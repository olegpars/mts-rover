# python listy.py P1=draft-P1-xxx.mp4 ... : листы приёмки
import sys, subprocess, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
SRC='D:/AI_main/Artifacts/mts-rover/site/board/r79-palcy-2026-12-03/v6-rover/vhod-gorod-1080-96k.mp4'
UP='_work/up-magnific-1360.jpg'
def frames(path,w=854,h=480):
    p=subprocess.run(['ffmpeg','-v','error','-i',path,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=len(p)//(w*h*3); return [Image.fromarray(np.frombuffer(p[i*w*h*3:(i+1)*w*h*3],np.uint8).reshape(h,w,3)) for i in range(n)]
items=[a.split('=',1) for a in sys.argv[1:]]
rows=[('исходный шот',frames(SRC))]+[(k,frames(v)) for k,v in items]
for k,fr in rows: print(k,len(fr))
TW,TH=427,240
def sheet(idx,name):
    S=Image.new('RGB',(110+TW*len(idx),TH*len(rows)+20),'white'); d=ImageDraw.Draw(S)
    for c,i in enumerate(idx): d.text((110+TW*c+4,4),f'кадр {i}',fill='black',font=F)
    for r,(k,fr) in enumerate(rows):
        d.text((4,20+TH*r+TH//2),k,fill='black',font=F)
        for c,i in enumerate(idx):
            S.paste(fr[min(i,len(fr)-1)].resize((TW,TH)),(110+TW*c,20+TH*r))
    S.save(name,quality=88)
sheet([0,32,64,96],'list-draft-plate.jpg')
sheet([0,16,32,48,64,80,96],'_work/list-7kadrov.jpg')
# последние кадры рядом с up-magnific
up=Image.open(UP).resize((640,360))
S=Image.new('RGB',(640*2,(360+20)*len(items)),'white'); d=ImageDraw.Draw(S)
for r,(k,fr) in enumerate(rows[1:]):
    S.paste(up,(0,20+380*r)); S.paste(fr[-1].resize((640,360)),(640,20+380*r))
    d.text((4,4+380*r),'up-magnific (образец)',fill='black',font=F); d.text((644,4+380*r),f'{k}: последний кадр ({len(fr)-1})',fill='black',font=F)
S.save('list-posledniy-vs-magnific.jpg',quality=88)
# 12 кадров подряд крупно в окне 53-90 (кадры 60-71) - нижняя левая четверть, где ровер
for k,fr in rows[1:]:
    T=Image.new('RGB',(320*6,180*2))
    for j,i in enumerate(range(60,72)):
        t=fr[min(i,len(fr)-1)].crop((150,240,534,456)).resize((320,180)); T.paste(t,(320*(j%6),180*(j//6)))
    T.save(f'_work/mercanie-60-71-{k}.jpg',quality=88)
