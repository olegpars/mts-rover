"""Проверки трёх версий 04.12 и листы list-nadpis.jpg, list-ruka.jpg. python proverka.py"""
import subprocess, numpy as np, cv2
D = 'D:/AI_main/Artifacts/mts-rover/site/board/r81-4k-shoty-2026-12-04/FINAL-4K-2026-12-04/'
F = {1: 'МТС 5G - 14 с 4K - без надписи.mp4', 2: 'МТС 5G - 14 с 4K - с надписью.mp4', 3: 'МТС 5G - 15 с 4K - с рукой и надписью.mp4'}
w, h = 960, 540
def frames(src):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', D + src, '-vf', f'scale={w}:{h}:flags=area', '-vsync', '0',
                          '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
v = {k: frames(s) for k, s in F.items()}
print('кадров', {k: len(x) for k, x in v.items()})
d = lambda a, b: np.abs(a.astype(np.float32) - b.astype(np.float32)).mean(axis=(-1, -2, -3))
d21 = d(v[2], v[1])
print('v2-v1 по кадрам 288-300:', ' '.join(f'{i}:{d21[i]:.2f}' for i in range(288, 301)))
on = [i for i in range(336) if d21[i] > 1.0]
print('надпись в v2 (|d|>1): кадры', on[0], '-', on[-1], 'всего', len(on), '; 0-287 макс', round(float(d21[:288].max()), 3))
d32 = d(v[3][24:], v[2])
print('v3[k+24] против v2[k]: 0-335 ср %.3f макс %.3f (кадр %d); 294-335 ср %.3f' % (d32.mean(), d32.max(), d32.argmax(), d32[294:].mean()))
d31 = d(v[3][24:], v[1])
on3 = [i + 24 for i in range(336) if d31[i] > 1.0]
print('отличие v3 от v1 со сдвигом 24 (рука+надпись): кадры v3', on3[:3], '...', on3[-3:], 'всего', len(on3))
seg = [i for i in on3 if i < 200]; print('   рука до кадра v3', max(seg) if seg else None)
d30 = d(v[3][:24], v[1][0][None])
print('v3 кадры 0-23 против v1 кадр 0 (под потоком):', ' '.join(f'{x:.1f}' for x in d30))
def lab(t, s):
    t = t.copy(); cv2.rectangle(t, (0, 0), (330, 36), (0, 0, 0), -1)
    cv2.putText(t, s, (6, 27), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2); return t
ks = [292, 293, 294, 296, 300, 310, 320, 335]
r2 = np.hstack([lab(v[2][k], f'v2 k{k} {k/24:.3f}s') for k in ks])
r3 = np.hstack([lab(v[3][k + 24], f'v3 k{k+24} {(k+24)/24:.3f}s') for k in ks])
cv2.imwrite(D + 'list-nadpis.jpg', cv2.resize(np.vstack([r2, r3]), None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
kr = [0, 9, 18, 27, 36, 45, 54, 63, 72, 84]
seam = [m for m in (max(seg) - 1, max(seg), max(seg) + 1, max(seg) + 2)] if seg else []
r1 = np.hstack([lab(v[3][k], f'v3 k{k} {k/24:.2f}s') for k in kr[:5]])
r2 = np.hstack([lab(v[3][k], f'v3 k{k} {k/24:.2f}s') for k in kr[5:]])
r3 = np.hstack([lab(v[3][k], f'styk k{k}') for k in [23, 24] + seam[1:3]] + [lab(v[1][max(seg) + 1 - 24], f'v1 k{max(seg)+1-24}')])
cv2.imwrite(D + 'list-ruka.jpg', cv2.resize(np.vstack([r1, r2, r3]), None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
print('листы готовы; стык руки', seam)
