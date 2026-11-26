import re
p='work/compose.py'; t=open(p,encoding='utf8').read()
a=t.index("    g = PchipInterpolator(["); b=t.index("    return np.stack([map_coordinates(A[..., i], [yy, xx + dx]")
t=t[:a]+'''    g = np.interp(xs, [0, 810, *d, 1560, W], [0, 810, *s, 1560, W]) - xs   # источник - приёмник у коробки
    h = -c['hx']
    mid = PchipInterpolator([0, 1010, 1085, 1265, 1400, W], [0, 0, h, h, 0, 0])(xs)
    gb = np.interp(xs, *zip(*[(x, np.interp(x, d, np.array(s) - np.array(d))) for x in d]))
    bl, br = min(x for x, _ in c['bow']), max(x for x, _ in c['bow'])
    bow = gb * np.clip((xs - bl + 50) / 45, 0, 1) * np.clip((br + 45 - xs) / 40, 0, 1)
    st = lambda y0, y1: (lambda q: q * q * (3 - 2 * q))(np.clip((yy - y0) / (y1 - y0), 0, 1))
    k = st(92, 110)
    yb = c['box'][0][1] - 30
    k2 = st(yb - 14, yb)
    dx = mid[None] * (1 - k) + bow[None] * k
    dx = dx * (1 - k2) + g[None] * k2
'''+t[b:]
t=t.replace("LIDT = CubicSpline(_k, gf1(_s[_k], .8))","LIDT = CubicSpline(_k, _s[_k])")
t=t.replace("np.exp(-(xx - c['xl'] + .3) / .45)","np.exp(np.clip(-(xx - c['xl'] + .3) / .45, -50, 50))")
open(p,'w',encoding='utf8').write(t)
