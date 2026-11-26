# r36: подарок, бант и пальцы из генерации на чистый s2-first; борт ровера и всё вне зоны - из s2-first; лёгкий расфокус
import os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as gf1, binary_dilation, distance_transform_edt as edt, map_coordinates
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.signal import fftconvolve
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(R)
def L(p):
    im = Image.open(p).convert('RGB')
    return np.asarray(im if im.size == (1672, 941) else im.resize((1672, 941), Image.LANCZOS)).astype(float)


S = L('work/s2-first.png')
H, W = S.shape[:2]
yy, xx = np.mgrid[:H, :W].astype(float)
LIN = lambda a: np.where(a / 255 <= .04045, a / 255 / 12.92, ((np.clip(a, 0, 255) / 255 + .055) / 1.055) ** 2.4)
SRGB = lambda a: 255 * np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 1e-9, None) ** (1 / 2.4) - .055)


def poly(pts, k=4):
    im = Image.new('L', (W * k, H * k))
    ImageDraw.Draw(im).polygon([(x * k, y * k) for x, y in pts], fill=255)
    return np.asarray(im.resize((W, H), Image.BOX)).astype(float) / 255


def pull(img, known, sig=(15, 30, 60, 120)):
    kn = known.astype(float)
    out, done = np.zeros_like(img), np.zeros((H, W))
    for sg in sig:
        n = gf(kn, sg)
        f = np.stack([gf(img[..., c] * kn, sg) for c in range(3)], -1) / (n[..., None] + 1e-9)
        a = np.clip(n / .2, 0, 1) * (1 - done)
        out += f * a[..., None]
        done += a
    return out / np.maximum(done, 1e-6)[..., None]


def disc(r):
    n = int(np.ceil(r)) + 1
    q = 8
    c = (np.arange((2 * n + 1) * q) + .5) / q - n - .5
    k = ((c[:, None] ** 2 + c[None] ** 2) <= r * r).astype(float)
    k = k.reshape(2 * n + 1, q, 2 * n + 1, q).mean((1, 3))
    k = gf(np.pad(k, 2), .45)
    return k / k.sum()


def dblur(a, r):
    k = disc(r)
    p = k.shape[0]
    f = lambda z: fftconvolve(np.pad(z, p, mode='edge'), k, mode='same')[p:-p, p:-p]
    return f(a) if a.ndim == 2 else np.stack([f(a[..., i]) for i in range(a.shape[2])], -1)


# борт и полки проёма s2-first, которые закрывают низ коробки (верхняя кромка замерена по s2-first)
RIM = poly([(700, 474), (800, 471), (840, 472.5), (875, 474), (950, 476), (1000, 477.2), (1060, 478.2), (1120, 479.2), (1200, 480.2), (1280, 480.4),
            (1340, 479.6), (1352, 478.6), (1370, 474.5), (1400, 467.5), (1440, 459.8), (1500, 449.5), (1560, 441), (1600, 434), (1672, 420), (1672, 941), (700, 941)])
RIM = gf(RIM, .75)
# старые захват и подарок s2-first
OLD = np.maximum.reduce([poly([(1128, -5), (1276, -5), (1276, 38), (1372, 108), (1384, 152), (1376, 300), (1330, 302), (1330, 160), (1240, 80), (1150, 80), (1066, 150), (1062, 302), (1008, 300), (1006, 150), (1026, 116), (1120, 42)]),
                         poly([(1040, 120), (1362, 115), (1362, 368), (1040, 368)])])
