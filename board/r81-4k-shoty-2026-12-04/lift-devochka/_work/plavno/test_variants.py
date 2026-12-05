"""Сравнение способов синтеза на трудных вставках: кадры-соседи и варианты, кропы 1:1 -> var_<jump>.jpg"""
import sys, subprocess, numpy as np, cv2
from interp_lib import *
src = sys.argv[1]; jumps = [int(x) for x in sys.argv[2].split(",")]
crops = {20: (250, 80, 1100, 1100), 44: (700, 150, 1500, 1900), 68: (1800, 500, 2040, 1600), 92: (700, 100, 2300, 1500), 116: (800, 300, 2200, 1500), 140: (800, 900, 2200, 1260), 164: (1500, 600, 1700, 1500), 188: (1500, 700, 1700, 1460)}
sel = "+".join(f"eq(n\,{j-1})+eq(n\,{j})" for j in jumps)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select='{sel}'", "-vsync", "0",
                      "-f", "rawvideo", "-pix_fmt", "yuv420p10le", "-"], capture_output=True).stdout
fr = [split(raw[i*FS:(i+1)*FS]) for i in range(len(raw)//FS)]
variants = [("flow", "dis", 2), ("flow", "fb", 4), ("blend", None, 0)]
for k, j in enumerate(jumps):
    A, B = fr[2*k], fr[2*k+1]
    x, y, w, h = crops.get(j, (1000, 400, 1200, 1000))
    tiles = [to_rgb8(A)[y:y+h, x:x+w]]
    names = ["prev"]
    for m, fm, dv in variants:
        t, st = mid(A, B, m, fm, dv)
        tiles.append(to_rgb8(t)[y:y+h, x:x+w]); names.append(f"{m}-{fm}-{dv}")
        print(j, names[-1], st, flush=True)
    tiles.append(to_rgb8(B)[y:y+h, x:x+w]); names.append("next")
    for t, n in zip(tiles, names):
        cv2.putText(t, n, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 4)
    row = np.hstack(tiles)
    cv2.imwrite(f"var_{j}.jpg", cv2.resize(row, None, fx=0.4, fy=0.4, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
