import sys, numpy as np
from PIL import Image
from scipy.ndimage import label, binary_dilation, distance_transform_edt
def one(n,i):
    a=np.asarray(Image.open(f'fr_{n}/f{i+1:03d}.png').convert('RGB')).astype(float)
    L=a.mean(2); y0,y1,x0,x1=150,290,330,560
    S=a[y0:y1,x0:x1]; l=L[y0:y1,x0:x1]
    beige=(S[...,0]>150)&(S[...,0]-S[...,2]>15)
    lab,k=label(beige)
    if k==0: return None
    sizes=np.bincount(lab.ravel())[1:]; best=None
    for j in np.argsort(-sizes)[:4]:
        ys,xs=np.nonzero(lab==j+1)
        if ys.mean()<120 and sizes[j]>40: best=j+1; break
    if best is None: return None
    m=lab==best; ys,xs=np.nonzero(m); w=xs.max()-xs.min()+1
    dist=distance_transform_edt(~m)
    lane=(l<95)  # тёмный асфальт
    ring=lane&(dist>2)&(dist<0.9*w)
    far=lane&(dist>1.6*w)&(dist<3.5*w)
    if ring.sum()<30 or far.sum()<30: return None
    return l[ring].mean()-l[far].mean(), w
for n in sys.argv[1:]:
    v=[one(n,i) for i in range(53,91)]; d=[x[0] for x in v if x]; ws=[x[1] for x in v if x]
    print(n,'кадров',len(d),'ореол mean %.1f max %.1f'%(np.mean(d),np.max(d)),'ширина ровера px %d-%d'%(min(ws),max(ws)))
