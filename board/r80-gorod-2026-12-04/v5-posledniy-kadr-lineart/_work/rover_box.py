# поверх рефов - ровер чистой капсулой по траектории KEYS (как болванка в блокинге); асфальт не трогаем
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b: t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
K=4
for i in range(96):
    cx,cy,w=key(i); bw,bh=1.08*w,1.12*w
    box=[(cx-bw/2)*K,(cy-0.57*w)*K,(cx+bw/2)*K,(cy+0.55*w)*K]
    for kind in ('la','bl'):
        im=Image.open(f'{kind}/f{i:03d}.png').convert('L')
        m=Image.new('L',(1920*K,1080*K),0); dm=ImageDraw.Draw(m)
        dm.rounded_rectangle(box,radius=0.3*w*K,fill=255)
        m=m.resize((1920,1080),Image.LANCZOS)
        if kind=='bl':
            top=Image.new('L',(1920,1080),240)
        else:
            o=Image.new('L',(1920*K,1080*K),0); do=ImageDraw.Draw(o)
            do.rounded_rectangle(box,radius=0.3*w*K,outline=255,width=int(3*K))
            vy=(cy-0.12*w)*K; do.line([(cx-0.4*w)*K,vy,(cx+0.4*w)*K,vy],fill=255,width=int(3*K))
            top=o.resize((1920,1080),Image.LANCZOS)
        # затираем всё под капсулой, рисуем капсулу
        a=np.asarray(im).astype(float); mm=np.asarray(m)/255.; t=np.asarray(top).astype(float)
        mm2=np.asarray(m.filter(ImageFilter.MaxFilter(5)))/255.
        out=a*(1-mm2)+t*mm2 if kind=='bl' else a*(1-mm2)+t*mm2
        Image.fromarray(out.clip(0,255).astype(np.uint8)).save(f'{kind}2/f{i:03d}.png')
print('ok')
