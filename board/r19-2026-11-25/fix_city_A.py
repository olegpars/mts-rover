from PIL import Image, ImageDraw, ImageFilter
import numpy as np
A=Image.open('out/city-A-light.png').convert('RGB'); B=Image.open('out/city-B-red.png').convert('RGB')
a=np.asarray(A).astype(float); b=np.asarray(B).astype(float)
# тон дороги: подгон B к A по чистому асфальту рядом
ra=a[640:668,400:480].mean((0,1)); rb=b[640:668,400:480].mean((0,1)); print(ra,rb)
g=ra/rb
# асфальт подгоняем, шарик и крылья нет: вес по насыщенности
sat=b.max(2)-b.min(2)
w=np.clip((45-sat)/20,0,1)
w=np.asarray(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))).astype(float)/255
b2=b*(1+(g-1)*w[...,None])
m=Image.new('L',A.size,0); d=ImageDraw.Draw(m)
d.polygon([(470,575),(670,575),(670,640),(632,668),(598,690),(566,690),(548,684),(520,679),(485,678),(470,679)],fill=255)
m=m.filter(ImageFilter.GaussianBlur(2.5)); mm=np.asarray(m).astype(float)[...,None]/255
o=a*(1-mm)+np.clip(b2,0,255)*mm
# отражение ног дальней женщины: клон асфальта слева
m2=Image.new('L',A.size,0); ImageDraw.Draw(m2).rectangle([878,547,893,558],fill=255)
m2=m2.filter(ImageFilter.GaussianBlur(1.2)); m2=np.asarray(m2).astype(float)[...,None]/255
o=o*(1-m2)+np.roll(o,16,axis=1)*m2
O=Image.fromarray(np.clip(o,0,255).astype('uint8')); O.save('out/city-A2-light.png')
c1=O.crop((430,550,730,720)).resize((1200,680),3); c0=A.crop((430,550,730,720)).resize((1200,680),3)
c2=O.crop((850,480,930,570)).resize((600,675),3); c3=A.crop((850,480,930,570)).resize((600,675),3)
s=Image.new('RGB',(1800,1360)); s.paste(c0,(0,0)); s.paste(c1,(0,680)); s.paste(c3,(1200,0)); s.paste(c2,(1200,680)); s.save('acceptance/lead/A2.jpg')
