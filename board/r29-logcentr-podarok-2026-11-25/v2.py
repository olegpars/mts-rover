# r29: 2-vzlet A/B - подарок внутри ровера того же размера, что в s2-first
# пустой багажник берётся из s2-first (кадры совпадают попиксельно), подарок собран из пикселей s2-first
import numpy as np
from PIL import Image
from s2 import *

K = {'A': 1.0, 'B': 229 / 286.}
YF = {'A': 469.0, 'B': 473.5}                              # передняя верхняя кромка коробки (у x центра)
CX = 1182.                                                 # центр передней грани в s2-first: (1046+1318)/2
CXB = 1182. + 2.0

# --- зона правки: старый подарок
M0 = poly([(866, 484), (866, 470), (950, 458), (950, 425), (962, 405), (1010, 395), (1060, 398), (1110, 415), (1150, 405), (1200, 392), (1270, 392), (1306, 412), (1308, 448), (1300, 458), (1396, 460), (1398, 472), (1360, 484)])
rim = lambda x: np.interp(x, [860, 1045, 1150, 1250, 1320, 1362, 1400], [476.5, 478.6, 480.0, 481.0, 480.6, 478.6, 474.])


def bow_layer():
    """бант s2-first: цвет на чёрном, альфа по яркости золота"""
    reg = poly([(1076, 181), (1076, 140), (1106, 124), (1150, 124), (1200, 148), (1240, 123), (1290, 118), (1327, 138), (1327, 168), (1312, 181)])
    lum = S.max(2)
    a = np.clip((lum - 34) / 40., 0, 1) * reg
    # верх коробки под бантом (кремовая кромка) в слой банта не берём
    cream = (S[..., 2] > 120) & (S[..., 0] - S[..., 2] < 45) & (yy > 168)
    a = np.where(cream, 0, a)
    a = a * np.clip((181.5 - yy) / 1.5, 0, 1)
    return np.dstack([S * a[..., None], a])


