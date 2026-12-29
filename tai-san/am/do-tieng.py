"""Dò thông số để tiếng tổng hợp nghe giống thật: tai máy CED chấm, máy đổi thông số dần.  python do-tieng.py [tên...]  -> thong-so.json"""
import sys, json, time, pathlib, importlib.util, numpy as np
from scipy.signal import lfilter, resample_poly
G = pathlib.Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('nc', G / 'nhac-cu.py'); nc = importlib.util.module_from_spec(_s); _s.loader.exec_module(nc); SR, T, loc, quet, bao = nc.SR, nc.T, nc.loc, nc.quet, nc.bao
def cong(x, f, q): r = np.exp(-np.pi * f / q / SR); w = 2 * np.pi * f / SR; return lfilter([1 - r], [1, -2 * r * np.cos(w), r * r], x)
def nhieu(d, s=0): return np.random.default_rng(s).standard_normal(int(d * SR))
def cham(d, f, s): n = int(d * f) + 3; return np.interp(np.arange(int(d * SR)) / SR * f, np.arange(n), np.random.default_rng(s).standard_normal(n))
def hong(d, f0, cong_, rung=.02, ran=0., tho=.2, F=((600, 6, 1),), dut=0., sac=.5):        # thanh quản: xung + rạn tiếng (hạ âm) + hơi, qua các cộng hưởng
    n = int(d * SR); u = np.linspace(0, 1, n); f = f0 * np.interp(u, np.linspace(0, 1, len(cong_)), cong_) * (1 + rung * cham(d, 30, 1)); ph = np.cumsum(f) / SR; p = ph % 1; x = np.where(p < sac, .5 - .5 * np.cos(np.pi * p / sac), np.where(p < sac * 1.3, np.cos(np.pi / 2 * (p - sac) / (sac * .3)), 0)); x = np.diff(x, prepend=0) * 30
    x = x * (1 + ran * np.sign(np.sin(np.pi * ph)) + ran * .7 * np.sin(2 * np.pi * ph / 3 + 2 * cham(d, 12, 2))) * (1 - dut * (cham(d, 45, 3) > .7)) + tho * nhieu(d, 4) * (.5 + p); return sum(cong(x, a, q) * k for a, q, k in F)
def nhip(d, L): 
    x = np.zeros(int(d * SR))
    for t, q in L: i = int(t * SR); m = min(len(q), len(x) - i); x[i:i + m] += q[:max(0, m)]
    return x
