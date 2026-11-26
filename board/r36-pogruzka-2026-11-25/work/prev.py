from PIL import Image,ImageDraw
W=Image.new('RGB',(1910,1400))
for i in range(4):
  c=Image.open(f'out/pogruzka-{i+1}.png').crop((800,0,1500,520)).resize((942,700),3)
  ImageDraw.Draw(c).text((8,8),str(i+1),fill='red');W.paste(c,((i%2)*960,(i//2)*700))
W.save('work/n6.png')
