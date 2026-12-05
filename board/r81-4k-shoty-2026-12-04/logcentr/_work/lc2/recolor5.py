import numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.asarray(Image.open('et4k-1.png').convert('RGB')).astype(float)/255
r,g,b=im[...,0],im[...,1],im[...,2]; mx=im.max(2); mn=im.min(2); d=mx-mn+1e-6
s=(mx-mn)/(mx+1e-6)
h=np.select([mx==r,mx==g],[(60*(g-b)/d)%360,60*(b-r)/d+120],60*(r-g)/d+240)
L=0.299*r+0.587*g+0.114*b
B=[(568,1058,92,58),(1434,1088,108,69),(612,1217,130,95),(907,1330,165,139),(1348,1743,264,226),(320,820,90,60),(395,868,90,67),(440,930,105,70)]
H,W=L.shape; yy,xx=np.mgrid[0:H,0:W]
ell=np.zeros((H,W))
for x,y,w,hh in B:
    cx,cy=x+w/2,y+hh/2; ax,ay=w*0.58,hh*0.60
    e=1-np.clip(((xx-cx)/ax)**2+((yy-cy)/ay)**2,0,1.4)/1.0
    ell=np.maximum(ell,np.clip(e*4,0,1))
hue=((h<30)|(h>325)).astype(float)
red=(((h<8)|(h>340))&(s>0.38)).astype(float)
wsat=np.clip((s-0.045)/0.06,0,1)
w=nd.gaussian_filter(ell*hue*wsat*(1-red)*(mx>0.18),1.5)
w=np.clip(w*1.3,0,1)
white=np.clip(0.48+0.58*L,0,0.95)[...,None]*np.array([1,0.997,0.99])
out=im*(1-w[...,None])+white*w[...,None]
for x,y,ww,hh in B:
    yc=y+int(hh*0.74); th=max(3,int(hh*0.045))
    band=np.zeros((H,W)); band[yc:yc+th,x+int(ww*.08):x+int(ww*.92)]=1
    band*= (w>0.6)
    band=nd.gaussian_filter(band,0.9)[...,None]
    out=out*(1-0.8*band)+np.array([0.16,0.16,0.17])*0.8*band
o=Image.fromarray((out*255).clip(0,255).astype(np.uint8))
o.save('../ref-vid-obshiy-LC2-4k.png'); o.save('../ref-vid-obshiy-LC2-4k.jpg',quality=92)
a=o.crop((850,1300,1100,1500)).resize((500,400));b2=o.crop((1300,1700,1650,2000)).resize((467,400));c=Image.new('RGB',(967,400));c.paste(a,(0,0));c.paste(b2,(500,0));c.save('lc2/rec-zoom.png')
o.crop((250,780,1700,2100)).save('lc2/rec-crop.png')
