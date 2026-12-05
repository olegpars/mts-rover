import sys
from PIL import Image, ImageDraw, ImageFont
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
out=sys.argv[1]; a=int(sys.argv[2]); rows=sys.argv[3:]; fr=list(range(a,a+12))
box=(360,150,540,290); Z=1.6; cw,ch=int(180*Z),int(140*Z)
W=Image.new('RGB',(50+cw*6,25+ch*2*len(rows)+10*len(rows)),(20,20,20)); d=ImageDraw.Draw(W)
y=0
for n in rows:
    for h in range(2):
        d.text((5,25+y+ch//2),n,fill='white',font=font)
        for c in range(6):
            i=fr[h*6+c]; W.paste(Image.open(f'fr_{n}/f{i+1:03d}.png').crop(box).resize((cw,ch),Image.LANCZOS),(50+c*cw,25+y))
            d.text((50+c*cw+4,25+y+2),str(i),fill='yellow',font=font)
        y+=ch
    y+=10
W.save(out,quality=90)
