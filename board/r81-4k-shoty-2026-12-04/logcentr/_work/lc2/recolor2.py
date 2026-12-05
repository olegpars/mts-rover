import numpy as np, colorsys
from PIL import Image
from scipy import ndimage as nd
im=np.asarray(Image.open('et4k-1.png').convert('RGB')).astype(float)/255
r,g,b=im[...,0],im[...,1],im[...,2]; mx=im.max(2); mn=im.min(2); d=mx-mn+1e-6
s=(mx-mn)/(mx+1e-6)
h=np.select([mx==r,mx==g],[(60*(g-b)/d)%360,60*(b-r)/d+120],60*(r-g)/d+240)
m=((h<16)|(h>338))&(s>0.075)&(s<0.25)&(mx>0.3)
m[:, 2300:]=False          # hero rover and right side untouched
m[:700,:]=False            # racks area
m=nd.binary_opening(m,iterations=1); m=nd.binary_closing(m,iterations=4); m=nd.binary_fill_holes(m)
lab,n=nd.label(m); objs=nd.find_objects(lab); keep=np.zeros(n+1,bool)
info=[]
for i,sl in enumerate(objs):
    a=(lab[sl]==i+1).sum(); hh=sl[0].stop-sl[0].start; ww=sl[1].stop-sl[1].start
    if a>=250 and 0.35<hh/ww<1.6: keep[i+1]=True; info.append((sl[1].start,sl[0].start,ww,hh,int(a)))
m=keep[lab]
L=(0.299*r+0.587*g+0.114*b)
out=im.copy()
sm=nd.gaussian_filter(m.astype(float),1.0)[...,None]
white=(np.clip(0.50+0.55*L,0,0.96)[...,None]*np.array([1.0,0.997,0.99]))
out=out*(1-sm)+white*sm
lab,n=nd.label(m)
for i,sl in enumerate(nd.find_objects(lab)):
    cm=lab==i+1; ys=np.nonzero(cm[sl])[0]; y0=sl[0].start; hh=sl[0].stop-y0
    yc=y0+int(hh*0.62); th=max(3,int(hh*0.05))
    band=np.zeros_like(cm); band[yc:yc+th]=True; band&=nd.binary_erosion(cm,iterations=3)
    bs=nd.gaussian_filter(band.astype(float),0.9)[...,None]
    out=out*(1-0.85*bs)+np.array([0.15,0.15,0.16])*0.85*bs
print(len(info),info)
o=Image.fromarray((out*255).clip(0,255).astype(np.uint8))
o.save('../ref-vid-obshiy-LC2-4k.png'); o.save('../ref-vid-obshiy-LC2-4k.jpg',quality=92)
mm=(im*255).astype(np.uint8).copy(); mm[m]=[255,0,0]; Image.fromarray(mm).crop((0,700,2400,2160)).resize((1200,730)).save('lc2/mask.jpg')
