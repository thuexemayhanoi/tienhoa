"""Đọc kịch bản bằng giọng MC Bi đã khóa trong tai-san/giong-bi/giong-mc.json.

    VIENEU_DIR=<thư mục chứa vieneu_tts.py>  ~/.vieneu-tts/venv/bin/python cong-cu/doc-giong-mc.py kichban.txt ra.wav

Dòng trống = hết đoạn. Ra .wav hoặc .mp3, kèm .json cùng tên ghi mốc thời gian từng câu để dựng hình.
Mỗi câu được đọc lại tới khi đúng lời, đúng cao độ và giống giọng mẫu, nên giọng không trôi giữa các tập.
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path
import librosa, numpy as np, soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt
sys.path.insert(0, os.environ.get('VIENEU_DIR', '.'))
import audio_qa as aq, textproc as tp, vieneu_tts as vt

BI = Path(__file__).resolve().parent.parent / 'tai-san' / os.environ.get('GIONG', 'giong-bi')   # GIONG=giong-ke: người kể của kênh tiến hóa
C = json.loads((BI / 'giong-mc.json').read_text('utf8'))
N, CH, NG, AM = C['nguon'], C['chuan'], C['nghi_giay'], C['am']
SR = 48000


def pha_giong(tts):
    don_vi = lambda v: v / np.linalg.norm(v)
    emb = lambda ten: np.asarray(tts.get_preset_voice(ten)['speaker_emb'], np.float32)
    v = don_vi(sum(w * don_vi(emb(ten)) for ten, w in N['pha_giong'].items()))
    return {'speaker_emb': v * np.linalg.norm(emb(N['nhip_theo'])), 'codes': tts.get_preset_voice(N['nhip_theo'])['codes']}


def cao_do(x):
    f, co, _ = librosa.pyin(librosa.resample(x, orig_sr=SR, target_sr=16000), fmin=85, fmax=420, sr=16000, frame_length=1024)
    return float(np.nanmedian(f[co])) if co.any() else 0.0


def rut_nghi(x):
    """Cắt lặng hai đầu, chỗ nghỉ trong câu dài quá mức thì rút lại."""
    h = SR // 100; n = len(x) // h
    e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    im = e < np.percentile(e, 95) - 36
    ra, a = [], 0
    while a < n:
        b = a
        while b < n and im[b] == im[a]: b += 1
        d, dai = x[a * h:b * h], (b - a) * .01
        if im[a]:
            giu = .03 if a == 0 else .08 if b == n else min(dai, NG['trong_cau_toi_da'])
            if giu < dai:
                m = int(giu * SR / 2); d = np.concatenate([d[:m], d[-m:]])
        ra.append(d); a = b
    return np.concatenate(ra)


def doc_cau(may, giong, mau, asr, lex, chu):
    """Đọc một câu, đổi seed tới khi đạt chuẩn; không đạt thì lấy bản tốt nhất."""
    chuan_hoa = may.norm(chu); tot = None; cho = []
    def xet(re, x, seed, f0, giong_mau):   # nghe lại lời: bước tốn nhất nên chỉ làm khi bản này còn cơ hội thắng
        nonlocal tot
        sai = aq.cer(chuan_hoa, may.norm(tp.to_spoken(asr.transcribe(x, SR), lex))); diem = re + max(0, sai / CH['sai_loi_toi_da'] - 1)
        if tot is None or diem < tot[0]:
            tot = (diem, x, dict(seed=seed, f0=round(f0), giong_mau=round(giong_mau, 2), sai_loi=round(sai, 2), dat=bool(diem == 0)))
    for seed in N['seed']:
        np.random.seed(seed)
        x = np.asarray(may.tts.infer(chu, voice=giong, apply_watermark=False, temperature=N['temperature'],
                                     **({'phoneme_dict': lex.phoneme} if lex.phoneme else {})), np.float32)
        f0 = cao_do(x); lech = abs(12 * np.log2(f0 / CH['f0_hz'])) if f0 else 99
        giong_mau = float(mau @ may.speaker_embedding(x))
        re = sum(max(0, v - 1) for v in (lech / CH['lech_f0_toi_da_nua_cung'], CH['giong_mau_toi_thieu'] / max(giong_mau, .01)))
        if re: cho.append((re, len(cho), x, seed, f0, giong_mau)); continue
        xet(re, x, seed, f0, giong_mau)
        if tot[0] == 0: break
    else:
        for re, _, *q in sorted(cho, key=lambda v: v[:2]):
            if tot is None or re < tot[0]: xet(re, *q)
    x = rut_nghi(tot[1]); so = tp.count_syllables(chuan_hoa)
    x = aq.stretch(x, SR, float(np.clip(CH['chu_moi_giay'] * len(x) / SR / so, 1.09, 1.25)))   # nhanh hơn giọng gốc trung bình 15%
    return np.asarray(x, np.float32), tot[2]


def lam_am(x, ra, tam):
    """Chất ấm phòng thu: dày trầm, bớt gắt, bão hòa nhẹ, vang ngắn."""
    a, b = f'{tam}/a.wav', f'{tam}/b.wav'
    sf.write(a, x / np.abs(x).max() * .7, SR)
    loc = (f"highpass=f=70,equalizer=f=210:t=q:w=0.8:g={AM['day_210hz_db']},equalizer=f=420:t=q:w=1.2:g=-1,"
           'equalizer=f=2900:t=q:w=1.4:g=-1.2,equalizer=f=5000:t=q:w=1.2:g=1,highshelf=f=9500:g=-1,deesser=i=0.25,'
           'acompressor=threshold=-22dB:ratio=2.2:attack=14:release=140:makeup=2')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', loc, '-c:a', 'pcm_f32le', b], check=True)
    z, _ = sf.read(b); z = z / np.abs(z).max() * .7
    z = .7 * z + .24 * np.tanh(2.2 * z) / np.tanh(2.2)
    t = np.arange(int(.55 * SR)) / SR
    ir = np.random.default_rng(1).standard_normal((len(t), 2)) * np.exp(-13.8 * t)[:, None]
    ir = sosfilt(butter(2, [250, 5200], 'band', fs=SR, output='sos'), ir, axis=0)
    ir = np.vstack([np.zeros((SR // 50, 2)), ir / np.sqrt((ir ** 2).sum(0))])
    m = np.stack([fftconvolve(z, ir[:, c]) for c in (0, 1)], 1) * 10 ** (AM['vang_phong_db'] / 20)
    m[:len(z)] += z[:, None]
    sf.write(a, m[:len(z) + SR // 4], SR, subtype='FLOAT')
    ma = ['-c:a', 'libmp3lame', '-b:a', '192k'] if ra.endswith('.mp3') else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-af', f"afade=t=out:st={len(z) / SR:.3f}:d=0.24,loudnorm=I={AM['lufs']}:TP=-1.5:LRA=8",
                    '-ar', str(SR), '-metadata', 'comment=AI-generated voice', *ma, ra], check=True)


def main(kichban, ra):
    may = vt.Engine(N['precision']); lex = tp.Lexicon.load(None); giong = pha_giong(may.tts)
    mau = may.speaker_embedding(sf.read(BI / 'mau-goc-mc.flac', dtype='float32')[0])
    asr = vt.make_asr(type('A', (), dict(asr=True, asr_model=None, threads=0)))
    phan, moc, t = [], [], 0.0
    for doan in (d for d in Path(kichban).read_text('utf-8-sig').split('\n\n') if d.strip()):
        nhom = ['']                                   # gộp câu ngắn thành cụm tối đa 220 ký tự để ngữ điệu liền mạch
        for c in tp.split_sentences(' '.join(doan.split())):
            if nhom[-1] and len(nhom[-1]) + len(c) > 220: nhom.append('')
            nhom[-1] = f'{nhom[-1]} {c}'.strip()
        for i, chu in enumerate(nhom):
            if phan:
                nghi = NG['giua_doan'] if i == 0 else NG['giua_cau']
                phan.append(np.zeros(int(nghi * SR), np.float32)); t += nghi
            x, kq = doc_cau(may, giong, mau, asr, lex, tp.to_spoken(chu, lex))
            moc.append(dict(bat_dau=round(t, 3), ket_thuc=round(t + len(x) / SR, 3), chu=chu, **kq))
            phan.append(x); t += len(x) / SR
            print(('ĐẠT ' if kq['dat'] else 'NGHE LẠI ') + json.dumps(moc[-1], ensure_ascii=False), flush=True)
    with tempfile.TemporaryDirectory() as tam: lam_am(np.concatenate(phan), ra, tam)
    Path(ra).with_suffix('.json').write_text(json.dumps(moc, ensure_ascii=False, indent=1), 'utf8')
    print(f"{ra}: {t:.1f} giây, {sum(m['dat'] for m in moc)}/{len(moc)} cụm đạt chuẩn")


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
