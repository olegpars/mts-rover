# r29: s2-first A/B (размер подарка и захват) и оптический расфокус по слоям глубины
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve
from layers import *

P, OBJ = make_plate()
LIN = lambda a: np.where(a / 255 <= .04045, a / 255 / 12.92, ((np.clip(a, 0, 255) / 255 + .055) / 1.055) ** 2.4)
SRGB = lambda a: 255 * np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, None) ** (1 / 2.4) - .055)

# --- маски слоёв
ROVER = poly([(833, 146), (835, 136), (840, 126), (850, 115), (870, 101), (890, 89), (915, 78), (950, 67), (1000, 56), (1050, 49), (1110, 44), (1160, 43), (1240, 44), (1290, 48), (1330, 56), (1370, 68), (1410, 88), (1440, 112), (1470, 145), (1510, 196), (1550, 258), (1575, 302), (1600, 345), (1612, 366), (1614, 378), (1607, 388), (1590, 390),
              (1608, 399), (1622, 416), (1632, 434), (1639, 452), (1641, 475), (1641, 560), (1638, 600), (1636.5, 609), (1645, 609.5), (1655, 611), (1664, 613.5), (1672, 618), (1700, 630), (1700, 941), (1672, 941), (737.5, 941), (738, 622), (740, 600), (741.2, 578), (743, 572.5), (744, 560), (744, 500), (746, 482), (752, 477), (754, 471), (775, 465), (850, 455), (900, 449), (960, 441), (1032, 430), (1055, 411), (1080, 393), (1100, 385), (1085, 379), (1040, 367), (1022, 355), (990, 329), (940, 280), (880, 222), (850, 186), (838, 163)])
from scipy.ndimage import maximum_filter
ROVER0 = ROVER
_d = gf(maximum_filter(ROVER, footprint=np.hypot(*np.mgrid[-2:3, -2:3]) <= 2.3), .6)
ROVER = np.where((yy < 490) | (xx > 1400), np.maximum(ROVER, _d), ROVER)
FG = poly([(600, 575), (620, 582), (638, 586.5), (690, 605.5), (740, 622.5), (790, 640), (840, 656.5), (880, 674), (889, 679.5), (889, 683), (960, 687.5), (1030, 693), (1080, 698), (1115, 704), (1140, 711), (1154, 719), (1162, 727), (1163, 735), (1161.5, 863), (1154, 875), (1121, 897), (1119.5, 941), (600, 941)])
YR = np.clip((490 - yy) / 92., 0, 1)                       # глубина по проёму: передний борт -> петли
XR = np.clip((xx - 1395) / 240., 0, 1)                     # глубина по боку: передний угол -> корма
DEPTH = np.where(yy < 490, np.maximum(YR, XR * (yy > 385)), XR)
DEPTH = gf(DEPTH, 4)
LID = gf(poly([(830, 0), (1672, 0), (1672, 372), (1614, 378), (1600, 389), (1100, 384), (1060, 372), (1020, 356), (820, 200)]), 3)
DEPTH = DEPTH * (1 - LID) + 1.1 * LID

LEVELS = {'legkij': dict(front=.9, rear=3.0, gift=2.9), 'zametnyj': dict(front=1.6, rear=6.0, gift=5.6)}


def disc(r):
    n = int(np.ceil(r)) + 1
    q = 8
    c = (np.arange((2 * n + 1) * q) + .5) / q - n - .5
    k = ((c[:, None] ** 2 + c[None] ** 2) <= r * r).astype(float)
    k = k.reshape(2 * n + 1, q, 2 * n + 1, q).mean((1, 3))
    k = gf(np.pad(k, 2), .45)
    return k / k.sum()


def dblur(a, r):
    if r < .35:
        return a
    k = disc(r)
    p = k.shape[0]
    f = lambda z: fftconvolve(np.pad(z, p, mode='edge'), k, mode='same')[p:-p, p:-p]
    return f(a) if a.ndim == 2 else np.stack([f(a[..., i]) for i in range(a.shape[2])], -1)


# --- детали захвата и коробка
def rgba(pts, img=S, soft=.0):
    a = poly(pts)
    return np.dstack([img * a[..., None], a])


