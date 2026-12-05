# NCC-трек мелких роверов плана 1 (G1 k0-46) от опорного кадра 26 в обе стороны; размер - по цветовой маске
import numpy as np, json
from PIL import Image
from numpy.lib.stride_tricks import sliding_window_view as swv
from rmask import mask
S=2
G=[np.asarray(Image.open(f'g1/f{k+1:03d}.png').convert('L').resize((960,540))).astype(float) for k in range(47)]
R={'R1':(672,872,802,995),'R2':(452,679,534,745),'R3':(303,611,367,660),'R4':(283,530,331,563),'R5':(227,468,253,490),'R6':(204,446,227,458)}
def ncc(img,t,cx,cy,rad):
    th,tw=t.shape; x0=int(round(cx-tw/2))-rad; y0=int(round(cy-th/2))-rad
    x0=max(0,x0); y0=max(0,y0)
    win=img[y0:y0+th+2*rad, x0:x0+tw+2*rad]
    if win.shape[0]<th or win.shape[1]<tw: return None
    W=swv(win,(th,tw)); tm=t-t.mean(); tn=np.sqrt((tm**2).sum())+1e-6
    Wm=W-W.mean(axis=(2,3),keepdims=True)
    sc=(Wm*tm).sum(axis=(2,3))/(np.sqrt((Wm**2).sum(axis=(2,3)))*tn+1e-6)
    iy,ix=np.unravel_index(sc.argmax(),sc.shape)
    return x0+ix+tw/2, y0+iy+th/2, sc.max()
out={}
masks={}
for name,(x0,y0,x1,y1) in R.items():
    tr={26:[x0,y0,x1,y1,1.0]}
    for step in (1,-1):
        cx,cy=(x0+x1)/2/S,(y0+y1)/2/S; w,h=(x1-x0)/S,(y1-y0)/S
        k=26
        while 0<=k+step<=46:
            ty=int(round(cy-h/2)); tx=int(round(cx-w/2)); t=G[k][ty:ty+int(round(h)), tx:tx+int(round(w))]
            dx=cx-(tx+t.shape[1]/2); dy=cy-(ty+t.shape[0]/2)
            r=ncc(G[k+step],t,cx,cy,14)
            if r is None: break
            cx,cy,sc=r; cx+=dx; cy+=dy
            if sc<0.45: break
            k+=step
            # размер по маске: компонента, содержащая центр
            if k not in masks: masks[k]=mask(k)[1]
            best=None
            for o in masks[k]:
                if o[0]<=cx*S<=o[2] and o[1]<=cy*S<=o[3]:
                    ww,hh=(o[2]-o[0])/S,(o[3]-o[1])/S
                    if 0.6*w<ww<1.6*w and 0.6*h<hh<1.6*h: best=(ww,hh)
            if best: w,h=0.7*w+0.3*best[0],0.7*h+0.3*best[1]
            tr[k]=[round((cx-w/2)*S),round((cy-h/2)*S),round((cx+w/2)*S),round((cy+h/2)*S),round(float(sc),2)]
    out[name]={str(k):tr[k] for k in sorted(tr)}
    print(name,min(tr),max(tr),tr[min(tr)],tr[max(tr)])
json.dump(out,open('track.json','w'),indent=0)
