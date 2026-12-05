"""Вклейка заплатки на месте ровера в исходный up-magnific.png (родное разрешение).
python vkleika.py <src_full.png> <gen.png> <out.png> [--mask-out mask.png]
gen - вариант генератора по кропу BOX (любой размер 16:9, приводится к размеру кропа).
Маска: внутренность полосы между светящимися линиями (отступ INSET от центров линий),
по высоте Y0..Y1 кропа, мягкий край FEATHER. Линии полосы остаются исходными.
Тон заплатки подгоняется к исходнику по полосе асфальта выше и ниже маски (gain+offset по каналам).
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

BOX = (1440, 1990, 2960, 2845)   # кроп в исходнике 5440x3060
# центры линий в координатах кропа (замер lines.py по исходнику)
LEFT = [(250, 803), (300, 749), (350, 698), (400, 646), (450, 591), (500, 535), (550, 480),
        (600, 426), (650, 371), (700, 315), (750, 260), (800, 204), (850, 151)]
RIGHT = [(200, 1293), (250, 1259), (300, 1227), (350, 1194), (400, 1160), (450, 1126), (500, 1091),
         (600, 1022), (700, 956), (750, 925), (800, 888), (850, 857)]
INSET = 11
Y0, Y1 = 310, 835
FEATHER = 3


def fit(pts):
    y, x = np.array(pts, float).T
    return np.polyfit(y, x, 2)


def lane_mask(h, w, y0, y1, inset):
    pl, pr = fit(LEFT), fit(RIGHT)
    yy, xx = np.mgrid[0:h, 0:w]
    xl = np.polyval(pl, yy) + inset
    xr = np.polyval(pr, yy) - inset
    return (xx > xl) & (xx < xr) & (yy >= y0) & (yy <= y1)


def laplace_fix(c, g, region, k=2):
    from scipy.sparse import lil_matrix
    from scipy.sparse.linalg import spsolve
    D = ndimage.gaussian_filter(c - g, (4, 4, 0))[::k, ::k]
    R = region[::k, ::k]
    hh, ww = R.shape
    idx = -np.ones(R.shape, int); ys, xs = np.nonzero(R); idx[ys, xs] = np.arange(len(ys))
    A = lil_matrix((len(ys), len(ys)))
    B = np.zeros((len(ys), 3))
    for i, (y, x) in enumerate(zip(ys, xs)):
        A[i, i] = 4
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < hh and 0 <= xx < ww and R[yy, xx]:
                A[i, idx[yy, xx]] = -1
            else:
                B[i] += D[min(max(yy, 0), hh - 1), min(max(xx, 0), ww - 1)]
    A = A.tocsr()
    C = np.zeros((hh, ww, 3))
    for ch in range(3):
        C[ys, xs, ch] = spsolve(A, B[:, ch])
    C[~R] = D[~R]
    full = np.stack([ndimage.zoom(C[..., ch], k, order=1) for ch in range(3)], -1)
    H, W = c.shape[:2]
    out = np.zeros_like(c); hh2, ww2 = min(H, full.shape[0]), min(W, full.shape[1])
    out[:hh2, :ww2] = full[:hh2, :ww2]
    return out


def main(src_p, gen_p, out_p, mask_out=None):
    src = Image.open(src_p).convert('RGB')
    crop = src.crop(BOX)
    w, h = crop.size
    gen = Image.open(gen_p).convert('RGB')
    if gen.size != (w, h):
        gen = gen.resize((w, h), Image.LANCZOS)
    c = np.asarray(crop, float)
    g = np.asarray(gen, float)
    core = lane_mask(h, w, Y0, Y1, INSET)
    # тон: поправка Лапласа - разница (исходник - вариант) на краю маски
    # плавно протягивается внутрь, низкие частоты шва уходят, зерно варианта остаётся
    g = np.clip(g + laplace_fix(c, g, ndimage.binary_dilation(core, iterations=2 * FEATHER)), 0, 255)
    m = ndimage.gaussian_filter(core.astype(float), FEATHER)
    m = np.clip((m - 0.0) * 1.0, 0, 1)
    m[~ndimage.binary_dilation(core, iterations=3 * FEATHER)] = 0
    out_c = c * (1 - m[..., None]) + g * m[..., None]
    res = np.asarray(src).copy()
    x0, y0 = BOX[:2]
    res[y0:y0 + h, x0:x0 + w] = np.round(out_c).astype(np.uint8)
    Image.fromarray(res).save(out_p)
    if mask_out:
        full = np.zeros((src.size[1], src.size[0]), np.uint8)
        full[y0:y0 + h, x0:x0 + w] = np.round(m * 255).astype(np.uint8)
        Image.fromarray(full).save(mask_out)
    # проверка: вне маски пиксели равны исходнику
    s = np.asarray(src, int); r = res.astype(int)
    full_m = np.zeros(s.shape[:2], bool); full_m[y0:y0 + h, x0:x0 + w] = m > 0
    print(out_p, 'diff_outside_max=', int(np.abs(s - r)[~full_m].max()),
          'changed_px=', int((np.abs(s - r).sum(2) > 0).sum()), 'mask_px=', int(full_m.sum()))


if __name__ == '__main__':
    args = sys.argv[1:]
    mo = None
    if '--mask-out' in args:
        i = args.index('--mask-out'); mo = args[i + 1]; del args[i:i + 2]
    main(*args, mask_out=mo)
