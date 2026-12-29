"""13 bản nhạc nền của kênh Tiến Hoá, tự sáng tác. Mỗi nốt ghi `tên:số phách`, `-` là nghỉ, `+` nối hợp âm."""
import numpy as np, importlib.util, pathlib
_s = importlib.util.spec_from_file_location('nc', pathlib.Path(__file__).with_name('nhac-cu.py')); nc = importlib.util.module_from_spec(_s); _s.loader.exec_module(nc); SR, hz = nc.SR, nc.hz
class Ban:
    def __init__(s, bpm, phach, lap=True, du=2.5): s.b = 60 / bpm; s.n = int(phach * s.b * SR); s.x = np.zeros((2, s.n + int(du * SR))); s.lap = lap
    def dat(s, q, t, k, pan=0):
        i = int(t * SR); m = min(len(q), s.x.shape[1] - i)
        if m > 0: s.x[0, i:i + m] += q[:m] * k * min(1, 1 - pan); s.x[1, i:i + m] += q[:m] * k * min(1, 1 + pan)
    def giai(s, cu, chuoi, k=.3, pan=0, tu=0, lap=1, dai=1.):
        t = tu
        for _ in range(lap):
            for q in chuoi.split():
                n, d = q.split(':'); d = float(d)
                if n != '-':
                    for m in n.split('+'): s.dat(cu(hz(m), d * s.b * dai), t * s.b, k * (1 + .06 * np.sin(t * 2.3)), pan)
                t += d
        return s
    def trong(s, cu, mau, k=.4, pan=0, buoc=.25, tu=0, lap=1):
        mau = mau.replace(' ', '')
        for v in range(lap):
            for i, c in enumerate(mau):
                if c in 'xX': s.dat(cu(), (tu + (v * len(mau) + i) * buoc) * s.b, k * (1.35 if c == 'X' else 1), pan)
        return s
    def xong(s, vang=.14, d=1.1):
        y = nc.vang(s.x, d, vang)
        if s.lap: z = y[:, :s.n].copy(); du = y[:, s.n:]; m = min(du.shape[1], s.n); z[:, :m] += du[:, :m]; return z
        return y
def nn01():  # rón rén
    b = Ban(118, 64); b.giai(nc.nay, 'D2:1 A2:1 D2:1 A2:1 F2:1 C3:1 C2:1 G2:1', .75, lap=8); b.trong(nc.lac, '..x...x...x...x.', .28, .3, lap=16)
    b.giai(nc.go, 'D5:.5 -:.5 F5:.5 D5:.5 -:.5 A5:.5 G5:.5 -:.5 F5:.5 -:.5 D5:.5 C5:.5 -:.5 A4:.5 A#4:.5 C#5:.5', .34, -.2, lap=4); b.giai(nc.go, '-:32 A5:.5 -:.5 A5:.5 G5:.5 F5:1 -:1 E5:.5 F5:.5 E5:.5 D5:.5 C#5:1 -:1 A5:.5 -:.5 A#5:.5 A5:.5 G5:1 -:1 F5:.5 E5:.5 D5:.5 C#5:.5 D5:1 -:1', .30, .25, lap=1); b.trong(nc.mo, '....x.......x.x.', .16, -.4, tu=32, lap=8); return b.xong()
def nn02():  # nhạc hiệu 3 giây: năm bậc tiến hóa, trượt chân ở bậc cuối
    b = Ban(150, 7.5, False, 1.2); b.giai(nc.go, 'C5:.5 E5:.5 G5:.5 A5:.5 C6:.75 -:.25', .5); b.giai(nc.nay, 'C3:.5 E3:.5 G3:.5 A3:.5 C4:1', .7); b.giai(nc.chuong, '-:2 E6:1', .2); t = nc.T(.42); b.dat(nc.quet(900 * np.exp(-t * 3.2)) * nc.bao(len(t), .01, .1), 3 * b.b, .32); b.trong(nc.com, '..............x.X', .8); b.giai(nc.tuba, '-:4 C2+C3:1', .5); b.trong(nc.chum, '................x', .35); x = b.xong(.16, .7); return x[:, :int(3.9 * SR)] * nc.bao(int(3.9 * SR), .001, .5)
