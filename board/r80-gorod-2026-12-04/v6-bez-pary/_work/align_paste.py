# совмещение правки модели с вырезкой (масштаб+сдвиг перебором и фазовой корреляцией) и вклейка по маске в оригинал 2720x1530
import sys, numpy as np
from PIL import Image, ImageFilter
CX0,CY0,CS=471,231,768
MASK=(330,315,445,450)   # пара в координатах вырезки
def g(a): return np.asarray(a.convert('L')).astype(float)
def pc(A,B):
    F=np.fft.fft2(A)*np.conj(np.fft.fft2(B)); c=np.fft.ifft2(F/(np.abs(F)+1e-6)).real
    dy,dx=np.unravel_index(np.argmax(c),c.shape); H,W=A.shape
    if dy>H//2: dy-=H
    if dx>W//2: dx-=W
    return dx,dy,c.max()
src=Image.open(sys.argv[1]).convert('RGB'); out=sys.argv[2]
orig=Image.open('start2-orig.png').convert('RGB'); crop=orig.crop((CX0,CY0,CX0+CS,CY0+CS))
O=g(crop); best=None
for s in np.arange(0.90,1.101,0.005):
    n=int(round(src.width*CS/src.width*s)); im=src.resize((n,n),Image.LANCZOS)
    # центральная часть, чтобы сравнение было одного размера
    if n>=CS: o=(n-CS)//2; T=im.crop((o,o,o+CS,o+CS)); off=o
    else: T=Image.new('RGB',(CS,CS)); o=(CS-n)//2; T.paste(im,(o,o)); off=-o
    dx,dy,v=pc(O,g(T))
    if best is None or v>best[0]: best=(v,s,dx,dy,n,off)
v,s,dx,dy,n,off=best; print('scale %.3f dx %d dy %d peak %.3f'%(s,dx,dy,v))
im=src.resize((n,n),Image.LANCZOS)
al=Image.new('RGB',(CS,CS)); al.paste(im,(dx-off,dy-off))
A=np.asarray(al).astype(float); C=np.asarray(crop).astype(float)
m=Image.new('L',(CS,CS),0); from PIL import ImageDraw
ImageDraw.Draw(m).rounded_rectangle(MASK,radius=25,fill=255); m=m.filter(ImageFilter.GaussianBlur(10))
M=np.asarray(m)[...,None]/255.
# поправка цвета по кольцу вокруг маски
ring=(np.asarray(m.filter(ImageFilter.MaxFilter(41)))>0)&(np.asarray(m)==0)
corr=C[ring].mean(0)-A[ring].mean(0); A=A+corr; print('color corr',corr.round(1))
R=(A*M+C*(1-M)).clip(0,255).astype(np.uint8)
res=orig.copy(); res.paste(Image.fromarray(R),(CX0,CY0)); res.save(out)
d=np.abs(np.asarray(res).astype(int)-np.asarray(orig).astype(int)).sum(2)
mm=np.zeros(d.shape,bool); mm[CY0:CY0+CS,CX0:CX0+CS]=np.asarray(m)>0
print('пикселей вне маски изменено:',int((d[~mm]>0).sum()),'в маске:',int((d[mm]>0).sum()))