def build(v):
    k = K[v]
    yf = YF[v]
    cx = CX if v == 'A' else CXB
    X = lambda x: cx + (x - CX) * k                         # s2-first -> кадр
    base = V.copy()
    m = gf(binary_dilation(M0 > 0, iterations=2).astype(float), 1.5)
    m = np.clip(m, 0, 1) * np.clip((488 - yy) / 4., 0, 1)
    base = blend(base, S, m)
    # --- слой подарка
    o = np.zeros((H, W, 4))

    def add(pts, col, tex=None):
        nonlocal o
        a = poly(pts)
        c = np.broadcast_to(np.asarray(col, float), (H, W, 3)) if tex is None else tex
        o = over(o, np.dstack([c * a[..., None], a]))
    x0, x1, xs = X(1046), X(1318), X(1355)
    tl = .004
    f = lambda x: yf + (x - cx) * tl
    dy = 8.5 * k                                            # глубина верха в перспективе кадра
    xb0 = xs - (x1 - x0) * .955
    # передняя грань: фактура s2-first, в тени борта темнее книзу
    sh = np.clip(1 - .26 * np.clip((yy - yf) / (14 * k), 0, 1), .6, 1)
    src = affine(np.dstack([S, np.ones((H, W))]), (CX, 184.), (cx, yf + 1.5), 0, k)[..., :3]
    face = src * (sh * .93)[..., None]
    add([(x0, f(x0)), (x1, f(x1)), (x1, 500), (x0, 500)], 0, face)
    # боковая грань
    side = np.array([196, 180, 167.]) * (sh * .88)[..., None]
    add([(x1 - .5, f(x1)), (xs, f(xs) - dy), (xs, 500), (x1 - .5, 500)], 0, side)
    sx0, sx1 = x1 + (xs - x1) * .40, x1 + (xs - x1) * .62
    add([(sx0, f(sx0) - dy * .40), (sx1, f(sx1) - dy * .62), (sx1, 500), (sx0, 500)], 0, np.array([168, 124, 66.]) * sh[..., None])
    # верх
    g = np.clip((yy - (yf - dy)) / dy, 0, 1)[..., None]
    top = np.array([222, 212, 203.]) * (1 - g) + np.array([238, 230, 223.]) * g
    top = top * (1 - .10 * gf(poly([(X(1090) + 12, yf - dy), (X(1310) + 12, yf - dy), (X(1300) + 12, yf - 1), (X(1080) + 12, yf - 1)]), 3))[..., None]
    add([(x0, f(x0)), (x1, f(x1)), (xs, f(xs) - dy), (xb0, f(xb0) - dy)], 0, top)
    # лента по верху: вдоль глубины и поперёк
    r0, r1 = X(1152.5), X(1199)
    s0, s1 = xb0 + (r0 - x0) * .955, xb0 + (r1 - x0) * .955
    add([(r0, f(r0)), (r1, f(r1)), (s1, f(s1) - dy), (s0, f(s0) - dy)], 0, np.array([214, 165, 98.]) * (1 - .12 * (1 - g)))
    lx = lambda t: (x0 + (xb0 - x0) * t, x1 + (xs - x1) * t)
    a0, a1 = lx(.40), lx(.62)
    add([(a0[0], f(a0[0]) - dy * .40), (a0[1], f(a0[1]) - dy * .40), (a1[1], f(a1[1]) - dy * .62), (a1[0], f(a1[0]) - dy * .62)], 0, np.array([205, 154, 88.]) * (1 + 0 * g))
    # бант: узел в центре верха
    bx = (x0 + x1 + xs + xb0) / 4
    by = yf - dy * .42
    b = affine(bow_layer(), (1176 + 6, 180.), (bx, by + 1.0), 0, k)
    # тень банта на верхе
    tops = poly([(x0, f(x0)), (x1, f(x1)), (xs, f(xs) - dy), (xb0, f(xb0) - dy)])
    bsh = gf(affine(bow_layer(), (1182, 180.), (bx + 2, by + 4.0), 0, k)[..., 3], 2.2) * tops
    o[..., :3] *= (1 - .33 * np.clip(bsh, 0, 1))[..., None]
    o = over(o, np.clip(b, 0, 255))
    # --- мягкость: диск 1.9 px в линейном свете, потом передний борт поверх
    g_ = np.dstack([LIN(np.where(o[..., 3:] > 1e-3, o[..., :3] / np.maximum(o[..., 3:], 1e-3), 0)) * o[..., 3:], o[..., 3]])
    g_ = dblur(g_, 1.9)
    ga = np.clip(g_[..., 3], 0, 1)
    cut = np.clip(rim(xx) - yy + .5, 0, 1)
    cut = gf(cut, .7)
    comp = SRGB(np.clip(LIN(base) * (1 - ga)[..., None] + g_[..., :3], 0, 1))
    rnd = np.random.RandomState(5).randn(H, W)
    comp = comp + (gf(rnd, .6) * 1.1 * ga)[..., None]
    out = blend(base, comp, cut)
    zone = np.maximum(m > .004, ga * cut > .004)
    out = np.where(zone[..., None], out, V)
    return np.clip(out, 0, 255).round().astype('uint8'), zone, dict(face=(round(x0, 1), round(x1, 1)), side=round(xs, 1), yf=yf)


if __name__ == '__main__':
    for v in 'AB':
        o, z, info = build(v)
        Image.fromarray(o).save(f'out/2-vzlet-{v}.png')
        d = np.abs(o.astype(int) - V).max(2)
        print(v, info, 'вне маски max', int(d[~z].max()), 'маска %.2f%%' % (z.mean() * 100), 'y маски', np.where(z.any(1))[0][[0, -1]], 'x', np.where(z.any(0))[0][[0, -1]])
    s = Image.new('RGB', (1500, 1500))
    for i, p in enumerate(('refs/2-vzlet.png', 'out/2-vzlet-A.png', 'out/2-vzlet-B.png')):
        s.paste(Image.open(p).convert('RGB').crop((860, 350, 1460, 550)).resize((1500, 500), 3), (0, 500 * i))
    s.save('work/v2.png')
