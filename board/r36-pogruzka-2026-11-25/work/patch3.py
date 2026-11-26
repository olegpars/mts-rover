p='work/compose.py'; t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("    k = st(92, 110)\n    yb = c['box'][0][1] - 30\n","    kt = c.get('kt', 130)\n    y0 = kt + np.clip(xx - 1300, 0, 120) * .35 * (kt < 120)\n    k = np.clip((yy - y0) / 18, 0, 1)\n    k = k * k * (3 - 2 * k)\n    yb = c['box'][0][1] - c.get('yb', 4)\n")
r("hover=True, warp","hover=True, kt=92, yb=14, warp"); r("hx=-28","hx=-30"); r("hx=-17","hx=-19"); r("hx=0,","hx=-1.5,")
r("1244, *range(1362, 1436, 6))","1244, 1250, *range(1376, 1436, 6))")
open(p,'w',encoding='utf8').write(t)
