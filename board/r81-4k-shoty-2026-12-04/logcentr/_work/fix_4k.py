# 4K-стиллы вида: эталон k0 (= G1 k26) и k67 (= G1 k93) с теми же исправлениями, что в рефе
import numpy as np, json
from PIL import Image, ImageFilter
from scipy import ndimage as nd
F=1.9; Z=2
def rmask(w,h,feather,r=0.35):
    yy,xx=np.mgrid[0:h,0:w]; rx,ry=w/2,h/2; cr=min(w,h)*r
    dx=np.maximum(np.abs(xx+0.5-rx)-(rx-cr),0); dy=np.maximum(np.abs(yy+0.5-ry)-(ry-cr),0)
    return np.clip(0.5-(np.sqrt(dx**2+dy**2)-cr)/feather,0,1)
def comp(dst,src,m,x0,y0):
    H,W,_=dst.shape; h,w,_=src.shape
    xa,ya=max(0,x0),max(0,y0); xb,yb=min(W,x0+w),min(H,y0+h)
    s=src[ya-y0:yb-y0, xa-x0:xb-x0]; mm=m[ya-y0:yb-y0, xa-x0:xb-x0,None]
    dst[ya:yb,xa:xb]=dst[ya:yb,xa:xb]*(1-mm)+s*mm
T=json.load(open('track.json')); BG=json.load(open('track-bg.json'))
src=Image.open('et4k-1.png').convert('RGB'); out=np.asarray(src).astype(float).copy()
for b in sorted([tr['26'] for tr in T.values()], key=lambda b:b[3]):
    x0,y0,x1,y1=[v*Z for v in (b[0]-3,b[1]-3,b[2]+3,b[3]+2)]
    W,H=int((x1-x0)*F),int((y1-y0)*F)
    p=np.asarray(src.crop((x0,y0,x1,y1)).resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=4,percent=120,threshold=2))).astype(float)
    comp(out,p,rmask(W,H,max(5,W*0.06)),(x0+x1)//2-W//2,y1-H)
Image.fromarray(out.clip(0,255).astype(np.uint8)).save('../ref-vid-obshiy-4k.png')
src=Image.open('et4k-2.png').convert('RGB'); out=np.asarray(src).astype(float).copy()
g96=Image.open('g1/f097.png').convert('RGB'); spr=g96.crop((795,335,1240,870))
x0,y0,x1,y1=[v*Z for v in BG['93']]
W=int((x1-x0)*1.04); H=int(W*spr.height/spr.width)
p=nd.gaussian_filter(np.asarray(spr.resize((W,H),Image.LANCZOS)).astype(float),(2.5,2.5,0))
comp(out,p,rmask(W,H,14,0.45),(x0+x1)//2-W//2,y1+6-H)
Image.fromarray(out.clip(0,255).astype(np.uint8)).save('../ref-vid-pogruzka-4k.png')
print(BG['93'])
