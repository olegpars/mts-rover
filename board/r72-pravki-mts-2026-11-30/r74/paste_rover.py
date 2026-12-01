# r74: вырезать ровер из генерации (разница с чистым кадром), уменьшить до нужной ширины,
# поставить низом-центром в точку на полосе исходного кадра, лёгкий motion blur вдоль полосы.
# python paste_rover.py GEN OUT --w 115 --at 714,290 [--blur 4] [--thr 22]
import argparse, numpy as np
from PIL import Image
from scipy import ndimage as ndi
ap = argparse.ArgumentParser()
ap.add_argument('gen'); ap.add_argument('out')
ap.add_argument('--clean', default='start-clean.png')
ap.add_argument('--w', type=float, default=115); ap.add_argument('--at', default='714,290')
ap.add_argument('--blur', type=float, default=4); ap.add_argument('--thr', type=float, default=22)
ap.add_argument('--soft', type=float, default=0.6)
ap.add_argument('--shadow', type=float, default=0.75)
a = ap.parse_args()
S = 1024
A = np.asarray(Image.open(a.clean).convert('RGB')).astype(np.float32)
G = np.asarray(Image.open(a.gen).convert('RGB').resize((S, S), Image.LANCZOS)).astype(np.float32)
D = ndi.gaussian_filter(np.abs(G - A).max(2), 1.5)
m = D > a.thr
m = ndi.binary_closing(m, iterations=3); m = ndi.binary_fill_holes(m)
lab, n = ndi.label(m); sz = np.bincount(lab.ravel()); sz[0] = 0
m = lab == sz.argmax()
# низ: конец тёмной зоны колёса+тень; ширина - по полосе крыльев (35-75% высоты), где тени ещё нет
lum = G.mean(2)
dark = m & (lum < 45)
ys, xs = np.nonzero(m); top = ys.min()
dy, dx = np.nonzero(dark)
bot = np.percentile(dy, 99.0)
strong = m & (D > 45)
sy, sx = np.nonzero(strong)
h = bot - top
rows = (sy > top + 0.35 * h) & (sy < top + 0.75 * h)
x0, x1 = np.percentile(sx[rows], 0.3), np.percentile(sx[rows], 99.7)
gw, gcx = x1 - x0, (x0 + x1) / 2
print(f'gen rover: x {x0:.0f}-{x1:.0f} w {gw:.0f} top {top} bot {bot:.0f}')
tx, ty = map(float, a.at.split(','))
k = a.w / gw
# вклейка разностью: (генерация - чистый кадр) под маской с широким мягким краем, переносится на новое место.
# Тень сама сходит на нет к краю (в генерации она мягкая), корпус на ровном асфальте = как непрозрачный.
soft = ndi.gaussian_filter(ndi.binary_dilation(m, iterations=6).astype(np.float32), 3.0)
Dl = (G - A) * soft[..., None]
Dl[..., :] *= 1.0
aff = (1 / k, 0, gcx - tx / k, 0, 1 / k, bot - ty / k)
def warp(arr, res=Image.BICUBIC):
    if arr.ndim == 2:
        return np.asarray(Image.fromarray(arr.astype(np.float32), 'F').transform((S, S), Image.AFFINE, aff, res))
    return np.stack([warp(arr[..., c], res) for c in range(3)], -1)
pre = ndi.gaussian_filter(Dl, (0.5 / k, 0.5 / k, 0))
Rw = warp(pre)
# тень слабее: отрицательная разница ниже колёс
yy = np.arange(S)[:, None]
shadow = (yy > ty - 0.10 * a.w) & (Rw.mean(2) < 0)
# тень - только яркостью (без лилового ореола генерации)
Rw[shadow] = Rw[shadow].mean(1, keepdims=True) * a.shadow
if a.blur > 0:
    v = np.array([200.0, -113.0]); v /= np.linalg.norm(v)  # (dy, dx) вдоль полосы к камере
    L = int(np.ceil(a.blur)) * 2 + 1; K = np.zeros((L, L), np.float32); c = L // 2
    for t in np.linspace(-a.blur / 2, a.blur / 2, 4 * L):
        K[int(round(c + t * v[0])), int(round(c + t * v[1]))] += 1
    K /= K.sum()
    Rw = np.stack([ndi.convolve(Rw[..., i], K) for i in range(3)], -1)
if a.soft > 0:
    Rw = ndi.gaussian_filter(Rw, (a.soft, a.soft, 0))
O = A + Rw
Aw = np.abs(Rw).max(2) > 20
Image.fromarray(np.clip(O, 0, 255).astype(np.uint8)).save(a.out)
ys2, xs2 = np.nonzero(Aw)
print(f'placed: x {xs2.min()}-{xs2.max()} y {ys2.min()}-{ys2.max()} k {k:.3f}')
