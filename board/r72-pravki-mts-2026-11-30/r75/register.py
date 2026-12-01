# r75: совместить фон генерации с чистым кропом r74/crop_clean.mp4 (камера генерации ходит по-своему).
# На каждый кадр: масштаб + сдвиг (+ лёгкий поворот), подбор по яркости и градиенту на 256 px, ровер исключён.
# python r75/register.py GEN.mp4 CLEAN.mp4 OUT.mp4
import sys, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi, optimize
S = 1024; Q = 256
def frames(p, vf):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    o = []
    while True:
        b = pr.stdout.read(S * S * 3)
        if len(b) < S * S * 3: break
        o.append(np.frombuffer(b, np.uint8).reshape(S, S, 3))
    pr.wait(); return o
G = frames(sys.argv[1], f'fps=24,scale={S}:{S}:flags=lanczos'); C = frames(sys.argv[2], f'scale={S}:{S}:flags=lanczos')
n = len(C); gi = lambda i: round(i * (len(G) - 1) / (n - 1)); print('gen', len(G), 'clean', len(C))
# путь ровера в кропе (по g1): (784,160) -> (752,320) к 48 -> (624,528) к 88 -> (592,576) к 96
K = [(0, 784, 160), (48, 752, 320), (88, 624, 528), (96, 592, 576)]
def rpos(i):
    for (a, xa, ya), (b, xb, yb) in zip(K, K[1:]):
        if a <= i <= b: t = (i - a) / (b - a); return xa + t * (xb - xa), ya + t * (yb - ya)
    return K[-1][1:]
yy, xx = np.mgrid[0:Q, 0:Q] * (S / Q)
def small(f): return ndi.gaussian_filter(np.asarray(Image.fromarray(f).resize((Q, Q), Image.BILINEAR)).astype(np.float32).mean(2), 1.0)
def feat(g): return np.stack([g, 3 * ndi.sobel(g, 0), 3 * ndi.sobel(g, 1)], -1) if False else g
def warp(img, p, size, res=Image.BILINEAR):
    s, r, tx, ty = p; c, sn = np.cos(r) / s, np.sin(r) / s; cx = size / 2
    # обратное: выход (u,v) -> вход
    aff = (c, -sn, cx - c * cx + sn * cx - tx * c + ty * sn * 1, sn, c, cx - sn * cx - c * cx - tx * sn - ty * c)
    aff = (c, -sn, cx - c * (cx + tx) + sn * (cx + ty), sn, c, cx - sn * (cx + tx) - c * (cx + ty))
    if img.ndim == 2: return np.asarray(Image.fromarray(img.astype(np.float32), 'F').transform((size, size), Image.AFFINE, aff, res))
    return np.stack([warp(img[..., k], p, size, res) for k in range(img.shape[2])], -1)
p = np.array([1.0, 0.0, 0.0, 0.0]); P = []
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', '24', '-i', '-',
                       '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', sys.argv[3]], stdin=subprocess.PIPE)
for i in range(n):
    g, c = small(G[gi(i)]), small(C[i]); rx, ry = rpos(i)
    m = (((xx - rx) / 190) ** 2 + ((yy - ry) / 190) ** 2 > 1).astype(np.float32)
    gc, cc = g - g.mean(), c - c.mean()
    def cost(q):
        w = warp(gc, (q[0], q[1], q[2] * Q / S, q[3] * Q / S), Q)
        vm = m * (warp(np.ones((Q, Q), np.float32), (q[0], q[1], q[2] * Q / S, q[3] * Q / S), Q) > 0.99)
        d = (w - cc) * vm
        gw = ndi.sobel(w, 0) - ndi.sobel(cc, 0), ndi.sobel(w, 1) - ndi.sobel(cc, 1)
        return (np.abs(d).sum() + 0.5 * (np.abs(gw[0] * vm).sum() + np.abs(gw[1] * vm).sum())) / max(vm.sum(), 1)
    r = optimize.minimize(cost, p, method='Powell', options={'xtol': 1e-3, 'ftol': 1e-4, 'maxiter': 3000})
    p = r.x; P.append((i, *p, r.fun, cost([1, 0, 0, 0])))
    wr.stdin.write(np.clip(warp(G[gi(i)].astype(np.float32), p, S, Image.BICUBIC), 0, 255).astype(np.uint8).tobytes())
    if i % 8 == 0 or i == n - 1: print(i, np.round(p, 4), 'cost', round(r.fun, 2), 'id', round(P[-1][-1], 2), flush=True)
wr.stdin.close(); wr.wait()
np.savetxt(sys.argv[3] + '.params.txt', np.array(P), fmt='%.4f')