def affine(l, piv, to, ang=0., k=1.):
    """поворот ang (рад, по часовой на экране) и масштаб k вокруг piv, перенос piv -> to"""
    s = max(0, .42 * (1 / k - 1))
    f = gf(l, (s, s, 0)) if s else l
    ca, sa = np.cos(ang), np.sin(ang)
    dx, dy = xx - to[0], yy - to[1]
    sx, sy = (ca * dx + sa * dy) / k + piv[0], (-sa * dx + ca * dy) / k + piv[1]
    return np.stack([map_coordinates(f[..., i], [sy, sx], order=3 if i < 3 else 1, mode='constant', prefilter=True) for i in range(4)], -1)


def over(b, t):
    return b * (1 - t[..., 3:]) + t


def gripper(v):
    """слой «голова + захват + коробка» (premultiplied)"""
    head = rgba(HEAD)
    if v == 'A':
        a = np.zeros((H, W))
        for p in list(PARTS.values()) + [HEAD]:
            a = np.maximum(a, poly(p))
        return np.dstack([S * a[..., None], a]), {}
    k = 229 / 286.
    cx0, cy0 = 1200., 270.
    # пальцы: сдвиг внутрь до боков новой коробки, звенья поворачиваются вокруг верхних винтов, длина звена сохраняется
    cx1 = 1198.5
    Lp, Lj, Rp, Rj = np.array([1126., 57.]), np.array([1034., 136.]), np.array([1261., 53.]), np.array([1348.5, 132.])
    dxL = (cx1 + (1045.5 - cx0) * k) - 1045.5
    dxR = (cx1 + (1331.5 - cx0) * k) - 1331.5

    def joint(p, j, dx):
        v0 = j - p
        ln = np.hypot(*v0)
        vx = v0[0] + dx
        v1 = np.array([vx, np.sqrt(ln ** 2 - vx ** 2)])
        return p + v1, np.arctan2(v1[1], v1[0]) - np.arctan2(v0[1], v0[0])
    nL, aL = joint(Lp, Lj, dxL)
    nR, aR = joint(Rp, Rj, dxR)
    dy = (nL[1] - Lj[1] + nR[1] - Rj[1]) / 2
    cy1 = cy0 + dy - 2
    # внутренняя полка левого пальца продолжена вниз (в исходнике её закрывала коробка); бок коробки под правым пальцем
    X = S.copy()
    X[181:232, 1046:1064] = S[176:181, 1046:1064].mean(0)
    LF2 = [p for p in LFING]
    i = LF2.index((1061.5, 181.5))
    LF2[i] = (1060.5, 228)
    LF2[i + 1] = (1046, 229)
    Y = S.copy()
    Y[186:312, 1330:1358] = S[314:320, 1330:1358].mean(0)
    lf = affine(rgba(LF2, X), (0, 0), (dxL, dy))
    rf = affine(rgba(RFING), (0, 0), (dxR, dy))
    st = affine(rgba(RSTEM), (0, 0), (dxR, dy))
    sh = lambda n, j, dx: np.array([j[0] + dx, j[1] + dy])
    ll = affine(rgba(LLINK), Lp, Lp, aL)
    RL2 = RLINK[:4] + [(1283, 41.2), (1294, 51), (1310, 64.3), (1330, 80.3), (1342, 91.2), (1352, 100.6), (1366.5, 113)] + RLINK[7:]
    rl = affine(rgba(RL2), Rp, Rp, aR)
    bx = affine(rgba(BOX, Y), (cx0, cy0), (cx1, cy1), 0, k)
    o = np.zeros((H, W, 4))
    for l in (head, lf, ll, bx, st, rf, rl):
        o = over(o, l)
    info = dict(k=round(k, 3), dxL=round(dxL, 1), dxR=round(dxR, 1), dy=round(dy, 1), aL=round(np.degrees(aL), 1), aR=round(np.degrees(aR), 1),
                front=(round(cx1 + (1046 - cx0) * k, 1), round(cx1 + (1332 - cx0) * k, 1)), y=(round(cy1 + (181 - cy0) * k, 1), round(cy1 + (358 - cy0) * k, 1)))
    return np.clip(o, 0, 255), info


