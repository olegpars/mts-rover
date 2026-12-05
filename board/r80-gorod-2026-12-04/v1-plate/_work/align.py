"""Совмещение варианта генератора с кропом исходника: масштаб + сдвиг.
python align.py <crop.png> <gen.png> <out_aligned.png>
Перебор масштаба, сдвиг - фазовая корреляция по градиентам; зона ровера исключена.
"""
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage

ROVER = (520, 320, 1010, 760)  # x0,y0,x1,y1 в координатах кропа - исключается при совмещении


def grad(a):
    gx = ndimage.sobel(a, 1); gy = ndimage.sobel(a, 0)
    g = np.hypot(gx, gy)
    return g / (g.std() + 1e-6)


def load(p, size=None):
    im = Image.open(p).convert('RGB')
    if size and im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return im


def warp(im, s, tx, ty, size):
    # выход(x,y) = вход((x - tx)/s ... ) - масштаб вокруг центра, затем сдвиг
    W, H = size
    cx, cy = W / 2, H / 2
    a = 1 / s
    coeffs = (a, 0, cx - a * (cx + tx), 0, a, cy - a * (cy + ty))
    return im.transform(size, Image.AFFINE, coeffs, resample=Image.BICUBIC)


def score(ref_g, mov_g, m):
    a = ref_g[m]; b = mov_g[m]
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum()))


def main(crop_p, gen_p, out_p):
    ref = load(crop_p); size = ref.size
    gen = Image.open(gen_p).convert('RGB')
    W, H = size
    if abs(gen.size[0] / gen.size[1] - W / H) > 0.01:
        # другой формат (Gemini дорисовал поля): ширина по кропу, центр по высоте
        nh = round(gen.size[1] * W / gen.size[0])
        gen = gen.resize((W, nh), Image.LANCZOS)
        top = (nh - H) // 2
        gen = gen.crop((0, top, W, top + H))
    else:
        gen = gen.resize(size, Image.LANCZOS)
    rg = grad(np.asarray(ref.convert('L'), float))
    m = np.ones(rg.shape, bool)
    x0, y0, x1, y1 = ROVER; m[y0:y1, x0:x1] = False
    m[:20] = m[-20:] = False; m[:, :20] = m[:, -20:] = False
    best = None
    # грубо: масштаб перебором, сдвиг фазовой корреляцией
    F = np.fft.fft2(np.where(m, rg, 0))
    for s in np.arange(0.88, 1.121, 0.005):
        w = warp(gen, s, 0, 0, size)
        g = grad(np.asarray(w.convert('L'), float))
        G = np.fft.fft2(np.where(m, g, 0))
        R = F * np.conj(G); R /= np.abs(R) + 1e-9
        r = np.real(np.fft.ifft2(R))
        iy, ix = np.unravel_index(np.argmax(r), r.shape)
        if iy > r.shape[0] / 2: iy -= r.shape[0]
        if ix > r.shape[1] / 2: ix -= r.shape[1]
        sc = score(rg, grad(np.asarray(warp(gen, s, ix, iy, size).convert('L'), float)), m)
        if best is None or sc > best[0]:
            best = (sc, s, ix, iy)
    # тонко: субпиксель вокруг лучшего
    sc0, s0, tx0, ty0 = best
    for s in np.arange(s0 - 0.004, s0 + 0.0041, 0.001):
        for tx in np.arange(tx0 - 2, tx0 + 2.01, 0.5):
            for ty in np.arange(ty0 - 2, ty0 + 2.01, 0.5):
                sc = score(rg, grad(np.asarray(warp(gen, s, tx, ty, size).convert('L'), float)), m)
                if sc > best[0]:
                    best = (sc, s, tx, ty)
    sc, s, tx, ty = best
    warp(gen, s, tx, ty, size).save(out_p)
    print(json.dumps({'gen': gen_p, 'ncc_grad': round(sc, 4), 'scale': round(float(s), 4), 'tx': float(tx), 'ty': float(ty)}))


if __name__ == '__main__':
    main(*sys.argv[1:4])
