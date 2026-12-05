# лайн-арт куска 150-335: кадры 150-204 из эталона (резкие), 205-335 из B2 1080 без размытия.
# usage: la.py [кадры финала...]  (без аргументов - все), выход _work/la/f{финал}.png 1280x720
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
os.makedirs('_work/la',exist_ok=True)
FACE=json.load(open('_work/face.json')) if os.path.exists('_work/face.json') else {}
def src(i):
    return f'_work/et/f{i-149:03d}.png' if i<=204 else f'_work/b2/f{i-204:03d}.png'
def face_ellipse(i):
    # линейная интерполяция ключей {кадр:[cx,cy,rx,ry]} в долях 1920x1080
    ks=sorted(int(k) for k in FACE)
    if not ks or i<ks[0] or i>ks[-1]: return None
    for a,b in zip(ks,ks[1:]+[ks[-1]]):
        if a<=i<=b:
            t=0 if b==a else (i-a)/(b-a); A=np.array(FACE[str(a)]);B=np.array(FACE[str(b)])
            v=A+(B-A)*t; return None if v[2]<=0 else v
def la(i):
    g=np.asarray(Image.open(src(i)).convert('L').resize((1920,1080))).astype(float)
    s=nd.gaussian_filter(g,2.4)
    mag=np.hypot(nd.sobel(s,0),nd.sobel(s,1))
    hi=mag>60; lo=mag>28
    lab,n=nd.label(lo); keep=np.zeros(n+1,bool); keep[np.unique(lab[hi])]=True; keep[0]=False
    e=keep[lab]
    lab,n=nd.label(e); sz=nd.sum(e,lab,range(1,n+1)); big=np.zeros(n+1,bool); big[1:]=sz>=140; e=big[lab]
    fe=face_ellipse(i)
    if fe is not None:
        cx,cy,rx,ry=fe[0]*1920,fe[1]*1080,fe[2]*1920,fe[3]*1080
        yy,xx=np.mgrid[0:1080,0:1920]; r=((xx-cx)/rx)**2+((yy-cy)/ry)**2
        e[r<1]=False
        # контур головы даёт линия волос; овал не рисуем (модель могла бы принять его за предмет)
    e=nd.binary_dilation(e,iterations=1)
    a=nd.gaussian_filter(e.astype(float)*255,0.7)
    Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((1280,720),Image.LANCZOS).save(f'_work/la/f{i}.png')
fr=[int(x) for x in sys.argv[1:]] or list(range(150,336))
for i in fr: la(i)
print('ok',len(fr))
