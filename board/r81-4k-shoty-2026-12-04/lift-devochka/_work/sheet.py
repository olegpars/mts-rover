import sys
from PIL import Image, ImageDraw, ImageFont
# usage: sheet.py out cols w idx1 idx2 ... (idx = frame of final, file f{idx-149:03d})
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); idx=[int(x) for x in sys.argv[4:]]
h=w*9//16; rows=(len(idx)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h),'black'); d=ImageDraw.Draw(S)
f=ImageFont.truetype('arial.ttf',max(14,w//16))
for k,i in enumerate(idx):
    im=Image.open(f'_work/et/f{i-149:03d}.png').resize((w,h)); x,y=(k%cols)*w,(k//cols)*h; S.paste(im,(x,y))
    d.rectangle([x,y,x+w//4,y+w//14],fill='black'); d.text((x+4,y+2),str(i),fill='yellow',font=f)
S.save(out,quality=88)
