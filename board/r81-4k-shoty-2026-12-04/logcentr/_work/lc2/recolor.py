import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
T=json.load(open('track.json'))
im=np.asarray(Image.open('et4k-1.png').convert('RGB')).astype(float)/255
r,g,b=im[...,0],im[...,1],im[...,2]; mx=im.max(2); mn=im.min(2); s=(mx-mn)/(mx+1e-6)
h=np.where(mx==r,60*((g-b)/(mx-mn+1e-6)),999)
hm=(h>5)&(h<22)&(s>0.06)&(s<0.42)&(mx>0.22)
out=im.copy(); L=0.299*r+0.587*g+0.114*b
for name,tr in T.items():
    x0,y0,x1,y1=[v*2 for v in tr['26'][:4]]; w,hh=x1-x0,y1-y0
    x0-=int(w*.08);x1+=int(w*.08);y0-=int(hh*.1);y1+=int(hh*.05)
    m=np.zeros(hm.shape,bool); m[y0:y1,x0:x1]=hm[y0:y1,x0:x1]
    m=nd.binary_closing(m,iterations=3); m=nd.binary_fill_holes(m)
    lab,n=nd.label(m)
    if n>1:
        sz=nd.sum(m,lab,range(1,n+1)); m=lab==(np.argmax(sz)+1)
    ys,xs=np.nonzero(m); yt,yb=ys.min(),ys.max()
    sm=nd.gaussian_filter(m.astype(float),1.2)[...,None]
    Ln=L[...,None]
    white=np.clip(Ln*1.25+0.18,0,0.97)*np.array([1.0,0.995,0.985])
    # keep red tail lights: pixels with strong red saturation stay
    red=((h<5)|(h>340))&(s>0.45); keep=red[...,None]
    new=np.where(keep,im,white)
    out=out*(1-sm)+new*sm
    # thin dark stripe along the side
    yc=int(yt+(yb-yt)*0.60); th=max(2,int((yb-yt)*0.045))
    band=np.zeros_like(m); band[yc:yc+th]=m[yc:yc+th]
    band=nd.binary_erosion(m,iterations=2)&band
    bs=nd.gaussian_filter(band.astype(float),0.8)[...,None]
    out=out*(1-bs*0.85)+np.array([0.16,0.16,0.17])*bs*0.85
    print(name,(x0,y0,x1,y1),m.sum())
Image.fromarray((out*255).clip(0,255).astype(np.uint8)).save('../ref-vid-obshiy-LC2-4k.png')
Image.fromarray((out*255).clip(0,255).astype(np.uint8)).save('../ref-vid-obshiy-LC2-4k.jpg',quality=92)
