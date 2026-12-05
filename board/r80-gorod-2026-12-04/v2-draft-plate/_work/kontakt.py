import sys
from PIL import Image, ImageDraw, ImageFont
tags=sys.argv[2].split(','); fr=[int(x) for x in sys.argv[3].split(',')]; out=sys.argv[1]
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16); W,H=427,240
S=Image.new('RGB',(60+W*len(fr),H*len(tags)),(20,20,20)); d=ImageDraw.Draw(S)
for r,t in enumerate(tags):
    d.text((5,r*H+H//2),t,fill='white',font=font)
    for c,i in enumerate(fr):
        im=Image.open(f'fr_{t}/f{i+1:03d}.png').convert('RGB').resize((W,H)); S.paste(im,(60+c*W,r*H))
        d.text((60+c*W+4,r*H+2),str(i),fill='yellow',font=font)
S.save(out,quality=88)
