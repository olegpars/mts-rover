# два рефа движения из vhod-gorod-1080-96k: (a) лайн-арт - белые контуры на чёрном; (b) блокинг - серые объёмы (размытие + постеризация)
import numpy as np, os
from PIL import Image
from scipy import ndimage as nd
SRC='D:/AI_main/Artifacts/mts-rover/site/board/r80-gorod-2026-12-04/v2-draft-plate/_work/src'
os.makedirs('la',exist_ok=True); os.makedirs('bl',exist_ok=True)
for i in range(96):
    g=np.asarray(Image.open(f'{SRC}/f{i+1:03d}.png').convert('L')).astype(float)
    # (a) лайн-арт
    s=nd.gaussian_filter(g,2.2)
    mag=np.hypot(nd.sobel(s,0),nd.sobel(s,1))
    hi=mag>70; lo=mag>32
    lab,n=nd.label(lo); keep=np.zeros(n+1,bool); keep[np.unique(lab[hi])]=True; keep[0]=False
    e=keep[lab]
    lab,n=nd.label(e); sz=nd.sum(e,lab,range(1,n+1)); big=np.zeros(n+1,bool); big[1:]=sz>=110; e=big[lab]
    e=nd.binary_dilation(e,iterations=1)
    a=nd.gaussian_filter(e.astype(float)*255,0.7)
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'la/f{i:03d}.png')
    # (b) блокинг
    b=nd.median_filter(g[::2,::2],size=5); b=nd.gaussian_filter(b,2.2)
    lv=np.array([30,75,120,170,225]); q=lv[np.clip(np.digitize(b,[55,98,145,198]),0,4)]
    q=nd.median_filter(q,size=5).astype(np.uint8)
    Image.fromarray(q).resize((1920,1080),Image.NEAREST).filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(1.2)).save(f'bl/f{i:03d}.png')
print('ok')
