from PIL import Image, ImageDraw, ImageFont
import sys
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b: t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
    return list(KEYS[-1][1:])
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18); T=260
rows=[[0,16,32,48,64,80,95],list(range(84,96))]
out=sys.argv[1]
H=T*3; S=Image.new('RGB',(T*12,H),(20,20,20)); d=ImageDraw.Draw(S)
for c,i in enumerate(rows[0][:6]+[95]):
    cx,cy,w=key(i); box=(int(cx-1.6*w),int(cy-1.6*w),int(cx+1.6*w),int(cy+1.6*w))
    S.paste(Image.open(f'src/f{i+1:03d}.png').convert('RGB').crop(box).resize((T,T)),(c*T,0))
    S.paste(Image.open(f'bolv/f{i:03d}.png').convert('RGB').crop(box).resize((T,T)),(c*T,T))
    d.text((c*T+4,2),f'исх {i}',fill='yellow',font=font); d.text((c*T+4,T+2),f'болв {i}',fill='yellow',font=font)
# 12 кадров подряд в фиксированном окне (дрожь видна относительно кустов)
cx,cy,w=key(90)
box=(int(cx-90),int(cy-90),int(cx+90),int(cy+90))
for c,i in enumerate(rows[1]):
    S.paste(Image.open(f'bolv/f{i:03d}.png').convert('RGB').crop(box).resize((T,T)),(c*T,2*T)); d.text((c*T+4,2*T+2),str(i),fill='yellow',font=font)
S.save(out,quality=90)