# mỗi tiếng: (hàm theo thông số, khoảng thông số, nhãn cần nghe ra)
def su_tu(p): d = 2.4; return hong(d, p['f'], [.7, 1.25, 1.35, 1.1, .75, .5], p['r'], p['ran'], p['tho'], ((p['f1'], p['q'], 1), (p['f2'], p['q'], .8), (p['f3'], 5, p['g3'])), p['dut'], p['sac']) * bao(int(d * SR), .25, 1.)
def gam(p): d = 2.6; x = su_tu(p); y = np.interp(np.linspace(0, len(x), int(d * SR)), np.arange(len(x)), x); return np.tanh(y / np.abs(y).max() * p['meo']) + .5 * loc(nhieu(d, 9), 'band', [120, 900]) * p['gio'] * bao(int(d * SR), .5, 1.)
def de(p): d = p['d']; e = 1 + p['am'] * np.sin(2 * np.pi * p['tr'] * T(d)); n = min(len(e), int(d * SR)); x = hong(d, p['f'], [.9, 1.08, 1.05, 1, .92], p['r'], p['ran'], p['tho'], ((p['f1'], p['q'], 1), (p['f2'], p['q'], .9), (p['f3'], 7, .5)), 0, p['sac']); return x[:n] * e[:n] * bao(n, .04, .15)
def xi(p): d = 1.7; return loc(nhieu(d), 'band', [p['a'], min(22000, p['a'] + p['b'])]) * bao(int(d * SR), p['v'], .5) * (1 + p['m'] * cham(d, 18, 2))
def phun(p): d = 1.6; return loc(nhieu(d), 'band', [p['a'], min(22000, p['a'] + p['b'])]) * bao(int(d * SR), .05, .5) * (1 + p['m'] * cham(d, p['n'], 2)) + p['g'] * nhip(d, [(t, quet(np.linspace(f, f * p['len'], 1400)) * np.hanning(1400)) for t, f in zip(np.random.default_rng(3).uniform(0, 1.5, int(p['k'])), np.random.default_rng(4).uniform(350, 2400, int(p['k'])))])
def tom(p): d = 1.6; t = T(d); x = loc(nhieu(d), 'band', [p['a'], min(22000, p['a'] + p['b'])]) * (np.exp(-t * p['k1']) + p['h'] * np.exp(-((t - .28) / .11) ** 2)) + p['l'] * loc(nhieu(d, 2), 'low', 300) * np.exp(-t * 14) * 3; r = np.random.default_rng(3); return x + p['g'] * nhip(d, [(a, quet(np.linspace(f, f * p['len'], 1700)) * np.hanning(1700)) for a, f in zip(r.uniform(.05, 1.4, int(p['k'])) ** 1.3, r.uniform(300, 1900, int(p['k'])))])
def gio(p): d = 2.4; t = T(d); c = p['f'] * (1 + p['m'] * cham(d, 2.4, 5)); x = nhieu(d); y = np.zeros(len(x)); b = 2400; w = np.hanning(2 * b)
def gio(p):
    d = 2.4; x = nhieu(d); lo = loc(x, 'low', p['a']); m1 = loc(x, 'band', [p['f'], p['f'] * p['w']]); m2 = loc(x, 'band', [p['f'] * 1.5, p['f'] * 1.5 * p['w']]); k = np.clip(.5 + .5 * cham(d, 2.2, 5), 0, 1); return (lo * p['l'] + m1 * k * 2 + m2 * (1 - k) * 2) * (1 + p['m'] * cham(d, 5, 6)) * bao(len(x), .4, .5)
