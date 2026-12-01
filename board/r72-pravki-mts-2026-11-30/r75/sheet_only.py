# лист: было x0,6 (сверху) и новая вклейка (снизу) по кадрам --only; python r75/sheet_only.py PREFIX OUT.jpg 0,12,...
import sys, io, subprocess
from PIL import Image, ImageDraw
KEYS=[(0,1076,356),(32,1055,416),(52,1035,460),(72,1006,510),(95,964,570)]
def key(i):
    for (a,xa,ya),(b,xb,yb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b: t=(i-a)/(b-a); return xa+t*(xb-xa), ya+t*(yb-ya)
pre, out = sys.argv[1], sys.argv[2]; idx=[int(v) for v in sys.argv[3].split(',')]; W=260; R=70
s=Image.new('RGB',(W*len(idx),W*2)); d=ImageDraw.Draw(s)
for k,i in enumerate(idx):
    x,y=key(i); box=(int(x-R),int(y-R),int(x+R),int(y+R))
    n=Image.open(f'{pre}.f{i}.png').convert('RGB').crop(box).resize((W,W),Image.LANCZOS)
    o=subprocess.run(['ffmpeg','-v','error','-i','out/r74-gorod-v1-k60-1080.mp4','-vf',f'select=eq(n\\,{i})','-vframes','1','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    ob=Image.open(io.BytesIO(o)).convert('RGB').crop(box).resize((W,W),Image.LANCZOS)
    s.paste(ob,(k*W,0)); s.paste(n,(k*W,W)); d.text((k*W+4,4),f'{i} x0,6 было',fill='yellow'); d.text((k*W+4,W+4),f'{i} новый',fill='yellow')
s.save(out,quality=90)
