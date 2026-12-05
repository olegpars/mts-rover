# лист: эталон (финал 0-67) / драфт LC2 / драфт LC3; кадр драфта = кадр финала + 26. Запуск из _work (там et/ и dr2/)
import sys, subprocess, os
from PIL import Image, ImageDraw
D=sys.argv[1]; os.makedirs('lc4/dr4',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',D,'-vf','fps=24,scale=854:480','lc4/dr4/f%03d.png'],check=True)
n=len(os.listdir('lc4/dr4')); print('draft frames',n)
E=[0,8,16,20,21,26,34,42,50,58,67]
w,h=427,240
S=Image.new('RGB',(w*len(E),3*h+24),(20,20,20)); d=ImageDraw.Draw(S)
d.text((4,4),'top: etalon (final v8)   middle: draft LC2   bottom: draft LC4 (frame = etalon+26)',fill=(255,255,0))
for i,k in enumerate(E):
    S.paste(Image.open(f'et/f{k+1:03d}.png').resize((w,h)),(i*w,24))
    for j,dd in ((1,'dr2'),(2,'lc4/dr4')):
        m=len(os.listdir(dd)); dk=min(k+26,m-1)
        S.paste(Image.open(f'{dd}/f{dk+1:03d}.png').resize((w,h)),(i*w,24+j*h))
        d.rectangle([i*w,24+j*h,i*w+90,38+j*h],fill=(0,0,0)); d.text((i*w+3,25+j*h),f"{'LC2' if j==1 else 'LC4'} {dk}",fill=(0,255,255))
    d.rectangle([i*w,24,i*w+70,38],fill=(0,0,0)); d.text((i*w+3,25),f'et {k}',fill=(255,255,0))
S.save('../list-draft-LC4-vs-LC2-vs-etalon.jpg',quality=88)
print('ok')
