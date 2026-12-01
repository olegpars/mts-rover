# r72: финал = ниша с надписью «ВАМ ДОСТАВКА» из квартиры Astra (кадры NICHE_FROM..60) + солома Astra с кадра 61 до конца,
# с нарастающим сильным блюром, когда камера уходит вверх (дома за окном плохо выглядят - решение Олега 30.11).
# python scripts/final_blur.py [--from 6] [--b0 118] [--b1 144] [--sigma 30]
import argparse, subprocess, pathlib, numpy as np
from PIL import Image, ImageFilter

D = pathlib.Path(__file__).parent.parent
ap = argparse.ArgumentParser()
ap.add_argument('--from', dest='nfrom', type=int, default=6, help='первый кадр ниши')
ap.add_argument('--b0', type=int, default=118, help='кадр соломы, где блюр начинается')
ap.add_argument('--b1', type=int, default=144, help='кадр соломы, где блюр полный')
ap.add_argument('--sigma', type=float, default=30)
ap.add_argument('--out', default=str(D / 'out/r72-final-nisha-solomka-blur.mp4'))
ap.add_argument('--nisha', default=str(D / 'out/r72-kvartira-astra2-1080.mp4'), help='откуда ниша: квартира (надпись на дверях) или солома (двери чистые)')
a = ap.parse_args()
KV = pathlib.Path(a.nisha)
SO = D / 'out/r72-solomka-astra2-1080.mp4'
W, H, CUT = 1920, 1080, 61

def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.wait()

t0 = a.nfrom / 24
n = (CUT - a.nfrom) + (192 - CUT)
# звук: квартира до склейки, солома после
fc = (f'[1:a]atrim={t0}:{CUT/24},asetpts=PTS-STARTPTS[a0];[2:a]atrim={CUT/24},asetpts=PTS-STARTPTS[a1];'
      f'[a0][a1]concat=n=2:v=0:a=1[a]')
# звук в том же проходе обрезался до ~4 с (видео из трубы медленное) -> видео отдельно, звук вторым проходом
tmp = a.out.replace('.mp4', '-v.mp4')
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                        '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
for i, f in enumerate(frames(KV)):
    if a.nfrom <= i < CUT: enc.stdin.write(f.tobytes())
for i, f in enumerate(frames(SO)):
    if i < CUT: continue
    t = min(max((i - a.b0) / (a.b1 - a.b0), 0), 1); t = t * t * (3 - 2 * t)
    if t > 0:
        f = np.array(Image.fromarray(f).filter(ImageFilter.GaussianBlur(a.sigma * t)))
    enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-i', str(KV), '-i', str(SO), '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', a.out], check=True)
pathlib.Path(tmp).unlink(); print(a.out, n, 'кадров')
