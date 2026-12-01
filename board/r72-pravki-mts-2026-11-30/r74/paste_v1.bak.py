# r74: ровер из видео v1 (генерация от первого кадра, камера = crop_clean) -> обратно в город.
# В кропе: comp = чистая дорога (crop_clean) + ровер из v1 по маске разницы v1/crop_clean.
# В кадре города: comp кладётся точным аффинным преобразованием туда, где был старый ровер (дыра) и где новый.
# python r74/paste_v1.py BASE V1 CLEAN OUT [--k 1.0] [--debug]
import argparse, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
ap = argparse.ArgumentParser()
ap.add_argument('base'); ap.add_argument('v1'); ap.add_argument('clean'); ap.add_argument('out')
ap.add_argument('--thr', type=float, default=35)
ap.add_argument('--k', type=float, default=1.0)
ap.add_argument('--debug', action='store_true')
a = ap.parse_args()
KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
S, W, H = 1024, 1920, 1080
def key(i):
    for (p, *va), (q, *vb) in zip(KEYS, KEYS[1:]):
        if p <= i <= q:
            t = (i - p) / (q - p); return [x + (y - x) * t for x, y in zip(va, vb)]
    return list(KEYS[-1][1:])
def box(i):
    cx, cy, w = key(i); s = max(160.0, 4.0 * w); return cx - s / 2, cy - s / 2 - 0.05 * s, s