def nn03():  # quầy mượn đồ: nhạc thang máy cửa hàng
    b = Ban(104, 32); hop = ['F3+A3+C4+E4', 'D3+F3+A3+C4', 'G3+A#3+D4+F4', 'C3+E3+G3+A#3']
    for v in range(2):
        for i, h in enumerate(hop): b.giai(nc.go, f'-:.5 {h}:.5 -:1 {h}:.5 -:.5 {h}:.5 -:.5', .20, .25, tu=(v * 4 + i) * 4)
    b.giai(nc.tram, 'F2:1.5 C2:.5 F2:1 A2:1 D2:1.5 A2:.5 D2:1 F2:1 G2:1.5 D2:.5 G2:1 A#2:1 C2:1.5 G2:.5 C2:1 E2:1', .34, lap=2); b.trong(nc.lac, 'x.xxx.xxx.xxx.xx', .22, -.3, lap=8); b.trong(nc.mo, 'x..x..x...x.x...', .13, .4, lap=8)
    b.giai(nc.chuong, 'A5:1 C6:.5 A5:.5 G5:1 F5:1 -:.5 F5:.5 A5:.5 C6:.5 D6:1 C6:1 A#5:1 D6:.5 A#5:.5 A5:1 G5:1 -:.5 E5:.5 G5:.5 A#5:.5 A5:2 C6:.5 A5:.5 F5:.5 A5:.5 G5:1 F5:1 -:.5 D5:.5 F5:.5 A5:.5 C6:1.5 A5:.5 A#5:.5 A5:.5 G5:.5 F5:.5 D5:1 G5:1 E5:.5 G5:.5 E5:.5 D5:.5 F5:2', .30); return b.xong(.2)
def nn04():  # tác dụng phụ: lật hài
    b = Ban(108, 32); b.giai(nc.tuba, 'G2:1 -:.5 F#2:.5 F2:1 -:1 E2:.5 -:.5 D#2:.5 -:.5 D2:1 -:1', .55, lap=4); b.giai(nc.nay, '-:.5 A#3+D4:.5 -:.5 A#3+D4:.5 -:.5 A3+C4:.5 -:.5 A3+C4:.5 -:.5 G3+A#3:.5 -:.5 G3+A#3:.5 -:.5 F#3+A3:.5 -:.5 F#3+A3:.5', .32, .3, lap=4)
    b.giai(nc.go, 'D5:.5 D5:.5 C#5:.5 D5:.5 A#4:1 -:1 C5:.5 C5:.5 B4:.5 C5:.5 A4:1 -:1 A#4:.5 A4:.5 G4:.5 F#4:.5 G4:.5 A4:.5 A#4:1 A4:.5 -:.5 D5:.5 -:.5 G4:1 -:1', .36, -.25, lap=2); b.trong(nc.com, 'X...x...X...x.x.', .4, lap=8); return b.xong()
def nn05():  # lẻ loi, buồn cười
    b = Ban(78, 48); b.giai(nc.nay, 'A2:1 E3+C4:1 E3+C4:1 F2:1 C3+A3:1 C3+A3:1 G2:1 D3+B3:1 D3+B3:1 E2:1 B2+G#3:1 B2+G#3:1', .42, .2, lap=4)
    b.giai(nc.saoo, 'E5:2 C5:1 D5:1.5 C5:.5 A4:1 B4:2 D5:1 C5:1 B4:2 C5:2 E5:1 F5:1.5 E5:.5 C5:1 D5:1 B4:1 G4:1 A4:3', .2, -.1, lap=2); b.giai(nc.go, '-:44 E4:.5 D#4:.5 E4:1 -:2', .25); return b.xong(.32, 1.6)
def nn06():  # khoe mẽ: đi sàn diễn
    b = Ban(118, 32); b.trong(nc.dap, 'x...x...x...x...', .42, lap=8); b.trong(nc.vo, '....x.......x...', .42, .1, lap=8); b.trong(nc.lac, '..x...x...x...x.', .4, -.3, lap=8)
    b.giai(nc.tram, 'E2:.5 E3:.5 E2:.5 E3:.5 E2:.5 E3:.5 D3:.5 E3:.5 C2:.5 C3:.5 C2:.5 C3:.5 D2:.5 D3:.5 D2:.5 D#3:.5', .30, lap=4); b.giai(nc.ken, '-:1 E4+G4+B4:.25 -:.25 E4+G4+B4:.25 -:1.25 D4+F#4+A4:.5 -:.5 C4+E4+G4:.5 -:1 C4+E4+G4:.25 -:.25 D4+F#4+A4:.75 -:.25 D#4+F#4+B4:.5 -:.5', .20, .25, lap=4)
    b.giai(nc.viol, '-:8 B5:1.5 A5:.5 G5:1 E5:1 G5:1.5 A5:.5 F#5:1 D5:1 -:8 B5:.5 -:.5 B5:.5 A5:.5 G5:.5 A5:.5 B5:1 D6:1 C6:.5 A5:.5 B5:2', .40, -.2); return b.xong(.16)
