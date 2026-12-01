from PIL import Image, ImageDraw, ImageFont
import subprocess, numpy as np, sys
f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
def g(p,n):
  b=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'select=eq(n\,{n})','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
  return Image.frombytes('RGB',(1920,1080),b)
src=sys.argv[1]; out=sys.argv[2]
W=Image.new('RGB',(3*420,2*420+30),(20,20,20)); d=ImageDraw.Draw(W)
for k,n in enumerate([52,72,90]):
  im=g(src,n); cx,cy=[(1035,460),(1006,510),(980,550)][k]
  c=im.crop((cx-140,cy-140,cx+140,cy+140))
  W.paste(c.resize((420,420),Image.LANCZOS),(k*420,30))
  a=np.clip((np.asarray(c).astype(float)-55)*3.2,0,255).astype(np.uint8)
  W.paste(Image.fromarray(a).resize((420,420),Image.LANCZOS),(k*420,450))
  d.text((k*420+8,5),f'кадр {n} (x1,5; снизу контраст)',font=f,fill=(255,230,0))
W.save(out,quality=92)
