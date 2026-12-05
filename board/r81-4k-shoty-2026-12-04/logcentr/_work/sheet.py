import sys
from PIL import Image, ImageDraw
# sheet.py out.jpg cols w label_prefix path1:idx path2:idx ...
out=sys.argv[1]; cols=int(sys.argv[2]); w=int(sys.argv[3]); items=sys.argv[4:]
ims=[]
for it in items:
    p,lab=it.rsplit('|',1)
    im=Image.open(p).convert('RGB'); h=int(im.height*w/im.width); im=im.resize((w,h))
    d=ImageDraw.Draw(im); d.rectangle([0,0,len(lab)*8+8,16],fill=(0,0,0)); d.text((4,2),lab,fill=(255,255,0))
    ims.append(im)
h=ims[0].height; rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h),(40,40,40))
for i,im in enumerate(ims): S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out,quality=88)