# имя финала -> слой из генерации
FIN = {'1': '4', '2': '2c', '3': '3e'}
V = {
    '4': dict(src='v4-a', xl=880, box=[(876, 262), (880, 252), (905, 248), (1000, 238), (1390, 238), (1440, 244), (1454, 256), (1454, 490), (876, 490)],
              bow=[(990, 176), (1080, 174), (1150, 215), (1200, 215), (1260, 168), (1350, 175), (1354, 245), (990, 248)],
              hand=[(1086, -5), (1268, -5), (1256, 100), (1224, 226), (1118, 226), (1088, 60)]),
    '2c': dict(src='v2c-a', gain=(.984, 1.002, 1.02), tl=[(880.5, 279.5), (889, 276), (936, 271), (1012, 264)], xl=880.5, warp=[(876, 880.5), (1350, 1344.5), (1458, 1450)], hx=-1.5, box=[(877, 276), (884, 270), (940, 264), (1010, 260), (1390, 260), (1440, 264), (1454, 272), (1454, 490), (877, 490)],
               bow=[(1004, 196), (1070, 192), (1150, 225), (1210, 225), (1300, 190), (1362, 195), (1368, 262), (980, 278), (1004, 250)],
               hand=[(1118, -5), (1280, -5), (1284, 100), (1270, 150), (1232, 246), (1162, 246), (1112, 140), (1106, 90)]),
    '3e': dict(src='v3e-b', gain=(.979, 1.002, 1.026), tl=[(893.5, 206.5), (902, 203), (924, 198.5), (968, 189), (1012, 181)], xl=893.5, hover=True, kt=92, yb=14, warp=[(922, 893), (1374, 1343), (1454, 1443)], hx=-30, box=[(890, 208), (900, 200), (960, 188), (1030, 182), (1380, 182), (1430, 190), (1448, 202), (1448, 446), (1400, 456), (1346, 474), (890, 470)],
               bow=[(976, 112), (1040, 108), (1130, 150), (1200, 150), (1280, 108), (1345, 112), (1350, 190), (976, 195)],
               hand=[(1072, -5), (1264, -5), (1262, 60), (1240, 90), (1190, 182), (1128, 182), (1080, 90), (1070, 40)]),
    '2cb': dict(src='v2c-b', tl=[(880.5, 296), (889, 292), (936, 283.5), (968, 279.5), (1012, 270)], xl=880.5, warp=[(888, 880.5), (1370, 1344.5), (1479, 1448)], hx=-19, box=[(877, 290), (884, 282), (940, 274), (1010, 266), (1390, 266), (1440, 272), (1452, 282), (1452, 490), (877, 490)],
                bow=[(985, 200), (1060, 194), (1130, 225), (1230, 225), (1290, 194), (1352, 204), (1358, 270), (985, 282)],
                hand=[(1096, -5), (1262, -5), (1264, 100), (1232, 250), (1130, 260), (1096, 130), (1092, 70)]),
}


def hwarp(A, c):
    """горизонтальная подгонка под проём: коробка по опорным рёбрам, у руки над бантом сдвиг hx, фон на месте"""
    if not c.get('warp'):
        return A
    s, d = zip(*c['warp'])
    xs = np.arange(W)
    g = np.interp(xs, [0, 810, *d, 1560, W], [0, 810, *s, 1560, W]) - xs   # источник - приёмник у коробки
    h = -c['hx']
    mid = PchipInterpolator([0, 1010, 1085, 1265, 1400, W], [0, 0, h, h, 0, 0])(xs)
    gb = np.interp(xs, *zip(*[(x, np.interp(x, d, np.array(s) - np.array(d))) for x in d]))
    bl, br = min(x for x, _ in c['bow']), max(x for x, _ in c['bow'])
    bow = gb * np.clip((xs - bl + 50) / 45, 0, 1) * np.clip((br + 45 - xs) / 40, 0, 1)
    st = lambda y0, y1: (lambda q: q * q * (3 - 2 * q))(np.clip((yy - y0) / (y1 - y0), 0, 1))
    kt = c.get('kt', 130)
    y0 = kt + np.clip(xx - 1300, 0, 120) * .35 * (kt < 120)
    k = np.clip((yy - y0) / 18, 0, 1)
    k = k * k * (3 - 2 * k)
    yb = c['box'][0][1] - c.get('yb', 4)
    k2 = st(yb - 14, yb)
    dx = mid[None] * (1 - k) + bow[None] * k
    dx = dx * (1 - k2) + g[None] * k2
    return np.stack([map_coordinates(A[..., i], [yy, xx + dx], order=3, mode='nearest') for i in range(3)], -1)


def lidy(A):
    out = np.full(W, np.nan)
    for x in range(960, 1440):
        c = gf1(A[40:150, x - 1:x + 2, 0].mean(1), .6)
        k = [i for i in range(len(c) - 1) if c[i] >= 85 > c[i + 1]]
        if k:
            i = k[-1]
            out[x] = 40 + i + (c[i] - 85) / (c[i] - c[i + 1])
    return out


_s = lidy(S)
_k = [x for x in (*range(960, 1024, 6), 1160, 1172, 1184, 1196, 1208, 1220, 1232, 1244, 1250, *range(1376, 1436, 6)) if not np.isnan(_s[x])]
LIDT = CubicSpline(_k, _s[_k])


def lidup(A):
    """верхняя кромка бронзы (тёплый тон под холодным фоном)"""
    out = np.full(W, np.nan)
    for x in range(1000, 1400):
        c = gf1((A[20:100, x - 1:x + 2, 0] - A[20:100, x - 1:x + 2, 2]).mean(1), .8)
        k = [i for i in range(len(c) - 1) if c[i] < 18 <= c[i + 1]]
        if k:
            i = k[-1]
            out[x] = 20 + i + (18 - c[i]) / (c[i + 1] - c[i])
    return out


_u = lidup(S)


