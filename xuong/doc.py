"""Đọc lời cho một hay nhiều tập bằng giọng Bi đã khóa.
    VIENEU_DIR=<thư mục có vieneu_tts.py> ~/.vieneu-tts/venv/bin/python xuong/doc.py <thư mục tạm của tập> [...]
Mỗi thư mục có loi.txt (mỗi đoạn cách nhau dòng trống là một cụm). Ra giong.flac, giong.json. Cụm nào đã đọc và không đổi chữ thì dùng lại."""
import sys, json, hashlib, pathlib, importlib.util, tempfile, time
G = pathlib.Path(__file__).resolve().parent.parent; s = importlib.util.spec_from_file_location('dg', G / 'cong-cu/doc-giong-mc.py'); dg = importlib.util.module_from_spec(s); s.loader.exec_module(dg); np, sf, vt, tp, SR = dg.np, dg.sf, dg.vt, dg.tp, dg.SR
may = vt.Engine(dg.N['precision']); lex = tp.Lexicon.load(None); giong = dg.pha_giong(may.tts); mau = may.speaker_embedding(sf.read(dg.BI / 'mau-goc-mc.flac', dtype='float32')[0]); asr = vt.make_asr(type('A', (), dict(asr=True, asr_model=None, threads=0))); khoa = hashlib.md5(json.dumps(dg.C, sort_keys=True).encode()).hexdigest()[:8]
for d in map(pathlib.Path, sys.argv[1:]):
    t0 = time.time(); kho = d / 'cum'; kho.mkdir(exist_ok=True); phan, moc, t = [], [], 0.; L = [q.strip() for q in (d / 'loi.txt').read_text('utf8').split('\n\n') if q.strip()]
    for i, chu in enumerate(L):
        h = hashlib.md5((khoa + chu).encode()).hexdigest()[:14]; f = kho / f'{h}.npy'
        if f.exists(): x = np.load(f); kq = json.loads((kho / f'{h}.json').read_text('utf8'))
        else: x, kq = dg.doc_cau(may, giong, mau, asr, lex, tp.to_spoken(chu, lex)); np.save(f, x); (kho / f'{h}.json').write_text(json.dumps(kq), 'utf8')
        if phan: phan.append(np.zeros(int(.3 * SR), np.float32)); t += .3
        moc.append(dict(bat_dau=round(t, 3), ket_thuc=round(t + len(x) / SR, 3), chu=chu, **kq)); phan.append(x); t += len(x) / SR
        if not kq['dat']: print('  nghe lại:', chu[:60], kq, flush=True)
    with tempfile.TemporaryDirectory() as tam: dg.lam_am(np.concatenate(phan), str(d / 'giong.wav'), tam)
    y, _ = sf.read(d / 'giong.wav'); sf.write(d / 'giong.flac', y, SR, subtype='PCM_16'); (d / 'giong.wav').unlink(); (d / 'giong.json').write_text(json.dumps(moc, ensure_ascii=False, indent=1), 'utf8')
    print(f"{d.name}: {t:.1f} giây lời, {sum(m['dat'] for m in moc)}/{len(moc)} cụm đạt, đọc mất {time.time() - t0:.0f} giây", flush=True)
