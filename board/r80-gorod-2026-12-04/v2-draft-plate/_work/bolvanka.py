# реф «с болванкой»: спрайт ровера (вид спереди с листа) поверх старого ровера по KEYS; асфальт не трогаем
import numpy as np, os, sys, json
from PIL import Image, ImageFilter
from scipy import ndimage as nd
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def key(i):
    for (a,*va),(b,*vb) in zip(KEYS,KEYS[1:]):
        if a<=i<=b: t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
    return list(KEYS[-1][1:])
SW=float(sys.argv[1]) if len(sys.argv)>1 else 1.33   # ширина спрайта в w
BOT=float(sys.argv[2]) if len(sys.argv)>2 else 0.56; BLUR=0.55
# спрайт без серой тени листа
L=np.asarray(Image.open('D:/AI_main/Artifacts/mts-rover/site/board/r79-palcy-2026-12-03/v13-draft-kamera/rover-list.png').convert('RGB')).astype(float)
c=L[30:440,600:1060]; bg=np.array([210,209,211])
lum=c.mean(2); chroma=c.max(2)-c.min(2)
m=(np.abs(c-bg).sum(2)>18)&~((chroma<14)&(lum>110))
m=nd.binary_opening(m,iterations=2); lab,n=nd.label(m); s=nd.sum(m,lab,range(1,n+1)); m=lab==(np.argmax(s)+1); m=nd.binary_fill_holes(m)
m=m&~((chroma<16)&(lum>70)&(np.arange(m.shape[0])[:,None]>0.8*np.nonzero(m)[0].max()))
ys,xs=np.nonzero(m); c=c[ys.min():ys.max()+1,xs.min():xs.max()+1]; m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
a=nd.gaussian_filter(m.astype(float),0.8)
SPR=Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype(np.uint8),'RGBA'); SPR.save('sprite-front.png')
ar=SPR.height/SPR.width
os.makedirs('bolv',exist_ok=True); log=[]
for i in range(96):
    src=Image.open(f'src/f{i+1:03d}.png').convert('RGB'); A=np.asarray(src).astype(float)
    cx,cy,w=key(i); old=A[int(cy-0.45*w):int(cy+0.15*w),int(cx-0.38*w):int(cx+0.38*w)]  # тело старого ровера
    sw=SW*w; sh=sw*ar; X0=cx+0.04*w-sw/2; Y1=cy+BOT*w; Y0=Y1-sh
    # рендер в 4x и уменьшение - субпиксельная точность без дрожи
    k=4; big=SPR.resize((max(1,round(sw*k)),max(1,round(sh*k))),Image.LANCZOS)
    ox,oy=int(np.floor(X0)),int(np.floor(Y0)); fx,fy=X0-ox,Y0-oy
    can=Image.new('RGBA',((int(sw)+6)*k,(int(sh)+6)*k),(0,0,0,0)); can.paste(big,(round(fx*k),round(fy*k)))
    sm=can.resize((int(sw)+6,int(sh)+6),Image.LANCZOS).filter(ImageFilter.GaussianBlur(BLUR+max(0,(60-i)/60)*0.8))
    S=np.asarray(sm).astype(float); rgb=S[...,:3]; al=S[...,3:]/255
    # тон: средний цвет тела спрайта -> средний цвет старого ровера (поканально), низкочастотно
    msk=(al[...,0]>0.9); msk[int(msk.shape[0]*0.65):]=False
    o=old.reshape(-1,3); ol=o.mean(1); o=o[ol>np.percentile(ol,40)]
    sp=rgb[msk]; spl=sp.mean(1); sp=sp[spl>np.percentile(spl,40)]
    g=np.median(o,0)/np.maximum(np.median(sp,0),1)
    mu_s,sd_s=sp.mean(0),sp.std(0)+1; mu_o,sd_o=o.mean(0),o.std(0)+1
    rgb=(rgb-mu_s)*np.minimum(sd_o/sd_s,1.3)+mu_o
    # тень: мягкий эллипс под колёсами
    H,W=A.shape[:2]; Y,Xg=np.mgrid[0:H,0:W]
    sh_e=((Xg-cx)/(0.62*sw))**2+((Y-(Y1-0.02*w))/(0.13*w))**2
    shadow=np.clip(1-sh_e,0,1)**1.5*0.45
    B=A*(1-shadow[...,None])
    hh,ww=rgb.shape[:2]; sl=(slice(oy,oy+hh),slice(ox,ox+ww))
    B[sl]=B[sl]*(1-al)+rgb*al
    Image.fromarray(B.clip(0,255).astype(np.uint8)).save(f'bolv/f{i:03d}.png')
    log.append([i,round(cx,1),round(Y1,1),round(sw,1),[round(x,2) for x in g]])
json.dump({'SW':SW,'BOT':BOT,'BLUR':BLUR,'log':log},open('bolv-log.json','w'))
print('ok',SW,log[0],log[95])
