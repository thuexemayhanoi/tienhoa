"""Tiếng động tự làm: 10 tiếng đầu lấy từ xuong/am.py, 22 tiếng mới dưới đây."""
import numpy as np, importlib.util, pathlib
_s = importlib.util.spec_from_file_location('nc', pathlib.Path(__file__).with_name('nhac-cu.py')); nc = importlib.util.module_from_spec(_s); _s.loader.exec_module(nc); SR = nc.SR
T, on, loc, quet, rang, bao = nc.T, nc.on, nc.loc, nc.quet, nc.rang, nc.bao; RG = np.random.default_rng(5)
def ghep(d, *L):
    x = np.zeros(int(d * SR))
    for t, q, k in L: i = int(t * SR); m = min(len(q), len(x) - i); x[i:i + m] += q[:max(0, m)] * k
    return x
def chuong_quay(): return ghep(1.5, (0, nc.chuong(2093, 1.2), .6), (.13, nc.chuong(2637, 1.3), .5))
def tac_dung_phu(): return ghep(1.7, *[(.0 + i * .19, nc.tuba(f, .17), .8) for i, f in enumerate((196, 185, 174.6))], (.57, nc.ken(np.float64(164.8), .75, 700) * (1 + .5 * np.sin(2 * np.pi * 7 * T(.8))), .9), (.57, nc.com(.4, 150), .7))
def lo_ten(): t = T(.5); return ghep(2.8, (0, loc(on(.5), 'band', [500, 6000]) * (t / .5) ** 3, .7), (.5, nc.cai(2, 48), 1.5), (.5, nc.chum(2.2), .8), (.5, nc.hop(146.8, 1.3), .5), (.5, nc.ken(73.4, 1.3, 1100), .5))
def xoet(): t = T(.11); q = lambda: loc(on(.11), 'band', [3200, 11000]) * np.exp(-((t - .05) / .03) ** 2); return ghep(.5, (0, q(), 1), (.13, q(), 1.2), (.17, quet(np.full(3000, 3900.)) * np.exp(-np.arange(3000) / 500), .35))
def phut(): t = T(.9); e = np.exp(-t * 3.4) * np.minimum(1, t / .01); return loc(on(.9), 'band', [250, 2600]) * e * (1 + .7 * np.sign(np.sin(2 * np.pi * (38 - 22 * t) * t))) + .5 * rang(95 - 45 * t, 6) * e * .5
def tuot(): t = T(1.1); f = 420 + 900 * t + 60 * np.sin(2 * np.pi * 23 * t); return (rang(f, 5) * .35 + loc(on(1.1), 'band', [1200, 5200]) * .35) * bao(len(t), .03, .12) * (1 + .3 * np.sin(2 * np.pi * 31 * t))
def click_hang(): c = lambda: loc(on(.006), 'band', [7000, 18000]); L = [(i * .055, c(), 1.) for i in range(7)] + [(.9 + i * .045, c(), 1.) for i in range(9)]; x = ghep(2.4, *L); return x + sum(np.roll(x, int(d * SR)) * k for d, k in ((.21, .34), (.38, .2), (.6, .1)))
def doi_bay(): return sum(ghep(2., *[(a + i * (.075 + .01 * j), loc(on(.05), 'band', [180, 1500]) * np.hanning(int(.05 * SR)), .8 * np.sin(np.pi * min(1, (a + i * .08) / 2))) for i in range(22)]) for j, a in enumerate((0, .13, .31, .4))) + sum(ghep(2., (t, quet(np.linspace(8200, 5200, int(.05 * SR))) * np.hanning(int(.05 * SR)), .22)) for t in (.3, .42, .95, 1.3, 1.36))
def dung_nham(): x = loc(on(3.2), 'low', 110) * 1.8 * bao(int(3.2 * SR), .3, .5); L = [];  [L.append((t, (lambda q, f: quet(f * (1 + 1.2 * q / .16)) * np.exp(-((q - .07) / .045) ** 2))(T(.16), RG.uniform(65, 170)), RG.uniform(.4, 1.))) for t in np.sort(RG.uniform(0, 2.9, 26))]; return x + ghep(3.2, *L) + loc(on(3.2), 'high', 4000) * .05 * bao(int(3.2 * SR), .3, .5)
def tia_nong(): q = lambda: loc(on(.018), 'band', [900, 9000]) * np.exp(-T(.018) * 190); return ghep(1.4, *[(i * .021, q(), 1. * (1 - i / 60)) for i in range(50)]) + loc(on(1.4), 'high', 5000) * .16 * bao(int(1.4 * SR), .02, .6)
def ran_xi(): t = T(1.6); return loc(on(1.6), 'band', [3800, 12000]) * bao(len(t), .12, .5) * (1 + .25 * np.sin(2 * np.pi * 9 * t)) + ghep(1.6, *[(.9 + i * .034, loc(on(.012), 'band', [2500, 9000]), .5) for i in range(16)])
def dien(): t = T(1.3); g = (loc(on(1.3), 'low', 28) * 9 > .15).astype(float); g = loc(g, 'low', 300); return (np.sign(quet(np.full(len(t), 100.))) * .35 + loc(on(1.3), 'high', 3000) * .8) * g * bao(len(t), .003, .3) + ghep(1.3, (0, loc(on(.05), 'band', [600, 14000]) * np.exp(-T(.05) * 80), 1.8))
def phun(): t = T(1.5); return loc(on(1.5), 'band', [700, 7000]) * bao(len(t), .04, .5) * (.8 + .2 * np.sin(2 * np.pi * 13 * t)) + ghep(1.5, *[(a, quet(np.linspace(700, 1500, 1700)) * np.hanning(1700), .3) for a in RG.uniform(.6, 1.4, 9)])
def chan_ret(): return ghep(1.8, *[(i * .036 + RG.uniform(0, .008), nc.mo(.05, RG.uniform(1500, 3100)), .5 + .4 * np.sin(i * .5)) for i in range(48)])
def dam(): t = T(.05); return ghep(1.1, (0, loc(on(.12), 'band', [400, 4000]) * (T(.12) / .12) ** 2, .5), (.12, loc(on(.05), 'band', [900, 15000]) * np.exp(-t * 90), 2.2), (.12, nc.dap(.4), 1.5), (.135, loc(on(.04), 'high', 5000) * np.exp(-T(.04) * 110), 1.4), (.2, sum(np.pad(quet(np.linspace(f, f * 1.8, 2600)) * np.hanning(2600), (int(a * SR), 0))[:int(.6 * SR)] if False else np.concatenate([np.zeros(int(a * SR)), quet(np.linspace(f, f * 1.8, 2600)) * np.hanning(2600), np.zeros(int(.7 * SR) - int(a * SR) - 2600)]) for a, f in ((0, 500), (.1, 700), (.2, 420), (.33, 800))), .35))
def ken_ket(): t = T(1.9); f = 210 + 70 * np.sin(2 * np.pi * .55 * t) + 12 * np.sin(2 * np.pi * 3 * t); x = np.maximum(0, quet(f * .16)) ** 6 * loc(on(1.9), 'band', [300, 2600]) * 2 + rang(f, 9) * .16 * (np.sin(2 * np.pi * .55 * t) ** 2); return x * bao(len(t), .1, .3) + ghep(1.9, (.9, nc.mo(.2, 300), .5))
def giong_thu(f, d, F, tho=.2, rung=0, meo=1.): t = T(d); q = f(t / d) * (1 + rung * np.sin(2 * np.pi * 27 * t)); x = np.tanh(rang(q, 22) * meo) + on(d) * tho; return sum(loc(x, 'band', [a * .82, a * 1.2]) * k for a, k in F) * bao(len(t), .02, .12)
def khi(): h = lambda p: giong_thu(lambda u: p * (1 + .5 * np.sin(np.pi * u)), .15, [(900, 1), (1700, .9), (3200, .4)], .15); return ghep(1.9, *[(i * .2, h(330 + i * 45), .8 + i * .05) for i in range(5)], (1.08, giong_thu(lambda u: 900 + 500 * np.sin(np.pi * u), .5, [(1300, 1), (2600, .9)], .15, .12), 1.1))
def de_keu(): return ghep(1.6, (0, giong_thu(lambda u: 300 - 40 * u, 1.3, [(700, 1), (1500, .8), (2700, .4)], .1) * (1 + .75 * np.sin(2 * np.pi * 8.5 * T(1.3))), 1))
def su_tu(): return ghep(2.8, (0, giong_thu(lambda u: 85 + 55 * np.sin(np.pi * u ** .6) - 20 * u, 2.5, [(260, 1.3), (520, 1), (1050, .5), (2300, .16)], .5, .22, 2.6), 1.3))
def sua(p, d=.17): return giong_thu(lambda u: p * (1.25 - .55 * u), d, [(620, 1), (1250, .9), (2500, .3)], .35, 0, 1.8)
def ba_dau(): return ghep(2.2, (0, sua(300), 1), (.11, sua(420, .13), .8), (.24, sua(170, .24), 1.2), (.62, sua(300), 1), (.70, sua(420, .13), .8), (.80, sua(170, .24), 1.2), (1.2, sua(520, .09), .7), (1.5, sua(170, .3), 1.2))
def xich(): return ghep(1.9, *[(t, sum(np.sin(2 * np.pi * f * T(.16)) * np.exp(-T(.16) * k) for f, k in ((RG.uniform(1700, 2600), 30), (RG.uniform(3300, 5200), 44), (RG.uniform(6000, 8000), 60))), RG.uniform(.35, .9)) for t in np.sort(RG.uniform(0, 1.7, 26))]) + loc(on(1.9), 'band', [1500, 5000]) * .06 * bao(int(1.9 * SR), .1, .3)
def trong_dinh(): return ghep(3.4, (0, nc.cai(1.6, 70), 1.2), (.55, nc.cai(1.6, 70), .9), (1.1, nc.cai(1.6, 70), 1.2), (1.32, nc.mo(.2, 620), .4), (1.54, nc.mo(.2, 620), .4), (1.76, nc.cai(1.6, 70), 1.4))
def giong(ten, ha, ham, meo):                                     # giọng người (máy đọc VieNeu, Hải Đăng) giả tiếng thú, hạ/nâng giọng rồi làm rạn
    import soundfile as sf
    x, r = sf.read(pathlib.Path(__file__).parent / 'giong' / f'{ten}.ogg'); y = np.interp(np.arange(0, len(x), ha * r / SR), np.arange(len(x)), x); y = y[-int(3.6 * SR):] if len(y) > 3.6 * SR else y; t = np.arange(len(y)) / SR; y = y * np.minimum(1, t / .12) * (1 + ham * np.sign(np.sin(2 * np.pi * 37 * t))); return np.tanh(y / np.abs(y).max() * meo)
