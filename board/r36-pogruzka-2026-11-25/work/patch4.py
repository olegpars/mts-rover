p='work/compose.py'; t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("src='v2c-a',","src='v2c-a', tl=[(880.5, 279.5), (889, 276), (936, 271), (1012, 264)],")
r("src='v3e-b',","src='v3e-b', tl=[(893.5, 206.5), (902, 203), (924, 198.5), (968, 189), (1012, 181)],")
r("src='v2c-b',","src='v2c-b', tl=[(880.5, 294), (889, 289.5), (936, 280.5), (968, 276), (1012, 269)],")
r("    z = z * (1 - side * (1 - cut))\n","""    z = z * (1 - side * (1 - cut))
    if c.get('tl'):
        tm = gf(poly(c['tl'] + [(1012, 492), (c['tl'][0][0], 492)]), .6)
        rp = np.clip((970 - xx) / 16, 0, 1) * np.clip((yy - 150) / 20, 0, 1)
        z = np.minimum(z, 1 - rp * (1 - tm))
""")
r("    boxm = gf(poly(c['box']), 3)\n","""    boxm = gf(poly(c['box']), 3)
    if c.get('gain'):   # тон бумаги к коробке s2-first
        A = A * (1 + (np.array(c['gain']) - 1) * gf(obj, 1.2)[..., None])
""")
open(p,'w',encoding='utf8').write(t)
