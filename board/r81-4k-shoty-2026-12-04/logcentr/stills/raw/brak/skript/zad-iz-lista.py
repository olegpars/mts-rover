# вклейка заднего ракурса ровера с листа (rover-ZAD-iz-lista.jpg, левый вид) на место дальнего ровера плана 2
# zad-iz-lista.py orig4k.jpg x_left y_bottom width blur_sigma tone(shampan|belyi) out.jpg
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
o = np.asarray(Image.open(sys.argv[1]).convert('RGB'), float)
XL, YB, W, S = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); TONE = sys.argv[6]; OUT = sys.argv[7]
s = np.asarray(Image.open('rover-ZAD-iz-lista.jpg').convert('RGB'), float)[:, :440]
bg = np.array([210, 210, 212.])
m = np.abs(s - bg).sum(2) > 24
m = nd.binary_opening(m, iterations=1); m = nd.binary_fill_holes(nd.binary_closing(m, iterations=3))
lab, n = nd.label(m); m = lab == (np.bincount(lab.ravel())[1:].argmax() + 1)
# серый фон листа между колёсами (нижняя треть) - не ровер
near = np.abs(s - bg).sum(2) <= 24; low = np.zeros_like(m); low[int(m.nonzero()[0].max() * .7):] = True; m &= ~(near & low)
ys, xs = np.where(m); s = s[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; m = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
H = int(round(W * s.shape[0] / s.shape[1]))
s = np.asarray(Image.fromarray(s.astype(np.uint8)).resize((W, H), Image.LANCZOS), float)
m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS), float) / 255
# тон кузова: светлые не-чёрные пиксели ровера подгоняем к среднему кузова исходного ровера
body = (m > .9) & (s.mean(2) > 120)
if TONE == 'shampan':
    ref = o[1000:1110, 3650:3800].reshape(-1, 3); ref = ref[ref.mean(1) > 110].mean(0)
    s[body] = s[body] * (ref / s[body].mean(0))
else:  # белый матовый: обесцветить и поднять
    g = s[body].mean(1, keepdims=True); s[body] = np.clip(g * (205 / g.mean()) + np.array([2, 2, 4]), 0, 255)
y0, x0 = YB - H, XL
out = o.copy()
# лёгкая контактная тень под ровером
sh = np.zeros(o.shape[:2]); sh[YB - 6:YB + 4, x0 + 6:x0 + W - 6] = 1; sh = nd.gaussian_filter(sh, 8)
out *= (1 - .35 * sh)[..., None]
# вырезаем кусок под ровером, кладём ровера, размываем кусок, кладём по размытой маске
pad = int(4 * S) + 4
cy0, cx0 = y0 - pad, x0 - pad; cy1, cx1 = YB + pad, min(x0 + W + pad, o.shape[1] + W)
lay = np.zeros((cy1 - cy0, (x0 + W + pad) - cx0, 3)); lm = np.zeros(lay.shape[:2])
lay[pad:pad + H, pad:pad + W] = s; lm[pad:pad + H, pad:pad + W] = m
lay = np.stack([nd.gaussian_filter(lay[..., c] * lm, S) for c in range(3)], 2)
lmb = nd.gaussian_filter(lm, S); lay = lay / np.maximum(lmb, 1e-3)[..., None]
w = min(lay.shape[1], o.shape[1] - cx0)
reg = out[cy0:cy1, cx0:cx0 + w]
out[cy0:cy1, cx0:cx0 + w] = reg * (1 - lmb[:, :w, None]) + lay[:, :w] * lmb[:, :w, None]
Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(OUT, quality=95)
print('rover', W, 'x', H, 'top', y0, 'mask px', int(m.sum()))
