# реф fast2: старый ровер заменён линиями с кадра j (сдвиг камеры по фазовой корреляции), новая капсула с лицом
import numpy as np, json
from PIL import Image, ImageDraw
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def lk(K,i):
    for (a,*va),(b,*vb) in zip(K,K[1:]):
        if a<=i<=b: t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
LINE=[(0,935,0.525),(48,937,0.60),(95,940,0.69)]
def xr(i,y): x7,s=lk(LINE,i); return x7-s*(y-700)
Y0=128; KW=0.14
la=[np.asarray(Image.open(f'la/f{i:03d}.png').convert('L')).astype(float) for i in range(96)]
def obox(i,pad=1.0):
    cx,cy,w=lk(KEYS,i); return [int(cx-0.66*w*pad),int(cy-0.75*w*pad),int(cx+0.66*w*pad),int(cy+0.72*w*pad)]
def shift(i,j):
    cx,cy,w=lk(KEYS,i); R=160
    x0,y0=int(cx-R),int(cy-R)
    def patch(k):
        p=la[k][y0:y0+2*R,x0:x0+2*R].copy()
        for kk in (i,j):
            b=obox(kk,1.3); p[max(0,b[1]-y0):max(0,b[3]-y0),max(0,b[0]-x0):max(0,b[2]-x0)]=0
        return p
    A=np.fft.fft2(patch(i)); B=np.fft.fft2(patch(j))
    c=np.fft.ifft2(A*np.conj(B)/(np.abs(A*np.conj(B))+1e-6)).real
    dy,dx=np.unravel_index(np.argmax(c),c.shape)
    if dy>R: dy-=2*R
    if dx>R: dx-=2*R
    return dx,dy   # кадр i в точке p = кадр j в точке p-(dx,dy)
# траектория
# X3: скорость по земле 0,7 от спорткара (спорткар = 1,42 старого ровера по ширине 97->300 px), конец ширина 78 (~0,87 ровера start2)
W0=35.9; W95=78; Z0=KW/W0; Z95=KW/W95; v=(Z0-Z95)/95
traj=[]
for i in range(96):
    Z=Z0-v*i; cy=Y0+1/Z; w=KW*(cy-Y0); cx=xr(i,cy)-w; traj.append((i,round(cx,1),round(cy,1),round(w,1)))
json.dump(traj,open('traj-fast3.json','w'))
K=4; log=[]
for i in range(96):
    im=la[i].copy()
    b=obox(i,1.3); log.append(i)
    yy,xx=np.mgrid[b[1]:b[3],b[0]:b[2]]
    ocx,ocy,ow=lk(KEYS,i)
    ell=(((xx-ocx)/(0.82*ow))**4+((yy-(ocy-0.01*ow))/(0.82*ow))**4)<=1
    # скольжение к точке схода полосы: линии вдоль полосы (кромка, кусты) переходят сами в себя
    VPx=xr(i,Y0); f=(ocy-2.0*ow-Y0)/(ocy-Y0)
    sx=np.clip(np.round(VPx+(xx-VPx)*f).astype(int),0,1919); sy=np.clip(np.round(Y0+(yy-Y0)*f).astype(int),0,1079)
    src=la[i][sy,sx]
    def linex(y):
        # начало белого прогона, ближайшее к расчётной линии xr (не тело ровера левее)
        x0=int(xr(i,y)); row=(la[i][y,x0-40:x0+40]>128).astype(int)
        st=np.where(np.diff(np.r_[0,row])==1)[0]
        return x0-40+st[np.argmin(abs(st-40))] if len(st) else x0
    # правая белая линия полосы: реальная левая граница белого прогона у xr в каждой строке
    cut=np.zeros(yy.shape[0])
    for r,y in enumerate(range(b[1],b[3])):
        cut[r]=linex(y)
    LX={y:linex(y) for y in np.unique(sy)}
    slx=np.vectorize(LX.get)(sy)
    src=np.where((sx>slx-8)|(xx>cut[:,None]-0.55*ow),0,src)
    m=ell&(xx<cut[:,None]-3)
    sub=im[b[1]:b[3],b[0]:b[2]]; sub[m]=src[m]; im[b[1]:b[3],b[0]:b[2]]=sub
    _,cx,cy,w=traj[i]; bw=1.08*w
    box=[(cx-bw/2)*K,(cy-0.57*w)*K,(cx+bw/2)*K,(cy+0.55*w)*K]
    m=Image.new('L',(1920*K,1080*K),0); ImageDraw.Draw(m).rounded_rectangle(box,radius=0.3*w*K,fill=255)
    o=Image.new('L',(1920*K,1080*K),0); do=ImageDraw.Draw(o)
    do.rounded_rectangle(box,radius=0.3*w*K,outline=255,width=int(3*K))
    # лицо: полоса визора (заливка) с двумя огнями-прорезями, колёса снизу
    vb=[(cx-0.4*w)*K,(cy-0.25*w)*K,(cx+0.4*w)*K,(cy-0.02*w)*K]
    do.rounded_rectangle(vb,radius=0.08*w*K,fill=255)
    for sx in (-0.25,0.25):
        do.rectangle([(cx+sx*w-0.1*w)*K,(cy-0.15*w)*K,(cx+sx*w+0.1*w)*K,(cy-0.11*w)*K],fill=0)
    mm=np.asarray(m.resize((1920,1080),Image.LANCZOS))/255.; oo=np.asarray(o.resize((1920,1080),Image.LANCZOS)).astype(float)
    out=im*(1-mm)+oo*mm
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(f'la5/f{i:03d}.png')
print(traj[0],traj[48],traj[95]); print('Z-path ratio %.2f'%((Z0-Z95)/(1/228-1/442)))

