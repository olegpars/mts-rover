# r29: слои s2-first - чистая подложка (открытый пустой ровер без захвата и коробки), детали захвата, коробка
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf, binary_dilation, map_coordinates
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(float)
S, V = L('refs/s2-first.png'), L('refs/2-vzlet.png')
H, W = S.shape[:2]
yy, xx = np.mgrid[:H, :W].astype(float)


def poly(pts, k=4):
    im = Image.new('L', (W * k, H * k))
    ImageDraw.Draw(im).polygon([(x * k, y * k) for x, y in pts], fill=255)
    return np.asarray(im.resize((W, H), Image.BOX)).astype(float) / 255


def blend(a, b, m):
    return a * (1 - m[..., None]) + b * m[..., None]


def pull(img, known, sig=(3, 7, 15, 30, 60)):
    """заполнение неизвестного размытием известного, от мелкого к крупному"""
    kn = known.astype(float)
    out, done = np.zeros_like(img), np.zeros((H, W))
    for sg in sig:
        n = gf(kn, sg)
        f = np.stack([gf(img[..., c] * kn, sg) for c in range(img.shape[2])], -1) / (n[..., None] + 1e-9)
        a = np.clip(n / .2, 0, 1) * (1 - done)
        out += f * a[..., None]
        done += a
    return out / np.maximum(done, 1e-6)[..., None]


LLINK = [(1123, 40.5), (1131, 40.5), (1138, 45), (1141.5, 51), (1142, 62), (1141.5, 67), (1151, 67.5), (1151, 74), (1145, 81.5), (1110, 106.5), (1066, 140), (1058, 144), (1050, 145), (1046, 147.5), (1041, 148.8), (1030, 148.8), (1025, 145), (1025, 137), (1024.5, 123), (1026.5, 118), (1031, 113.5), (1050, 98.5), (1080, 73.5), (1113, 45.5)]
LFING = [(1019, 147.5), (1042, 147.5), (1047, 145), (1057, 143.5), (1060, 143), (1059, 150), (1060, 152), (1062.5, 157), (1061.5, 181.5), (1047, 183), (1046, 200), (1045, 250), (1045, 297.5), (1031, 297.5), (1022, 294.5), (1016, 287), (1014.5, 278), (1011.5, 200), (1010.5, 160), (1013, 152)]
RLINK = [(1259, 36.5), (1266, 36), (1275, 38), (1280, 39), (1285, 42.5), (1340, 86.5), (1368, 111), (1369.5, 118), (1362, 121), (1361, 132), (1357, 141), (1350, 146.5), (1338, 146.5), (1333, 143), (1330, 138), (1255, 80), (1250, 75), (1246, 71), (1245, 60), (1245, 52), (1248, 44), (1253, 39)]
RSTEM = [(1361, 119), (1369, 119), (1367.5, 128), (1372, 146), (1362, 147), (1356, 142), (1360, 134)]
RFING = [(1337, 146), (1345, 144), (1362, 144), (1371, 144), (1378, 150), (1382, 157), (1381, 170), (1373, 270), (1371, 285), (1365, 294), (1357, 297.5), (1333, 297.5), (1331.5, 290), (1330, 284), (1330, 256), (1331.5, 247), (1331.5, 186), (1332.5, 155)]
BOX = [(1047.5, 182.5), (1062, 180), (1074, 168), (1078, 140), (1108, 127), (1150, 127), (1200, 150), (1240, 126), (1290, 121), (1324, 140), (1324, 165), (1310, 177), (1333, 182), (1357, 190), (1357, 355), (1347, 361), (1290, 363), (1050, 363), (1043.5, 356), (1045.2, 297), (1045.2, 250), (1046, 200)]
HEAD = [(1128, -5), (1276, -5), (1273, 18), (1276, 24), (1275, 38), (1285, 43), (1262, 62), (1247, 67), (1242, 69), (1158, 71), (1150, 65), (1142, 66), (1120, 48), (1128, 20)]
PARTS = dict(llink=LLINK, lfing=LFING, rlink=RLINK, rstem=RSTEM, rfing=RFING, box=BOX)

