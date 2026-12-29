"""Đặt tiếng động và nhạc theo bảng cảnh: ai diễn gì, rơi lúc nào, hiện chữ lúc nào thì có tiếng đúng lúc đó.
    node xuong/may/bang.mjs <thư mục tập> <tạm>/phim.json <tạm>/bang.json && python3 xuong/goi-am.py <thư mục tập> <thư mục tạm>
Ghi ra <thư mục tập>/am.json. Muốn thêm hay bỏ tiếng của riêng tập nào thì viết <thư mục tập>/am-rieng.json: {"them": [[cảnh, giây, mã, dB]], "bo": [[cảnh, mã]], "nhac": {"cảnh": "NNxx"}}."""
import sys, json, pathlib, re
tap, tam = map(pathlib.Path, sys.argv[1:3]); P = json.loads((tam / 'phim.json').read_text('utf8'))['canh']; B = json.loads((tam / 'bang.json').read_text('utf8'))
rieng = json.loads((tap / 'am-rieng.json').read_text('utf8')) if (tap / 'am-rieng.json').exists() else {}
NEN = {'BC24': ('AT51', -19), 'BC27': ('AT51', -18), 'BC07': ('AT06', -16), 'BC26': ('AT06', -17), 'BC06': ('AT06', -17), 'BC18': ('AT56', -21), 'BC21': ('AT56', -20), 'BC31': ('AT56', -21), 'BC33': ('AT61', -21), 'BC34': ('AT61', -21),
       'BC17': ('AT40', -16), 'BC20': ('AT45', -15), 'BC32': ('AT41', -20), 'BC12': ('AT09', -20), 'BC11': ('AT32', -17), 'BC25': ('AT33', -20), 'BC09': ('AT56', -23), 'BC13': ('AT51', -21), 'BC16': ('AT51', -23)}
DAI = {'AT51': 16, 'AT06': 6, 'AT56': 16, 'AT61': 16, 'AT40': 2.6, 'AT45': 4.5, 'AT41': 4.9, 'AT09': 6, 'AT32': 6, 'AT33': 3}
KEU = {'SV42': ('AT53', -11, 2.6), 'SV40': ('AT53', -11, 2.2), 'SV39': ('AT52', -10, 0), 'de': ('AT52', -10, 0), 'SV34': ('AT50', -11, 0), 'khi': ('AT50', -12, 0), 'cao': ('AT37', -12, 0), 'SV15': ('AT36', -9, 0), 'SV43': ('AT43', -9, 0), 'SV54': ('AT43', -9, 0),
       'SV24': ('AT43', -12, 0), 'SV49': ('AT57', -11, 0), 'SV55': ('AT57', -12, 0), 'SV17': ('AT39', -14, 1.9), 'HU17': ('AT48', -6, 0), 'HU14': ('AT42', -9, 0), 'SV27': ('AT44', -11, 0), 'HU15': ('AT34', -8, 3), 'SV50': ('AT08', -9, 2.4), 'SV45': ('AT54', -9, 0), 'SV46': ('AT55', -12, 0), 'HU04': ('AT29', -7, 0), 'SV56': ('AT60', -13, 0)}
