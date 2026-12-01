# лист сравнения вариантов ровера в городе: ряды - ролики, столбцы - кадры 52/72/90, крупно x2
from PIL import Image, ImageDraw, ImageFont
import subprocess, sys
f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',20)
def g(p,n):
  b=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'select=eq(n\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
  return Image.frombytes('RGB',(1920,1080),b)
rows=[('r72 (было)','out/r72-gorod-fix-astra2-1080.mp4'),('Swap r73','out/r73-gorod-sd-swap-1080.mp4'),
      ('Swap -25% (plate4)','out/r73-gorod-sd-swap-plate4-1080.mp4'),('новый, как есть','out/r74-gorod-v1b-1080.mp4'),
      ('новый x0,6','out/r74-gorod-v1-k60-1080.mp4'),('новый x0,5','out/r74-gorod-v1-k50-1080.mp4')]
fr=[(52,1035,470),(72,1006,520),(90,975,570)]; R=110; Z=3; C=2*R*Z
W=Image.new('RGB',(220+3*C,len(rows)*C+34),(20,20,20)); d=ImageDraw.Draw(W)
for j,(n,_,_) in enumerate(fr): d.text((220+j*C+8,6),f'кадр {n}',font=f,fill=(255,230,0))
for i,(name,p) in enumerate(rows):
  d.text((8,34+i*C+C//2-12),name,font=f,fill=(255,255,255))
  for j,(n,cx,cy) in enumerate(fr):
    W.paste(g(p,n).crop((cx-R,cy-R,cx+R,cy+R)).resize((C,C),Image.LANCZOS),(220+j*C,34+i*C))
W.save(sys.argv[1],quality=90)