def nn07():  # gay cấn
    b = Ban(142, 64); b.giai(nc.viol, 'D3:.5 D3:.5 F3:.5 D3:.5 G#3:.5 D3:.5 G3:.5 F3:.5', .36, -.25, lap=8, dai=.6); b.giai(nc.viol, 'D3:.5 D4:.5 F3:.5 D4:.5 G#3:.5 D4:.5 A3:.5 G#3:.5', .40, -.25, tu=32, lap=8, dai=.6)
    b.trong(nc.cai, 'X.....x.x.......', .32, lap=16); b.trong(nc.lac, 'x.x.x.x.x.x.x.xx', .25, .35, tu=16, lap=12); b.giai(nc.ken, 'D2+D3:3 -:5 F2+F3:3 -:5 G#2+G#3:3 -:5 G2+G3:3 -:1 A2+A3:3 -:1', .17, .1, tu=16); b.giai(nc.ken, 'D2+D3:2 F3:1 G#3:1 A3:4 A#3:2 A3:1 G#3:1 F3:3 -:1', .2, .1, tu=48); b.trong(nc.dang, 'x...............', .5, tu=60); return b.xong(.18)
def nn08():  # biển sâu, bí ẩn
    b = Ban(60, 32); b.giai(nc.dem, 'D2+A2+D3:8 A#1+F2+D3:8 G1+D2+A#2:8 A1+E2+C#3:8', .42); b.giai(nc.chuong, '-:1.5 A5:1 F5:1.5 -:4 E5:1 D5:3 -:4 -:1 A#5:1 A5:2 -:3 G5:1 C#5:3 -:4', .11, .35)
    for t0, f0 in ((5, 420), (13, 330), (22, 500), (28.5, 290)): t = nc.T(2.4); b.dat(nc.loc(nc.quet(f0 * (1 + .45 * np.sin(np.pi * t / 2.4) - .3 * t / 2.4)), 'low', 900) * nc.bao(len(t), .7, 1.), t0, .13, -.3)
    b.trong(nc.cai, 'x...............................', .3, lap=4); return b.xong(.45, 2.4)
def nn09():  # lửa và bão
    b = Ban(152, 64); b.trong(nc.cai, 'X..x..x.X..x..x.X..x..x.X.x.x.xx', .34, lap=8); b.trong(nc.com, '..x..x....x..x....x..x....x.xxxx', .34, .3, lap=8); b.trong(nc.lac, 'x.x.x.x.', .3, -.35, lap=32)
    b.giai(nc.ken, 'E2+B2:3 -:1 E2+B2:1 G2:1 F2+C3:2 E2+B2:3 -:1 D2+A2:2 D#2+A#2:2', .24, 0, lap=4); b.giai(nc.viol, '-:32 E4:.5 F4:.5 G4:.5 F4:.5 E4:.5 D4:.5 E4:1 B4:2 A#4:2 E4:.5 F4:.5 G4:.5 A4:.5 B4:.5 C5:.5 B4:1 E5:4 E4:.5 F4:.5 G4:.5 F4:.5 E4:.5 D4:.5 E4:1 B4:2 C5:2 B4:.5 A4:.5 G4:.5 F4:.5 G4:.5 F4:.5 D#4:1 E4:4', .46, -.2); b.trong(nc.chum, 'x...............', .4, tu=32); return b.xong(.2)
