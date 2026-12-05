import sys
from PIL import Image
B=(1440+380,1990+255,1440+1180,1990+855)
fs=sys.argv[2:]
for mode in ['c','n']:
  ims=[]
  for f in fs:
    c=Image.open(f).crop(B)
    if mode=='c': c=c.convert('L').point(lambda v: max(0,min(255,(v-30)*4)))
    ims.append(c.convert('RGB').resize((600,450)))
  s=Image.new('RGB',(1800,900));[s.paste(im,((i%3)*600,(i//3)*450)) for i,im in enumerate(ims)];s.save(sys.argv[1]+'-'+mode+'.jpg',quality=88)