headm = np.clip(gf(binary_dilation(poly(HEAD) > 0, iterations=2).astype(float), .8), 0, 1)
PL = blend(P, pull(P, headm < .01), headm)                 # подложка и под головой захвата
BG = S
bgk = ~(binary_dilation(ROVER > .02, iterations=3) | binary_dilation(poly(HEAD) > 0, iterations=3) | OBJ)
_w = np.clip(gf(binary_dilation(ROVER > .02, iterations=3).astype(float), 1.6), 0, 1) * ((yy < 640) | (xx > 1500)) + ((ROVER > .02) & (yy >= 640) & (xx <= 1500))
_w = np.where((xx > 1560) & (yy > 385), np.clip(gf(binary_dilation(ROVER > .02, iterations=4).astype(float), 2.2), 0, 1), _w)
_w = np.maximum(np.clip(_w, 0, 1), binary_dilation(OBJ | (poly(HEAD) > 0), iterations=1).astype(float))
BGF = blend(S, pull(S, bgk, (2, 4, 8, 15, 30, 60)), _w)
# переходный слой фона у кромки ровера: чистый фон без примеси кромки
near = binary_dilation(ROVER > .02, iterations=3) & ~(ROVER > .02)


def render(v, lev):
    c = LEVELS[lev]
    G, info = gripper(v)
    rmap = c['front'] + (c['rear'] - c['front']) * DEPTH
    w = ROVER * (1 - FG)
    wl = LIN(PL) * w[..., None]
    am = np.maximum(ROVER, (FG > 0) * (xx > 738))          # под столом ровер продолжается
    rs = np.linspace(0, c['rear'] * 1.12, 9)
    st, al = [], []
    for r in rs:
        b, bw = dblur(wl, r), dblur(w, r)
        st.append(b / np.maximum(bw, 1e-4)[..., None])
        al.append(np.clip(dblur(am, r), 0, 1))
    t = np.clip(rmap / rs[1], 0, len(rs) - 1.001)
    i = t.astype(int)
    f = t - i
    st, al = np.stack(st), np.stack(al)
    I, J = np.mgrid[:H, :W]
    rgb = st[i, I, J] * (1 - f)[..., None] + st[i + 1, I, J] * f[..., None]
    a = al[i, I, J] * (1 - f) + al[i + 1, I, J] * f
    # фон: вне ровера - исходник, под его краем - продолжение фона
    out = LIN(BGF) * (1 - a)[..., None] + rgb * a[..., None]
    g = np.dstack([LIN(np.where(G[..., 3:] > 1e-3, G[..., :3] / np.maximum(G[..., 3:], 1e-3), 0)) * G[..., 3:], G[..., 3]])
    g = dblur(g, c['gift'])
    ga = np.clip(g[..., 3], 0, 1)
    out = out * (1 - ga)[..., None] + g[..., :3]
    out = SRGB(np.clip(out, 0, 1))
    out = blend(out, S, FG)
    # вне зоны действия слоёв - строго исходник
    zone = np.maximum(a * (1 - FG), ga)
    zone = np.maximum(zone, ((_w > .004) & (FG < .01) & (xx > 720)) * .05)   # фон у кромки сходит к исходнику плавно, без среза
    out = blend(S, out, np.clip((zone - .002) / .02, 0, 1))
    rnd = np.random.RandomState(7).randn(H, W)
    out = out + np.where((zone > .5) & (FG < .01), 1., 0.)[..., None] * gf(rnd, .6)[..., None] * 1.1   # зерно исходника
    return np.clip(out, 0, 255).round().astype('uint8'), zone, info


if __name__ == '__main__':
    for v in 'AB':
        for lev in LEVELS:
            o, z, info = render(v, lev)
            Image.fromarray(o).save(f'out/s2-first-{v}-{lev}.png')
            d = np.abs(o.astype(int) - S).max(2)
            print(v, lev, info, 'вне зоны: max', int(d[z <= .002].max()), 'зона', round((z > .002).mean() * 100, 1), '%')
    # резкая сборка B - для проверки геометрии
    G, info = gripper('B')
    Image.fromarray((PL * (1 - G[..., 3:]) + G[..., :3]).clip(0, 255).astype('uint8')).save('work/s2-B-rezkij.png')