def ket(p): d = 1.8; r = p['n'] * (1 + p['m'] * cham(d, 4, 2)); x = np.diff((np.cumsum(np.abs(r)) / SR) % 1, prepend=0); x = (x < -.5) * 1. * (1 + .5 * cham(d, 60, 3)); return sum(cong(x, a, p['q']) * k for a, k in ((p['f1'], 1), (p['f2'], .8), (p['f3'], .5))) * bao(int(d * SR), .15, .3)
def xich(p): r = np.random.default_rng(6); d = 1.8; return nhip(d, [(t, sum(np.sin(2 * np.pi * f * T(.2) * 1) * np.exp(-T(.2) * p['k']) for f in r.uniform(p['a'], p['a'] * p['b'], 7)) * r.uniform(.3, 1) + loc(nhieu(.2, i), 'high', 3000) * np.exp(-T(.2) * 200) * p['on']) for i, t in enumerate(np.sort(r.uniform(0, 1.55, int(p['n']))))])
def canh(p): d = 2.; r = np.random.default_rng(8); return nhip(d, [(b / p['n'] + a + r.uniform(0, .012), loc(nhieu(.09, b), 'band', [p['a'], p['a'] * p['b']]) * np.hanning(int(.09 * SR)) ** p['e'] * r.uniform(.5, 1)) for a in np.linspace(0, .05, 3) for b in range(int((d - .2) * p['n']))])
def soi(p): d = 3.; r = np.random.default_rng(9); n = int(p['n']); return loc(nhieu(d), 'low', p['a']) * p['l'] * bao(int(d * SR), .3, .5) + nhip(d, [(t, quet(np.linspace(f, f * p['len'], int(w * SR))) * np.hanning(int(w * SR)) * g) for t, f, w, g in zip(np.sort(r.uniform(0, 2.8, n)), r.uniform(p['f'], p['f'] * 3, n), r.uniform(.03, .12, n), r.uniform(.3, 1, n))])
def dien(p): d = 1.4; h = (cham(d, p['n'], 3) > p['ng']) * 1.; h = loc(h, 'low', 400); x = np.sign(quet(np.full(int(d * SR), p['f']))) * p['g'] + loc(nhieu(d), 'high', p['a']) * p['on']; return x * h * bao(int(d * SR), .003, .25)
def chay(p): d = 1.8; r = np.random.default_rng(2); return nhip(d, [(i / p['n'] + j * .043 + r.uniform(0, .02), loc(nhieu(.09, i + 9 * j), 'band', [p['a'], p['a'] * p['b']]) * np.exp(-T(.09) * p['k']) + p['l'] * quet(np.full(int(.09 * SR), p['f'])) * np.exp(-T(.09) * 50)) for j in range(3) for i in range(int(1.6 * p['n']))])
def khi(p): return nhip(1.9, [(i * p['c'], hong(p['d'], p['f'] * (1 + .10 * i), [.8, 1.35, 1.1], .02, p['ran'], p['tho'], ((p['f1'], p['q'], 1), (p['f2'], p['q'], .8), (3400, 7, .4)), 0, p['sac']) * bao(int(p['d'] * SR), .02, .05) * (.6 + .1 * i)) for i in range(6)])
M = {'Sư tử gầm': (su_tu, dict(f=(45, 130), r=(.0, .12), ran=(.1, 1.2), tho=(.05, 1.2), f1=(180, 520), f2=(480, 1200), f3=(1400, 3200), g3=(.05, .8), q=(2, 9), dut=(0, .7), sac=(.2, .7)), 'Roar|Roaring cats (lions, tigers)|Growling|Wild animals'),
 'Tiếng gầm': (gam, dict(f=(35, 100), r=(.0, .14), ran=(.2, 1.4), tho=(.05, 1.2), f1=(140, 480), f2=(420, 1100), f3=(1200, 3000), g3=(.05, .7), q=(2, 9), dut=(0, .8), sac=(.2, .7), meo=(1, 5), gio=(0, 1)), 'Roar|Growling|Roaring cats (lions, tigers)|Groan'),
 'Dê kêu': (de, dict(d=(.7, 1.3), f=(230, 520), am=(.2, .9), tr=(6, 14), r=(0, .06), ran=(0, .7), tho=(.02, .5), f1=(500, 1100), f2=(1200, 2300), f3=(2500, 4000), q=(3, 12), sac=(.2, .7)), 'Goat|Bleat|Sheep'),
 'Khỉ kêu': (khi, dict(c=(.12, .26), d=(.07, .2), f=(280, 1000), ran=(0, .8), tho=(.02, .6), f1=(600, 1500), f2=(1500, 2800), q=(3, 12), sac=(.2, .7)), 'Wild animals|Animal|Chatter|Squawk|Yip|Whoop'),
 'Rắn xì': (xi, dict(a=(1500, 7000), b=(3000, 15000), v=(.03, .4), m=(0, .4)), 'Hiss|Snake|Steam'),
 'Phun nước': (phun, dict(a=(200, 3000), b=(2000, 14000), m=(0, .6), n=(8, 60), g=(0, .8), len=(1.1, 2.4), k=(5, 70)), 'Spray|Water|Hiss|Stream|Splash, splatter|Water tap, faucet'),
 'Rơi tõm': (tom, dict(a=(150, 1500), b=(2000, 14000), k1=(3, 16), h=(0, 1), l=(0, 1), g=(0, .8), len=(1.1, 2.4), k=(5, 60)), 'Splash, splatter|Water|Slosh|Plop'),
 'Gió rít': (gio, dict(a=(80, 400), f=(250, 900), w=(1.08, 2), l=(0, 1.2), m=(0, .5)), 'Wind|Howl (wind)|Wind noise (microphone)|Whistling'),
 'Thuyền gỗ kẽo kẹt': (ket, dict(n=(20, 130), m=(.1, .7), f1=(300, 900), f2=(900, 2000), f3=(2000, 4200), q=(4, 30)), 'Creak|Squeak|Wood|Door|Rowboat, canoe, kayak'),
 'Xích kéo': (xich, dict(k=(15, 90), a=(900, 4500), b=(1.6, 4), on=(0, 1.5), n=(12, 60)), 'Chink, clink|Clatter|Rattle|Keys jangling|Clang|Jingle, tinkle|Coin (dropping)'),
 'Dơi bay': (canh, dict(n=(8, 18), a=(80, 700), b=(2, 12), e=(1, 5)), 'Bird flight, flapping wings|Flap|Flutter'),
 'Dung nham sôi': (soi, dict(n=(20, 120), a=(80, 400), l=(0, 1.5), f=(60, 420), len=(1.1, 2.6)), 'Boiling|Gurgling|Bubble|Eruption|Glug'),
 'Điện giật': (dien, dict(n=(15, 90), ng=(-.3, 1), f=(50, 130), g=(0, 1), a=(1500, 7000), on=(.1, 1.4)), 'Buzz|Static|Crackle|Sizzle|Zing|Electric toothbrush'),
 'Chạy tán loạn': (chay, dict(n=(3.5, 7), a=(100, 700), b=(2, 12), k=(25, 110), l=(0, .8), f=(60, 180)), 'Run|Walk, footsteps|Patter|Shuffle')}
