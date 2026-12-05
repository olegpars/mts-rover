"""Синтез промежуточного кадра для YUV 4:2:0 10 бит 4K.
Методы: flow (двунаправленный поток, варп в середину, веса по прямо-обратной согласованности),
blend (простое смешивание 50/50, читается как смаз движения).
Поток: 'dis' (OpenCV DIS medium) или 'fb' (Farneback), считается в уменьшенном разрешении (div)."""
import numpy as np, cv2

W, H = 3840, 2160
YS, CS = W * H, (W // 2) * (H // 2)
FS = (YS + 2 * CS) * 2
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))


def split(buf):
    a = np.frombuffer(buf, np.uint16)
    return (a[:YS].reshape(H, W).astype(np.float32),
            a[YS:YS + CS].reshape(H // 2, W // 2).astype(np.float32),
            a[YS + CS:].reshape(H // 2, W // 2).astype(np.float32))


def join(y, u, v):
    return b"".join(np.clip(np.rint(p), 0, 1023).astype(np.uint16).tobytes() for p in (y, u, v))


def _small(a, div):
    s = cv2.resize(a, (W // div, H // div), interpolation=cv2.INTER_AREA)
    return np.clip(s / 4, 0, 255).astype(np.uint8)


def flow(a, b, method="dis", div=2):
    sa, sb = _small(a, div), _small(b, div)
    if method == "dis":
        d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
        d.setFinestScale(0)
        f = d.calc(sa, sb, None)
    else:
        f = cv2.calcOpticalFlowFarneback(sa, sb, None, 0.5, 6, 41 * 2 // div, 5, 7, 1.5,
                                         cv2.OPTFLOW_FARNEBACK_GAUSSIAN)
    return cv2.resize(f, (W, H), interpolation=cv2.INTER_LINEAR) * div


def _remap(img, mx, my, interp=cv2.INTER_LINEAR):
    return cv2.remap(img, mx, my, interp, borderMode=cv2.BORDER_REPLICATE)


def inv_half(f):
    mx, my = gx.copy(), gy.copy()
    for _ in range(6):
        mx, my = gx - 0.5 * _remap(f[..., 0], mx, my), gy - 0.5 * _remap(f[..., 1], mx, my)
    return mx, my


def fb_err(f, g):
    px, py = gx + f[..., 0], gy + f[..., 1]
    return np.hypot(f[..., 0] + _remap(g[..., 0], px, py), f[..., 1] + _remap(g[..., 1], px, py))


def mid(A, B, method="flow", fmethod="dis", div=2, edge_fix=False, static_blend=False):
    (y0, u0, v0), (y1, u1, v1) = A, B
    if method == "blend":
        return ((y0 + y1) / 2, (u0 + u1) / 2, (v0 + v1) / 2), (0, 0, 1)
    f01, f10 = flow(y0, y1, fmethod, div), flow(y1, y0, fmethod, div)
    if edge_fix:
        # у верхнего/нижнего края содержимое входит/уходит из кадра и поток там врёт:
        # плавно заменяем его на общий сдвиг камеры (медиана)
        for f in (f01, f10):
            med = np.median(f.reshape(-1, 2), axis=0)
            band = abs(med[1]) * 1.5 + 24
            r = np.arange(H, dtype=np.float32)
            k = np.clip(1 - np.minimum(r, H - 1 - r) / band, 0, 1)[:, None]
            f[..., 0] = f[..., 0] * (1 - k) + med[0] * k
            f[..., 1] = f[..., 1] * (1 - k) + med[1] * k
    e0, e1 = fb_err(f01, f10), fb_err(f10, f01)
    m0x, m0y = inv_half(f01)
    m1x, m1y = inv_half(f10)
    # выборка за краем кадра (камера уводит/приводит содержимое) - вес 0
    inb = lambda mx, my: ((mx >= 0) & (mx <= W - 1) & (my >= 0) & (my <= H - 1)).astype(np.float32)
    w0 = cv2.GaussianBlur(np.exp(-_remap(e0, m0x, m0y) / 2.0) * inb(m0x, m0y) + 1e-3, (0, 0), 3)
    w1 = cv2.GaussianBlur(np.exp(-_remap(e1, m1x, m1y) / 2.0) * inb(m1x, m1y) + 1e-3, (0, 0), 3)
    a = w0 / (w0 + w1)
    # там, где пара кадров почти не отличается (статичный фон, ровные плоскости),
    # варп не нужен: берём простое среднее, оно там точное и без рваных краёв
    d = cv2.GaussianBlur(np.abs(y0 - y1), (0, 0), 4)
    s = np.clip(1 - (d - 10) / 14, 0, 1)
    s = cv2.GaussianBlur(s, (0, 0), 4) if static_blend else np.zeros_like(d)
    yw = a * _remap(y0, m0x, m0y, cv2.INTER_CUBIC) + (1 - a) * _remap(y1, m1x, m1y, cv2.INTER_CUBIC)
    yt = s * (y0 + y1) / 2 + (1 - s) * yw
    hs = lambda m: cv2.resize(m, (W // 2, H // 2), interpolation=cv2.INTER_AREA) / 2
    c0x, c0y, c1x, c1y = hs(m0x), hs(m0y), hs(m1x), hs(m1y)
    ac = cv2.resize(a, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    sc = cv2.resize(s, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    ut = ac * _remap(u0, c0x, c0y, cv2.INTER_CUBIC) + (1 - ac) * _remap(u1, c1x, c1y, cv2.INTER_CUBIC)
    vt = ac * _remap(v0, c0x, c0y, cv2.INTER_CUBIC) + (1 - ac) * _remap(v1, c1x, c1y, cv2.INTER_CUBIC)
    ut = sc * (u0 + u1) / 2 + (1 - sc) * ut
    vt = sc * (v0 + v1) / 2 + (1 - sc) * vt
    return (yt, ut, vt), (float(np.median(f01[..., 1])), float(np.percentile(e0, 95)), float(s.mean()))


def to_rgb8(yuv):
    """для просмотра: YUV 10 бит (BT.709, ограниченный диапазон) -> BGR 8 бит."""
    y, u, v = yuv
    u = cv2.resize(u, (W, H), interpolation=cv2.INTER_LINEAR)
    v = cv2.resize(v, (W, H), interpolation=cv2.INTER_LINEAR)
    Y = (y - 64) / 876.0; U = (u - 512) / 896.0; V = (v - 512) / 896.0
    r = Y + 1.5748 * V; g = Y - 0.1873 * U - 0.4681 * V; b = Y + 1.8556 * U
    return np.clip(np.dstack([b, g, r]) * 255 + 0.5, 0, 255).astype(np.uint8)
