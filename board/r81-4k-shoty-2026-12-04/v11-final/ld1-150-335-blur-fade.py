# v11: то же, что v10-final/ld1-150-335-blur.py (срез SKIP, 186 кадров, размытие конца), плюс фейд надписи
# «ВАМ ДОСТАВКА» на кадрах финала 162-165 (alpha 0,8/0,6/0,4/0,2). Патч считается по 10-битным кадрам
# исходника (fade_patch.py) и добавляется дельтой к 8-битному кадру внутри маски букв; вне маски байты кадра
# те же, что в v10. Кодирование одно - то же, что в v10 (x264 crf 6).
# usage: python ld1-150-335-blur-fade.py <LD1-4k-plavno-6.mp4> <out.mp4> [SKIP=2]
import sys, os, json, subprocess, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageFilter
import fade_patch as fp
SIG=json.load(open('D:/AI_main/Artifacts/mts-rover/site/board/r76-sverka-os-2026-12-02/final3/final-b2high-v2-nishaHigh-dveri4-serga-blur112b-sigma.json'))['sigma']
SKIP=int(sys.argv[3]) if len(sys.argv)>3 else 2; N=186
W,H=3840,2160; YS=W*H; CS=YS//4; FS=YS+2*CS
FADE=sorted(fp.ALPHA)                      # кадры финала
# 10 бит: кадры исходника, нужные патчу (финал f = 150 + src - SKIP)
need={f:f-150+SKIP for f in FADE}
p10=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-map','0:v:0','-vsync','0','-frames:v',str(max(need.values())+1),'-f','rawvideo','-pix_fmt','yuv420p10le','-'],stdout=subprocess.PIPE)
raw10={}
for i in range(max(need.values())+1):
    b=np.frombuffer(p10.stdout.read(FS*2),np.uint16)
    for f,s in need.items():
        if s==i: raw10[f]=b.copy()
p10.stdout.close(); p10.wait()
D=fp.make(raw10)
def apply(b,deltas):
    a=np.frombuffer(b,np.uint8).copy()
    Y=a[:YS].reshape(H,W); U=a[YS:YS+CS].reshape(H//2,W//2); V=a[YS+CS:].reshape(H//2,W//2)
    for pl,d,sc in ((Y,deltas[0],1),(U,deltas[1],2),(V,deltas[2],2)):
        sl=pl[fp.Y0//sc:fp.Y1//sc, fp.X0//sc:fp.X1//sc]
        sl[:]=np.clip(sl.astype(np.int16)+np.rint(d/4).astype(np.int16),0,255).astype(np.uint8)
    return a.tobytes()
dec=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-map','0:v:0','-vsync','0','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','6','-preset','medium','-pix_fmt','yuv420p','-color_range','tv',sys.argv[2]],stdin=subprocess.PIPE)
k=n=0; log=[]
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    k+=1
    if k<=SKIP: continue
    i=n; s=2*SIG[i] if 0<=i<len(SIG) else 0.0
    if 150+n in D: b=apply(b,D[150+n])
    if s>0.4:
        y=Image.frombytes('L',(W,H),b[:YS]).filter(ImageFilter.GaussianBlur(s)).tobytes()
        u=Image.frombytes('L',(W//2,H//2),b[YS:YS+CS]).filter(ImageFilter.GaussianBlur(s/2)).tobytes()
        v=Image.frombytes('L',(W//2,H//2),b[YS+CS:]).filter(ImageFilter.GaussianBlur(s/2)).tobytes()
        b=y+u+v
    enc.stdin.write(b); log.append(round(s,2)); n+=1
dec.stdout.close(); dec.kill(); enc.stdin.close(); enc.wait()
print(sys.argv[2],'срезано',SKIP,'кадров',n,'фейд на кадрах',FADE,'размытие с кадра финала',150+next(j for j,v in enumerate(log) if v>0.4),'макс',max(log))
