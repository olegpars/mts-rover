# r73: вклейка правки по силуэту ровера, а не эллипсом - кусты и полоса остаются исходными (без дребезга).
# Силуэт = где правка отличается от исходного кропа, только связная область вокруг ровера, сглажена по времени.
# + --tavg N: ровер из правки усредняется по N соседним кадрам (в кропе он почти неподвижен) - гасит «кипение» корпуса.
# + маска устойчивая: силуэт усредняется по --mwin кадрам (в кропе ровер одного размера), порог 0.35 - форма не «гуляет».
# python paste_tavg.py BASE PATCH OUT [--stretch] [--thr 28] [--debug]
import sys, argparse, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0])
ap = argparse.ArgumentParser()
ap.add_argument('base'); ap.add_argument('patch'); ap.add_argument('out')
ap.add_argument('--stretch', action='store_true'); ap.add_argument('--thr', type=float, default=28)
ap.add_argument('--debug', action='store_true'); ap.add_argument('--tavg', type=int, default=5); ap.add_argument('--mwin', type=int, default=31); ap.add_argument('--idle', action='store_true')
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
patch = frames(a.patch, S, S, f'fps=24,scale={S}:{S}:flags=lanczos')
yy, xx = np.mgrid[0:S, 0:S]
# 1) силуэты в пространстве кропа
mats, crops, pats = [], [], []
for i in range(n):
    k = round(i * (len(patch) - 1) / (n - 1)) if a.stretch else min(i, len(patch) - 1)
    x, y, s = box(i)
    O = np.asarray(Image.fromarray(base[i]).transform((S, S), Image.EXTENT, (x, y, x + s, y + s), Image.BICUBIC)).astype(np.float32)
    P = patch[k].astype(np.float32)
    cx, cy, rw = key(i)
    rcx, rcy = (cx - x) / s * S, (cy - y) / s * S; rpx = rw / s * S   # ровер в кропе
    D = ndi.gaussian_filter(np.abs(P - O).mean(2), 2)
    ell = ((xx - rcx) / (rpx * 0.85)) ** 2 + ((yy - rcy) / (rpx * 0.85)) ** 2 < 1
    m = (D > a.thr) & ell
    m = ndi.binary_closing(m, iterations=6); m = ndi.binary_fill_holes(m)
    lab, nl = ndi.label(m)
    if nl:
        c = lab[int(rcy), int(rcx)] or (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
        m = lab == c
    # силуэт старого ровера тоже закрыть (если новый меньше) - центральное ядро
    core = ((xx - rcx) / (rpx * 0.5)) ** 2 + ((yy - rcy) / (rpx * 0.5)) ** 2 < 1
    m = ndi.binary_dilation(m | core, iterations=8) & ell
    mats.append(m.astype(np.float32)); crops.append(O); pats.append(P)
# 2) сглаживание силуэта по времени (+-2 кадра) и мягкий край
M = np.stack(mats); M = (ndi.uniform_filter1d(M, a.mwin, axis=0, mode='nearest') > 0.35).astype(np.float32)
M = np.stack([ndi.binary_closing(m > 0, iterations=10).astype(np.float32) for m in M])
wts = np.convolve(np.ones((a.tavg + 1) // 2), np.ones((a.tavg + 1) // 2)); h = len(wts) // 2   # треугольные веса
src = pats; pats = []
for i in range(n):
    acc = 0; ws = 0
    for j, wt in enumerate(wts):
        q = i + j - h
        if 0 <= q < n: acc = acc + src[q] * wt; ws += wt
    pats.append(acc / ws)
del src
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for i in range(n):
    x, y, s = box(i)
    m = ndi.gaussian_filter(M[i], 6)[..., None]
    O, P = crops[i], pats[i]
    # цвет патча к исходнику по кольцу вокруг силуэта
    ring = (m[..., 0] < 0.02) & (ndi.gaussian_filter(M[i], 30) > 0.02)
    if ring.sum() > 500:
        P = P * (O[ring].mean(0) / np.maximum(1, P[ring].mean(0)))
    comp = O * (1 - m) + P * m
    if a.idle: comp = O       # кроп с правкой только по силуэту
    # обратно в кадр: вклеиваем только разницу (comp - O), чтобы вне силуэта кадр был ровно исходный
    # обратно в кадр без округления: точное аффинное отображение кадр -> кроп, кроп сперва размыт под уменьшение
    X0, Y0 = int(np.floor(x)), int(np.floor(y)); sz = int(np.ceil(s)) + 2; k = S / s
    aff = (k, 0, (X0 - x) * k, 0, k, (Y0 - y) * k)
    sig = 0.5 * k
    cb = np.stack([ndi.gaussian_filter(comp[..., c], sig) for c in range(3)], 2)
    mb = ndi.gaussian_filter(m[..., 0], sig)
    ac = np.stack([np.asarray(Image.fromarray(cb[..., c].astype(np.float32), 'F').transform((sz, sz), Image.AFFINE, aff, Image.BICUBIC)) for c in range(3)], 2)
    am = np.asarray(Image.fromarray(mb.astype(np.float32), 'F').transform((sz, sz), Image.AFFINE, aff, Image.BILINEAR))[..., None]
    am = np.clip(am, 0, 1)
    F = base[i].astype(np.float32).copy()
    ys, xs = slice(max(0, Y0), min(H, Y0 + sz)), slice(max(0, X0), min(W, X0 + sz))
    sub_m = am[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0]; sub_c = ac[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0]
    F[ys, xs] = F[ys, xs] * (1 - sub_m) + sub_c * sub_m
    if a.debug and i in (20, 60, 90):
        Image.fromarray((M[i] * 255).astype(np.uint8)).save(f'{a.out}.m{i}.png')
    w.stdin.write(np.clip(F, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print('out', a.out, n, len(patch))
