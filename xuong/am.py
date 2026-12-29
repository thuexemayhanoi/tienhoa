"""Tiếng động và nhạc tự làm bằng mã, trộn dưới giọng đọc.
    python3 xuong/am.py <thư mục tạm> <ra.wav> [số cảnh đầu cần trộn]
Đọc giong.flac, phim.json và danh sách tiếng `AM` trong <thư mục tạm>/am.json: [cảnh, giây trong cảnh, tên tiếng, âm lượng dB].
Tên tiếng là mã trong kho ("AT08", "AT08:2.3"); mã nhạc ("NN01") chạy từ cảnh đó tới mốc nhạc kế tiếp (cảnh 0 = từ đầu phim). Tên cũ (sao, gio, tom…) vẫn dùng được."""
import sys, json, pathlib, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR = 48000; R = np.random.default_rng(7); T = lambda d: np.arange(int(d * SR)) / SR
def loc(x, kieu, f): return sosfilt(butter(2, f, kieu, fs=SR, output='sos'), x)
def on(d): return R.standard_normal(int(d * SR))
def bao(n, vao, ra): e = np.ones(n); a, b = int(vao * SR), int(ra * SR); e[:a] = np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b) ** 2; return e
def quet(f, d): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def sao(d=2.3): t = T(d); f = 1500 * (.30 ** (t / d)) * (1 + .022 * np.sin(2 * np.pi * 7 * t)); return (quet(f, d) * .5 + .10 * quet(2 * f, d)) * bao(len(t), .04, .12)           # còi trượt: rơi tự do
def gio(d=2.6): t = T(d); return loc(on(d), 'band', [300, 1800]) * (t / d) ** 1.6 * bao(len(t), .05, .06) * 1.6
def tom(d=1.5):
    t = T(d); x = loc(on(d), 'band', [180, 5200]) * np.exp(-t * 6) * 1.3 + loc(on(d), 'low', 260) * np.exp(-t * 9) * 4
    for _ in range(16): x += bot(.0, d)
    return x
def bot(_=0, d=1.5):                                       # một bong bóng ục
    x = np.zeros(int(d * SR)); s = R.uniform(.12, d - .15); l = R.uniform(.03, .08); t = T(l); f0 = R.uniform(350, 1100); q = quet(f0 * (1 + 1.4 * t / l), l) * np.exp(-t * 28) * .35; i = int(s * SR); x[i:i + len(q)] += q; return x
def uc(d=1.6): return sum(bot(0, d) for _ in range(14))
def the(): t = T(.16); return loc(on(.16), 'band', [900, 6000]) * np.exp(-t * 55) * .9 + np.sin(2 * np.pi * 210 * t) * np.exp(-t * 38) * .8      # thẻ giấy rơi xuống
def nuoc(d): t = T(d); return loc(on(d), 'low', 420) * .8 * bao(len(t), .3, .4) * (1 + .3 * np.sin(2 * np.pi * .6 * t))
def dung(d=2.2): t = T(d); return np.sin(2 * np.pi * np.cumsum(38 + 55 * np.exp(-t * 9)) / SR) * np.exp(-t * 2.2) * 1.3 + loc(on(d), 'low', 150) * np.exp(-t * 3) * 2.2
def gam(d=2.6): t = T(d); f = 58 + 16 * np.sin(np.pi * t / d); m = np.sign(quet(f, d)) * .5 + quet(f * 1.5, d) * .4; x = m * (1 + .8 * loc(on(d), 'low', 34) * 6); return loc(np.tanh(x * 1.4), 'band', [55, 900]) * bao(len(t), .5, .9)
def de(d): t = T(d); g = (np.sin(2 * np.pi * 21 * t) > 0) * ((t * 1.35) % 1 < .55); return np.sin(2 * np.pi * 4300 * t) * loc(g.astype(float), 'low', 160) * bao(len(t), .4, .4) * .5
def chay(d=1.4): x = np.zeros(int(d * SR));  [x.__setitem__(slice(i, i + 2400), x[i:i + 2400] + loc(on(.05), 'band', [250, 2400]) * np.exp(-T(.05) * 80) * 1.4) for i in range(0, len(x) - 2400, 3300)]; return x * bao(len(x), .02, .5)
def gay(f, d=.5): t = T(d); return (np.sin(2 * np.pi * f * t) + .45 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .18 * np.sin(6 * np.pi * f * t) * np.exp(-t * 16)) * np.exp(-t * 9) * np.minimum(1, t / .003)
def nhac(d, bpm=118):                                      # điệu rón rén: bát âm giọng rê thứ, gảy ngắt tiếng
    b = 60 / bpm; x = np.zeros(int((d + 1) * SR)); N = lambda m: 440 * 2 ** ((m - 69) / 12)
    def dat(q, t, k): i = int(t * SR); m = min(len(q), len(x) - i); x[i:i + m] += q[:m] * k if m > 0 else 0
    tram = [38, 45, 38, 45, 41, 48, 36, 43]; cao = [62, None, 65, 62, None, 69, 67, None, 65, None, 62, 60, None, 57, 58, 61]
    for i in range(int(d / b) + 1): dat(gay(N(tram[i % 8]), .55), i * b, .75); dat(loc(on(.05), 'high', 6000) * np.exp(-T(.05) * 90), i * b + b / 2, .22)
    for i in range(int(d / b * 2) + 1):
        n = cao[i % 16]
        if n: dat(gay(N(n + 12), .4), i * b / 2, .34)
    x = x[:int(d * SR)]; return x * bao(len(x), .05, .6)
