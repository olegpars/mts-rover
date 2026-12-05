# Поиск двух линий полосы в каждом кадре: x = x(cy) + b*(y-cy), отдельно левая и правая, RANSAC; затем сглаживание по кадрам.
import numpy as np, json
from PIL import Image
from scipy.ndimage import gaussian_filter
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
rng=np.random.default_rng(0); res=[]
for i in range(96):
    f=np.asarray(Image.open(f'src/f{i+1:03d}.png').convert('RGB')).astype(np.float32); L=f.mean(2)
    cx,cy,w=key(i); R=int(2.4*w); y0,y1,x0,x1=int(cy-R),int(cy+R),int(cx-R),int(cx+R)
    Ls=L[y0:y1,x0:x1]; F=f[y0:y1,x0:x1]; Y,X=np.mgrid[y0:y1,x0:x1]
    P=((Ls-gaussian_filter(Ls,3))>15)&((F[...,0]-F[...,2])>20)&(Ls>115)
    rover=(np.abs(X-cx)<0.8*w)&(Y>cy-0.75*w)&(Y<cy+0.8*w)
    P&=~rover
    py,px=Y[P].astype(float),X[P].astype(float)
    u=px+0.55*(py-cy)-cx   # грубая поперечная координата (наклон ~ -0.55)
    out={}
    for side,sel in (('L',(u<-0.3*w)&(u>-1.6*w)),('R',(u>0.3*w)&(u<1.6*w))):
        yy,xx=py[sel],px[sel]; best=(0,None)
        for _ in range(400):
            j=rng.choice(len(yy),2,replace=False)
            if abs(yy[j[0]]-yy[j[1]])<0.5*w: continue
            b=(xx[j[1]]-xx[j[0]])/(yy[j[1]]-yy[j[0]])
            if not -0.9<b<-0.3: continue
            a=xx[j[0]]+b*(cy-yy[j[0]])
            inl=np.abs(xx-(a+b*(yy-cy)))<1.8
            if inl.sum()>best[0]: best=(inl.sum(),inl)
        inl=best[1]; A=np.vstack([np.ones(inl.sum()),yy[inl]-cy]).T
        a,b=np.linalg.lstsq(A,xx[inl],rcond=None)[0]
        out[side]=((a-cx)/w,b,int(best[0]))
    res.append(dict(i=i,aL=out['L'][0],bL=out['L'][1],nL=out['L'][2],aR=out['R'][0],bR=out['R'][1],nR=out['R'][2]))
    if i%8==0: print({k:(round(v,3) if isinstance(v,float) else v) for k,v in res[-1].items()},flush=True)
json.dump(res,open('linii-raw.json','w'))
ii=np.arange(96); sm=[{} for _ in ii]
for k in ['aL','bL','aR','bR']:
    v=np.array([r[k] for r in res]); keep=np.ones(96,bool)
    for _ in range(4):
        p=np.polyfit(ii[keep],v[keep],2); r=v-np.polyval(p,ii); s=np.median(np.abs(r[keep]))*1.5+1e-4; keep=np.abs(r)<3*s
    f=np.polyval(p,ii); print(k,'kept',keep.sum(),np.round(f[::19],3))
    for j in ii: sm[j][k]=float(f[j])
json.dump(sm,open('linii-smooth.json','w'))
