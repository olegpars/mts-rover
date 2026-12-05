# Закрывает старого ровера в исходном шоте: асфальт полосы из места на 1,4 ширины ближе к камере вдоль полосы, мягкий край.
import sys, numpy as np, subprocess
from PIL import Image
from scipy.ndimage import gaussian_filter
KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
SLOPE = float(sys.argv[1]) if len(sys.argv)>1 else -0.42   # dx/dy полосы
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
    return list(KEYS[-1][1:])
H,W=1080,1920
yy,xx=np.mgrid[0:H,0:W]
import os; os.makedirs('patched',exist_ok=True)
for i in range(96):
    f=np.asarray(Image.open(f'src/f{i+1:03d}.png').convert('RGB')).astype(np.float32)
    cx,cy,w=key(i)
    cy2=cy+0.08*w
    m=(((xx-cx)/(0.78*w))**2+((yy-cy2)/(0.72*w))**2)<=1
    m=gaussian_filter(m.astype(np.float32),2.0+0.03*w); m=np.clip(m*1.6,0,1)
    dy=int(round(1.35*w)); dx=int(round((-0.70-0.15*i/95)*dy))
    sh=np.roll(np.roll(f,dy,axis=0),-dx,axis=1)  # пиксель (y,x) <- (y+dy, x-? ) 
    # src pixel = f[y+dy, x+dx] (ближе к камере: ниже и левее при slope<0)
    sh=np.roll(np.roll(f,-dy,axis=0),-dx,axis=1)
    # яркость заплатки к кольцу вокруг маски
    ring=(gaussian_filter(m,4)>0.02)&(m<0.02)
    g=(f[ring].mean(0)+1)/(sh[ring].mean(0)+1)
    sh=sh*g
    out=f*(1-m[...,None])+sh*m[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'patched/f{i:03d}.png')
print('ok')
