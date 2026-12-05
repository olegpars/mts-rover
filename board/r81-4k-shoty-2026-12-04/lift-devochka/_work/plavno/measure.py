"""Замер шага движения между соседними кадрами.
python measure.py <video> <out.csv> [w h]
Для каждой пары (i-1, i): медиана вертикального/горизонтального потока Farneback
по всему кадру, фазовая корреляция (dy, dx), средняя абсолютная разница яркости.
"""
import sys, subprocess, csv
import numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (960, 540)

cmd = ["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=area,format=gray",
       "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
frames = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H:
        break
    frames.append(np.frombuffer(b, np.uint8).reshape(H, W))
p.wait()
win = cv2.createHanningWindow((W, H), cv2.CV_64F)
rows = []
for i in range(1, len(frames)):
    a, b = frames[i - 1], frames[i]
    fl = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 4, 25, 3, 7, 1.5, 0)
    fy, fx = np.median(fl[..., 1]), np.median(fl[..., 0])
    mag = np.median(np.hypot(fl[..., 0], fl[..., 1]))
    (px, py), resp = cv2.phaseCorrelate(a.astype(np.float64), b.astype(np.float64), win)
    diff = np.mean(np.abs(a.astype(np.int16) - b.astype(np.int16)))
    rows.append([i, round(float(fy), 3), round(float(fx), 3), round(float(mag), 3),
                 round(py, 3), round(px, 3), round(resp, 3), round(float(diff), 3)])
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["frame", "flow_dy", "flow_dx", "flow_mag", "pc_dy", "pc_dx", "pc_resp", "absdiff"])
    w.writerows(rows)
print(f"{len(frames)} frames -> {out}")
