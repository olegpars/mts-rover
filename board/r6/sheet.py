# Контакт-лист: py -3.11 sheet.py out.jpg cols файл1 файл2 ...
import sys, os
from PIL import Image, ImageDraw, ImageFont
out, cols, fs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
W = 2400 // cols; H = int(W * 0.6)
rows = (len(fs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 30)), "white"); d = ImageDraw.Draw(sheet)
try: font = ImageFont.truetype("arial.ttf", 20)
except Exception: font = None
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB"); im.thumbnail((W - 8, H))
    x = (i % cols) * W; y = (i // cols) * (H + 30)
    sheet.paste(im, (x, y)); d.text((x + 4, y + H + 4), f"{i+1}. {os.path.basename(f)}", fill="black", font=font)
sheet.save(out, quality=85)
