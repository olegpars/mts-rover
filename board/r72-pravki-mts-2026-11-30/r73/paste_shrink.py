# r73: ровер Swap меньше в --k раз (умолч. 0.75). В кропе: место обоих роверов (старого и Swap) заливается дорогой,
# взятой дальше по полосе (сдвиг вдоль линий разметки), поверх - ровер Swap, уменьшенный вокруг точки опоры (низ-центр).
# Вклейка обратно - точная (без округления), только в зоне роверов; кусты и полоса вне её - исходные.
# python paste_shrink.py BASE PATCH OUT [--k 0.75] [--tavg 3] [--debug]
import sys, argparse, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0])
ap = argparse.ArgumentParser()
ap.add_argument('base'); ap.add_argument('patch'); ap.add_argument('out')
ap.add_argument('--stretch', action='store_true'); ap.add_argument('--thr', type=float, default=28)
ap.add_argument('--debug', action='store_true'); ap.add_argument('--tavg', type=int, default=5); ap.add_argument('--mwin', type=int, default=31); ap.add_argument('--idle', action='store_true'); ap.add_argument('--sharp', type=float, default=0); ap.add_argument('--ht', type=float, default=0.56); ap.add_argument('--dthr', type=float, default=0); ap.add_argument('--crad', type=float, default=0.16); ap.add_argument('--dump', default=None, help='префикс: кроп 1024 чистой дороги (_clean.mp4) и с новым ровером (_rover.mp4)'); ap.add_argument('--sharpr', type=float, default=4)
ap.add_argument('--k', type=float, default=0.75); ap.add_argument('--shdw', type=float, default=30); ap.add_argument('--hw', type=float, default=0.50); ap.add_argument('--hb', type=float, default=0.74); ap.add_argument('--lag', type=int, default=36); ap.add_argument('--fill', default='lane'); ap.add_argument('--plate', default=None, help='видео чистой дороги в кропе 1024 (тот же кроп без ровера)'); ap.add_argument('--csig', type=float, default=40); ap.add_argument('--hwr', type=float, default=0.62); ap.add_argument('--hwb', type=float, default=0.62); ap.add_argument('--lm', type=float, default=14); ap.add_argument('--shd', type=float, default=0.45); ap.add_argument('--lane', default='0.66,-0.75')
a = ap.parse_args()
KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
S, W, H = 1024, 1920, 1080
def key(i):
    for (p, *va), (q, *vb) in zip(KEYS, KEYS[1:]):
        if p <= i <= q:
            t = (i - p) / (q - p); return [x + (y - x) * t for x, y in zip(va, vb)]
    return list(KEYS[-1][1:])
def box(i):
    cx, cy, w = key(i); s = max(160.0, 4.0 * w); return cx - s / 2, cy - s / 2 - 0.05 * s, s
