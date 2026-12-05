# Исправленный лайн-арт G1: (1) мелкие роверы плана 1 увеличены по перспективе (F=1.9, якорь - низ по центру);
# (2) плоский ровер без крыши на дальнем плане плана 2 закрыт контуром главного ровера с крышей (G1 k96, вид сзади).
import numpy as np, json, os
from PIL import Image
from numpy.lib.stride_tricks import sliding_window_view as swv
F=1.9
os.makedirs('la_fix',exist_ok=True)
T=json.load(open('track.json'))
def paste(dst,patch,x0,y0):
    H,W=dst.shape; h,w=patch.shape
    xa,ya=max(0,x0),max(0,y0); xb,yb=min(W,x0+w),min(H,y0+h)
    if xa>=xb or ya>=yb: return
    dst[ya:yb,xa:xb]=patch[ya-y0:yb-y0, xa-x0:xb-x0]
# --- трек ровера плана 2 (NCC по серому 1/2), опора k63
G=lambda k: np.asarray(Image.open(f'g1/f{k+1:03d}.png').convert('L').resize((960,540))).astype(float)
def ncc(img,t,x0,y0,rad):
    th,tw=t.shape; win=img[y0-rad:y0+th+rad, x0-rad:x0+tw+rad]
    W=swv(win,(th,tw)); tm=t-t.mean(); Wm=W-W.mean(axis=(2,3),keepdims=True)
    sc=(Wm*tm).sum(axis=(2,3))/(np.sqrt((Wm**2).sum(axis=(2,3)))*np.sqrt((tm**2).sum())+1e-6)
    iy,ix=np.unravel_index(sc.argmax(),sc.shape); return x0-rad+ix, y0-rad+iy, sc.max()
b0=(1705,495,1855,578); w2,h2=(b0[2]-b0[0])//2,(b0[3]-b0[1])//2
bg={63:(b0[0]//2,b0[1]//2)}
for step,end in ((1,96),(-1,47)):
    x,y=bg[63]; k=63
    while k!=end:
        img=G(k); t=img[y:y+h2, x:x+min(w2,959-x)]
        nk=k+step; rad=10
        if x+t.shape[1]+rad>=960: t=t[:, :max(10,960-x-rad-1)]
        nx,ny,sc=ncc(G(nk),t,x,y,rad)
        if sc<0.5: nx,ny=x,y   # потеря (размытие фокуса) - держим место
        bg[nk]=(int(nx),int(ny)); x,y=nx,ny; k=nk
json.dump({k:[v[0]*2,v[1]*2,v[0]*2+w2*2,v[1]*2+h2*2] for k,v in sorted(bg.items())},open('track-bg.json','w'))
la96=np.asarray(Image.open('la/f096.png')).astype(np.uint8)
sprite_src=la96[330:872, 790:1240]          # главный ровер сзади, крыша закрыта
for k in range(97):
    a=np.asarray(Image.open(f'la/f{k:03d}.png')).copy()
    if k<=46:
        items=[(n,tr[str(k)]) for n,tr in T.items() if str(k) in tr]
        items.sort(key=lambda it: it[1][3])   # дальние первыми
        for n,b in items:
            x0,y0,x1,y1=b[0]-4,b[1]-4,b[2]+4,b[3]+3
            patch=Image.fromarray(a[y0:y1,x0:x1]) if False else Image.fromarray(np.asarray(Image.open(f'la/f{k:03d}.png'))[y0:y1,x0:x1])
            w,h=x1-x0,y1-y0; W,H=int(w*F),int(h*F)
            p=np.asarray(patch.resize((W,H),Image.LANCZOS))
            p=np.where(p>110,255,0).astype(np.uint8)   # толщина линии как у остальных
            from scipy import ndimage as nd
            p=(nd.gaussian_filter(nd.binary_erosion(p>0,iterations=1).astype(float)*255,0.7)).clip(0,255).astype(np.uint8) if W>60 else p
            cx=(x0+x1)//2; paste(a,p,cx-W//2,y1-H)
    else:
        x0,y0,x1,y1=[int(v) for v in json.load(open('track-bg.json'))[str(k)]] if False else [int(v) for v in [bg[k][0]*2,bg[k][1]*2,bg[k][0]*2+w2*2,bg[k][1]*2+h2*2]]
        W=int((x1-x0)*1.04); H=int(W*sprite_src.shape[0]/sprite_src.shape[1])
        sp=np.asarray(Image.fromarray(sprite_src).resize((W,H),Image.LANCZOS))
        cx=(x0+x1)//2; paste(a,sp,cx-W//2,y1+4-H)
    Image.fromarray(a).save(f'la_fix/f{k:03d}.png')
print('ok', {k:bg[k] for k in (47,55,63,80,96)})
