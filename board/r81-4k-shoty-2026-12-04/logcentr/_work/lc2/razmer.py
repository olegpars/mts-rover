# лист размеров мелких роверов: финал (et, 960x540) против драфта (dr2, 854x480), кадр драфта = кадр финала + 26
# рамка ровера - из track.json (G1 1920x1080, кадры G1 = кадры финала + 26); масштаб драфт/финал - многомасштабная NCC по градиенту
import sys, json, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
T = json.load(open('track.json'))
DR = sys.argv[1]  # папка кадров драфта 24 к/с, f%03d.png
OUT = sys.argv[2]
G = [26, 32, 38, 44]
def grad(a):
    a = nd.gaussian_filter(a, 1.0)
    return np.hypot(nd.sobel(a, 0), nd.sobel(a, 1))
def ncc(a, b):
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / (np.sqrt((a * a).sum() * (b * b).sum()) + 1e-6))
def best_scale(tpl, win):
    best = (-1, 1.0, 0, 0)
    for s in np.arange(0.6, 1.61, 0.05):
        th, tw = int(round(tpl.shape[0] * s)), int(round(tpl.shape[1] * s))
        if th < 6 or tw < 6 or th > win.shape[0] or tw > win.shape[1]: continue
        t = np.asarray(Image.fromarray(tpl).resize((tw, th), Image.BILINEAR))
        for y in range(0, win.shape[0] - th + 1, 1):
            for x in range(0, win.shape[1] - tw + 1, 1):
                c = ncc(t, win[y:y + th, x:x + tw])
                if c > best[0]: best = (c, s, x, y)
    return best
rows = []; res = {}
CW = 200
for g in G:
    e = Image.open(f'et/f{g - 26 + 1:03d}.png').convert('RGB')
    d = Image.open(f'{DR}/f{g + 1:03d}.png').convert('RGB')
    row = []
    for name in sorted(T):
        b = T[name].get(str(g))
        if not b: continue
        x0, y0, x1, y1 = b[:4]
        w, h = x1 - x0, y1 - y0
        m = 0.6
        box = (x0 - m * w, y0 - m * h, x1 + m * w, y1 + m * h)
        se, sd = 960 / 1920, 854 / 1920
        ce = e.crop(tuple(v * se for v in box)); cd = d.crop(tuple(v * sd for v in box))
        res.setdefault(name, {})[g] = {'final_box_px_1920': [round(w), round(h)]}
        pair = Image.new('RGB', (2 * CW, CW + 16), (25, 25, 25))
        for j, (cr, sc) in enumerate(((ce, se), (cd, sd))):
            im = cr.resize((CW, int(CW * cr.height / cr.width)))
            dd = ImageDraw.Draw(im); k = CW / cr.width
            cx, cy = (m * w + w / 2) * sc * k, (m * h + h / 2) * sc * k
            for f, col in ((1.0, (255, 255, 0)),) + (((0.85, (0, 255, 0)), (1.15, (0, 255, 0))) if j else ()):
                dd.rectangle([cx - f * w / 2 * sc * k, cy - f * h / 2 * sc * k, cx + f * w / 2 * sc * k, cy + f * h / 2 * sc * k], outline=col)
            pair.paste(im, (j * CW, 16))
        dd = ImageDraw.Draw(pair)
        dd.text((3, 2), f'{name} final {g - 26} | draft {g}', fill=(0, 255, 255))
        row.append(pair)
    rows.append(row)
W = max(len(r) for r in rows) * 2 * CW + 10 * max(len(r) for r in rows)
H = sum(max(p.height for p in r) for r in rows) + 30
S = Image.new('RGB', (W, H), (10, 10, 10)); D = ImageDraw.Draw(S)
D.text((4, 6), 'rovers size: left = final v8, right = draft LC2; yellow box = final rover size (same place on both); green on draft = -15% / +15%', fill=(255, 255, 0))
y = 30
for r in rows:
    x = 0
    for p in r: S.paste(p, (x, y)); x += p.width + 10
    y += max(p.height for p in r)
S.save(OUT, quality=90)
json.dump(res, open(OUT.rsplit('.', 1)[0] + '.json', 'w'), indent=1)
print('ok', OUT)
