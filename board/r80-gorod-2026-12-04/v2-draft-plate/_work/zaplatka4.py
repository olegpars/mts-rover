# Заплатка v4: маска только по асфальту между двумя тёплыми линиями (linii-smooth.json, отступ 3 px), вдоль полосы - эллипс с мягким краем.
# Источник - тот же кадр со сдвигом вдоль полосы к камере; тон - только яркость, низкочастотно, не больше ±8.
import numpy as np, os, json
from PIL import Image
from scipy.ndimage import gaussian_filter
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
SM=json.load(open('linii-smooth.json'))
H,W=1080,1920; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
os.makedirs('patched4',exist_ok=True)
for i in range(96):
    f=np.asarray(Image.open(f'src/f{i+1:03d}.png').convert('RGB')).astype(np.float32)
    cx,cy,w=key(i); s=SM[i]
    xL=cx+s['aL']*w+s['bL']*(yy-cy); xR=cx+s['aR']*w+s['bR']*(yy-cy)
    lane=((xx>xL+3)&(xx<xR-3)).astype(np.float32)
    across=gaussian_filter(lane,0.8)*lane
    e=((xx-cx)/(1.25*w))**2+((yy-cy-0.02*w)/(1.15*w))**2
    along=np.clip(gaussian_filter((e<=1).astype(np.float32),0.18*w)*2.0,0,1)
    m=across*along
    b=(s['bL']+s['bR'])/2; dy=int(round(2.5*w)); dx=int(round(b*dy))
    sh=np.roll(np.roll(f,-dy,axis=0),-dx,axis=1)
    lf=f.mean(2); ls=sh.mean(2)
    # сдвинутая полоса тоже должна лежать между линиями в своём месте
    lane_s=np.roll(np.roll(lane,-dy,0),-dx,1)
    wgt=(along<0.02).astype(np.float32)*lane*lane_s*((lf<110)&(ls<110))*(e<8)
    sg=0.45*w; den=gaussian_filter(wgt,sg)+1e-4
    D=np.clip(gaussian_filter((lf-ls)*wgt,sg)/den,-8,8)
    fix=sh+D[...,None]
    out=f*(1-m[...,None])+fix*m[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'patched4/f{i:03d}.png')
    print(i,round(float(D[int(cy),int(cx)]),1),flush=True)