A, dung = [], {}
def cho(c, t, ma, db): A.append([c, round(max(0, t), 2), ma, db])
nhac = {0: 'NN01'}; n = len(P); quay = hd = ten = None
for i, (p, b) in enumerate(zip(P, B), 1):
    d, nh = p['d'], p['nhan'][0]; hinh = nh.startswith('HÓA ĐƠN'); mon = nh.startswith('MÓN'); phu = nh.startswith('TÁC DỤNG PHỤ')
    if b is None: continue
    if nh != '...' and not hinh and not b['ten']: cho(i, .06 * d + .12, 'AT05', -8)
    if 'SAU' in nh[-3:]: cho(i, 0, 'AT07', -6); cho(i, .35, 'AT08:2.2', -10); nhac[i] = 'NN11'; nhac[i + 1] = 'NN01'
    if nh.startswith('QUẦY'): cho(i, .45, 'AT11', -7); quay = i; nhac[i] = 'NN03'; nhac[i + 1] = 'NN01'
    if mon: cho(i, 0, 'AT19', -10); cho(i, .10 * d + .1, 'AT21', -11)
    if phu: cho(i, .08, 'AT12', -9)
    if hinh: cho(i, .1, 'AT13', -7); cho(i, max(.5, d - 1.35), 'AT14', -8); hd = i; nhac[i] = 'NN03'
    if b['ten']: cho(i, (.62 if any('sao@.5' in b['h'] for _ in [0]) else .42) * d - .35, 'AT15', -4); ten = i; nhac[i] = 'NN11'; nhac[i + 1] = 'NN12'
    q = [m for m in [NEN.get(b['b'])] if m]
    if 'mua' in b['h'].split() or re.search(r'\bmua\b', b['h']): q = [('AT32', -14)]
    for ma, db in q:
        L, t = DAI[ma], 0
        while t < d - .3: cho(i, t, f'{ma}:{min(L, d - t):.2f}', db); t += L - .25
    da = set()
    for h in b['h'].split():
        a, t0 = (h.split('@') + ['0'])[:2]; k = a.split(':')[0]; t = float(t0) * d
        if k == 'rung' and '.02' not in a and '.03' not in a and 'AT07' not in da: cho(i, t, 'AT07:1.4', -9); da.add('AT07')
        if k == 'chop' and t > .3 and not b['ten'] and t not in da: cho(i, t - .05, 'AT18:1.3' if any(v.get('tu') for v in b['v']) else 'AT38:1.2', -11); da.add(t)
        if k == 'sao' and 'AT38' not in da: cho(i, t, 'AT38:1.6', -13); da.add('AT38')
        if k == 'net' and 'AT19' not in da: cho(i, t, 'AT19', -11); da.add('AT19')
        if k == 'bot' and 'AT04' not in da and i % 2: cho(i, .2 * d, 'AT04:1.2', -14); da.add('AT04')
    for v in b['v']:
        if v['toi'] or v['m'] in ('DC05', 'DC07'): continue
        for m in v['dt'].split():
            a, t0 = (m.split('@') + ['0'])[:2]; k = a.split(':')[0]; t = float(t0) * d
            r = dict(roi=(t + .36, 'AT25', -8), nga=(t, 'AT26:1.2', -10), lonlen=(t, 'AT18', -10), raP=(t, 'AT10:1.3', -10), raT=(t, 'AT10:1.3', -10), vaoT=(t, 'AT19', -12), vaoP=(t, 'AT19', -12), moc=(t, 'AT17:.8', -13), lonc=(t, 'AT19', -11), lao=(t, 'AT19', -11), xuong=(t, 'AT01:1.2', -15)).get(k)
            if k == 'dam': r = (t + .1, 'AT28', -13)
            if r and r[1][:4] not in da: cho(i, *r); da.add(r[1][:4])
        for k, t0, *_ in v['ic']:
            r = {'!': ('AT22', -13), '?': ('AT23', -15), 'vo': ('AT20', -12), 'z': ('AT27:1.8', -13), 'gian': ('AT20', -14), 'tien': ('AT14', -12)}.get(k)
            if r and r[0][:4] not in da: cho(i, t0 * d, *r); da.add(r[0][:4])
        k = KEU.get(v['m'])
        if k and i - dung.get(k[0], -9) >= 3 and k[0] not in da: cho(i, (v.get('tu') or .12) * d, k[0] + (f':{min(k[2], d):.2f}' if k[2] else ''), k[1]); dung[k[0]] = i; da.add(k[0])
        if v['p'].get('sua'): cho(i, .05, 'AT58' if n > 5 and nh.startswith('BA TIẾNG') else 'AT57', -5)
gt = next((i for i, p in enumerate(P, 1) if any('giả tưởng' in q for q in p['nhan']) and i < (hd or n) and i > 5), None)
if gt: nhac[gt] = 'NN10'
nhac[n - 1] = nhac.get(n - 1) or 'NN13'; nhac[n] = 'NN13'; nhac.update({int(k): v for k, v in rieng.get('nhac', {}).items()})
A = [a for a in A if not any(a[0] == c and a[2].startswith(m) for c, m in rieng.get('bo', []))] + rieng.get('them', [])
truoc = None; N = []
for c in sorted(nhac):
    if nhac[c] != truoc and c <= n: N.append([c, 0.0, nhac[c], -7]); truoc = nhac[c]
A = N + sorted(A, key=lambda a: (a[0], a[1])); (tap / 'am.json').write_text('[\n' + ',\n'.join(' ' + json.dumps(a, ensure_ascii=False) for a in A) + '\n]\n', 'utf8'); print(f'{len(A)} tiếng, nhạc:', ' → '.join(f'{a[0]}:{a[2]}' for a in N))
