from PIL import Image, ImageDraw, ImageFont
K=[(150,'Shot 1. Closed frosted doors, text "ВАМ ДОСТАВКА" glows'),
   (158,'Girl runs in from the left toward the niche'),
   (165,'Text still glowing, doors closed'),
   (170,'Text has faded out. Doors still closed'),
   (174,'Only now the doors start sliding apart'),
   (186,'Doors open: box on gold pedestal, she reaches'),
   (202,'She lifts the box off the pedestal'),
   (205,'CUT. Shot 2: close-up, lid with bow flies off'),
   (222,'Lid gone. Red crinkle paper inside, she smiles'),
   (255,'She looks into the box. Camera starts rising'),
   (280,'Camera cranes up, she sinks out of frame'),
   (320,'Camera ends on the window and snowy city')]
W,H,C=768,432,64; cols=4
S=Image.new('RGB',(cols*W,3*(H+C)),'white'); d=ImageDraw.Draw(S)
f=ImageFont.truetype('arialbd.ttf',22); f2=ImageFont.truetype('arial.ttf',22)
for k,(i,t) in enumerate(K):
    x,y=(k%cols)*W,(k//cols)*(H+C)
    src=f'_work/et/f{i-149:03d}.png' if i<=204 else f'_work/b2/f{i-204:03d}.png'
    S.paste(Image.open(src).convert('RGB').resize((W,H),Image.LANCZOS),(x,y))
    d.rectangle([x,y+H,x+W-1,y+H+C-1],fill='white',outline='black')
    d.text((x+8,y+H+4),f'{k+1}  {(i-150)/24:.2f} s',fill='black',font=f)
    d.text((x+8,y+H+32),t,fill='black',font=f2)
    d.line([(x+W-1,y),(x+W-1,y+H)],fill='white',width=2)
S.save('kontakt-list-150-335.jpg',quality=92); print(S.size)