def do_san(ten):                                                  # tiếng đã dò thông số bằng do-tieng.py
    import json; s = importlib.util.spec_from_file_location('dt', pathlib.Path(__file__).with_name('do-tieng.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.M[ten][0](json.loads(pathlib.Path(__file__).with_name('thong-so.json').read_text('utf8'))[ten]['p'])
def mau(ten):                                                     # mẫu thu sẵn trong giong/, về 48 kHz một kênh
    import soundfile as sf
    x, r = sf.read(pathlib.Path(__file__).parent / 'giong' / f'{ten}.ogg'); x = x.mean(1) if x.ndim > 1 else x; return np.interp(np.arange(0, len(x), r / SR), np.arange(len(x)), x)
def cao(x, k): return np.interp(np.arange(0, len(x), k), np.arange(len(x)), x)
def gon(x): e = np.convolve(np.abs(x), np.ones(960) / 960, 'same'); k = np.nonzero(e > e.max() * .06)[0]; return x[k[0]:k[-1]]
def chuan(*L): return [(t, y / (np.abs(y).max() + 1e-9), k) for t, y, k in L]
def ba_cho(): d = gon(mau('cho')); return ghep(3.4, *chuan((0, d, 1), (.28, cao(d, 1.3), .75), (.6, cao(d, .8), 1)))                       # chó của kênh Bi sủa ba giọng
def thuyen(): y = gon(mau('cua')); return ghep(3.2, *chuan((.1, cao(y, .9), .6), (1.5, cao(y[::-1].copy(), .99), .48), (0, mau('song'), .45)))    # tiếng gỗ rít trên nền sóng
def soi_dac():                                                    # dung nham: ít bọt, to, trầm, kêu "ục" chậm
    q = np.random.default_rng(3); x = np.zeros(3 * SR)
    for t in np.sort(q.uniform(0, 2.75, 16)): w = q.uniform(.05, .17); m = int(w * SR); u = np.arange(m) / SR; f = q.uniform(150, 500); y = np.sin(2 * np.pi * np.cumsum(f * (1 + 2.4 * (u / w) ** 2)) / SR) * np.sin(np.pi * u / w) ** 1.5 * q.uniform(.3, 1); i = int(t * SR); x[i:i + m] += y[:len(x) - i]
    return x
def dap_canh():
    q = np.random.default_rng(4); x = np.zeros(int(2.2 * SR)); m = int(.1 * SR)
    for _ in range(2):
        t = q.uniform(0, .3)
        while t < 1.95: y = loc(q.standard_normal(m + 400), 'band', [90, 700])[400:] * np.exp(-np.linspace(0, 5, m)) * np.minimum(1, np.arange(m) / 60); i = int(t * SR); x[i:i + m] += y[:len(x) - i] * q.uniform(.5, 1); t += 1 / 8 * q.uniform(.9, 1.1)
    for a in (.3, .42, .95, 1.3, 1.36): y = quet(np.linspace(7600, 5000, m // 2)) * np.hanning(m // 2); i = int(a * SR); x[i:i + len(y)] += y * np.abs(x).max() * .10    # vài tiếng chíp
    return x
def chay_loan():                                                  # nhiều người chạy trên đất: cắt từng bước chân trong mẫu rồi rải lại
    b = mau('buoc'); e = np.convolve(np.abs(b), np.ones(960) / 960, 'same'); K = np.nonzero(np.diff((e > e.max() * .25).astype(int)) == 1)[0]; S = []; l = -9999; q = np.random.default_rng(2)
    for i in K:
        if i - l > .12 * SR: y = b[max(0, i - 240):i + int(.16 * SR)]; S.append(y * np.linspace(1, 0, len(y))); l = i
    L = []
    for _ in range(2):
        t = q.uniform(0, .2); v = 3.4 * q.uniform(.92, 1.08); p = .9 * q.uniform(.9, 1.12); k = q.uniform(.5, 1)
        while t < 2.1: L.append((t, cao(S[q.integers(len(S))], p), k * q.uniform(.7, 1))); t += 1 / v * q.uniform(.94, 1.06)
    return ghep(2.3, *chuan(*L))
DO = {t: (lambda t=t: do_san(t)) for t in ('Dê kêu', 'Rắn xì', 'Phun nước', 'Rơi tõm', 'Gió rít', 'Xích kéo', 'Điện giật')} | {'Sư tử gầm': lambda: giong('gao', .38, .6, 4), 'Tiếng gầm': lambda: giong('gam', .38, .6, 4), 'Khỉ kêu': lambda: giong('khi', 1.8, 0, 4), 'Ba tiếng sủa lệch nhau': ba_cho, 'Thuyền gỗ kẽo kẹt': thuyen, 'Dung nham sôi': soi_dac, 'Dơi bay': dap_canh, 'Chạy tán loạn': chay_loan}
MOI = [('Chuông quầy mượn đồ', chuong_quay), ('Nhấn "tác dụng phụ"', tac_dung_phu), ('Lộ tên quái vật', lo_ten), ('Xoẹt cắt', xoet), ('Phụt nhớt', phut), ('Trượt dài tuột tay', tuot), ('Tiếng click dội hang', click_hang), ('Dơi bay', doi_bay), ('Dung nham sôi', dung_nham), ('Tia nóng tạch tạch', tia_nong), ('Rắn xì', ran_xi), ('Điện giật', dien), ('Phun nước', phun), ('Chân rết lách cách', chan_ret), ('Cú đấm tôm tít', dam), ('Thuyền gỗ kẽo kẹt', ken_ket), ('Khỉ kêu', khi), ('Dê kêu', de_keu), ('Sư tử gầm', su_tu), ('Ba tiếng sủa lệch nhau', ba_dau), ('Xích kéo', xich), ('Trống đình', trong_dinh)]
