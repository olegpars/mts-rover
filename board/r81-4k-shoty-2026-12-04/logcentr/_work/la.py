# лайн-арт G1 по рецепту refy.py (Собель + гистерезис, мелочь <110 px убрана)
import numpy as np, os
from PIL import Image
from scipy import ndimage as nd
os.makedirs('la',exist_ok=True)
for i in range(97):
    g=np.asarray(Image.open(f'g1/f{i+1:03d}.png').convert('L')).astype(float)
    s=nd.gaussian_filter(g,2.2)
    mag=np.hypot(nd.sobel(s,0),nd.sobel(s,1))
    hi=mag>70; lo=mag>32
    lab,n=nd.label(lo); keep=np.zeros(n+1,bool); keep[np.unique(lab[hi])]=True; keep[0]=False
    e=keep[lab]
    lab,n=nd.label(e); sz=nd.sum(e,lab,range(1,n+1)); big=np.zeros(n+1,bool); big[1:]=sz>=110; e=big[lab]
    e=nd.binary_dilation(e,iterations=1)
    a=nd.gaussian_filter(e.astype(float)*255,0.7)
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'la/f{i:03d}.png')
print('ok')
