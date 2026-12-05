"""Замер LC3 4K: по каждой паре кадров - средняя разница, медиана сдвига LK (весь кадр), DIS медиана dx/dy и модуль медианы.
python meas.py <video> <out.csv>"""
import sys, subprocess, csv
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]; W, H = 960, 540
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"setpts=N/24/TB,scale={W}:{H}:flags=area,format=gray",
                      "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
lk = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 0.01))
rows = []
for i in range(1, len(fr)):
    a, b = fr[i - 1], fr[i]
    mad = float(np.abs(a.astype(np.int16) - b).mean())
    pts = cv2.goodFeaturesToTrack(a, 800, 0.01, 8)
    dx = dy = np.nan; n = 0
    if pts is not None:
        p1, st, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None, **lk)
        p0r, st2, _ = cv2.calcOpticalFlowPyrLK(b, a, p1, None, **lk)
        ok = (st[:, 0] == 1) & (st2[:, 0] == 1) & (np.linalg.norm((p0r - pts)[:, 0], axis=1) < 0.3)
        d = (p1 - pts)[ok, 0]; n = int(ok.sum())
        if n: dx, dy = np.median(d[:, 0]), np.median(d[:, 1])
    f = dis.calc(a, b, None)
    m = np.hypot(f[..., 0], f[..., 1]).ravel()
    rows.append([i, round(mad, 2), round(float(dx), 3), round(float(dy), 3), n,
                 round(float(np.median(f[..., 0])), 3), round(float(np.median(f[..., 1])), 3),
                 round(float(np.median(m)), 3), round(float(np.sort(m)[int(len(m) * .9):].mean()), 3)])
with open(out, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["frame", "mad", "lk_dx", "lk_dy", "lk_n", "dis_mdx", "dis_mdy", "dis_med_mag", "dis_top10"]); w.writerows(rows)
print(len(fr), "frames")
for r in rows: print(*r)
