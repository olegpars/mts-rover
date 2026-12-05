# дальний ровер плана 2 крупнее: ровер из ответа Gemini (вырез 4K R), маска по разнице с исходником, масштаб от низа колёс
# krupnee.py orig4k gemini R(x0,y0,x1,y1) zona(x0,y0,x1,y1 где искать ровера) anchor(x,y) scale blur out
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
o = Image.open(sys.argv[1]).convert('RGB'); R = [int(v) for v in sys.argv[3].split(',')]; Z = [int(v) for v in sys.argv[4].split(',')]
AX, AY = [int(v) for v in sys.argv[5].split(',')]; K = float(sys.argv[6]); B = float(sys.argv[7]); OUT = sys.argv[8]
g = Image.open(sys.argv[2]).convert('RGB').resize((R[2] - R[0], R[3] - R[1]), Image.LANCZOS)
full = o.copy(); full.paste(g, (R[0], R[1]))
A = np.asarray(full, float); O = np.asarray(o, float)
d = nd.gaussian_filter(np.abs(A - O).sum(2), 2)
m = np.zeros(d.shape, bool); zz = np.s_[Z[1]:Z[3], Z[0]:Z[2]]; m[zz] = d[zz] > 30
m = nd.binary_fill_holes(nd.binary_closing(m, iterations=6))
lab, n = nd.label(m); m = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)
m = nd.binary_dilation(m, iterations=6)
ys, xs = np.where(m); print('rover box', xs.min(), ys.min(), xs.max(), ys.max())
# масштаб вокруг якоря: новая точка p' = A + K (p - A)
W, H = o.size
def sc(im):
    return im.transform((W, H), Image.AFFINE, (1 / K, 0, AX - AX / K, 0, 1 / K, AY - AY / K), Image.BICUBIC)
gs = sc(full.filter(ImageFilter.GaussianBlur(B)))
ms = np.asarray(sc(Image.fromarray((m * 255).astype(np.uint8))), float) / 255
ms = nd.gaussian_filter(ms, 5)
res = O * (1 - ms[..., None]) + np.asarray(gs, float) * ms[..., None]
Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(OUT, quality=95)
ys, xs = np.where(ms > .5); print('scaled box', xs.min(), ys.min(), xs.max(), ys.max())
