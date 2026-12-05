# вклейка правки Gemini в исходный 4K только в заданном прямоугольнике, с мягким краем
# patch.py orig4k.jpg gemini.jpg region(x0,y0,x1,y1 - что покрывает картинка Gemini в 4K) mask(x0,y0,x1,y1 в 4K) feather out.jpg [blur_sigma - размыть кусок Gemini под расфокус фона]
import sys, numpy as np
from PIL import Image, ImageFilter
o = Image.open(sys.argv[1]).convert('RGB')
g = Image.open(sys.argv[2]).convert('RGB')
R = [int(v) for v in sys.argv[3].split(',')]
M = [int(v) for v in sys.argv[4].split(',')]
F = int(sys.argv[5]); out = sys.argv[6]
g = g.resize((R[2] - R[0], R[3] - R[1]), Image.LANCZOS)
if len(sys.argv) > 7: g = g.filter(ImageFilter.GaussianBlur(float(sys.argv[7])))
# сдвиг Gemini относительно исходника: фазовая корреляция по серому, вне маски не важно - берём всю область
a = np.asarray(o.crop(R).convert('L'), float); b = np.asarray(g.convert('L'), float)
A = np.fft.fft2(a - a.mean()); B = np.fft.fft2(b - b.mean())
c = np.fft.ifft2(A * np.conj(B) / (np.abs(A * np.conj(B)) + 1e-9)).real
dy, dx = np.unravel_index(c.argmax(), c.shape)
if dy > c.shape[0] // 2: dy -= c.shape[0]
if dx > c.shape[1] // 2: dx -= c.shape[1]
print('shift gemini->orig dx,dy', dx, dy)
full = o.copy(); full.paste(g, (R[0] + dx, R[1] + dy))
m = Image.new('L', o.size, 0); m.paste(255, (M[0] + F, M[1] + F, M[2] - F, M[3] - F))
m = m.filter(ImageFilter.GaussianBlur(F / 2))
res = Image.composite(full, o, m)
res.save(out, quality=95)
d = np.abs(np.asarray(full.crop(R), float) - np.asarray(o.crop(R), float)).mean()
print('mean diff gemini vs orig in region', round(d, 2))