def do(ten, lan=260, giay=75):
    import sherpa_onnx as so; from huggingface_hub import hf_hub_download as tai; K = 'k2-fsa/sherpa-onnx-ced-tiny-audio-tagging-2024-04-19'; may = so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=tai(K, 'model.onnx'), num_threads=1), labels=tai(K, 'class_labels_indices.csv'), top_k=527))
    ham, B, nhan = M[ten]; N = nhan.split('|'); r = np.random.default_rng(1); tot = (-1, None, None); t0 = time.time(); so_lan = 0
    def cham_(p):
        x = np.nan_to_num(ham(p)); x = resample_poly(x, 1, 3); x = x - x.mean(); x = (x / (np.abs(x).max() + 1e-9) * .6).astype(np.float32); s = may.create_stream(); s.accept_waveform(16000, np.pad(x, (0, max(0, 16000 - len(x))))); e = {a.name: a.prob for a in may.compute(s, 527)}; return sum(e.get(a, 0) * (1 if i < 3 else .6) for i, a in enumerate(N)) - .25 * e.get('Music', 0) - .25 * e.get('Synthesizer', 0), sorted(e.items(), key=lambda t: -t[1])[:3]
    while so_lan < lan and time.time() - t0 < giay:
        if tot[1] is None or so_lan < 70 or r.random() < .12: p = {k: r.uniform(*b) for k, b in B.items()}
        else: s = .22 * (1 - so_lan / lan) + .04; p = {k: float(np.clip(tot[1][k] + r.normal() * s * (b[1] - b[0]) * (r.random() < .5), *b)) for k, b in B.items()}
        d, e = cham_(p); so_lan += 1
        if d > tot[0]: tot = (d, p, e)
    print(ten, so_lan, 'lần', round(tot[0], 3), [(a, round(b, 2)) for a, b in tot[2]], flush=True); return dict(diem=round(float(tot[0]), 3), p={k: round(float(v), 5) for k, v in tot[1].items()}, nghe=[(a, round(float(b), 3)) for a, b in tot[2]])
if __name__ == '__main__':
    f = G / 'thong-so.json'
    for t in sys.argv[1:] or M: D = json.loads(f.read_text('utf8')) if f.exists() else {}; D[t] = do(t); f.write_text(json.dumps(D, ensure_ascii=False, indent=1), 'utf8')
