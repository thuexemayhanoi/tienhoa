"""Xuất toàn bộ âm thanh ra tep/*.ogg và đo.   python tai-san/am/lam-am.py [AT|NN] [mã...]
Tiếng −16 LUFS (tiếng ngắn đo theo RMS đỉnh), nhạc −18 LUFS, đỉnh ≤ −1 dBTP."""
import sys, json, csv, subprocess, tempfile, pathlib, importlib.util, shutil, re, numpy as np, soundfile as sf
G = pathlib.Path(__file__).resolve().parent; RA = G / 'tep'; RA.mkdir(exist_ok=True); SR = 48000
def nap(p, t): s = importlib.util.spec_from_file_location(t, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def lufs(f): e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; I = float(re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', e)[-1]); P = float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', e)[-1]); return I, P
def phan(x): S = np.abs(np.fft.rfft(x)) ** 2; q = np.fft.rfftfreq(len(x), 1 / SR); return S[q > 250].sum() / (S.sum() + 1e-12)
def ghi(x, ten, muc, nhac=False):
    from scipy.signal import butter, sosfilt, resample_poly
    lo = lambda x, k, f: sosfilt(butter(2, f, k, fs=SR, output='sos'), x)
    x = np.atleast_2d(np.asarray(x, float)); x = np.vstack([x, x]) if len(x) == 1 else x; x = np.nan_to_num(x - x.mean(1, keepdims=True)); x /= np.abs(x).max() + 1e-9; g = x.copy()
    for i in range(14):                                   # loa điện thoại không phát được tiếng quá trầm: nhạc thì bớt trầm, tiếng động thì thêm bồi âm
        if phan(x.mean(0)) >= (.38 if nhac else .30): break
        x = g - np.stack([lo(c, 'low', 190) for c in g]) * min(.9, .1 * (i + 1)) if nhac else x + .16 * np.stack([lo(np.tanh(c / (np.sqrt((c ** 2).mean()) + 1e-9) * 2.2), 'band', [280, 1700]) for c in g])
    if not nhac:
        e = np.sqrt((x ** 2).mean(0)); e = np.convolve(e, np.ones(960) / 960, 'same'); k = np.nonzero(e > e.max() * .003)[0]; x = x[:, max(0, k[0] - 480):k[-1] + 2400]; n = min(1200, x.shape[1] // 4); x[:, -n:] *= np.linspace(1, 0, n)
    x /= np.abs(x).max(); f = RA / ten; k = 1.
    for _ in range(5):
        y = x * k; c = 10 ** (-2.2 / 20); A = np.abs(y); y = np.where(A > c * .7, np.sign(y) * (c * .7 + c * .3 * np.tanh((A - c * .7) / (c * .3))), y); tp = max(np.abs(resample_poly(q, 4, 1)).max() for q in y); y *= min(1, 10 ** (-1.7 / 20) / tp)
        with tempfile.NamedTemporaryFile(suffix='.wav') as w: sf.write(w.name, y.T, SR, 'FLOAT'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w.name, '-c:a', 'libvorbis', '-q:a', '5', str(f)], check=True)
        if y.shape[1] < .45 * SR: break
        I, _p = lufs(f)
        if abs(I - muc) < .4: break
        k *= 10 ** (np.clip(muc - I, -12, 9) / 20)
    _i, _p = lufs(f)
    if _p > -1.: sf.write('/tmp/_g.wav', y.T * 10 ** ((-1.4 - _p) / 20), SR, 'FLOAT'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/_g.wav', '-c:a', 'libvorbis', '-q:a', '5', str(f)], check=True)
def main():
    am = nap(G.parent.parent / 'xuong/am.py', 'am'); ti = nap(G / 'tieng.py', 'ti'); nh = nap(G / 'nhac.py', 'nh'); B = list(csv.DictReader(open(G.parent / 'bang-tai-san-10-tap.csv', encoding='utf-8-sig'))); loc = sys.argv[1:]
    CU = dict(zip(['Còi trượt rơi tự do', 'Gió rít', 'Rơi tõm', 'Bong bóng ục ục', 'Thẻ giấy rơi', 'Nền dưới nước', 'Cú đùng', 'Tiếng gầm', 'Dế đêm', 'Chạy tán loạn'], [am.sao, am.gio, am.tom, am.uc, am.the, lambda: am.nuoc(6), am.dung, am.gam, lambda: am.de(6), am.chay])); MOI = dict(ti.MOI); D = []
    for loai, nhom, muc in (('AT', 'Tiếng động', -16), ('NN', 'Nhạc nền', -18)):
        for i, b in enumerate([b for b in B if b['Nhóm'] == nhom], 1):
            ma, ten = f'{loai}{i:02d}', b['Tài sản']; f = RA / f'{ma}.ogg'; muon = re.search(r'\((AT\d+)\)', b['Tình trạng']); nguon = 'tự làm'
            if muon or b.get('Ghi chú', '').startswith('từ bi-video'): nguon = 'bi-video ' + (muon.group(1) if muon else b['Ghi chú'].split()[-1])
            if not loc or loai in loc or ma in loc:
                if muon: shutil.copy(pathlib.Path('/home/claude/thuexemayhanoi/bi-video/tai-san/am/tep') / f'{muon.group(1)}.ogg', f)
                elif nguon == 'tự làm': ghi((getattr(nh, f'nn{i:02d}') if loai == 'NN' else ti.DO.get(ten) or CU.get(ten) or MOI[ten])(), f.name, muc, loai == 'NN')
            I, P = lufs(f); x, sr = sf.read(f); x = x.mean(1); d = len(x) / sr; S = np.abs(np.fft.rfft(x)); q = np.fft.rfftfreq(len(x), 1 / sr); dien = phan(x); tam = float((q * S ** 2).sum() / (S ** 2).sum()); e = np.sqrt(np.convolve(x ** 2, np.ones(2400) / 2400, 'same')); lang = float((e < e.max() * .003).mean())
            D.append(dict(ma=ma, ten=ten, nguon=nguon, dai=round(d, 2), lufs=round(I, 1), dinh=round(P, 1), phan_loa_dien_thoai=round(float(dien), 2), trong_tam_hz=round(tam), lang=round(lang, 2)))
    (G / 'do-am.json').write_text(json.dumps(D, ensure_ascii=False, indent=1), 'utf8')
    for x in D: print(*x.values(), sep=' | ')
if __name__ == '__main__': main()