KHO = pathlib.Path(__file__).resolve().parent.parent / 'tai-san/am/tep'
def kho(ma, dai=None):                                     # tiếng có sẵn trong kho: "AT08", hoặc "AT08:2.3" để cắt còn 2,3 giây
    x, r = sf.read(KHO / f'{ma}.ogg'); x = x.mean(1) if x.ndim > 1 else x
    if dai and dai < len(x) / SR: x = x[:int(dai * SR)] * bao(int(dai * SR), .001, min(.25, dai / 3))
    return x
def main(d, ra, so=None):
    d = pathlib.Path(d); P = json.loads((d / 'phim.json').read_text('utf8')); C = P['canh'][:so]; dai = C[-1]['a'] + C[-1]['d']; n = int(dai * SR)
    g, sr = sf.read(d / 'giong.flac'); g = g if g.ndim == 1 else g.mean(1); v = np.zeros(n); v[:min(n, len(g))] = g[:n]
    s = np.zeros(n); nen = None; ds = json.loads((d / 'am.json').read_text('utf8')); NH = sorted([(C[c - 1]['a'] + t if c else 0, ten, db) for c, t, ten, db in ds if ten[:2] == 'NN' and c <= len(C)])
    for j, (a, ten, db) in enumerate(NH):                    # nối các đoạn nhạc, chồng mờ 0,35 giây
        b = min(n, int((NH[j + 1][0] + .35) * SR)) if j + 1 < len(NH) else n; a = int(a * SR); q = kho(ten); q = np.tile(q, (b - a) // len(q) + 1)[:b - a]; nen = np.zeros(n) if nen is None else nen; nen[a:b] += q * bao(b - a, .05 if a == 0 else .35, .35) * 10 ** (db / 20)
    for c, t, ten, db in ds:
        if ten[:2] == 'NN' or c > len(C): continue
        k = C[c - 1]; ham = ten.split(':'); so_ = [k['d'] if a == 'canh' else float(a) for a in ham[1:]]; q = kho(ham[0], *so_) if ham[0][:2] == 'AT' else globals()[ham[0]](*so_); i = int((k['a'] + t) * SR); m = min(len(q), n - i); s[i:i + m] += q[:m] * 10 ** (db / 20)
    e = np.sqrt(np.convolve(v[::48] ** 2, np.ones(200) / 200, 'same')); e = np.repeat(np.clip(e / .05, 0, 1), 48)[:n]; e = np.pad(e, (0, n - len(e)))
    x = v + (s * 10 ** (-3.5 * e / 20) + (nhac(dai) * 10 ** (-17 / 20) if nen is None else nen) * 10 ** (-5 * e / 20)); x[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR)); sf.write(d / 'tron.wav', x / max(1, np.abs(x).max()) * .9, SR)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(d / 'tron.wav'), '-af', 'alimiter=limit=.89,loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', '48000', '-ac', '2', ra], check=True); print(f'âm thanh {dai:.1f} giây')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
