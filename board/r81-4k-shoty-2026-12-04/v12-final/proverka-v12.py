"""Проверки v12 против v11: |dY| по кадрам, средняя Y и RGB логцентра 0-67, стык 67|68, склейка 20|21, листы.
python proverka-v12.py"""
import subprocess, numpy as np, cv2
D = 'D:/AI_main/Artifacts/mts-rover/site/board/r81-4k-shoty-2026-12-04/'
V11 = D + 'v11-final/МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K + девочка 4K - фейд.mp4'
V12 = D + 'v12-final/МТС 5G - 14 с 4K - v12 - логцентр LC3 4K.mp4'
W, H = 3840, 2160


def frames(src, pix='bgr24', w=W, h=H):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={w}:{h}:flags=area' if w != W else 'null',
                          '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', pix, '-'], stdout=subprocess.PIPE)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)


def luma(f):  # BT.709 по RGB 8 бит
    return 0.2126 * f[..., 2] + 0.7152 * f[..., 1] + 0.0722 * f[..., 0]


# всё считается по кадрам, уменьшенным до 960x540 (area); листы - из них же
SH = {0, 7, 14, 19, 20, 21, 22, 30, 40, 50, 60, 66, 67, 68, 69}
st = {'v11': [], 'v12': []}; keep = {'v11': {}, 'v12': {}}
for tag, src in (('v11', V11), ('v12', V12)):
    for i, f in enumerate(frames(src, w=960, h=540)):
        s = f.astype(np.float32)
        st[tag].append(s)
        if i in SH: keep[tag][i] = f.copy()
a, b = np.array(st['v11']), np.array(st['v12'])
print('кадров v11/v12', len(a), len(b))
dY = np.abs(luma(a) - luma(b)).mean(axis=(1, 2))
print('|dY| 68-335: ср %.3f, макс по кадру %.3f (кадр %d)' % (dY[68:].mean(), dY[68:].max(), 68 + dY[68:].argmax()))
print('|dY| 0-67: ср %.2f' % dY[:68].mean())
for tag, x in (('v11', a), ('v12', b)):
    lc = x[:68]
    print(f'{tag} 0-67: Y {luma(lc).mean():.2f}  R {lc[...,2].mean():.2f} G {lc[...,1].mean():.2f} B {lc[...,0].mean():.2f}')
    for k in (0, 20, 21, 67, 68):
        f = x[k]; print(f'   кадр {k}: Y {luma(f).mean():.2f} R {f[...,2].mean():.2f} G {f[...,1].mean():.2f} B {f[...,0].mean():.2f}')
    md = np.abs(np.diff(luma(x[:72]), axis=0)).mean(axis=(1, 2))
    print(f'   |dY| соседних кадров 17..23:', ' '.join(f'{i}|{i+1}:{md[i]:.1f}' for i in range(17, 23)),
          ' 65..69:', ' '.join(f'{i}|{i+1}:{md[i]:.1f}' for i in range(64, 70)))


def lab(t, s):
    t = t.copy(); cv2.rectangle(t, (0, 0), (300, 36), (0, 0, 0), -1)
    cv2.putText(t, s, (6, 27), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2); return t


ks = [0, 7, 14, 20, 21, 30, 40, 50, 60, 67]
cols = [np.vstack([lab(keep['v12'][k], f'v12 k{k}'), lab(keep['v11'][k], f'v11 k{k}')]) for k in ks]
sheet = np.vstack([np.hstack(cols[:5]), np.hstack(cols[5:])])
cv2.imwrite(D + 'v12-final/list-logcentr-v11-vs-v12.jpg', cv2.resize(sheet, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
r1 = np.hstack([lab(keep['v12'][k], f'v12 k{k}') for k in (19, 20, 21, 22)])
r2 = np.hstack([lab(keep['v12'][k], f'v12 k{k}') for k in (66, 67, 68, 69)])
cv2.imwrite(D + 'v12-final/list-styki-v12.jpg', cv2.resize(np.vstack([r1, r2]), None, fx=0.75, fy=0.75, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 88])
print('листы готовы')
