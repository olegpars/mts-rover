import sys, numpy as np
from PIL import Image
from scipy.ndimage import label, binary_closing
def rover(n,i):
    a=np.asarray(Image.open(f'fr_{n}/f{i+1:03d}.png').convert('RGB')).astype(int)
    y0,y1,x0,x1=140,330,300,480
    S=a[y0:y1,x0:x1]; r,g,b=S[...,0],S[...,1],S[...,2]
    m=(r>178)&(g>150)&(r-b>12)
    m=binary_closing(m,iterations=3)
    lab,k=label(m)
    if k==0: return None
    sz=np.bincount(lab.ravel())[1:]; j=sz.argmax()+1
    ys,xs=np.nonzero(lab==j)
    return (xs.max()-xs.min()+1, ys.max()-ys.min()+1, int(xs.mean())+x0, int(ys.mean())+y0, int(sz.max()))
for n in sys.argv[1:]:
    print(n,[ (i,rover(n,i)) for i in (53,72,90)])
