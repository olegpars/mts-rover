# плита сверху: средняя разница верхних 60 строк (854x480) против Q4, кадры 0-56
import sys, numpy as np
from PIL import Image
for t in sys.argv[1:]:
    v=[]
    for i in range(0,57,4):
        a=np.asarray(Image.open(f'fr_{t}/f{i+1:03d}.png').convert('L'))[:60].astype(float)
        b=np.asarray(Image.open(f'fr_Q4/f{i+1:03d}.png').convert('L'))[:60].astype(float)
        v.append(np.abs(a-b).mean())
    print(t,'плита: разница с Q4',round(np.mean(v),1),'макс',round(max(v),1))
