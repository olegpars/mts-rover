# r72: вклейка правленого кропа обратно в полный кадр.
# Кроп (квадрат size, левый верх x,y) правился в Krea и вернулся в другом размере -> масштаб к size,
# подгонка цвета к оригиналу по кольцу вокруг маски, вклейка только внутри движущегося эллипса с мягким краем.
# python scripts/patch_composite.py BASE PATCH OUT --crop x y size --track "0:cx,cy,w,h;95:cx,cy,w,h" [--feather 12] [--debug]
# track - ключевые кадры в координатах полного кадра (центр и размер эллипса), между ними линейно.
import argparse, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument('base'); ap.add_argument('patch'); ap.add_argument('out')
ap.add_argument('--crop', nargs=3, type=int, required=True)
ap.add_argument('--track', required=True)
ap.add_argument('--feather', type=int, default=12)
ap.add_argument('--offset', type=int, default=0, help='сдвиг патча по кадрам')
ap.add_argument('--stretch', action='store_true', help='патч короче базы (модель сжала время) - растянуть линейно')
ap.add_argument('--debug', action='store_true', help='рисовать контур маски')
a = ap.parse_args()
X, Y, S = a.crop
W, H = 1920, 1080

def frames(path, w, h, vf):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    out = []
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        out.append(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    p.wait(); return out

base = frames(a.base, W, H, 'fps=24')
patch = frames(a.patch, S, S, f'fps=24,scale={S}:{S}:flags=lanczos')
n = len(base)
print('base', n, 'patch', len(patch))
def pj(i):
    k = round(i * (len(patch) - 1) / (n - 1)) if a.stretch else i + a.offset
    return min(max(k, 0), len(patch) - 1)

keys = sorted((int(k), list(map(float, v.split(',')))) for k, v in (t.split(':') for t in a.track.split(';')))
def box(i):
    if i <= keys[0][0]: return keys[0][1]
    if i >= keys[-1][0]: return keys[-1][1]
    for (f0, b0), (f1, b1) in zip(keys, keys[1:]):
        if f0 <= i <= f1:
            t = (i - f0) / (f1 - f0); return [p0 + (p1 - p0) * t for p0, p1 in zip(b0, b1)]

def mask(i, grow=0):
    cx, cy, w, h = box(i); cx -= X; cy -= Y
    m = Image.new('L', (S, S), 0)
    ImageDraw.Draw(m).ellipse([cx - w / 2 - grow, cy - h / 2 - grow, cx + w / 2 + grow, cy + h / 2 + grow], fill=255)
    return m

# цвет: линейная подгонка по каналам на кольце вокруг маски, по всем кадрам сразу (без мерцания)
sb, sp = [], []
for i in range(n):
    j = pj(i)
    ring = (np.array(mask(i, 40)) > 0) & ~(np.array(mask(i, 4)) > 0)
    bc = base[i][Y:Y + S, X:X + S]
    sb.append(bc[ring].astype(np.float32)); sp.append(patch[j][ring].astype(np.float32))
sb = np.concatenate(sb); sp = np.concatenate(sp)
gain = sb.std(0) / np.maximum(sp.std(0), 1e-3); bias = sb.mean(0) - sp.mean(0) * gain
print('color gain', gain.round(3), 'bias', bias.round(1))

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                        '-i', a.base, '-map', '0:v', '-map', '1:a?', '-c:a', 'copy', '-c:v', 'libx264', '-crf', '12', '-preset', 'slow',
                        '-pix_fmt', 'yuv420p', '-shortest', a.out], stdin=subprocess.PIPE)
for i in range(n):
    j = pj(i)
    f = base[i].copy()
    pc = np.clip(patch[j].astype(np.float32) * gain + bias, 0, 255)
    m = np.array(mask(i).filter(ImageFilter.GaussianBlur(a.feather)), np.float32)[..., None] / 255
    bc = f[Y:Y + S, X:X + S].astype(np.float32)
    f[Y:Y + S, X:X + S] = (bc * (1 - m) + pc * m).astype(np.uint8)
    if a.debug:
        im = Image.fromarray(f); cx, cy, w, h = box(i)
        ImageDraw.Draw(im).ellipse([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], outline=(255, 0, 0), width=2); f = np.array(im)
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait(); print(a.out)
