"""Лист vstavki-1to1.jpg: каждая вставка (центр) рядом с соседями, кропы 1:1 из готового файла.
python sheet_1to1.py <plavno.mp4> <out.jpg>"""
import sys, subprocess, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
W, H, S = 3840, 2160, 640
# выходной кадр вставки -> (исходный jump, способ, [центры кропов A, B])
ins = {20: (20, "fb4s", [(1060, 450), (1500, 560)]), 45: (44, "dis2s", [(1150, 640), (2000, 830)]),
       70: (68, "blend", [(1520, 560), (2960, 1020)]), 95: (92, "dis2e", [(1490, 760), (2420, 470)]),
       120: (116, "dis2e", [(1400, 980), (2030, 1840)]), 145: (140, "dis2e", [(1400, 1600), (2420, 1190)]),
       170: (164, "dis2e", [(2370, 1560), (1270, 720)]), 195: (188, "dis2e", [(2420, 1780), (1450, 1480)])}
need = sorted({k + d for k in ins for d in (-1, 0, 1)})
sel = "+".join(f"eq(n\,{i})" for i in need)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select='{sel}'", "-vsync", "0",
                      "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
fr = dict(zip(need, np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)))
rows = []
for k, (j, m, cs) in ins.items():
    tiles = []
    for (cx, cy) in cs:
        x0 = int(np.clip(cx - S // 2, 0, W - S)); y0 = int(np.clip(cy - S // 2, 0, H - S))
        for d, lab in ((-1, f"{k-1} (src {j-1})"), (0, f"{k} NEW {m}"), (1, f"{k+1} (src {j})")):
            t = fr[k + d][y0:y0 + S, x0:x0 + S].copy()
            col = (0, 0, 255) if d == 0 else (255, 255, 255)
            cv2.rectangle(t, (0, 0), (S - 1, 44), (0, 0, 0), -1)
            cv2.putText(t, lab, (8, 32), cv2.FONT_HERSHEY_SIMPLEX, 1.0, col, 2)
            if d == 0:
                cv2.rectangle(t, (0, 0), (S - 1, S - 1), (0, 0, 255), 4)
            tiles.append(t)
        tiles.append(np.zeros((S, 24, 3), np.uint8))
    rows.append(np.hstack(tiles[:-1]))
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("ok", out)