def nn10():  # tua triệu năm: 12 giây, dồn dần
    b = Ban(120, 24, False, 2); n = ['D4', 'F4', 'A4', 'C5', 'D5', 'F5', 'A5', 'C6']; t, i = 0, 0
    while t < 22: d = .5 * (1 - .78 * t / 22); b.dat(nc.go(hz(n[i % 8]) * 2 ** (int(t / 8) * 2 / 12), .3), t * b.b, .34, .5 * np.sin(i)); t += d; i += 1
    q = nc.T(11); b.dat(nc.loc(nc.rang(110 * 2 ** (q / 11 * 2), 10), 'low', 1500) * (q / 11) ** 2 * nc.bao(len(q), .1, .05), 0, .10); b.trong(nc.dang, 'x', .7, tu=18); b.trong(nc.dang, 'x', .5, tu=18.5); b.trong(nc.cai, 'X', .9, tu=22); b.trong(nc.chum, 'x', .7, tu=22); b.giai(nc.chuong, 'D6:2', .25, tu=22); return b.xong(.25, 1.6)
def nn11():  # quái vật lộ diện: 16 giây
    b = Ban(92, 24, False, 2.5); b.trong(nc.cai, 'X...x.X.x.......', .95, lap=5); b.trong(nc.cai, 'X.x.x.x.xxxxxxxxX', .8, tu=20 - 1); b.giai(nc.hop, 'D3+D4:4 F3+F4:2 E3+E4:2 D3+A3+D4:4 A#3+D4:2 C4+E4:2 D3+A3+D4+F4:7', .30); b.giai(nc.ken, 'D2+D3:4 A#1+A#2:2 C2+C3:2 D2+D3:4 G2+G3:2 A2+A3:2 D2+D3:7', .30)
    for i, m in enumerate(['A5', 'G5', 'F5', 'D5', 'C5', 'A4', 'G4', 'F4', 'D4']): b.dat(nc.tranh(hz(m), 1), (7.1 + i * .1) * b.b, .3, .3)
    b.trong(nc.chum, 'x...............x...............x', .6, tu=0, lap=1); b.trong(nc.chum, 'x', .8, tu=16); return b.xong(.35, 2.2)
def nn12():  # dân gian Việt
    b = Ban(96, 64); b.trong(nc.mo, 'x...x...x.x.x...', .22, .35, lap=16); b.trong(nc.com, 'x..x..x.x..xx.x.', .32, -.3, tu=16, lap=12); b.giai(nc.tranh, 'C3:1 G3:.5 C4:.5 -:1 G3:1 D3:1 A3:.5 D4:.5 -:1 A3:1 F3:1 C4:.5 F4:.5 -:1 C4:1 G3:1 D4:.5 G4:.5 -:.5 D4:.5 G3:1', .30, .2, lap=4)
    b.giai(nc.tranh, 'G4:1 A4:.5 C5:.5 D5:1 C5:1 A4:.5 C5:.5 A4:.5 G4:.5 F4:2 F4:.5 G4:.5 A4:1 C5:1 D5:.5 F5:.5 D5:1 C5:.5 A4:.5 G4:2', .34, -.15, lap=2); b.giai(nc.saoo, 'G5:1.5 F5:.5 D5:1 C5:1 D5:.5 F5:.5 D5:.5 C5:.5 A4:2 C5:.5 D5:.5 F5:1 G5:1 A5:.5 G5:.5 F5:.5 D5:.5 C5:1 D5:.5 F5:.5 G5:1', .19, .05, tu=32, lap=2); return b.xong(.24, 1.5)
def nn13():  # kết dí dỏm: 8 giây
    b = Ban(126, 16, False, 1.6); b.giai(nc.go, 'G4:.5 A4:.5 B4:.5 D5:.5 E5:.5 D5:.5 B4:.5 A4:.5 C5:.5 B4:.5 A4:.5 G4:.5 F#4:.5 A4:.5 D5:1 E5:.5 -:.5 C5:.5 -:.5 A4:.5 F#4:.5 G4:1 -:1.5 G5:.5', .42); b.giai(nc.nay, 'G2:1 D3:1 G2:1 D3:1 C3:1 E3:1 D3:1 F#3:1 C3:1 E3:1 D3:1 D2:.5 -:.5 G2:1 -:1.5 G2+G3:.5', .8); b.trong(nc.lac, 'x.x.x.x.x.x.x.x.', .28, .3, lap=3); b.trong(nc.com, 'x', .8, tu=14.5); b.giai(nc.chuong, '-:14.5 G6:1', .22); return b.xong(.18)
