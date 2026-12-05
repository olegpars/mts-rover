# Фейд надписи «ВАМ ДОСТАВКА» на кадрах финала 162-165 (src = финал-148) в 10 бит.
# Слой надписи = кадр 162 минус его же стекло, залитое под буквами (нормированная свёртка по чистому стеклу вокруг).
# Кадр k: фон под буквами = заливка из самого кадра k (его стекло вокруг букв), + alpha_k x слой, сдвинутый по ходу камеры.
# Возвращает дельты (10 бит, float) по плоскостям Y,U,V для ROI; вне маски дельта = 0.
import numpy as np, cv2
W,H=3840,2160; YS=W*H; CS=YS//4
X0,X1,Y0,Y1=1150,2450,250,950          # ROI (чётные, для хромы /2)
REF=162; ALPHA={162:0.8,163:0.6,164:0.4,165:0.2}
V=(-1.7,-1.1)                            # скорость надписи, px/кадр (фазовая корреляция 158-163)
def planes(fr):
    y=fr[:YS].reshape(H,W)[Y0:Y1,X0:X1].astype(np.float32)
    u=fr[YS:YS+CS].reshape(H//2,W//2)[Y0//2:Y1//2,X0//2:X1//2].astype(np.float32)
    v=fr[YS+CS:].reshape(H//2,W//2)[Y0//2:Y1//2,X0//2:X1//2].astype(np.float32)
    return [y,u,v]
def shift(img,dx,dy,border=cv2.BORDER_REFLECT):
    M=np.float32([[1,0,dx],[0,1,dy]])
    return cv2.warpAffine(img,M,(img.shape[1],img.shape[0]),flags=cv2.INTER_CUBIC,borderMode=border)
def fill(img,hole,sig):
    # нормированная свёртка: заливка дырки по чистому стеклу вокруг (несколько масштабов)
    w=(hole<0.5).astype(np.float32)
    # один масштаб достаточно, если den>0.2; иначе крупнее
    num=[cv2.GaussianBlur(img*w,(0,0),s) for s in (sig,sig*2,sig*4)]
    den=[cv2.GaussianBlur(w,(0,0),s) for s in (sig,sig*2,sig*4)]
    est=num[2]/np.maximum(den[2],1e-6)
    for n,d in zip(num[1::-1],den[1::-1]):
        e=n/np.maximum(d,1e-6); k=np.clip((d-0.1)/0.3,0,1); est=k*e+(1-k)*est
    return np.where(w>0,img,est)
BOX=(200,1110,180,515)   # x0,x1,y0,y1 в ROI: только строки надписи (бант подарка ниже, с y=547)
def boxmask(shape):
    b=np.zeros(shape,np.uint8); b[BOX[2]:BOX[3],BOX[0]:BOX[1]]=1; return b
def letters(y,hole0=None):
    # грубая маска букв: ярче локального фона
    bg=cv2.GaussianBlur(y,(0,0),40) if hole0 is None else fill(y,hole0,12)
    r=cv2.GaussianBlur(y-bg,(0,0),1.5)
    return (r>12).astype(np.uint8)*boxmask(y.shape), bg
def make(frames):  # frames: dict финал->сырой кадр uint16
    P={k:planes(frames[k]) for k in frames}
    ky=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))
    # ref: маска букв в два прохода
    m0,_=letters(P[REF][0]); m0=cv2.dilate(m0,ky)
    m1,_=letters(P[REF][0],m0); m1=cv2.dilate(m1,ky)
    hole_ref=m1.astype(np.float32)
    out={}
    for k in sorted(ALPHA):
        dx,dy=(k-REF)*V[0],(k-REF)*V[1]
        hs=shift(hole_ref,dx,dy,cv2.BORDER_CONSTANT)
        # обрывки букв самого кадра k (для 164-165) тоже в дырку
        mk,_=letters(P[k][0],(hs>0.3).astype(np.float32)); mk=cv2.dilate(mk,ky)
        hole=np.maximum((hs>0.3).astype(np.float32),mk.astype(np.float32))
        hole=cv2.dilate(hole,ky)                         # запас
        soft=np.clip(cv2.GaussianBlur(hole,(0,0),4)*1.6,0,1)  # мягкий край, внутри = 1
        deltas=[]
        for c in range(3):
            sc=1 if c==0 else 2
            Fr=P[REF][c]; Fk=P[k][c]
            hr=hole_ref if c==0 else cv2.resize(hole_ref,(Fr.shape[1],Fr.shape[0]),interpolation=cv2.INTER_AREA)
            hr=(hr>0.01).astype(np.float32)
            T=Fr-fill(Fr,hr,12/sc)                       # слой надписи в ref
            Tk=shift(T,dx/sc,dy/sc,cv2.BORDER_CONSTANT)
            hk=hole if c==0 else (cv2.resize(hole,(Fk.shape[1],Fk.shape[0]),interpolation=cv2.INTER_AREA)>0.01).astype(np.float32)
            sk=soft if c==0 else cv2.resize(soft,(Fk.shape[1],Fk.shape[0]),interpolation=cv2.INTER_AREA)
            Bk=fill(Fk,hk,12/sc)                         # фон из самого кадра k
            Pk=Bk+ALPHA[k]*Tk
            deltas.append(sk*(Pk-Fk))
        out[k]=deltas
    return out
