# Исправленный G1 в фото: (1) мелкие роверы плана 1 увеличены по перспективе F=1.9 (якорь - низ по центру, мягкая маска);
# (2) плоский ровер без крыши (план 2, дальний план справа) закрыт главным ровером с крышей (G1 k96, вид сзади), уменьшенным.
# Потом лайн-арт по исправленным кадрам (рецепт refy.py) -> la_fix/.
import numpy as np, json, os
from PIL import Image, ImageFilter
from scipy import ndimage as nd
F=1.9
os.makedirs('g1fix',exist_ok=True); os.makedirs('la_fix',exist_ok=True)
T=json.load(open('track.json')); BG=json.load(open('track-bg.json'))
def rmask(w,h,feather,r=0.35):
    yy,xx=np.mgrid[0:h,0:w]; rx,ry=w/2,h/2
    # скруглённый прямоугольник
    cr=min(w,h)*r; dx=np.maximum(np.abs(xx+0.5-rx)-(rx-cr),0); dy=np.maximum(np.abs(yy+0.5-ry)-(ry-cr),0)
    d=np.sqrt(dx**2+dy**2)-cr
    return np.clip(0.5-d/feather,0,1)
def comp(dst,src,m,x0,y0):
    H,W,_=dst.shape; h,w,_=src.shape
    xa,ya=max(0,x0),max(0,y0); xb,yb=min(W,x0+w),min(H,y0+h)
    if xa>=xb or ya>=yb: return
    s=src[ya-y0:yb-y0, xa-x0:xb-x0]; mm=m[ya-y0:yb-y0, xa-x0:xb-x0,None]
    dst[ya:yb,xa:xb]=dst[ya:yb,xa:xb]*(1-mm)+s*mm
g96=np.asarray(Image.open('g1/f097.png').convert('RGB')).astype(float)
spr=g96[335:870, 795:1240]   # главный ровер сзади, крыша закрыта
def la(g):
    s=nd.gaussian_filter(g,2.2); mag=np.hypot(nd.sobel(s,0),nd.sobel(s,1))
    hi=mag>70; lo=mag>32
    lab,n=nd.label(lo); keep=np.zeros(n+1,bool); keep[np.unique(lab[hi])]=True; keep[0]=False
    e=keep[lab]; lab,n=nd.label(e); sz=nd.sum(e,lab,range(1,n+1)); big=np.zeros(n+1,bool); big[1:]=sz>=110; e=big[lab]
    e=nd.binary_dilation(e,iterations=1)
    return nd.gaussian_filter(e.astype(float)*255,0.7).clip(0,255).astype(np.uint8)
for k in range(97):
    src=Image.open(f'g1/f{k+1:03d}.png').convert('RGB'); a=np.asarray(src).astype(float); out=a.copy()
    if k<=46:
        items=sorted([tr[str(k)] for tr in T.values() if str(k) in tr], key=lambda b:b[3])
        for b in items:
            x0,y0,x1,y1=b[0]-3,b[1]-3,b[2]+3,b[3]+2
            w,h=x1-x0,y1-y0; W,H=int(w*F),int(h*F)
            p=np.asarray(src.crop((x0,y0,x1,y1)).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=3,percent=130,threshold=2))).astype(float)
            m=rmask(W,H,max(3,W*0.06))
            cx=(x0+x1)//2; comp(out,p,m,cx-W//2,y1-H)
    else:
        x0,y0,x1,y1=BG[str(k)]
        W=int((x1-x0)*1.04); H=int(W*spr.shape[0]/spr.shape[1])
        p=np.asarray(Image.fromarray(spr.astype(np.uint8)).resize((W,H),Image.LANCZOS)).astype(float)
        # глубина резкости как у фона: размытие по резкости исходного дальнего ровера
        p=nd.gaussian_filter(p,(1.6 if k>50 else 6,1.6 if k>50 else 6,0))
        m=rmask(W,H,4,0.25)
        cx=(x0+x1)//2; comp(out,p,m,cx-W//2,y1+3-H)
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(f'g1fix/f{k:03d}.png')
    g=np.asarray(Image.fromarray(out.clip(0,255).astype(np.uint8)).convert('L')).astype(float)
    Image.fromarray(la(g)).save(f'la_fix/f{k:03d}.png')
print('ok')
