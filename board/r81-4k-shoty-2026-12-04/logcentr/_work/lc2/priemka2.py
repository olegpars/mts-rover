# лист draft vs etalon: эталон (финал 0-67) сверху, драфт снизу; кадр драфта = кадр финала + 26 (окно G1 26-93)
import sys, subprocess, os
from PIL import Image, ImageDraw
D=sys.argv[1]; os.makedirs('dr2',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',D,'-vf','fps=24,scale=854:480','dr2/f%03d.png'],check=True)
n=len(os.listdir('dr2')); print('draft frames',n)
E=[0,8,16,20,21,26,34,42,50,58,67]
w,h=427,240
S=Image.new('RGB',(w*len(E),2*h+24),(20,20,20)); d=ImageDraw.Draw(S)
d.text((4,4),f'top: etalon (final v8, frames 0-67)   bottom: draft LC2 (frame = etalon+26, G1 timing)   draft 60 fps resampled to 24 fps: {n} frames',fill=(255,255,0))
for i,k in enumerate(E):
    S.paste(Image.open(f'et/f{k+1:03d}.png').resize((w,h)),(i*w,24)); dk=min(k+26,n-1)
    S.paste(Image.open(f'dr2/f{dk+1:03d}.png').resize((w,h)),(i*w,24+h))
    d.rectangle([i*w,24,i*w+70,38],fill=(0,0,0)); d.text((i*w+3,25),f'et {k}',fill=(255,255,0))
    d.rectangle([i*w,24+h,i*w+70,38+h],fill=(0,0,0)); d.text((i*w+3,25+h),f'dr {dk}',fill=(0,255,255))
S.save('../list-draft-LC2-vs-etalon.jpg',quality=88)
