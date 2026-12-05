import numpy as np
from PIL import Image
from scipy import ndimage as nd
def mask(k):
    im=np.asarray(Image.open(f'g1/f{k+1:03d}.png').convert('RGB')).astype(float)/255
    r,g,b=im[...,0],im[...,1],im[...,2]
    mx=im.max(2); mn=im.min(2); s=(mx-mn)/(mx+1e-6)
    # hue for r max
    h=np.where(mx==r, 60*((g-b)/(mx-mn+1e-6)), 999)
    m=(h>6)&(h<20.5)&(s>0.08)&(s<0.45)&(mx>0.25)
    m=nd.binary_opening(m,iterations=1); m=nd.binary_closing(m,iterations=3); m=nd.binary_fill_holes(m)
    lab,n=nd.label(m)
    objs=[]
    for i,sl in enumerate(nd.find_objects(lab)):
        area=(lab[sl]==i+1).sum()
        if area<150: continue
        y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop
        objs.append((x0,y0,x1,y1,int(area)))
    return m,objs
if __name__=='__main__':
    import sys
    from PIL import ImageDraw
    for k in map(int,sys.argv[1:]):
        m,objs=mask(k)
        im=Image.open(f'g1/f{k+1:03d}.png').convert('RGB'); d=ImageDraw.Draw(im)
        for o in objs:
            d.rectangle(o[:4],outline=(255,0,0),width=2); d.text((o[0],o[1]-12),f'{o[2]-o[0]}x{o[3]-o[1]}',fill=(255,0,0))
        print(k,[o for o in objs])
        im.save(f'tmp-mask-k{k}.jpg',quality=80)