def lidfix(A):
    """нижняя кромка бронзы крышки по s2-first: вертикальный сдвиг до ~2 px"""
    e, t = lidy(A), LIDT(np.arange(W))
    ok = (~np.isnan(e)) & (np.abs(e - t) < 2.6) & (np.arange(W) >= 960) & (np.arange(W) < 1436)
    ok &= gf1(ok.astype(float), 3) > .8
    v = np.interp(np.arange(W), np.where(ok)[0], (e - t)[ok], left=0, right=0)
    v = gf1(v, 4)
    u = lidup(A)
    X = np.arange(W)
    okk = ~np.isnan(u) & ~np.isnan(_u) & (np.abs(u - _u) < 3) & (((X > 1005) & (X < 1078)) | ((X > 1300) & (X < 1390)))
    vu = gf1(np.interp(X, X[okk], (u - _u)[okk], left=0, right=0), 5)
    v0 = v
    m = np.clip((yy - 56) / 18, 0, 1)
    v = v0[None] * m + vu[None] * (1 - m)
    b = np.clip((yy - 14) / 20, 0, 1) * np.clip((170 - yy) / 30, 0, 1)
    return np.stack([map_coordinates(A[..., i], [yy + v * b, xx], order=3, mode='nearest') for i in range(3)], -1), (round(np.abs(v0).max(), 2), round(np.abs(vu).max(), 2), int(okk.sum()))


def build(name, r, shade=.30):
    c = V[name]
    A = L(f"work/gen/{c['src']}/out.png")
    A = hwarp(A, c)
    A, lf = lidfix(A)
    A = np.clip(A, 0, 255)
    print('крышка', name, lf)
    obj = np.maximum.reduce([poly(c['box']), poly(c['bow']), poly(c['hand'])])
    obj = obj * (1 - RIM) if not c.get('hover') else obj
    near = binary_dilation((obj > .02) | (OLD > .02), iterations=4)
    dif = np.clip(pull(S - A, ~near & (yy < 560)), -7, 7)
    boxm = gf(poly(c['box']), 3)
    if c.get('gain'):   # тон бумаги к коробке s2-first
        A = A * (1 + (np.array(c['gain']) - 1) * gf(obj, 1.2)[..., None])
    A2 = A + dif * (1 - boxm[..., None])
    z = np.clip(gf(binary_dilation(near, iterations=6).astype(float), 4.0), 0, 1) * (1 - RIM)
    # левое ребро коробки: снаружи сразу s2-first
    ytop = min(y for _, y in c['box']) - 4
    cut = 1 / (1 + np.exp(np.clip(-(xx - c['xl'] + .3) / .45, -50, 50)))
    side = np.clip((yy - ytop) / 8, 0, 1) * np.clip((1000 - xx) / 20, 0, 1)
    z = z * (1 - side * (1 - cut))
    if c.get('tl'):
        tm = gf(poly(c['tl'] + [(1012, 492), (c['tl'][0][0], 492)]), .6)
        rp = np.clip((972 - xx) / 8, 0, 1) * np.clip((yy - 150) / 20, 0, 1)
        z = np.minimum(z, 1 - rp * (1 - tm))
    out = S * (1 - z[..., None]) + A2 * z[..., None]
    # борт и полки рядом с коробкой: мягкая тень касания
    if not c.get('hover'):
        bb = (poly(c['box']) > .5) & (RIM < .5)
        d = edt(~bb)
        sh = 1 - shade * np.exp(-d / 7.) * RIM * (yy < 486)
        out = out * sh[..., None]
    # расфокус слоя (подарок, бант, пальцы), борт не участвует
    w = 1 - RIM
    m = np.clip(gf(binary_dilation(obj > .5, iterations=3).astype(float), 1.5), 0, 1) * w
    if r > .35:
        b, bw = dblur(LIN(out) * w[..., None], r), dblur(w, r)
        bl = SRGB(np.clip(b / np.maximum(bw, 1e-3)[..., None], 0, 1))
        rnd = np.random.RandomState(7).randn(H, W)
        bl = bl + gf(rnd, .6)[..., None] * 1.1
        out = out * (1 - m[..., None]) + bl * m[..., None]
    zone = np.maximum(z, m) > .002
    if not c.get('hover'):
        zone |= (sh < .995)
    out = np.where(zone[..., None], out, S)
    return np.clip(out, 0, 255).round().astype('uint8'), zone


def edge(a, y, x0, x1):
    """ширина перепада 10-90 % по строкам, px"""
    g = a[y - 8:y + 8, x0:x1].astype(float).mean((0, 2))
    g = np.interp(np.arange(0, len(g) - 1, .1), np.arange(len(g)), g)
    lo, hi = np.percentile(g, 2), np.percentile(g, 98)
    t = (g - lo) / (hi - lo)
    if t[0] < t[-1]:
        t = t[::-1]
    return (np.argmax(t < .1) - np.argmax(t < .9)) / 10


if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
    for f, n in FIN.items():
        o, z = build(n, r)
        Image.fromarray(o).save(f'out/pogruzka-{f}.png')
        d = np.abs(o.astype(int) - S).max(2)
        print(f, V[n]['src'], 'вне зоны max', int(d[~z].max()), 'зона %', round(z.mean() * 100, 1))
