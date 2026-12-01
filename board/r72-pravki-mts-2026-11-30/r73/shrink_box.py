# r73: ровер из правки Kling крупнее нужного -> вырезать по форме корпуса (суперэллипс), уменьшить, посадить
# колёсами на место исходного. Место старого (более высокого) ровера сначала заливается дорогой выше по полосе.
# Все координаты - в кропе 1024 (follow_crop.py). Ключи - кадр: (cx, низ, ширина) ровера.
import sys, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
orig, patch, out = sys.argv[1:4]
S = 1024
NEW = [(0, 506, 736, 500), (48, 510, 770, 594), (95, 510, 780, 614)]   # ровер в правке Kling
OLD = [(0, 524, 686, 210), (48, 524, 686, 254), (95, 524, 686, 256)]  # ровер в исходном кропе
H_NEW, H_OLD = 0.86, 1.05   # высота / ширина
def lerp(K, i):
    for (a, *va), (b, *vb) in zip(K, K[1:]):
        if a <= i <= b:
            t = (i - a) / (b - a); return [x + (y - x) * t for x, y in zip(va, vb)]
    return list(K[-1][1:])
def frames(p):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps=24,scale={S}:{S}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    o = []
    while True:
        b = pr.stdout.read(S * S * 3)
        if len(b) < S * S * 3: break
        o.append(np.frombuffer(b, np.uint8).reshape(S, S, 3))
    pr.wait(); return o
O = frames(orig); P = frames(patch); n = len(O)
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
def sell(cx, bot, w, hr, p=5, grow=1.0):
    a = w / 2 * grow; b = w * hr / 2 * grow; cy = bot - w * hr / 2
    return (np.abs((xx - cx) / a) ** p + np.abs((yy - cy) / b) ** p) < 1
vx, vy = 0.67, -0.75
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for i in range(n):
    j = round(i * (len(P) - 1) / (n - 1))
    F = O[i].astype(np.float32)
    ncx, nbot, nw = lerp(NEW, j); ocx, obot, ow = lerp(OLD, i)
    k = ow / nw * 0.98
    # 1) дорога вместо старого ровера: сдвиг вдоль полосы до выхода из маски
    hole = sell(ocx, obot + 2, ow, H_OLD, p=6, grow=1.03)
    T = np.zeros((S, S), np.float32); left = hole.copy()
    hy, hx = np.nonzero(hole)
    tt = np.zeros(len(hy), np.float32); rem = np.ones(len(hy), bool)
    for t in range(4, 700, 4):
        X = np.clip(hx[rem] + vx * t, 0, S - 1).astype(int); Y = np.clip(hy[rem] + vy * t, 0, S - 1).astype(int)
        ok = ~hole[Y, X]
        idx = np.nonzero(rem)[0][ok]; tt[idx] = t + 6; rem[idx] = False
        if not rem.any(): break
    base = F.copy()
    base[hy, hx] = F[np.clip(hy + vy * tt, 0, S - 1).astype(int), np.clip(hx + vx * tt, 0, S - 1).astype(int)]
    ring0 = ndi.binary_dilation(hole, iterations=14) & ~ndi.binary_dilation(hole, iterations=4)
    g0 = F[ring0].mean(0) / np.maximum(1, base[hole].mean(0)) if hole.any() else 1
    base[hy, hx] = base[hy, hx] * g0
    hs = ndi.gaussian_filter(hole.astype(np.float32), 4)[..., None]
    base = F * (1 - hs) + base * hs
    # 2) новый ровер: уменьшить, опора низ-центр -> низ-центр старого
    sx, sy, dx, dy = ncx, nbot, ocx, obot
    aff = (1 / k, 0, sx - dx / k, 0, 1 / k, sy - dy / k)
    Ks = np.asarray(Image.fromarray(P[j]).transform((S, S), Image.AFFINE, aff, Image.BICUBIC)).astype(np.float32)
    # силуэт по цвету в кадре правки: тёплый корпус + тёмные колёса внизу, внутри короба
    Kp = P[j].astype(np.float32); R, G, B = Kp[..., 0], Kp[..., 1], Kp[..., 2]; lum = Kp.mean(2)
    boxk = sell(ncx, nbot, nw, H_NEW, p=6, grow=1.03)
    low = yy > nbot - nw * H_NEW * 0.42
    sil = boxk & (((R - B) > 16) & (lum > 70) | ((lum < 48) & low))
    sil = ndi.binary_closing(sil, iterations=5); sil = ndi.binary_fill_holes(sil); sil = ndi.binary_opening(sil, iterations=3)
    lab, nl = ndi.label(sil)
    if nl: sil = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    sil = ndi.binary_erosion(sil, iterations=2)
    mb = np.asarray(Image.fromarray((sil * 255).astype(np.uint8)).transform((S, S), Image.AFFINE, aff, Image.BILINEAR)) > 127
    ring = ndi.binary_dilation(mb, iterations=22) & ~ndi.binary_dilation(mb, iterations=6) & ~hole
    oldsil = sell(ocx, obot, ow, H_OLD, p=6, grow=0.85)
    if mb.sum() > 200:
        g = F[oldsil].mean(0) / np.maximum(1, Ks[mb].mean(0)); g = np.clip(g, 0.6, 1.6); Ks = Ks * g
    m = ndi.gaussian_filter(mb.astype(np.float32), 1.0)[..., None]
    o = base * (1 - m) + Ks * m
    w.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print('out', out, n, len(P))
