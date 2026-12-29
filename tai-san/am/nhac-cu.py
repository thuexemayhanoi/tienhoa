"""Nhạc cụ và tiếng gốc tính bằng công thức, không dùng bản thu hay mẫu của ai."""
import numpy as np
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
SR = 48000; R = np.random.default_rng(11)
T = lambda d: np.arange(int(d * SR)) / SR
on = lambda d: R.standard_normal(int(d * SR))
def loc(x, k, f, n=2): return sosfilt(butter(n, f, k, fs=SR, output='sos'), x)
def quet(f, d=None): return np.sin(2 * np.pi * np.cumsum(f) / SR)
def rang(f, n=12): return sum(np.sin(2 * np.pi * np.cumsum(f) * k / SR) / k for k in range(1, n + 1))
def bao(n, a, b): e = np.ones(n); a, b = min(n, max(1, int(a * SR))), min(n, max(1, int(b * SR))); e[:a] = np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b) ** 1.6; return e
TEN = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def hz(s): n = TEN[s[0]] + (1 if '#' in s else -1 if 'b' in s else 0); return 440 * 2 ** ((n + 12 * (int(s[-1]) + 1) - 69) / 12)
def day(f, d, tat=.996, sang=.5):                                        # dây gảy
    N = max(2, int(SR / f - .5)); x = np.zeros(int((d + .5) * SR)); b = R.uniform(-1, 1, N); b = loc(np.tile(b, 3), 'low', min(20000, 1200 + 9000 * sang))[N:2 * N]; x[:N] = b - b.mean()
    a = np.zeros(N + 2); a[0] = 1; a[N] = a[N + 1] = -.5 * tat; y = lfilter([1], a, x); return y / (np.abs(y).max() + 1e-9) * bao(len(y), .001, .3)
def tranh(f, d):                                                          # đàn tranh, nhấn nhẹ cuối nốt
    y = day(f, d + .5, .9985, .9); t = np.arange(len(y)) / SR; k = np.interp(t + .0009 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t * 3, 0, 1), t, y); return k + .25 * loc(k, 'high', 2500)
def nay(f, d): return day(f, min(d, .35), .985, .35)                       # dây búng ngắt
def go(f, d): t = T(max(.6, d)); return (np.sin(2 * np.pi * f * t) * np.exp(-t * 6) + .35 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t * 18) + .1 * np.sin(2 * np.pi * 9.2 * f * t) * np.exp(-t * 40)) * np.minimum(1, t / .002)
def chuong(f, d): t = T(max(1.6, d)); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in [(1, 1, 2.2), (2.76, .5, 3.4), (5.4, .28, 5), (8.9, .14, 8)])
def saoo(f, d):                                                           # sáo trúc
    t = T(d + .08); v = 1 + .007 * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - .12) * 5, 0, 1); q = f * v * (1 - .05 * np.exp(-t * 40)); return (quet(q) + .22 * quet(2 * q) + .08 * quet(3 * q) + .10 * loc(on(d + .08), 'band', [f * .9, min(20000, f * 4)])[:len(t)]) * bao(len(t), .035, .08)
def ken(f, d, sang=1800):                                                 # kèn đồng
    t = T(d + .05); x = rang(np.full(len(t), f) * (1 + .004 * np.sin(2 * np.pi * 5 * t)), 16); return loc(np.tanh(x * 1.3), 'low', sang) * bao(len(t), .04, .09)
def tuba(f, d): return ken(f, d, 520) * 1.2
def viol(f, d): t = T(d + .12); return loc(sum(rang(np.full(len(t), f * (1 + q)), 14) for q in (-.004, .0005, .005)), 'low', 3200) * bao(len(t), .05, .14) / 3
def dem(f, d): t = T(d + .6); return loc(sum(rang(np.full(len(t), f * (1 + q)), 8) for q in (-.006, .002, .007)), 'low', 900) * bao(len(t), min(.8, d / 2), .7) / 3
def hop(f, d):                                                            # giọng hợp xướng "a"
    t = T(d + .4); x = sum(rang(f * (1 + q + .006 * np.sin(2 * np.pi * (4.6 + q * 90) * t)), 20) for q in (-.007, .001, .006)); return (loc(x, 'band', [600, 950]) + .7 * loc(x, 'band', [1050, 1400]) + .25 * loc(x, 'band', [2500, 3100])) * bao(len(t), .16, .4)
def tram(f, d): t = T(d + .04); return (np.sin(2 * np.pi * f * t) + .35 * loc(rang(np.full(len(t), f), 9), 'low', 700)) * np.exp(-t * 2.2) * bao(len(t), .005, .04)
# trống
def cai(d=1.2, f=62): t = T(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.5 * np.exp(-t * 30))) / SR) * np.exp(-t * 4.2) + .35 * loc(on(d), 'low', 900) * np.exp(-t * 34)
def dap(d=.3): t = T(d); return np.sin(2 * np.pi * np.cumsum(48 + 130 * np.exp(-t * 38)) / SR) * np.exp(-t * 12)
def vo(d=.25): t = T(d); return loc(on(d), 'band', [900, 4200]) * (np.exp(-t * 26) + .7 * np.exp(-((t - .012) * 300) ** 2) + .6 * np.exp(-((t - .024) * 300) ** 2))
def lac(d=.09): t = T(d); return loc(on(d), 'high', 6500) * np.exp(-t * 48) * .7
def mo(d=.2, f=820): t = T(d); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.51 * t)) * np.exp(-t * 34)
def com(d=.3, f=210): t = T(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-t * 45))) / SR) * np.exp(-t * 15) + .2 * loc(on(d), 'band', [500, 3000]) * np.exp(-t * 60)
def chum(d=2.): t = T(d); return loc(on(d), 'high', 3800) * np.exp(-t * 2.4) * .55
def dang(d=2.): t = T(d); return loc(on(d), 'high', 2600) * (t / d) ** 3 * .7
def vang(x, d=1.1, k=.16):                                                 # vang phòng, trả về hai kênh
    x = np.atleast_2d(x); x = np.vstack([x, x]) if len(x) == 1 else x; t = T(d); ir = [loc(np.random.default_rng(i + 3).standard_normal(len(t)) * np.exp(-6.5 * t / d), 'band', [220, 6500]) for i in (0, 1)]; y = np.stack([fftconvolve(np.pad(x[c], (0, len(t))), ir[c] / np.sqrt((ir[c] ** 2).sum()))[:x.shape[1] + len(t)] for c in (0, 1)]); y *= k; y[:, :x.shape[1]] += x; return y
