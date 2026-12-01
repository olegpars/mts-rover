# r73: кроп, который едет за ровером (центр и размер по ключам), и вклейка правки обратно.
# crop:  python follow_crop.py crop  BASE OUT.mp4
# paste: python follow_crop.py paste BASE PATCH OUT.mp4 [--stretch] [--debug] [--gain g --bias b]
# Ключи - кадр: центр x,y ровера и его ширина в полном кадре 1920x1080 (24 к/с, 96 кадров).
import sys, subprocess, argparse, numpy as np
from PIL import Image, ImageDraw, ImageFilter

KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
OUT_S = 1024
W, H = 1920, 1080

def key(i):
    for (a, *va), (b, *vb) in zip(KEYS, KEYS[1:]):
        if a <= i <= b:
            t = (i - a) / (b - a)
            return [x + (y - x) * t for x, y in zip(va, vb)]
    return list(KEYS[-1][1:]) if i > KEYS[-1][0] else list(KEYS[0][1:])

def box(i):
    cx, cy, w = key(i)
    s = max(160.0, 4.0 * w)
    return cx - s / 2, cy - s / 2 - 0.05 * s, s  # чуть выше центра: впереди по ходу - низ кадра

def frames(path, w, h, vf):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    out = []
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        out.append(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    p.wait(); return out

def writer(path, w, h):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', '24', '-i', '-',
                             '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)

ap = argparse.ArgumentParser()
ap.add_argument('mode'); ap.add_argument('base'); ap.add_argument('a'); ap.add_argument('b', nargs='?')
ap.add_argument('--stretch', action='store_true'); ap.add_argument('--debug', action='store_true')
ap.add_argument('--gain', type=float, default=None); ap.add_argument('--bias', type=float, default=None)
ap.add_argument('--ell', type=float, default=1.9, help='эллипс маски в ширинах ровера')
args = ap.parse_args()

base = frames(args.base, W, H, 'fps=24')
n = len(base)
if args.mode == 'crop':
    w = writer(args.a, OUT_S, OUT_S)
    for i, f in enumerate(base):
        x, y, s = box(i)
        im = Image.fromarray(f).crop((x, y, x + s, y + s)).resize((OUT_S, OUT_S), Image.LANCZOS) if False else \
             Image.fromarray(f).transform((OUT_S, OUT_S), Image.EXTENT, (x, y, x + s, y + s), Image.BICUBIC)
        w.stdin.write(np.asarray(im).tobytes())
    w.stdin.close(); w.wait(); print('crop', n, args.a)
else:
    patch = frames(args.a, OUT_S, OUT_S, f'fps=24,scale={OUT_S}:{OUT_S}:flags=lanczos')
    print('base', n, 'patch', len(patch))
    w = writer(args.b, W, H)
    for i, f in enumerate(base):
        k = round(i * (len(patch) - 1) / (n - 1)) if args.stretch else min(i, len(patch) - 1)
        x, y, s = box(i)
        cx, cy, rw = key(i)
        ix, iy, isz = int(np.floor(x)), int(np.floor(y)), int(np.ceil(s)) + 2
        # патч обратно в масштаб кадра: точное покрытие области [x, x+s]
        p = Image.fromarray(patch[k]).resize((max(1, round(s)), max(1, round(s))), Image.LANCZOS)
        layer = Image.fromarray(f.copy()); layer.paste(p, (round(x), round(y)))
        L = np.asarray(layer).astype(np.float32); F = f.astype(np.float32)
        # маска - эллипс вокруг ровера с запасом, мягкий край
        m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
        ew, eh = rw * args.ell, rw * args.ell * 0.95
        d.ellipse((cx - ew / 2, cy - eh / 2 - rw * 0.1, cx + ew / 2, cy + eh / 2 - rw * 0.1), fill=255)
        m = np.asarray(m.filter(ImageFilter.GaussianBlur(max(3, rw * 0.12)))).astype(np.float32)[..., None] / 255
        # цвет: подгонка по кольцу вокруг маски
        ring = (m[..., 0] < 0.02)
        sx0, sy0, sx1, sy1 = round(x), round(y), round(x + s), round(y + s)
        reg = np.zeros((H, W), bool); reg[max(0, sy0):sy1, max(0, sx0):sx1] = True
        rr = ring & reg
        if args.gain is not None:
            L = L * args.gain + (args.bias or 0)
        elif rr.sum() > 100:
            for c in range(3):
                g = F[..., c][rr].mean() / max(1, L[..., c][rr].mean()); L[..., c] *= g
        o = F * (1 - m) + L * m
        if args.debug:
            oi = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)); dd = ImageDraw.Draw(oi)
            dd.ellipse((cx - ew / 2, cy - eh / 2 - rw * 0.1, cx + ew / 2, cy + eh / 2 - rw * 0.1), outline=(0, 255, 0))
            o = np.asarray(oi)
        w.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    w.stdin.close(); w.wait(); print('out', args.b)