def frames(p, w, h, vf):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    o = []
    while True:
        b = pr.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        o.append(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    pr.wait(); return o
base = frames(a.base, W, H, 'fps=24'); n = len(base)
V = frames(a.v1, S, S, f'scale={S}:{S}:flags=lanczos'); Cl = frames(a.clean, S, S, f'scale={S}:{S}:flags=lanczos')
yy, xx = np.mgrid[0:S, 0:S]
# 1) трек ровера в v1 (связная область разницы, ближайшая к прошлому положению), сглаженный полиномом
c = np.array([140., 780.]); bx = []
for i in range(min(91, n)):
    D = ndi.gaussian_filter(np.abs(V[i].astype(np.float32) - Cl[i].astype(np.float32)).max(2), 1.5)
    m = ndi.binary_opening(D > 45, iterations=3); lab, nl = ndi.label(m)
    cms = ndi.center_of_mass(m, lab, range(1, nl + 1)); sz = ndi.sum(m, lab, range(1, nl + 1))
    j = min(range(nl), key=lambda j: np.hypot(*(np.array(cms[j]) - c)) - 0.002 * sz[j])
    ys, xs = np.nonzero(lab == j + 1); c = np.array(cms[j]); bx.append((i, xs.min(), xs.max(), ys.min(), ys.max()))
bx = np.array(bx, float); t = np.arange(n)
fit = [np.polyval(np.polyfit(bx[:, 0], bx[:, k], 2), t) for k in range(1, 5)]   # x0 x1 y0 y1
# 2) маска нового ровера в кропе: выпуклая оболочка связной области разницы (крыша на фоне снега и колёса
#    на тёмном асфальте отличаются слабо - порог даёт дырки, оболочка - цельный силуэт)
from scipy.spatial import ConvexHull
from PIL import ImageDraw
def hull_mask(m):
    ys, xs = np.nonzero(m)
    if len(xs) < 10: return m
    pts = np.c_[xs, ys]; hv = pts[ConvexHull(pts).vertices]
    im = Image.new('L', (S, S), 0); ImageDraw.Draw(im).polygon([tuple(map(float, q)) for q in hv], fill=255)
    return np.asarray(im) > 127
mats, shs, gains, anc = [], [], [], []
for i in range(n):
    x0, x1, y0, y1 = (f[i] for f in fit); w_, h_ = x1 - x0, y1 - y0
    rb = (xx > x0 - 0.10 * w_) & (xx < x1 + 0.10 * w_) & (yy > y0 - 0.08 * h_) & (yy < y1 + 0.50 * h_)
    P = V[min(i, len(V) - 1)].astype(np.float32); C = Cl[i].astype(np.float32)
    D = ndi.gaussian_filter(np.abs(P - C).max(2), 1.5)
    m = (D > a.thr) & rb
    m = ndi.binary_opening(m, iterations=2)
    lab, nl = ndi.label(m)
    if nl:
        sz = np.bincount(lab.ravel()); sz[0] = 0; m = lab == sz.argmax()
    m = ndi.binary_erosion(hull_mask(m), iterations=1)
    lp, lc = P.mean(2), np.maximum(C.mean(2), 1)
    lane = ~ndi.binary_dilation(rb, iterations=30) & (lc > 50) & (lc < 120)
    ratio = max(0.3, float(np.median((lp / lc)[lane])))
    rr = ndi.gaussian_filter(lp, 3) / ndi.gaussian_filter(lc, 3) / ratio
    sh = np.clip(rr, 0.45, 1.0)
    sm = rb & (yy > y0 + 0.5 * h_) & ~m
    sh = np.where(sm, sh, 1.0); sh = ndi.gaussian_filter(sh, 4)
    ys, xs = np.nonzero(m)
    anc.append((xs.mean() if len(xs) else (x0 + x1) / 2, np.percentile(ys, 99.5) if len(ys) else y1))
    mats.append(m.astype(np.float32)); shs.append(sh.astype(np.float32)); gains.append(1 / ratio)
anc = np.array(anc); ta = np.arange(min(91, n))
ax = np.polyval(np.polyfit(ta, anc[ta, 0], 2), np.arange(n)); ay = np.polyval(np.polyfit(ta, anc[ta, 1], 2), np.arange(n))
M = np.stack(mats)
def scl(arr, i, res=Image.BICUBIC, fill=0.0):
    """масштаб a.k вокруг опоры (низ-центр ровера) в кропе"""
    kk = a.k; aff2 = (1 / kk, 0, ax[i] - ax[i] / kk, 0, 1 / kk, ay[i] - ay[i] / kk)
    def one(c):
        return np.asarray(Image.fromarray(c.astype(np.float32), 'F').transform((S, S), Image.AFFINE, aff2, res, fillcolor=fill))
    return one(arr) if arr.ndim == 2 else np.stack([one(arr[..., j]) for j in range(arr.shape[2])], -1)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                       '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for i in range(n):
    x, y, s = box(i); k = s / S
    cx, cy, rw = key(i); rcx, rcy = (cx - x) / s * S, (cy - y) / s * S; rpx = rw / s * S
    F = base[i].astype(np.float32)
    O = np.asarray(Image.fromarray(base[i]).transform((S, S), Image.EXTENT, (x, y, x + s, y + s), Image.BICUBIC)).astype(np.float32)
    P = V[min(i, len(V) - 1)].astype(np.float32); C = Cl[i].astype(np.float32)
    # заплатка на месте старого ровера (чистая дорога Krea) темнее асфальта вокруг - раньше её прятал ровер.
    # Низкие частоты яркости внутри дыры заменяем интерполяцией асфальта снаружи (нормированная свёртка).
    hole0 = (ndi.gaussian_filter(np.abs(C - O).max(2), 2) > 14) & (((xx - rcx) / (1.1 * rpx)) ** 2 + ((yy - rcy) / (1.1 * rpx)) ** 2 < 1)
    if hole0.sum() > 50:
        hd = ndi.binary_dilation(hole0, iterations=14)
        lc_ = C.mean(2); asph = (lc_ > 25) & (lc_ < 125)      # асфальт и пятно; линии и снег (ярче) не берём
        sig = max(8.0, 0.18 * rpx)
        def nconv(v, w):
            return ndi.gaussian_filter(v * w, sig) / np.maximum(ndi.gaussian_filter(w, sig), 1e-3)
        wout = (asph & ~hd).astype(np.float32); win = (asph & hd).astype(np.float32)
        hs = ndi.gaussian_filter(hd.astype(np.float32), 6) * np.clip(ndi.gaussian_filter(asph.astype(np.float32), 2) * 1.5, 0, 1)
        for ch in range(3):                                   # и яркость, и цвет (пятно бурое)
            corr = nconv(C[..., ch], wout) - nconv(C[..., ch], win)
            C[..., ch] = C[..., ch] + np.clip(corr, -50, 50) * hs
    # асфальт, колёса и тень в v1 темнее сцены - тёмные пиксели тянем к яркости сцены, светлый корпус не трогаем
    lum = P.mean(2, keepdims=True); wd = np.clip((110 - lum) / 40, 0, 1)
    Pc = P * (1 + (gains[i] - 1) * wd)
    pre = ndi.gaussian_filter(Pc, (0.5 / a.k, 0.5 / a.k, 0)) if a.k < 1 else Pc
    al = ndi.gaussian_filter(M[i], 1.0)
    # тёмное (тень, колёса, асфальт под ровером) - не вклеиваем пикселями, а затемняем им настоящий асфальт:
    # внутри силуэта множитель = яркость v1 / яркость чистой, снаружи - поле тени shs; край тени непрерывный
    lPc, lC = ndi.gaussian_filter(Pc.mean(2), 0.7), np.maximum(C.mean(2), 1)
    x0, x1, y0, y1 = (f[i] for f in fit); w_, h_ = x1 - x0, y1 - y0
    rbl = ((xx > x0 - 0.15 * w_) & (xx < x1 + 0.15 * w_) & (yy > y0 + 0.4 * h_) & (yy < y1 + 0.6 * h_)) | (M[i] > 0.5)
    rbs = ndi.gaussian_filter(rbl.astype(np.float32), 6)
    Sraw = np.clip(ndi.gaussian_filter(Pc.mean(2), 1.0) / lC, 0.25, 1.0)
    Sf = 1 - (1 - Sraw) * rbs                          # одно непрерывное поле затемнения: тень, колёса, низ
    red = np.clip((Pc[..., 0] - Pc[..., 1] - 30) / 20, 0, 1)
    wb = np.maximum(np.clip((lPc - 50) / 25, 0, 1), red) * al   # корпус и фонари - пикселями v1
    Ps = scl(pre, i); wbs = np.clip(scl(wb, i, Image.BILINEAR), 0, 1)[..., None]
    shs_ = scl(Sf, i, Image.BILINEAR, 1.0)
    als = wbs
    comp = (C * shs_[..., None]) * (1 - wbs) + Ps * wbs
    # дыра старого ровера: где чистая дорога отличается от исходного кропа, около старого ровера
    hole = (ndi.gaussian_filter(np.abs(C - O).max(2), 2) > 14) & (((xx - rcx) / (1.1 * rpx)) ** 2 + ((yy - rcy) / (1.1 * rpx)) ** 2 < 1)
    pm = ndi.binary_dilation(hole | (als[..., 0] > 0.02) | (shs_ < 0.97), iterations=10).astype(np.float32)
    pm = ndi.gaussian_filter(pm, 6)
    # обратно в кадр: точный аффин без округления, перед уменьшением - гаусс против алиасинга
    sg = 0.5 / k
    compb = ndi.gaussian_filter(comp, (sg, sg, 0)); pmb = ndi.gaussian_filter(pm, sg)
    aff = (S / s, 0, -x * S / s, 0, S / s, -y * S / s)
    cw = np.stack([np.asarray(Image.fromarray(compb[..., ch], 'F').transform((W, H), Image.AFFINE, aff, Image.BICUBIC)) for ch in range(3)], -1)
    mw = np.asarray(Image.fromarray(pmb, 'F').transform((W, H), Image.AFFINE, aff, Image.BILINEAR))[..., None]
    o = F * (1 - mw) + cw * mw
    if a.debug and i in (52, 72, 90):
        Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8)).save(f'{a.out}.comp{i}.jpg')
        Image.fromarray((pm * 255).astype(np.uint8)).save(f'{a.out}.pm{i}.jpg')
    wr.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait(); print('out', a.out, n, len(V))