def frames(p, w, h, vf):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    o = []
    while True:
        b = pr.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        o.append(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    pr.wait(); return o
base = frames(a.base, W, H, 'fps=24'); n = len(base)
patch = frames(a.patch, S, S, f'fps=24,scale={S}:{S}:flags=lanczos')
yy, xx = np.mgrid[0:S, 0:S]
plates = frames(a.plate, S, S, f'fps=24,scale={S}:{S}:flags=lanczos') if a.plate else None
idx_p = [min(i, len(plates) - 1) for i in range(n)] if a.plate else None   # Krea обрезает хвост, время 1:1 (проверено)
if a.plate: print('чистая дорога: кадров', len(plates))
# 1) силуэты в пространстве кропа
mats, crops, pats = [], [], []
for i in range(n):
    k = round(i * (len(patch) - 1) / (n - 1)) if a.stretch else min(i, len(patch) - 1)
    x, y, s = box(i)
    O = np.asarray(Image.fromarray(base[i]).transform((S, S), Image.EXTENT, (x, y, x + s, y + s), Image.BICUBIC)).astype(np.float32)
    P = patch[k].astype(np.float32)
    cx, cy, rw = key(i)
    rcx, rcy = (cx - x) / s * S, (cy - y) / s * S; rpx = rw / s * S   # ровер в кропе
    D = ndi.gaussian_filter(np.abs(P - O).mean(2), 2)
    ell = ((xx - rcx) / (rpx * 0.85)) ** 2 + ((yy - rcy) / (rpx * 0.85)) ** 2 < 1
    m = (D > a.thr) & ell
    m = ndi.binary_closing(m, iterations=6); m = ndi.binary_fill_holes(m)
    lab, nl = ndi.label(m)
    if nl:
        c = lab[int(rcy), int(rcx)] or (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
        m = lab == c
    # силуэт старого ровера тоже закрыть (если новый меньше) - центральное ядро
    core = ((xx - rcx) / (rpx * 0.5)) ** 2 + ((yy - rcy) / (rpx * 0.5)) ** 2 < 1
    m = ndi.binary_dilation(m | core, iterations=8) & ell
    mats.append(m.astype(np.float32)); crops.append(O); pats.append(P)
# 2) сглаживание силуэта по времени (+-2 кадра) и мягкий край
M = np.stack(mats); M = (ndi.uniform_filter1d(M, a.mwin, axis=0, mode='nearest') > 0.35).astype(np.float32)
M = np.stack([ndi.binary_closing(m > 0, iterations=10).astype(np.float32) for m in M])
wts = np.convolve(np.ones((a.tavg + 1) // 2), np.ones((a.tavg + 1) // 2)); h = len(wts) // 2   # треугольные веса
src = pats; pats = []
for i in range(n):
    acc = 0; ws = 0
    for j, wt in enumerate(wts):
        q = i + j - h
        if 0 <= q < n: acc = acc + src[q] * wt; ws += wt
    pats.append(acc / ws)
del src
vx, vy = map(float, a.lane.split(',')); nv = (vx * vx + vy * vy) ** .5; vx, vy = vx / nv, vy / nv
def gray(f): return f.astype(np.float32).mean(2)
def align(i, j):
    """сдвиг (dx, dy) в пикселях кадра: где в кадре j лежит то, что в кадре i (по окну вокруг ровера, роверы закрыты)"""
    x, y, s = box(i); m = int(s * 0.9)
    cx, cy, rw = key(i); x0, y0 = int(cx - m), int(cy - m); x0 = max(0, min(W - 2 * m, x0)); y0 = max(0, min(H - 2 * m, y0))
    A = gray(base[i])[y0:y0 + 2 * m, x0:x0 + 2 * m].copy(); Bj = gray(base[j])[y0:y0 + 2 * m, x0:x0 + 2 * m].copy()
    gy, gx = np.mgrid[y0:y0 + 2 * m, x0:x0 + 2 * m]
    for (k_, img) in ((i, A), (j, Bj)):
        for kk_ in (i, j):
            qx, qy, qw = key(kk_); img[((gx - qx) ** 2 + (gy - qy) ** 2) < (qw * 0.9) ** 2] = np.nan
    for img in (A, Bj):
        mu = np.nanmean(img); img[np.isnan(img)] = mu; img -= mu
    hw = np.outer(np.hanning(2 * m), np.hanning(2 * m)); A *= hw; Bj *= hw
    U = 2; A = ndi.zoom(A, U, order=1); Bj = ndi.zoom(Bj, U, order=1)
    R = np.fft.fft2(Bj) * np.conj(np.fft.fft2(A)); R /= np.abs(R) + 1e-6
    r = np.fft.fftshift(np.fft.ifft2(R).real); py, px = np.unravel_index(np.argmax(r), r.shape)
    def sp(c, l, h): d = l - 2 * c + h; return 0 if d == 0 else 0.5 * (l - h) / d
    return np.array([px + sp(r[py, px], r[py, px - 1], r[py, px + 1]) - r.shape[1] // 2, py + sp(r[py, px], r[py - 1, px], r[py + 1, px]) - r.shape[0] // 2]) / U
def align2(i, j):
    """перебор сдвига: где в кадре j то, что в кадре i; окно вокруг ровера, оба ровера закрыты"""
    cx, cy, w = key(i); m = int(w * 2.2)
    x0, y0 = int(cx) - m, int(cy) - m
    gy, gx = np.mgrid[y0:y0 + 2 * m, x0:x0 + 2 * m]
    A = gray(base[i])[y0:y0 + 2 * m, x0:x0 + 2 * m]
    ok = np.ones(A.shape, bool)
    for q in range(min(i, j), max(i, j) + 1, 4):
        qx, qy, qw = key(q); ok &= ((gx - qx) ** 2 + (gy - qy) ** 2) > (qw * 0.95) ** 2
    G = gray(base[j])
    def err(dx, dy):
        Bj = ndi.shift(G, (-dy, -dx), order=1, mode='nearest')[y0:y0 + 2 * m, x0:x0 + 2 * m] if (dx % 1 or dy % 1) else G[y0 + int(dy):y0 + int(dy) + 2 * m, x0 + int(dx):x0 + int(dx) + 2 * m]
        return np.abs(A - Bj)[ok].mean()
    best = min(((err(dx, dy), dx, dy) for dy in range(-70, 11, 2) for dx in range(-24, 25, 2)))
    _, bx, by = best
    best = min(((err(bx + dx, by + dy), bx + dx, by + dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1)))
    return best[1], best[2]
# 3) по кадрам: композит Swap, чистая дорога, силуэт нового ровера
Bs, comps, sils, holes, shadows = [], [], [], [], []
for i in range(n):
    x, y, s = box(i)
    O, P = crops[i], pats[i]
    m = ndi.gaussian_filter(M[i], 6)[..., None]
    ring = (m[..., 0] < 0.02) & (ndi.gaussian_filter(M[i], 30) > 0.02)
    if ring.sum() > 500: P = P * (O[ring].mean(0) / np.maximum(1, P[ring].mean(0)))
    comp = O * (1 - m) + P * m
    # дыра: силуэт из разницы не видит колёс и тени (у старого и нового они похожи) -> скруглённый прямоугольник
    # по габаритам старого ровера (в кропе ровер ~ rpx шириной) + силуэт разницы
    cx_, cy_, rw_ = key(i); rcx, rcy = (cx_ - x) / s * S, (cy_ - y) / s * S; rpx = rw_ / s * S
    hx0, hx1, hy0, hy1 = rcx - a.hw * rpx, rcx + a.hwr * rpx, rcy - a.ht * rpx, rcy + a.hb * rpx
    ex, ey = (hx1 - hx0) / 2, (hy1 - hy0) / 2
    hole = (np.abs((xx - (hx0 + hx1) / 2) / ex) ** 6 + np.abs((yy - (hy0 + hy1) / 2) / ey) ** 6) < 1
    hole |= (np.abs((xx - (rcx + 0.04 * rpx)) / (a.hwb * rpx)) ** 6 + np.abs((yy - (rcy + 0.5 * rpx)) / (0.22 * rpx)) ** 6) < 1   # колёса внизу шире
    # силуэт ищем в прежних узких габаритах (шире - цепляет левую линию разметки), дыра под дорогу - может быть шире
    sx0, sx1, sy0 = rcx - a.hw * rpx, rcx + 0.62 * rpx, rcy - 0.56 * rpx
    hole_s = (np.abs((xx - (sx0 + sx1) / 2) / ((sx1 - sx0) / 2)) ** 6 + np.abs((yy - (sy0 + hy1) / 2) / ((hy1 - sy0) / 2)) ** 6) < 1
    hole_s |= (np.abs((xx - (rcx + 0.04 * rpx)) / (a.hwb * rpx)) ** 6 + np.abs((yy - (rcy + 0.5 * rpx)) / (0.22 * rpx)) ** 6) < 1
    # левая линия разметки: по строкам - самый правый яркий тёплый пиксель левее ровера; дыра не заходит левее линии
    lumO = O.mean(2); warmO = O[..., 0] - O[..., 2]
    ln = (lumO > 165) & (warmO > 20) & (xx < rcx - 0.58 * rpx) & (xx > rcx - 1.4 * rpx)
    rows = np.nonzero(ln.any(1))[0]
    if len(rows) > 40:
        lx = np.array([np.nonzero(ln[r])[0].max() for r in rows])
        cf = np.polyfit(rows, lx, 1); res = np.abs(lx - np.polyval(cf, rows)); keep = res < 12
        cf = np.polyfit(rows[keep], lx[keep], 1)
        left = xx < np.polyval(cf, yy) - 2; hole &= ~left | ndi.binary_dilation(M[i] > 0.5, iterations=4)
        vx, vy = -cf[0], -1.0; nv = (vx * vx + vy * vy) ** .5; vx, vy = vx / nv, vy / nv   # заливка вдоль линии
    else: vx, vy = 0.66, -0.75; cf = None
    if i in (30, 60, 90): print(i, 'линия: строк', len(rows), 'направление', round(float(vx), 3), round(float(vy), 3))
    if a.debug and i in (66, 84):
        v = O.copy(); v[hole] = v[hole] * 0.5 + np.array([0, 120, 0]); v[ln] = [255, 0, 255]
        Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).resize((512, 512)).save(f'{a.out}.hole{i}.jpg')
    if a.plate:   # чистая дорога из генерации
        jp = idx_p[i]
        if jp == i: smp = plates[jp].astype(np.float32)
        else:   # хвоста нет: последний кадр чистой дороги, сдвинутый на движение камеры
            dxy = align2(i, jp); xj, yj, sj = box(jp); f = S / sj
            ex0, ey0 = (x + dxy[0] - xj) * f, (y + dxy[1] - yj) * f
            smp = np.asarray(Image.fromarray(plates[jp]).transform((S, S), Image.EXTENT, (ex0, ey0, ex0 + s * f, ey0 + s * f), Image.BICUBIC)).astype(np.float32)
            print(i, 'хвост: кадр', jp, 'сдвиг', dxy)
        band = ndi.binary_dilation(hole, iterations=10) & ~hole
        # у Krea асфальт лиловее и в цветных пятнах -> из чистой дороги берём только яркость, цвет - асфальта вокруг дыры
        smp_raw = smp
        gs = smp.mean(2, keepdims=True); cO = O[band].mean(0); smp = gs + (cO - cO.mean())
    elif a.fill == 'frame':
        j = max(0, i - a.lag); dxy = align2(i, j)
        smp = np.asarray(Image.fromarray(base[j]).transform((S, S), Image.EXTENT, (x + dxy[0], y + dxy[1], x + dxy[0] + s, y + dxy[1] + s), Image.BICUBIC)).astype(np.float32)
        band = ndi.binary_dilation(hole, iterations=10) & ~hole
    else:   # сдвиг вдоль полосы до выхода из дыры
        ext = ndi.binary_dilation(hole, iterations=10); band = ext & ~hole
        hy, hx = np.nonzero(ext); tt = np.zeros(len(hy), np.float32); rem = np.ones(len(hy), bool)
        for t in range(2, 900, 2):
            X = np.clip(hx[rem] + vx * t, 0, S - 1).astype(int); Y = np.clip(hy[rem] + vy * t, 0, S - 1).astype(int)
            ok = ~ext[Y, X]; idx = np.nonzero(rem)[0][ok]; tt[idx] = t + 6; rem[idx] = False
            if not rem.any(): break
        smp = O.copy(); smp[hy, hx] = O[np.clip(hy + vy * tt, 0, S - 1).astype(int), np.clip(hx + vx * tt, 0, S - 1).astype(int)]
    if i in (30, 60, 90): print(i, 'расхождение на полосе', round(float(np.abs(O - smp)[band].mean()), 2))
    band = band & (yy < rcy + 0.25 * rpx)   # тень внизу в подгонку не берём
    # поправка яркости - гладкое (гармоническое) продолжение разницы с границы дыры внутрь, на сетке 1/4
    q = 4; hq = hole[::q, ::q]; d0 = (O - smp)[::q, ::q]
    bq = ndi.binary_dilation(hq, iterations=2) & ~hq
    bandq = band[::q, ::q] | bq
    tb = np.zeros_like(d0)
    for c in range(3):   # граничное значение - медиана разницы в окрестности (устойчиво к линиям)
        tb[..., c] = ndi.median_filter(np.where(bandq, d0[..., c], np.nan), size=7, mode='nearest') if False else ndi.gaussian_filter(np.where(bandq, d0[..., c], 0), 2) / np.maximum(ndi.gaussian_filter(bandq.astype(np.float32), 2), 1e-3)
    cq = np.where(hq[..., None], 0, tb)
    for _ in range(600):
        nb = (np.roll(cq, 1, 0) + np.roll(cq, -1, 0) + np.roll(cq, 1, 1) + np.roll(cq, -1, 1)) / 4
        cq[hq] = nb[hq]
    corr = np.stack([ndi.zoom(cq[..., c], q, order=1)[:S, :S] for c in range(3)], 2)
    B = O.copy(); B[hole] = smp[hole] + corr[hole]
    hs = ndi.gaussian_filter(ndi.binary_erosion(hole, iterations=6).astype(np.float32), 8)[..., None]
    B = O * (1 - hs) + B * hs
    shadows.append((rcx, rcy, rpx))
    R_, G_, B_ = comp[..., 0], comp[..., 1], comp[..., 2]; lm = comp.mean(2)
    low = yy > rcy + 0.05 * rpx
    sil = hole_s & hole & (((R_ - B_) > 14) & (lm > 75) | ((lm > 140) & (yy < rcy + 0.2 * rpx) & (np.abs(xx - rcx) < 0.5 * rpx)) | ((lm < 60) & low & (np.abs(xx - rcx) < 0.5 * rpx)))
    if a.dthr > 0:   # силуэт по разнице «кадр Swap - та же дорога без ровера»: ровер целиком, без рамки, линия и снег не попадают
        # сравниваем сам кадр Swap (P) с чистой дорогой: оба сгенерированы по одному входу, разница - только ровер
        g = P - smp_raw   # по каналам: золотая крыша и снег одной яркости, но разного цвета
        sw0 = rcx - 0.80 * rpx
        reg = (np.abs((xx - (sw0 + hx1) / 2) / ((hx1 - sw0) / 2)) ** 6 + np.abs((yy - (hy0 + hy1) / 2) / ((hy1 - hy0) / 2)) ** 6) < 1
        ann = ndi.binary_dilation(reg, iterations=30) & ~ndi.binary_dilation(reg, iterations=8)
        gD = ndi.gaussian_filter(np.abs(g - np.median(g[ann], axis=0)).max(2), 1.5)
        sil = (gD > a.dthr) & reg
        if a.debug and i in (56, 66):
            cr = lambda im: Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).crop((int(rcx - rpx), int(rcy - rpx), int(rcx + rpx), int(rcy + rpx))).resize((400, 400))
            s_ = Image.new('RGB', (1600, 400)); s_.paste(cr(P), (0, 0)); s_.paste(cr(smp_raw), (400, 0)); s_.paste(cr(O), (800, 0)); s_.paste(cr(np.repeat(gD[..., None] * 3, 3, 2)), (1200, 0)); s_.save(f'{a.out}.gd{i}.jpg')
        # угол крыши слева-сверху лежит на фоне золотой линии и снега - по разнице его не отличить; достраиваем по форме:
        # корпус - скруглённый прямоугольник, левый край - по низу корпуса, верх - по правой части крыши
        s0 = ndi.binary_fill_holes(ndi.binary_closing(ndi.binary_opening(sil, iterations=2), iterations=6))
        rows = [r for r in range(int(rcy - 0.05 * rpx), int(rcy + 0.20 * rpx)) if s0[r].any()]
        cols = [c for c in range(int(rcx + 0.05 * rpx), int(rcx + 0.40 * rpx)) if s0[:, c].any()]
        if len(rows) > 10 and len(cols) > 10:
            Lx = np.percentile([np.nonzero(s0[r])[0].min() for r in rows], 70); Ty = np.median([np.nonzero(s0[:, c])[0].min() for c in cols])
            rr = a.crad * rpx
            q = (xx >= Lx) & (yy >= Ty) & (xx <= rcx) & (yy <= rcy + 0.1 * rpx)
            q &= ~((xx < Lx + rr) & (yy < Ty + rr) & ((xx - (Lx + rr)) ** 2 + (yy - (Ty + rr)) ** 2 > rr * rr))
            q &= ((P[..., 0] - P[..., 2]) > 14) & (P.mean(2) > 90)   # в угол - только цвет корпуса (не кусты, не тень, не снег)
            q = ndi.binary_closing(q, iterations=3)
            sil = (sil | q) & (yy >= Ty - 0.02 * rpx)   # выше крыши - только линия разметки
            if i in (30, 60, 90): print(i, 'угол: левый край', round(float(Lx - rcx) / rpx, 3), 'верх', round(float(Ty - rcy) / rpx, 3))
        comp = P.copy()   # ровер целиком из Swap, без примеси старого ровера из исходника
    sil = ndi.binary_opening(sil, iterations=2); sil = ndi.binary_closing(sil, iterations=8); sil = ndi.binary_fill_holes(sil)
    lab, nl = ndi.label(sil)
    if nl: sil = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    if a.debug and i in (56, 66, 76, 86):
        v = comp.copy(); e = lambda q: q & ~ndi.binary_erosion(q, iterations=2)
        v[e(sil)] = [255, 0, 0]; v[e(hole_s)] = [0, 255, 0]; v[e(hole)] = [0, 120, 255]
        if cf is not None: v[np.abs(xx - np.polyval(cf, yy)) < 1.5] = [255, 0, 255]
        Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).crop((int(rcx - rpx), int(rcy - rpx), int(rcx + rpx), int(rcy + rpx))).resize((400, 400)).save(f'{a.out}.sil{i}.jpg')
    Bs.append(B); comps.append(comp); sils.append(sil.astype(np.float32)); holes.append(hole)
print('силуэт по кадрам:', [int(v.sum()) for v in sils][::6])
if a.debug:
    for q in (30, 60, 90): Image.fromarray(np.clip(np.concatenate([crops[q], Bs[q], comps[q]], 1), 0, 255).astype(np.uint8)).resize((1536, 512)).save(f'{a.out}.B{q}.jpg')
SL = (ndi.uniform_filter1d(np.stack(sils), 9, axis=0, mode='nearest') > 0.5)
anc = []
for i in range(n):
    ys_, xs_ = np.nonzero(SL[i]); anc.append((xs_.mean(), np.percentile(ys_, 99)))
anc = np.array(anc); t = np.arange(n)
anc = np.stack([np.polyval(np.polyfit(t, anc[:, j], 2), t) for j in range(2)], 1)
print('опора (кроп):', anc[0].round(1), anc[n // 2].round(1), anc[-1].round(1))
w = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-crf', '12', '-preset', 'slow', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
for i in range(n):
    x, y, s = box(i)
    B, comp = Bs[i], comps[i]
    ax, ay = anc[i]; kk = a.k
    aff = (1 / kk, 0, ax - ax / kk, 0, 1 / kk, ay - ay / kk)
    Ps = np.stack([np.asarray(Image.fromarray(comp[..., c].astype(np.float32), 'F').transform((S, S), Image.AFFINE, aff, Image.BICUBIC)) for c in range(3)], 2)
    if a.sharp > 0:   # нерезкое маскирование ровера (в кропе; кадр мельче в ~5 раз)
        Ps = Ps + a.sharp * (Ps - np.stack([ndi.gaussian_filter(Ps[..., c], a.sharpr) for c in range(3)], 2))
    ms = np.asarray(Image.fromarray(ndi.binary_erosion(SL[i], iterations=2).astype(np.float32), 'F').transform((S, S), Image.AFFINE, aff, Image.BILINEAR))
    ms = ndi.gaussian_filter(ms, 1.5)[..., None]
    # контактная тень нового ровера: мягкий эллипс под колёсами
    rcx, rcy, rpx = shadows[i]
    sh = ((xx - ax) / (0.42 * kk * rpx)) ** 2 + ((yy - (ay - 0.01 * rpx)) / (0.05 * rpx)) ** 2 < 1
    sh = ndi.gaussian_filter(sh.astype(np.float32), 0.04 * rpx)[..., None]
    Bsh = B * (1 - a.shd * sh)
    comp2 = Bsh * (1 - ms) + Ps * ms
    m = ndi.gaussian_filter(ndi.binary_dilation(holes[i], iterations=4).astype(np.float32), 4)[..., None]
    comp = comp2
    if a.dump:
        if i == 0:
            enc = lambda f: subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{S}x{S}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
            dw_c, dw_r = enc(a.dump + '_clean.mp4'), enc(a.dump + '_rover.mp4')
        dw_c.stdin.write(np.clip(B, 0, 255).astype(np.uint8).tobytes()); dw_r.stdin.write(np.clip(comp2, 0, 255).astype(np.uint8).tobytes())
        if i == n - 1:
            for d_ in (dw_c, dw_r): d_.stdin.close(); d_.wait()
    if a.debug and i in (30, 60, 90):
        Image.fromarray(np.clip(np.concatenate([crops[i], B, comp2], 1), 0, 255).astype(np.uint8)).resize((1536, 512)).save(f'{a.out}.dbg{i}.jpg')
    # обратно в кадр без округления
    X0, Y0 = int(np.floor(x)), int(np.floor(y)); sz = int(np.ceil(s)) + 2; k = S / s
    aff = (k, 0, (X0 - x) * k, 0, k, (Y0 - y) * k)
    sig = 0.5 * k
    cb = np.stack([ndi.gaussian_filter(comp[..., c], sig) for c in range(3)], 2)
    mb = ndi.gaussian_filter(m[..., 0], sig)
    ac = np.stack([np.asarray(Image.fromarray(cb[..., c].astype(np.float32), 'F').transform((sz, sz), Image.AFFINE, aff, Image.BICUBIC)) for c in range(3)], 2)
    am = np.clip(np.asarray(Image.fromarray(mb.astype(np.float32), 'F').transform((sz, sz), Image.AFFINE, aff, Image.BILINEAR))[..., None], 0, 1)
    F = base[i].astype(np.float32).copy()
    ys, xs = slice(max(0, Y0), min(H, Y0 + sz)), slice(max(0, X0), min(W, X0 + sz))
    sub_m = am[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0]; sub_c = ac[ys.start - Y0:ys.stop - Y0, xs.start - X0:xs.stop - X0]
    F[ys, xs] = F[ys, xs] * (1 - sub_m) + sub_c * sub_m
    w.stdin.write(np.clip(F, 0, 255).astype(np.uint8).tobytes())
w.stdin.close(); w.wait(); print('out', a.out, n, len(patch))
