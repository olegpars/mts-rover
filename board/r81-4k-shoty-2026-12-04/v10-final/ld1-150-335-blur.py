# v10: кусок финала 150-335 из LD1-4k-plavno-6.mp4 (199 к.): срез SKIP кадров в начале, 186 кадров, хвост отрезан.
# Размытие конца - как r79/v5/devochka4k.py: sigma blur11b (r76 ...blur112b-sigma.json) x2 под 4K, индекс = кадр финала - 150,
# по плоскостям YUV (Y - sigma, U/V - sigma/2), без перевода в RGB, только при sigma > 0,4.
# usage: python ld1-150-335-blur.py <LD1-4k-plavno-6.mp4> <out.mp4> [SKIP=2]
import sys, json, subprocess
from PIL import Image, ImageFilter
SIG=json.load(open('D:/AI_main/Artifacts/mts-rover/site/board/r76-sverka-os-2026-12-02/final3/final-b2high-v2-nishaHigh-dveri4-serga-blur112b-sigma.json'))['sigma']
SKIP=int(sys.argv[3]) if len(sys.argv)>3 else 2; N=186
W,H=3840,2160; YS=W*H; CS=YS//4; FS=YS+2*CS
dec=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-map','0:v:0','-vsync','0','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','6','-preset','medium','-pix_fmt','yuv420p','-color_range','tv',sys.argv[2]],stdin=subprocess.PIPE)
k=n=0; log=[]
while n<N:
    b=dec.stdout.read(FS)
    if len(b)<FS: break
    k+=1
    if k<=SKIP: continue
    i=n; s=2*SIG[i] if 0<=i<len(SIG) else 0.0
    if s>0.4:
        y=Image.frombytes('L',(W,H),b[:YS]).filter(ImageFilter.GaussianBlur(s)).tobytes()
        u=Image.frombytes('L',(W//2,H//2),b[YS:YS+CS]).filter(ImageFilter.GaussianBlur(s/2)).tobytes()
        v=Image.frombytes('L',(W//2,H//2),b[YS+CS:]).filter(ImageFilter.GaussianBlur(s/2)).tobytes()
        b=y+u+v
    enc.stdin.write(b); log.append(round(s,2)); n+=1
dec.stdout.close(); dec.kill(); enc.stdin.close(); enc.wait()
print(sys.argv[2],'срезано в начале',SKIP,'кадров',n,'размытие с кадра финала',150+next(j for j,v in enumerate(log) if v>0.4),'макс',max(log))