# внутренность крышки (чёрная, без бронзового борта) - для заливки
INNER = poly([(905, 150), (950, 108), (1030, 93), (1120, 85), (1240, 84), (1330, 100), (1390, 125), (1460, 190), (1560, 350), (1560, 372), (1100, 372), (1030, 345)]) > .5


def make_plate():
    obj = np.zeros((H, W))
    for p in PARTS.values():
        obj = np.maximum(obj, poly(p))
    vgrip = np.maximum.reduce([
        poly([(1030, 0), (1195, 0), (1190, 46), (1150, 48), (1066, 48), (1030, 20)]),
        poly([(1035, 22), (1085, 22), (1084, 50), (1065, 88), (1064, 130), (1052, 226), (1008, 226), (997, 110), (1000, 50)]),
        poly([(1150, 20), (1182, 0), (1238, 60), (1241, 90), (1236, 218), (1186, 218), (1176, 95), (1172, 78), (1150, 48)])])
    streak = poly([(1120, 208), (1365, 208), (1365, 228), (1120, 228)])
    o = binary_dilation(obj > 0, iterations=4)
    vg = binary_dilation(vgrip > 0, iterations=3) | (streak > 0)
    # тон V приводится к S по кольцу вокруг заменяемого места
    ring = binary_dilation(o, iterations=16) & ~o & ~vg
    ring &= ~(binary_dilation(poly(HEAD) > 0, iterations=3))
    dif = pull(S - V, ring, (4, 10, 25, 60))
    V2 = V + dif * .9
    dark = INNER & (V2.max(2) < 45) & ~vg
    dark_s = INNER & ~o & (S.max(2) < 45)
    src = np.where(dark_s[..., None], S, V2)
    fill = pull(src, dark | dark_s)
    vb = np.where((vg & INNER)[..., None], fill, np.where(vg[..., None], S, V2))
    sm = np.clip(gf((vg & INNER).astype(float), 1.5), 0, 1)
    vb = np.where((vg & INNER)[..., None], vb, blend(vb, fill, sm * INNER))
    P = blend(S, vb, np.clip(gf(o.astype(float), 1.2), 0, 1))
    # борт крышки слева от головы захвата: профиль исходника у x=1040..1056, протянутый вдоль борта
    yin = lambda x: np.interp(x, [1040, 1060, 1100, 1160, 1240], [84.6, 83.2, 81.4, 80.2, 80.0])
    cols = np.arange(1036, 1054)
    t = np.arange(-60, 30, .5)
    prof = np.mean([np.stack([map_coordinates(S[..., c], [np.clip(t + yin(x), 0, H - 1), np.full_like(t, x)], order=1) for c in range(3)], -1) for x in cols], 0)
    g_in = S[72:77, 1165:1235].mean((0, 1)) / np.mean([S[int(round(yin(x) - d)), x] for x in cols for d in (4, 6, 8)], 0)
    rim = P.copy()
    for x in range(1054, 1160):
        yv = np.arange(30, 100)
        tt = yv - yin(x)
        u = np.clip((x - 1045) / 55., 0, 1)
        lim = 1.24 + (g_in - 1.24) * np.clip((tt[:, None] + 34) / 30., 0, 1)
        rim[30:100, x] = np.stack([np.interp(tt, t, prof[:, c]) for c in range(3)], -1) * np.where(tt[:, None] < 2, 1 + (lim - 1) * u, 1)
    rm = poly([(1056, 46), (1112, 43.5), (1160, 47), (1160, 86), (1082, 91), (1056, 93)])
    rm = gf(rm, 1.0) * np.clip(gf(o.astype(float), 1.0), 0, 1)
    P = blend(P, rim, rm)
    # мягкие швы подложки (под расфокусом не видны, но для варианта B - без ступенек)
    return P, o


if __name__ == '__main__':
    P, o = make_plate()
    Image.fromarray(P.clip(0, 255).round().astype('uint8')).save('work/plate-s2.png')
    I = Image.fromarray(P.clip(0, 255).round().astype('uint8'))
    I.crop((960, 0, 1440, 400)).resize((1440, 1200), 3).save('work/z6.png')
