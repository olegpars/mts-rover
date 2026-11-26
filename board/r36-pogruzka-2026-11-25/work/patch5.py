p='work/compose.py'; t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert a in t,a
    t=t.replace(a,b)
r("def lidfix(A):",'''def lidup(A):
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


def lidfix(A):''')
r("    b = np.clip((yy - 20) / 20, 0, 1) * np.clip((170 - yy) / 30, 0, 1)\n",'''    u = lidup(A)
    X = np.arange(W)
    okk = ~np.isnan(u) & ~np.isnan(_u) & (np.abs(u - _u) < 3) & (((X > 1005) & (X < 1078)) | ((X > 1300) & (X < 1390)))
    vu = gf1(np.interp(X, X[okk], (u - _u)[okk], left=0, right=0), 5)
    v0 = v
    m = np.clip((yy - 56) / 18, 0, 1)
    v = v0[None] * m + vu[None] * (1 - m)
    b = np.clip((yy - 14) / 20, 0, 1) * np.clip((170 - yy) / 30, 0, 1)
''')
r("yy + v[None] * b","yy + v * b")
r("np.abs(v).max()","(round(np.abs(v0).max(), 2), round(np.abs(vu).max(), 2), int(okk.sum()))")
r("    A = np.clip(A, 0, 255)\n","    A = np.clip(A, 0, 255)\n    print('крышка', name, lf)\n")
r("FIN = {'1': '4', '2': '2c', '3': '3e', '4': '2cb'}","FIN = {'1': '4', '2': '2c', '3': '3e'}")
open(p,'w',encoding='utf8').write(t)
l=open('work/list.py',encoding='utf8').read().replace(",('pogruzka-4','out/pogruzka-4.png')","")
open('work/list.py','w',encoding='utf8').write(l)
