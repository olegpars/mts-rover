"""Плотный поток DIS: средняя величина движения по 10% самых подвижных пикселей
(движение девочки/коробки при статичной камере). python measure_dis.py <video> <out.csv>"""
import sys, subprocess, csv
import numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]; W, H = 960, 540
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=area,format=gray",
                      "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
rows = []
for i in range(1, len(fr)):
    f = dis.calc(fr[i - 1], fr[i], None)
    m = np.hypot(f[..., 0], f[..., 1]).ravel()
    t = np.sort(m)[int(len(m) * 0.9):]
    rows.append([i, round(float(t.mean()), 3), round(float(np.median(f[..., 1])), 3)])
with open(out, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["frame", "dis_top10_mag", "dis_med_dy"]); w.writerows(rows)
