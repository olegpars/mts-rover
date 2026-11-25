from PIL import Image, ImageDraw, ImageFont
R = 'D:/AI_main/Artifacts/mts-rover/site/board/r19-2026-11-25/'
F = ImageFont.truetype('arial.ttf', 30); H = ImageFont.truetype('arialbd.ttf', 44)
def sheet(out, title, items, cols=2, w=960, h=540, cap=60, pad=24):
    rows = (len(items) + cols - 1) // cols
    s = Image.new('RGB', (cols*(w+pad)+pad, 90+rows*(h+cap+pad)), (20, 22, 28)); d = ImageDraw.Draw(s)
    d.text((pad, 24), title, font=H, fill='white')
    for i, (f, t) in enumerate(items):
        x = pad+(i % cols)*(w+pad); y = 90+(i//cols)*(h+cap+pad)
        s.paste(Image.open(f'{R}final/{f}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
        d.text((x, y+h+10), t, font=F, fill=(225, 225, 225))
    s.save(R+out, quality=90)
sheet('list-1-kvartira.jpg', 'Квартира: начало и шесть способов открыть стекло', [
 ('5-kv-0-nachalo','Начало: подарок поднимается снизу'),('5-kv-1-zakryto','Закрыто: подарок на месте'),
 ('5-kv-A','A · стекло целиком уходит вверх'),('5-kv-B','B · пополам, влево и вправо'),
 ('5-kv-C','C · пополам, вверх и вниз'),('5-kv-D','D · верх с надписью стоит, низ уходит вверх за него'),
 ('5-kv-E','E · стекло опускается до подставки'),('5-kv-F','F · стекло целиком уезжает вправо')])
sheet('list-2-gorod-vezd.jpg', 'Город и въезд', [
 ('3-gorod-A','Город A · графит со световой кромкой, как на въезде'),('3-gorod-B-krasnaya','Город B · тёмно-красная полоса'),
 ('4-vezd-a','Въезд a · шарик на прежнем месте'),('4-vezd-b','Въезд b · шарик снаружи, крупнее')])
sheet('list-3-logcentr.jpg', 'Логцентр и взлёт: шарики совпадают по отсекам', [
 ('1-logcentr','Шот 1 · красный шарик ещё в угловом отсеке'),('2-vzlet','Шот 2 · образец, он же взлетает')])
a=Image.open(R+'final/1-logcentr.png'); b=Image.open(R+'final/2-vzlet.png'); w,h=a.size
c=a.crop((0,int(h*.40),int(w*.43),int(h*.40)+int(w*.43*9/16))); b=b.crop((0,int(h*.30),int(w*.60),int(h*.30)+int(w*.60*9/16)))
s=Image.new('RGB',(960*2+72,700),(20,22,28)); d=ImageDraw.Draw(s); d.text((24,24),'Один и тот же лоток в двух шотах',font=H,fill='white')
for k,(im,t) in enumerate([(c,'Шот 1 · логцентр, до взлёта'),(b,'Шот 2 · взлёт, образец')]):
    s.paste(im.resize((960,540),Image.LANCZOS),(24+k*984,90)); d.text((24+k*984,640),t,font=F,fill=(225,225,225))
s.save(R+'list-4-shariki-krupno.jpg',quality=92)
