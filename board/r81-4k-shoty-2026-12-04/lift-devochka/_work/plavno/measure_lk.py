"""Шаг движения камеры: медиана сдвига по точкам Lucas-Kanade (fwd-bwd проверка)
+ фазовая корреляция по окну с ёлкой/стене (правая половина кадра).
python measure_lk.py <video> <out.csv> [w h]"""
import sys, subprocess, csv
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (960, 540)
cmd = ["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=area,format=gray",
       "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
raw = subprocess.run(cmd, capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
x0, x1 = int(W * 0.5), int(W * 0.82)   # правая часть: окно, ёлка, штора (без колонны справа)
win = cv2.createHanningWindow((x1 - x0, H), cv2.CV_64F)
lk = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 0.01))
rows = []
for i in range(1, len(fr)):
    a, b = fr[i - 1], fr[i]
    pts = cv2.goodFeaturesToTrack(a, 800, 0.01, 8)
    dy = dx = np.nan; n = 0
    if pts is not None:
        p1, st, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None, **lk)
        p0r, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, p1, None, **lk)
        ok = (st[:, 0] == 1) & (st2[:, 0] == 1) & (np.linalg.norm((p0r - pts)[:, 0], axis=1) < 0.3)
        d = (p1 - pts)[ok, 0]
        n = int(ok.sum())
        if n:
            dy, dx = np.median(d[:, 1]), np.median(d[:, 0])
    (px, py), r = cv2.phaseCorrelate(a[:, x0:x1].astype(np.float64), b[:, x0:x1].astype(np.float64), win)
    rows.append([i, round(float(dy), 3), round(float(dx), 3), n, round(py, 3), round(px, 3), round(r, 3)])
with open(out, "w", newline="") as f:
    w = csv.writer(f); w.writerow(["frame", "lk_dy", "lk_dx", "lk_n", "pcR_dy", "pcR_dx", "pcR_resp"]); w.writerows(rows)
print(len(fr), "frames")
