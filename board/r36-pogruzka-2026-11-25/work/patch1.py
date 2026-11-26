p='work/compose.py'; t=open(p,encoding='utf8').read()
t=t.replace("from scipy.ndimage import gaussian_filter as gf, binary_dilation, distance_transform_edt as edt",
"from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as gf1, binary_dilation, distance_transform_edt as edt, map_coordinates\nfrom scipy.interpolate import PchipInterpolator, CubicSpline")
t=t.replace("L = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(float)",
"def L(p):\n    im = Image.open(p).convert('RGB')\n    return np.asarray(im if im.size == (1672, 941) else im.resize((1672, 941), Image.LANCZOS)).astype(float)\n\n")
a=t.index("# имя финала"); b=t.index("def build(")
new='''# имя финала -> слой из генерации
FIN = {'1': '4', '2': '2c', '3': '3e', '4': '2cb'}
V = {
    '4': dict(src='v4-a', xl=880, box=[(876, 262), (880, 252), (905, 248), (1000, 238), (1390, 238), (1440, 244), (1454, 256), (1454, 490), (876, 490)],
              bow=[(990, 176), (1080, 174), (1150, 215), (1200, 215), (1260, 168), (1350, 175), (1354, 245), (990, 248)],
              hand=[(1086, -5), (1268, -5), (1256, 100), (1224, 226), (1118, 226), (1088, 60)]),
    '2c': dict(src='v2c-a', xl=880.5, warp=[(876, 880.5), (1350, 1344.5), (1458, 1450)], hx=0, box=[(877, 276), (884, 270), (940, 264), (1010, 260), (1390, 260), (1440, 264), (1454, 272), (1454, 490), (877, 490)],
               bow=[(1004, 196), (1070, 192), (1150, 225), (1210, 225), (1300, 190), (1362, 195), (1368, 262), (980, 278), (1004, 250)],
               hand=[(1118, -5), (1280, -5), (1284, 100), (1270, 150), (1232, 246), (1162, 246), (1112, 140), (1106, 90)]),
    '3e': dict(src='v3e-b', xl=893.5, hover=True, warp=[(922, 893), (1374, 1343), (1454, 1443)], hx=-28, box=[(890, 208), (900, 200), (960, 188), (1030, 182), (1380, 182), (1430, 190), (1448, 202), (1448, 446), (1400, 456), (1346, 474), (890, 470)],
               bow=[(976, 112), (1040, 108), (1130, 150), (1200, 150), (1280, 108), (1345, 112), (1350, 190), (976, 195)],
               hand=[(1072, -5), (1264, -5), (1262, 60), (1240, 90), (1190, 182), (1128, 182), (1080, 90), (1070, 40)]),
    '2cb': dict(src='v2c-b', xl=880.5, warp=[(888, 880.5), (1370, 1344.5), (1479, 1448)], hx=-17, box=[(877, 290), (884, 282), (940, 274), (1010, 266), (1390, 266), (1440, 272), (1452, 282), (1452, 490), (877, 490)],
                bow=[(985, 200), (1060, 194), (1130, 225), (1230, 225), (1290, 194), (1352, 204), (1358, 270), (985, 282)],
                hand=[(1096, -5), (1262, -5), (1264, 100), (1232, 250), (1130, 260), (1096, 130), (1092, 70)]),
}


def hwarp(A, c):
    """горизонтальная подгонка под проём: коробка по опорным рёбрам, у руки над бантом сдвиг hx, фон на месте"""
    if not c.get('warp'):
        return A
    s, d = zip(*c['warp'])
    xs = np.arange(W)
    g = PchipInterpolator([0, 810, *d, 1560, W], [0, 810, *s, 1560, W])(xs) - xs   # источник - приёмник у коробки
    mid = PchipInterpolator([0, 1010, 1085, 1265, 1400, W], [0, 0, -c['hx'], -c['hx'], 0, 0])(xs)
    k = np.clip((yy - 92) / 20, 0, 1)
    k = k * k * (3 - 2 * k)
    dx = g[None] * k + mid[None] * (1 - k)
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
_k = [x for x in (*range(960, 1024, 6), 1160, 1172, 1184, 1196, 1208, 1220, 1232, 1244, *range(1362, 1436, 6)) if not np.isnan(_s[x])]
LIDT = CubicSpline(_k, gf1(_s[_k], .8))


def lidfix(A):
    """нижняя кромка бронзы крышки по s2-first: вертикальный сдвиг до ~2 px"""
    e, t = lidy(A), LIDT(np.arange(W))
    ok = (~np.isnan(e)) & (np.abs(e - t) < 2.6) & (np.arange(W) >= 960) & (np.arange(W) < 1436)
    ok &= gf1(ok.astype(float), 3) > .8
    v = np.interp(np.arange(W), np.where(ok)[0], (e - t)[ok], left=0, right=0)
    v = gf1(v, 4)
    b = np.clip((yy - 20) / 20, 0, 1) * np.clip((170 - yy) / 30, 0, 1)
    return np.stack([map_coordinates(A[..., i], [yy + v[None] * b, xx], order=3, mode='nearest') for i in range(3)], -1), np.abs(v).max()


'''
t=t[:a]+new+t[b:]
t=t.replace('''    if c.get('dx'):   # сдвиг коробки внутрь проёма, px
        A = np.roll(A, c['dx'], 1)
''','''    A = hwarp(A, c)
    A, lf = lidfix(A)
    A = np.clip(A, 0, 255)
''')
o='''* (1 - RIM)
    out = S * (1 - z'''
assert o in t
t=t.replace(o,'''* (1 - RIM)
    # левое ребро коробки: снаружи сразу s2-first
    ytop = min(y for _, y in c['box']) - 4
    cut = 1 / (1 + np.exp(-(xx - c['xl'] + .3) / .45))
    side = np.clip((yy - ytop) / 8, 0, 1) * np.clip((1000 - xx) / 20, 0, 1)
    z = z * (1 - side * (1 - cut))
    out = S * (1 - z''')
open(p,'w',encoding='utf8').write(t)
