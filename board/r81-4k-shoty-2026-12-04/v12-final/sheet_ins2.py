"""Лист вставки 1:1: кадр до / вставка / кадр после, кропы 640x640 из 4K по зонам с самым быстрым движением
(DIS между исходными соседями) + общий вид вставки с рамками зон.
python sheet_ins.py <plavno.mp4> <out.jpg> <выходной кадр вставки> [N зон]"""
import sys, subprocess, numpy as np, cv2
src, out, k = sys.argv[1], sys.argv[2], int(sys.argv[3]); NZ = int(sys.argv[4]) if len(sys.argv) > 4 else 4
W, H, S = 3840, 2160, 640
need = [k - 1, k, k + 1]
sel = "+".join(f"eq(n\\,{i})" for i in need)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select='{sel}'", "-vsync", "0",
                      "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
fr = dict(zip(need, np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)))
g = [cv2.cvtColor(cv2.resize(fr[i], (960, 540), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY) for i in (k - 1, k + 1)]
f = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(g[0], g[1], None)
mag = cv2.blur(np.hypot(f[..., 0], f[..., 1]), (81, 81))
zones = []
m = mag.copy()
EXTRA = [tuple(map(int, c.split(","))) for c in sys.argv[5:]]
for _ in range(NZ):
    y, x = np.unravel_index(np.argmax(m), m.shape)
    zones.append((int(x * 4), int(y * 4), float(mag[y, x])))
    m[max(0, y - 160):y + 160, max(0, x - 160):x + 160] = -1
zones += [(x, y, float(mag[min(y//4,539), min(x//4,959)])) for x, y in EXTRA]
rows = []
ov = fr[k].copy()
for zi, (cx, cy, v) in enumerate(zones):
    x0 = int(np.clip(cx - S // 2, 0, W - S)); y0 = int(np.clip(cy - S // 2, 0, H - S))
    cv2.rectangle(ov, (x0, y0), (x0 + S, y0 + S), (0, 0, 255), 8)
    cv2.putText(ov, f"Z{zi+1}", (x0 + 12, y0 + 80), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 6)
    tiles = []
    for d, lab in ((-1, f"{k-1} do"), (0, f"{k} VSTAVKA"), (1, f"{k+1} posle")):
        t = fr[k + d][y0:y0 + S, x0:x0 + S].copy()
        col = (0, 0, 255) if d == 0 else (255, 255, 255)
        cv2.rectangle(t, (0, 0), (S - 1, 44), (0, 0, 0), -1)
        cv2.putText(t, f"Z{zi+1} {lab}  ~{v*4:.0f}px 4K", (8, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.9, col, 2)
        if d == 0:
            cv2.rectangle(t, (0, 0), (S - 1, S - 1), (0, 0, 255), 4)
        tiles += [t, np.zeros((S, 16, 3), np.uint8)]
    rows.append(np.hstack(tiles[:-1]))
top = cv2.resize(ov, (rows[0].shape[1], rows[0].shape[1] * H // W), interpolation=cv2.INTER_AREA)
cv2.imwrite(out, np.vstack([top] + rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("zones", zones)
