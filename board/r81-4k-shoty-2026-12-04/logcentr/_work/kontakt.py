# контактный лист раскадровки: 10 кадров G1 (исправленных) по порядку, 3 колонки, план 1 / склейка / план 2
from PIL import Image, ImageDraw, ImageFont
import textwrap
fnt=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22); fb=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',24)
S1=[(0,'High wide view over the white logistics hall; camera glides forward and descends. Hero rover waits, roof open, at conveyor end (right).'),
   (12,'Same-size rovers drive in the aisles between conveyors; robot arms move boxes.'),
   (24,'Camera keeps gliding and descending; boxes ride the rollers.'),
   (36,'Camera closer to the hero rover; rovers keep driving.'),
   (46,'End of shot 1.')]
S2=[(47,'Shot 2: low floor-level camera. Ornament tray blurred front-left; hero rover from behind, roof open; arm holds the cream gift.'),
   (58,'Arm brings the gift down into the open compartment.'),
   (68,'Gift rests on the bottom; gripper opens and rises away.'),
   (82,'Metal roof closes; two red rear light strips light up.'),
   (94,'Roof shut, red lights on. One more rover far right, with its roof.')]
w,h=600,338; cap=78; pad=10; hb=44; C=3
def rows(n): return (n+C-1)//C
Hh=hb+rows(5)*(h+cap+pad)+hb+rows(5)*(h+cap+pad)+pad
S=Image.new('RGB',(C*w+(C+1)*pad,Hh),(245,245,245)); d=ImageDraw.Draw(S)
y=0; n=0
for title,P,col in (('SHOT 1  (00.00-01.92 s) - order of events only',S1,(0,0,0)),('HARD CUT at 01.96 s  ->  SHOT 2  (01.96-04.00 s)',S2,(200,0,0))):
    d.rectangle([0,y,S.width,y+hb-6],fill=(230,230,230) if col==(0,0,0) else (255,225,225)); d.text((pad,y+8),title,font=fb,fill=col); y+=hb
    for i,(k,t) in enumerate(P):
        n+=1; r,c=i//C,i%C; x=pad+c*(w+pad); yy=y+r*(h+cap+pad)
        S.paste(Image.open(f'g1fix/f{k:03d}.png').convert('RGB').resize((w,h)),(x,yy))
        d.rectangle([x,yy,x+160,yy+30],fill=(0,0,0)); d.text((x+6,yy+3),f'{n}  {k/24:05.2f}s',font=fb,fill=(255,255,255))
        for j,line in enumerate(textwrap.wrap(t,55)[:3]): d.text((x+4,yy+h+4+j*24),line,font=fnt,fill=(0,0,0))
    y+=rows(len(P))*(h+cap+pad)
S.save('../kontakt-list-raskadrovka.jpg',quality=90); print(S.size, S.size[0]/S.size[1])
