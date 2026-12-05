# лист: исходник / v2 / v3 в зоне ровера, кадры 0..95 через 8; плюс "дыхание": средняя яркость в эллипсе минус кольцо, по кадрам
import numpy as np, sys, json
from PIL import Image, ImageDraw, ImageFont
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
rows=[('исходник',lambda i:f'src/f{i+1:03d}.png'),('v1',lambda i:f'patched/f{i:03d}.png'),('v2',lambda i:f'patched2/f{i:03d}.png'),('v3',lambda i:f'patched3/f{i:03d}.png')]
fr=list(range(0,96,8)); C=240; font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
W=Image.new('RGB',(90+C*len(fr),C*len(rows)),(20,20,20)); d=ImageDraw.Draw(W)
stat={}
for r,(n,f) in enumerate(rows):
    d.text((5,r*C+C//2),n,fill='white',font=font); st=[]
    for c,i in enumerate(fr):
        cx,cy,w=key(i); im=Image.open(f(i)).convert('RGB')
        W.paste(im.crop((int(cx-120),int(cy-120),int(cx+120),int(cy+120))),(90+c*C,r*C))
    for i in range(96):
        cx,cy,w=key(i); a=np.asarray(Image.open(f(i)).convert('L')).astype(float)
        Y,X=np.mgrid[0:1080,0:1920]; e=((X-cx)/(0.85*w))**2+((Y-cy-0.08*w)/(0.78*w))**2
        ins=(e<0.8)&(a<110); ring=(e>1.6)&(e<3)&(a<110)
        st.append(round(a[ins].mean()-a[ring].mean(),1))
    stat[n]=st
for c,i in enumerate(fr): d.text((90+c*C+5,3),str(i),fill='yellow',font=font)
W.save('zaplatka3-check.jpg',quality=88)
for n,st in stat.items(): print(n,'mean',round(np.mean(st),1),'std',round(np.std(st),1),'diffstep',round(np.mean(np.abs(np.diff(st))),1))
