# r73: вклейка правки по силуэту ровера, а не эллипсом - кусты и полоса остаются исходными (без дребезга).
# Силуэт = где правка отличается от исходного кропа, только связная область вокруг ровера, сглажена по времени.
# + стабилизация: ровер в правке ищется по тёплому корпусу, его путь и размер (в координатах кадра) сглаживаются
#   кубической кривой, кадр правки сдвигается и масштабируется на сглаженное; подгонка цвета сглажена по времени.
# python paste_stab.py BASE PATCH OUT [--stretch] [--thr 28] [--debug]
import sys, argparse, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0])
ap = argparse.ArgumentParser()
ap.add_argument('base'); ap.add_argument('patch'); ap.add_argument('out')
ap.add_argument('--stretch', action='store_true'); ap.add_argument('--thr', type=float, default=28)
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
patch = frames(a.patch, S, S, f'fps=24,scale={S}:{S}:flags=lanczos')
yy, xx = np.mgrid[0:S, 0:S]
# 0) ровер в правке: центр и размер по тёплому корпусу, в координатах кадра
idx = [round(i * (len(patch) - 1) / (n - 1)) if a.stretch else min(i, len(patch) - 1) for i in range(n)]
tr = []
for i in range(n):
    x, y, s = box(i); cx, cy, rw = key(i)
    rcx, rcy = (cx - x) / s * S, (cy - y) / s * S; rpx = rw / s * S
    P = patch[idx[i]].astype(np.float32)
    m = ((P[..., 0] - P[..., 2]) > 25) & (P.mean(2) > 90) & (((xx - rcx) ** 2 + (yy - rcy) ** 2) < (rpx * 0.85) ** 2)
    m = ndi.binary_opening(m, iterations=2)
    lab, nl = ndi.label(m)
    if nl: m = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    py, px = np.nonzero(m)
    tr.append((x + px.mean() / S * s, y + py.mean() / S * s, np.sqrt(m.sum()) / S * s))
tr = np.array(tr); t = np.arange(n)
sm = np.stack([np.polyval(np.polyfit(t, tr[:, j], 3), t) for j in range(3)], 1)
print('дрожь до: x %.2f y %.2f размер %.2f%%' % (np.abs(tr[:, 0] - sm[:, 0]).mean(), np.abs(tr[:, 1] - sm[:, 1]).mean(), 100 * np.abs(tr[:, 2] / sm[:, 2] - 1).mean()))
def stab(i, P):
    x, y, s = box(i)
    k = sm[i, 2] / tr[i, 2]
    sx, sy = (tr[i, 0] - x) / s * S, (tr[i, 1] - y) / s * S    # где ровер сейчас (кроп)
    dx, dy = (sm[i, 0] - x) / s * S, (sm[i, 1] - y) / s * S    # где должен быть
    return np.asarray(Image.fromarray(P).transform((S, S), Image.AFFINE, (1 / k, 0, sx - dx / k, 0, 1 / k, sy - dy / k), Image.BICUBIC)).astype(np.float32)
# 1) силуэты в пространстве кропа
mats, crops, pats, gains = [], [], [], []
for i in range(n):
    x, y, s = box(i)
    O = np.asarray(Image.fromarray(base[i]).transform((S, S), Image.EXTENT, (x, y, x + s, y + s), Image.BICUBIC)).astype(np.float32)
    P = stab(i, patch[idx[i]])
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
    ring = ndi.binary_dilation(m, iterations=40) & ~ndi.binary_dilation(m, iterations=14) & ell
    gains.append(O[ring].mean(0) / np.maximum(1, P[ring].mean(0)) if ring.sum() > 500 else np.ones(3))
    mats.append(m.astype(np.float32)); crops.append(O); pats.append(P)
# 2) сглаживание силуэта по времени (+-2 кадра) и мягкий край
M = np.stack(mats); M = ndi.uniform_filter1d(M, 5, axis=0)
G = np.stack(gains); G = np.stack([np.polyval(np.polyfit(np.arange(n), G[:, c], 2), np.arange(n)) for c in range(3)], 1)
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for i in range(n):
    x, y, s = box(i)
    m = ndi.gaussian_filter(M[i], 6)[..., None]
    O, P = crops[i], pats[i]
    # цвет патча к исходнику по кольцу вокруг силуэта
    P = P * G[i]
    comp = O * (1 - m) + P * m       # кроп с правкой только по силуэту
    # обратно в кадр: вклеиваем только разницу (comp - O), чтобы вне силуэта кадр был ровно исходный
    sz = max(1, round(s))
    dm = Image.fromarray((m[..., 0] * 255).astype(np.uint8)).resize((sz, sz), Image.BILINEAR)
    dc = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8)).resize((sz, sz), Image.LANCZOS)
    F = base[i].astype(np.float32).copy()
    X0, Y0 = round(x), round(y)
    am = np.asarray(dm).astype(np.float32)[..., None] / 255; ac = np.asarray(dc).astype(np.float32)
    ys, xs = slice(max(0, Y0), min(H, Y0 + sz)), slice(max(0, X0), min(W, X0 + sz))
    sub_m = am[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0]; sub_c = ac[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0]
    F[ys, xs] = F[ys, xs] * (1 - sub_m) + sub_c * sub_m
    if a.debug and i in (20, 60, 90):
        Image.fromarray((M[i] * 255).astype(np.uint8)).save(f'{a.out}.m{i}.png')
    w.stdin.write(np.clip(F, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print('out', a.out, n, len(patch))
