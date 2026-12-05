# лист: эталон сверху, драфт снизу, 10 кадров по одинаковому времени. usage: sravn.py draft.mp4 out.jpg
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont
dr,out=sys.argv[1],sys.argv[2]
os.makedirs('_work/dr',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',dr,'-vf','fps=24','_work/dr/f%03d.png'],check=True)
n=len(os.listdir('_work/dr'))
FR=[150,160,168,172,186,202,206,222,255,300]
W,H=384,216; S=Image.new('RGB',(W*10,H*2+30),'black'); d=ImageDraw.Draw(S); f=ImageFont.truetype('arial.ttf',20)
for k,i in enumerate(FR):
    S.paste(Image.open(f'_work/et/f{i-149:03d}.png').convert('RGB').resize((W,H)),(k*W,30))
    j=min(n,i-150+1); S.paste(Image.open(f'_work/dr/f{j:03d}.png').convert('RGB').resize((W,H)),(k*W,30+H))
    d.text((k*W+6,4),f'{i}  {(i-150)/24:.2f} s',fill='yellow',font=f)
S.save(out,quality=88); print(out,'кадров драфта',n)
