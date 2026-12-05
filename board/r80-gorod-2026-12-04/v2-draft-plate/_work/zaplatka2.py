# Заплатка v2: асфальт полосы со сдвигом к камере + низкочастотная подгонка тона по окружению
# (нормированная свёртка разницы, светлые линии и снег из расчёта исключены), мягкий край шире.
import numpy as np, os
from PIL import Image
from scipy.ndimage import gaussian_filter
KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
    return list(KEYS[-1][1:])
H,W=1080,1920
yy,xx=np.mgrid[0:H,0:W]
os.makedirs('patched2',exist_ok=True)
stat=[]
for i in range(96):
    f=np.asarray(Image.open(f'src/f{i+1:03d}.png').convert('RGB')).astype(np.float32)
    cx,cy,w=key(i); cy2=cy+0.08*w
    e=((xx-cx)/(0.80*w))**2+((yy-cy2)/(0.74*w))**2
    hard=(e<=1).astype(np.float32)
    m=np.clip(gaussian_filter(hard,0.18*w)*2.0,0,1)          # шире мягкий край
    dy=int(round(1.35*w)); dx=int(round((-0.70-0.15*i/95)*dy))
    sh=np.roll(np.roll(f,-dy,axis=0),-dx,axis=1)
    lf=f.mean(2); ls=sh.mean(2)
    dark=((lf<110)&(ls<110)).astype(np.float32)                # только асфальт, без линий и снега
    wgt=(m<0.02).astype(np.float32)*dark*(e<6)
    s=0.45*w
    den=gaussian_filter(wgt,s)+1e-4
    D=np.stack([gaussian_filter((f[...,c]-sh[...,c])*wgt,s)/den for c in range(3)],-1)
    fix=sh+D
    out=f*(1-m[...,None])+fix*m[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'patched2/f{i:03d}.png')
    ring=(e>1.6)&(e<3)&(lf<110); inside=(e<0.8)
    o=out.mean(2); stat.append((i,round(float(o[inside].mean()-o[ring].mean()),1)))
print(stat[::8], stat[-1])
