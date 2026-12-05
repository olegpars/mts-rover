"""Вставка синтезированного промежуточного кадра перед каждым «прыжковым» кадром.
Синтез - interp_lib.mid (поток OpenCV + варп в середину, либо смешивание 50/50),
работа прямо в YUV 4:2:0 10 бит, исходные кадры идут без изменений.

python interp.py <src.mp4> <out_video_only.mp4> <jump:method,...>
jump = номер кадра (0-based), который «прыгнул» относительно предыдущего;
новый кадр ставится между jump-1 и jump.
method: dis2 | dis4 | fb4 | fb8 | blend   (поток и делитель разрешения для его расчёта)
        суффиксы: s - простое среднее на статичных участках (для статичной камеры),
                  e - у верхнего/нижнего края поток заменяется общим сдвигом камеры
"""
import sys, subprocess
from interp_lib import FS, W, H, split, join, mid

src, out = sys.argv[1], sys.argv[2]
spec = dict((int(k), v) for k, v in (x.split(":") for x in sys.argv[3].split(",")))

dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-map", "0:v:0", "-vsync", "0",
                        "-f", "rawvideo", "-pix_fmt", "yuv420p10le", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p10le",
                        "-s", f"{W}x{H}", "-r", "24", "-i", "-",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p10le",
                        "-x264-params", "keyint=48:min-keyint=24", "-movflags", "+faststart", out],
                       stdin=subprocess.PIPE)

prev_buf = None
n = outn = 0
inserted = []
while True:
    buf = dec.stdout.read(FS)
    if len(buf) < FS:
        break
    if n in spec and prev_buf is not None:
        m = spec[n]
        if m == "blend":
            t, st = mid(split(prev_buf), split(buf), "blend")
        else:
            base = m.rstrip("se")
            t, st = mid(split(prev_buf), split(buf), "flow", base[:-1], int(base[-1]),
                        edge_fix="e" in m[len(base):], static_blend="s" in m[len(base):])
        enc.stdin.write(join(*t))
        inserted.append((n, outn))
        print(f"вставка между {n-1} и {n} [{m}]: выходной кадр {outn}; поток dy~{st[0]:.1f}px, fb95={st[1]:.1f}px, доля простого среднего={st[2]:.2f}", flush=True)
        outn += 1
    enc.stdin.write(buf)
    outn += 1
    prev_buf = buf
    n += 1
dec.wait(); enc.stdin.close(); enc.wait()
print(f"исходных кадров {n}, вставлено {len(inserted)}, итого {outn}, длительность {outn/24:.4f} c")
print("map", ";".join(f"{a}:{b}" for a, b in inserted))
