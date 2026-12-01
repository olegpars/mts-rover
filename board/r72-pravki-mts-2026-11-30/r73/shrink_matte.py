# r73: ровер из правки крупнее нужного. Вырезать его по силуэту (разница правка - исходник), уменьшить в k раз
# вокруг опоры src -> dst и положить на исходный кроп. Место старого ровера, которое новый не закрыл,
# заполняется дорогой, взятой выше по полосе (вдоль направления полосы - линии полосы сохраняются).
# python shrink_matte.py ORIG_CROP PATCH OUT --k 0.43 --src 510,770 --dst 524,686 --old 385,405,668,705 [--stretch] [--sheet out.jpg]
import argparse, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
ap = argparse.ArgumentParser()
ap.add_argument('orig'); ap.add_argument('patch'); ap.add_argument('out')
ap.add_argument('--k', type=float, required=True)
ap.add_argument('--src', required=True); ap.add_argument('--dst', required=True)
ap.add_argument('--old', required=True, help='рамка старого ровера x0,y0,x1,y1 в кропе 1024')
ap.add_argument('--thr', type=float, default=55)
ap.add_argument('--lane', default='0.67,-0.75', help='направление полосы вдаль')
ap.add_argument('--stretch', action='store_true')
ap.add_argument('--pell', default='510,515,640,560', help='эллипс ровера в правке cx,cy,w,h')
ap.add_argument('--debug', action='store_true')
a = ap.parse_args()
S = 1024
def frames(p):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps=24,scale={S}:{S}:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    out = []
    while True:
        b = pr.stdout.read(S * S * 3)
        if len(b) < S * S * 3: break
        out.append(np.frombuffer(b, np.uint8).reshape(S, S, 3))
    pr.wait(); return out
O = frames(a.orig); P = frames(a.patch); n = len(O)
sx, sy = map(float, a.src.split(',')); dx, dy = map(float, a.dst.split(','))
x0, y0, x1, y1 = map(int, a.old.split(','))
vx, vy = map(float, a.lane.split(',')); nv = (vx * vx + vy * vy) ** .5; vx, vy = vx / nv, vy / nv
k = a.k
yy, xx = np.mgrid[0:S, 0:S]
inbox = lambda X, Y: (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)
OLD = inbox(xx, yy)
# для каждой точки рамки - сдвиг вдоль полосы до выхода из рамки (одинаковый для всех кадров)
T = np.zeros((S, S), np.float32); left = OLD.copy()
for t in range(1, 800):
    X = xx + vx * t; Y = yy + vy * t
    out = left & ~inbox(X, Y)
    T[out] = t + 4; left &= ~out
    if not left.any(): break
FX = np.clip(xx + vx * T, 0, S - 1).astype(np.int32); FY = np.clip(yy + vy * T, 0, S - 1).astype(np.int32)
oldsoft = ndi.gaussian_filter(OLD.astype(np.float32), 10)[..., None]
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for i in range(n):
    j = round(i * (len(P) - 1) / (n - 1)) if a.stretch else min(i, len(P) - 1)
    K = P[j].astype(np.float32); F = O[i].astype(np.float32)
    # силуэт нового ровера на масштабе правки
    D = np.abs(K - F).sum(2)
    ex, ey, ew, eh = map(float, a.pell.split(','))
    m = (D > a.thr) & (((xx - ex) / (ew / 2)) ** 2 + ((yy - ey) / (eh / 2)) ** 2 < 1)
    m = ndi.binary_opening(m, iterations=2); m = ndi.binary_closing(m, iterations=6)
    lab, nl = ndi.label(m)
    if nl:
        c = lab[int(sy) - 120, int(sx)] or np.argmax(np.bincount(lab.ravel())[1:]) + 1
        m = lab == c
    m = ndi.binary_fill_holes(m); m = ndi.binary_erosion(m, iterations=2)
    Ma = Image.fromarray((m * 255).astype(np.uint8))
    aff = (1 / k, 0, sx - dx / k, 0, 1 / k, sy - dy / k)
    Ks = np.asarray(Image.fromarray(P[j]).transform((S, S), Image.AFFINE, aff, Image.BICUBIC)).astype(np.float32)
    Ms = np.asarray(Ma.transform((S, S), Image.AFFINE, aff, Image.BILINEAR)).astype(np.float32) / 255
    Ms = ndi.gaussian_filter(Ms, 1.2)[..., None]
    # дорога вместо старого ровера
    road = F[FY, FX]
    base = F * (1 - oldsoft) + road * oldsoft
    o = base * (1 - Ms) + Ks * Ms
    if a.debug and i == n // 2:
        Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(a.out + '.road.png')
        Image.fromarray((Ms[..., 0] * 255).astype(np.uint8)).save(a.out + '.matte.png')
    w.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print('out', a.out, n, len(P))
