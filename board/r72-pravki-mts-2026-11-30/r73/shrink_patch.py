# r73: правка вернула ровера крупнее нужного -> уменьшить его в k раз вокруг точки опоры (низ-центр)
# и положить на исходный кроп по эллипсу вокруг ровера. Выход - кроп 1024, дальше follow_crop.py paste.
# python shrink_patch.py ORIG_CROP PATCH OUT --k 0.5 --src 512,734 --dst 512,672 --ew 300 --eh 260 [--stretch]
import argparse, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter
ap = argparse.ArgumentParser()
ap.add_argument('orig'); ap.add_argument('patch'); ap.add_argument('out')
ap.add_argument('--k', type=float, required=True)
ap.add_argument('--src', required=True); ap.add_argument('--dst', required=True)
ap.add_argument('--ew', type=float, default=300); ap.add_argument('--eh', type=float, default=260)
ap.add_argument('--ecy', type=float, default=-110, help='центр эллипса относительно dst по y')
ap.add_argument('--stretch', action='store_true')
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
m = Image.new('L', (S, S), 0)
ImageDraw.Draw(m).ellipse((dx - a.ew / 2, dy + a.ecy - a.eh / 2, dx + a.ew / 2, dy + a.ecy + a.eh / 2), fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(7))).astype(np.float32)[..., None] / 255
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
k = a.k
for i in range(n):
    j = round(i * (len(P) - 1) / (n - 1)) if a.stretch else min(i, len(P) - 1)
    # точка src патча -> dst, масштаб k: x_patch = sx + (x - dx)/k
    im = Image.fromarray(P[j]).transform((S, S), Image.AFFINE, (1 / k, 0, sx - dx / k, 0, 1 / k, sy - dy / k), Image.BICUBIC)
    L = np.asarray(im).astype(np.float32); F = O[i].astype(np.float32)
    o = F * (1 - m) + L * m
    w.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print('out', a.out, n, len(P))
