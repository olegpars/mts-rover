"""Центры двух светящихся линий полосы по строкам кропа. python lines.py <img> -> json {y: [xl, xr]}"""
import sys, json
import numpy as np
from PIL import Image

a = np.asarray(Image.open(sys.argv[1]).convert('RGB'), float)
L = a.mean(2)
warm = (a[..., 0] > 200) & (L > 190) & (a[..., 0] - a[..., 2] > 15)
out = {}
for y in range(0, a.shape[0], 5):
    xs = np.where(warm[y])[0]
    if len(xs) == 0:
        continue
    # кластеры
    groups = np.split(xs, np.where(np.diff(xs) > 25)[0] + 1)
    cs = [float((L[y, g] * g).sum() / L[y, g].sum()) for g in groups if len(g) >= 3]
    out[y] = cs
json.dump(out, open(sys.argv[2], 'w'))
