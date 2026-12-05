import numpy as np, subprocess, sys
from PIL import Image, ImageDraw
ks=[26,36,46,47,63,80,93]
raw=subprocess.run(['ffmpeg','-v','error','-i','ref-lineart-G1-raw-97k.mp4','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,1080,1920)
print('frames',len(fr))
diffs=[np.abs(fr[i].astype(int)-np.asarray(Image.open(f'la/f{i:03d}.png')).astype(int)).mean() for i in range(97)]
print('mean abs diff mp4 vs la/ max',max(diffs))
W=640;H=360
sheet=Image.new('RGB',(W*2,H*len(ks)),'black');d=ImageDraw.Draw(sheet)
for r,k in enumerate(ks):
    g=Image.open(f'g1/f{k+1:03d}.png').convert('RGB').resize((W,H))
    l=Image.fromarray(fr[k]).convert('RGB').resize((W,H))
    sheet.paste(g,(0,r*H));sheet.paste(l,(W,r*H))
    d.text((5,r*H+5),f'G1 k{k}',fill=(255,255,0));d.text((W+5,r*H+5),f'LA raw k{k}',fill=(255,255,0))
sheet.save('../list-ref-lineart-LC2-chistyi.jpg',quality=85)
