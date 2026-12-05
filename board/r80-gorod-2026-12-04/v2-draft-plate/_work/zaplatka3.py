# Заплатка v3: место ровера берётся из кадра i-30 (или i+30), когда ровера там нет;
# совмещение по окну вокруг ровера (масштаб + сдвиг, перебор SSD без зон обоих роверов), мягкий край, тон - низкочастотно.
import numpy as np, os, json
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
    return list(KEYS[-1][1:])
K=30
fr=[np.asarray(Image.open(f'src/f{i+1:03d}.png').convert('RGB')).astype(np.float32) for i in range(96)]
os.makedirs('patched3',exist_ok=True); log=[]
def ell(X,Y,i,k=1.0):
    cx,cy,w=key(i); return ((X-cx)/(0.85*w*k))**2+((Y-cy-0.08*w)/(0.78*w*k))**2
for i in range(96):
    j=i-K if i>=K else i+K
    cx,cy,w=key(i); R=int(max(110,2.2*w))
    x0,y0=int(cx-R),int(cy-R); Y,X=np.mgrid[y0:y0+2*R,x0:x0+2*R].astype(np.float32)
    A=fr[i].mean(2)[y0:y0+2*R,x0:x0+2*R]
    valid=(ell(X,Y,i,1.3)>1)
    best=None
    # перебор: масштаб вокруг центра окна и сдвиг; точка (X,Y) кадра i <- (cx+(X-cx)*s+dx, cy+(Y-cy)*s+dy) кадра j
    G=fr[j].mean(2)
    Xq,Yq,Aq,Vq=X[::3,::3],Y[::3,::3],A[::3,::3],valid[::3,::3]
    for s in np.arange(0.91,1.10,0.03):
        for dy in range(-88,89,4):
            for dx in range(-44,45,4):
                Xs=cx+(Xq-cx)*s+dx; Ys=cy+(Yq-cy)*s+dy
                vv=Vq&(ell(Xs,Ys,j,1.3)>1)
                B=map_coordinates(G,[Ys,Xs],order=1)
                e=((Aq-B)**2)[vv].mean()
                if best is None or e<best[0]: best=(e,s,dx,dy)
    e,s,dx,dy=best
    for s2 in (s-0.01,s,s+0.01):
        for dy2 in range(dy-3,dy+4):
            for dx2 in range(dx-3,dx+4):
                Xs=cx+(X-cx)*s2+dx2; Ys=cy+(Y-cy)*s2+dy2
                v=valid&(ell(Xs,Ys,j,1.3)>1)
                B=map_coordinates(G,[Ys,Xs],order=1)
                e2=((A-B)**2)[v].mean()
                if e2<best[0]: best=(e2,s2,dx2,dy2)
    e,s,dx,dy=best
    Xs=cx+(X-cx)*s+dx; Ys=cy+(Y-cy)*s+dy
    P=np.stack([map_coordinates(fr[j][...,c],[Ys,Xs],order=1) for c in range(3)],-1)
    m=np.clip(gaussian_filter((ell(X,Y,i,1.0)<=1).astype(np.float32),0.15*w)*2.0,0,1)
    # тон: разница вне маски, протянутая внутрь
    wgt=((m<0.02)&(ell(Xs,Ys,j,1.3)>1)).astype(np.float32)
    sg=0.5*w; den=gaussian_filter(wgt,sg)+1e-4
    D=np.stack([gaussian_filter((fr[i][y0:y0+2*R,x0:x0+2*R,c]-P[...,c])*wgt,sg)/den for c in range(3)],-1)
    out=fr[i].copy(); reg=out[y0:y0+2*R,x0:x0+2*R]
    out[y0:y0+2*R,x0:x0+2*R]=reg*(1-m[...,None])+(P+D)*m[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(f'patched3/f{i:03d}.png')
    log.append(dict(i=i,j=j,s=round(float(s),3),dx=int(dx),dy=int(dy),rms=round(float(np.sqrt(e)),2)))
    print(log[-1],flush=True)
json.dump(log,open('zaplatka3-log.json','w'),indent=0)
