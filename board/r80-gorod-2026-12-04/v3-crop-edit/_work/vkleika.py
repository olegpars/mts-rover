"""Вклейка правленого кропа обратно в исходный шот.
python vkleika.py <ishodnik_1080.mp4> <edit.mp4> <out.mp4> <mask_preview_dir>
Окно кропа: x=912, y=300, 480x640. Правка растягивается до 480x640 (проба).
Маска: только коридор полосы ровера (многоугольник в координатах кропа, свой на каждый
кадр - интерполяция по ключевым кадрам), внутри коридора - там, где правка отличается
от исходника (новый ровер + стёртый старый), с расширением и мягким краем.
"""
import subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC, EDIT, OUT, PREV = sys.argv[1:5]
X0, Y0, W, H = 912, 300, 480, 640
FW, FH = 1920, 1080
N = 96
# центр ровера в исходнике (координаты кропа), ключевые кадры
KEY = {0: (164, 56), 32: (142, 114), 64: (108, 190), 95: (52, 264)}
os.makedirs(PREV, exist_ok=True)


def read_frames(path, w, h, vf=None, n=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    if vf:
        cmd += ["-vf", vf]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    return a[:n] if n else a


def center(f):
    ks = sorted(KEY)
    for a, b in zip(ks, ks[1:]):
        if a <= f <= b:
            t = (f - a) / (b - a)
            return tuple(KEY[a][i] + t * (KEY[b][i] - KEY[a][i]) for i in range(2))
    return KEY[ks[-1]]


src = read_frames(SRC, FW, FH, n=N)
ed = read_frames(EDIT, W, H, vf=f"scale={W}:{H}:flags=lanczos", n=None)
ne = len(ed)
print("кадров правки:", ne)
out_dir = os.path.join(PREV, "_frames")
os.makedirs(out_dir, exist_ok=True)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                      "-s", f"{FW}x{FH}", "-r", "24", "-i", "-", "-i", SRC,
                      "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "14",
                      "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", OUT],
                     stdin=subprocess.PIPE)
for f in range(N):
    fr = src[f].copy()
    if f < ne:
        crop = fr[Y0:Y0 + H, X0:X0 + W].astype(np.float32)
        e = ed[f].astype(np.float32)
        cx, cy = center(f)
        s = 1.0 + 1.2 * f / (N - 1)  # ровер растёт к камере
        rx, ry = 70 * s, 60 * s
        cor = Image.new("L", (W, H), 0)
        ImageDraw.Draw(cor).ellipse([cx - rx, cy - ry * 1.1, cx + rx, cy + ry * 0.9], fill=255)
        cor = np.asarray(cor, np.float32) / 255
        d = np.abs(e - crop).mean(axis=2)
        m = (d > 22).astype(np.uint8) * 255
        mi = Image.fromarray(m).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9))
        mi = mi.filter(ImageFilter.GaussianBlur(6))
        m = np.asarray(mi, np.float32) / 255 * cor
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
        m = np.clip(m * 1.4, 0, 1)[..., None]
        fr[Y0:Y0 + H, X0:X0 + W] = (crop * (1 - m) + e * m).astype(np.uint8)
        if f in (0, 16, 32, 48, 64, 80, 95):
            Image.fromarray((m[..., 0] * 255).astype(np.uint8)).save(os.path.join(PREV, f"mask-{f}.png"))
    p.stdin.write(fr.tobytes())
p.stdin.close()
p.wait()
print("готово", OUT)
