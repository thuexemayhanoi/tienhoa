"""Tách kịch bản một tập.   python3 xuong/tach.py <thư mục tập> <thư mục tạm>
Lần 1 (chưa có giọng): ra loi.txt để đọc, seo.json. Lần 2 (đã có giong.json): ra thêm canh.json, phim.json (để quay), canh.csv, phu-de.srt khớp giọng thật.
Kịch bản: đầu file là `khóa: giá trị`; sau đó `# đoạn`, mỗi cảnh một dòng `hình | nhãn trên màn hình | lời đọc`."""
import sys, re, json, csv, pathlib
tap, tam = map(pathlib.Path, sys.argv[1:3]); tam.mkdir(parents=True, exist_ok=True)
dau, than = re.split(r'\n(?=# )', (tap / 'kich-ban.txt').read_text('utf8'), maxsplit=1)
K = dict(re.match(r'(\w+):\s*(.*)', l).groups() for l in dau.splitlines() if re.match(r'\w+:', l))
C, doan = [], ''
for so, l in enumerate(than.splitlines(), 1):
    l = l.strip()
    if l.startswith('# '): doan = l[2:]; continue
    if not l: continue
    p = [q.strip() for q in l.split('|')]
    if len(p) != 3: sys.exit(f'Dòng {so} cần đúng 3 phần cách nhau bằng dấu |: {l[:60]}')
    C.append(dict(doan=doan, hinh=p[0], nhan=[q.strip() for q in p[1].split('~')], loi=p[2]))
if len(K['tieude']) > 100: sys.exit(f"Tiêu đề dài {len(K['tieude'])} ký tự, YouTube cho tối đa 100")
(tam / 'loi.txt').write_text('\n\n'.join(c['loi'] for c in C) + '\n', 'utf8')
nguon = tap / 'nguon.md'; ngan = re.findall(r'^- \*\*(.+?)\*\*.*?<(https?://[^>]+)>', nguon.read_text('utf8'), re.M) if nguon.exists() else []
mo = K['mota'].replace('\\n', '\n') + ('\n\nNguồn khoa học:\n' + '\n'.join(f'• {a}: {b}' for a, b in ngan) if ngan else '') + '\n\nGiọng đọc trong phim là giọng AI.\n\n' + K['hashtag']
(tap / 'seo.json').write_text(json.dumps(dict(tap=int(K['tap']), ten=K['ten'], tieu_de=K['tieude'], mo_ta=mo, hashtag=K['hashtag'].split(), binh_luan_ghim=K['ghim'], danh_cho_tre_em=False), ensure_ascii=False, indent=1), 'utf8')
chu = sum(len(re.findall(r'\w+', c['loi'])) for c in C); print(f"{K['ten']}: {len(C)} cảnh, {chu} chữ")
if not (tam / 'giong.json').exists(): sys.exit(0)

G = json.loads((tam / 'giong.json').read_text('utf8'))
if [g['chu'] for g in G] != [c['loi'] for c in C]: sys.exit('Lời đã đổi sau khi đọc: chạy lại xuong/doc.py')
def cum(s, n=5):                                   # bẻ phụ đề thành cụm ngắn, ưu tiên ngắt ở dấu câu
    ra = []
    for ve in re.findall(r'[^,.?!:…]+[,.?!:…]*', s):
        w = ve.split()
        while w:
            k = len(w) if len(w) <= n else n if len(w) - n >= 2 else n - 1; ra.append(' '.join(w[:k])); w = w[k:]
    return ra
gio = lambda t: f'{int(t // 3600):02}:{int(t % 3600 // 60):02}:{int(t % 60):02},{int(round(t % 1 * 1000)) % 1000:03}'
S = []
for i, (c, g) in enumerate(zip(C, G)):
    c['bat_dau'] = g['bat_dau']; c['ket_thuc'] = G[i + 1]['bat_dau'] if i + 1 < len(G) else round(g['ket_thuc'] + 1.2, 3)
    m = cum(c['loi']); nang = [len(re.findall(r'\w+', q)) + (.8 if re.search(r'[.?!…]$', q) else .4 if q[-1] in ',:' else 0) for q in m]; t, d = g['bat_dau'], (g['ket_thuc'] - g['bat_dau']) / sum(nang)
    for q, n in zip(m, nang): S.append((t, t + n * d, q)); t += n * d
(tap / 'phu-de.srt').write_text('\n'.join(f'{i}\n{gio(a)} --> {gio(b)}\n{q}\n' for i, (a, b, q) in enumerate(S, 1)), 'utf8')
(tam / 'canh.json').write_text(json.dumps(C, ensure_ascii=False, indent=1), 'utf8')
with open(tap / 'canh.csv', 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f); w.writerow(['Cảnh', 'Đoạn', 'Bắt đầu (giây)', 'Dài (giây)', 'Hình', 'Nhãn trên màn hình', 'Lời đọc'])
    for i, c in enumerate(C, 1): w.writerow([i, c['doan'], round(c['bat_dau'], 1), round(c['ket_thuc'] - c['bat_dau'], 1), c['hinh'], ' / '.join(c['nhan']), c['loi']])
FPS = 24                                           # 24 hình một giây như phim chiếu rạp, quay nhanh hơn 30
K30 = lambda s: round(s * FPS)
(tam / 'phim.json').write_text(json.dumps(dict(fps=FPS, ten=K['ten'], canh=[dict(a=K30(c['bat_dau']) / FPS, d=(K30(c['ket_thuc']) - K30(c['bat_dau'])) / FPS, n=K30(c['ket_thuc']) - K30(c['bat_dau']), nhan=c['nhan']) for c in C], chu=[dict(a=round(a, 3), b=round(b, 3), chu=q) for a, b, q in S]), ensure_ascii=False), 'utf8')
dai = C[-1]['ket_thuc']; print(f'dài {int(dai // 60)}:{dai % 60:04.1f}', '' if 120 <= dai <= 175 else '⚠ ngoài khoảng 2:00–2:55')
