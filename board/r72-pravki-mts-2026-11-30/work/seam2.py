import numpy as np, glob
from PIL import Image
def L(p): return np.asarray(Image.open(p).convert('L'),dtype=np.float32)
S=sorted(glob.glob('s/*.png')); E=sorted(glob.glob('e/*.png'))
print('solomka diffs 87..96:',[round(float(np.abs(L(S[i])-L(S[i-1])).mean()),1) for i in range(87,97)])
print('extend diffs 1..10:',[round(float(np.abs(L(E[i])-L(E[i-1])).mean()),1) for i in range(1,11)])
last=L(S[-1])
print('last vs extend 0..12:',[round(float(np.abs(last-L(E[i])).mean()),1) for i in range(13)])
e0=L(E[0])
print('e0 vs solomka 84..96:',[(i,round(float(np.abs(e0-L(S[i])).mean()),1)) for i in range(84,97)])
H,W=last.shape; best=None
im=Image.fromarray(last.astype(np.uint8))
for s in np.arange(1.00,1.14,0.01):
  nw,nh=int(round(W*s)),int(round(H*s)); im2=im.resize((nw,nh),Image.BICUBIC)
  for dx in range(-30,31,2):
    for dy in range(-30,31,2):
      x0=(nw-W)//2-dx; y0=(nh-H)//2-dy
      if x0<0 or y0<0 or x0+W>nw or y0+H>nh: continue
      c=np.asarray(im2.crop((x0,y0,x0+W,y0+H)),dtype=np.float32)
      d=np.abs(c[40:-40,60:-60]-e0[40:-40,60:-60]).mean()
      if best is None or d<best[0]: best=(round(float(d),2),round(float(s),2),dx,dy)
print('best warp last->e0 (diff,scale,dx,dy):',best)
