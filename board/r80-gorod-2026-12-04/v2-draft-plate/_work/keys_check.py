from PIL import Image, ImageDraw
KEYS = [(0, 1076, 356, 32), (32, 1055, 416, 38), (52, 1035, 460, 45), (72, 1006, 510, 52), (95, 964, 570, 62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b:
            t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
    return list(KEYS[-1][1:])
tiles=[]
for i in [0,16,32,48,64,80,95]:
    im=Image.open(f'src/f{i+1:03d}.png').convert('RGB')
    cx,cy,w=key(i)
    crop=im.crop((int(cx-150),int(cy-150),int(cx+150),int(cy+150))).resize((450,450))
    d=ImageDraw.Draw(crop); s=1.5
    d.rectangle(((150-w/2)*s,(150-w/2)*s,(150+w/2)*s,(150+w/2)*s),outline=(0,255,0))
    tiles.append(crop)
sheet=Image.new('RGB',(450*7,450))
for k,t in enumerate(tiles): sheet.paste(t,(450*k,0))
sheet.save('keys-check.jpg',quality=88)
