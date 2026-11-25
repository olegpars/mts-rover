import os, glob
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 34)
NAMES = {
    'T1': '1 - широкий пьедестал', 'T2': '2 - световой пояс', 'T3': '3 - телескоп',
    'T4': '4 - зеркальный раструб', 'T5': '5 - шампань, рифлёная', 'T6': '6 - красная линия',
}
fs = sorted(glob.glob('final/T*.png')) or sorted(glob.glob('out/T*.png'))


def sheet(name, crop, cell):
    W, H = cell
    n = len(fs)
    cols = 3
    rows = (n + cols - 1) // cols
    s = Image.new('RGB', (W * cols + 16 * (cols + 1), (H + 60) * rows + 16), 'white')
    d = ImageDraw.Draw(s)
    for i, f in enumerate(fs):
        im = Image.open(f).convert('RGB')
        if crop:
            w, h = im.size
            im = im.crop([int(c * k) for c, k in zip(crop, (w, h, w, h))])
        im = im.resize((W, H), Image.LANCZOS)
        x = 16 + (i % cols) * (W + 16)
        y = 12 + (i // cols) * (H + 60)
        d.text((x, y), NAMES[os.path.basename(f)[:2]], font=F, fill='black')
        s.paste(im, (x, y + 46))
    s.save(name, quality=92)
    print(name, s.size)


sheet('list-1-celikom.jpg', None, (1000, 560))
sheet('list-2-truba-krupno.jpg', (.62, .34, .90, .93), (660, 780))
