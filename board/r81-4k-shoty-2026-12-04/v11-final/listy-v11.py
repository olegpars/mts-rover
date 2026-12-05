# лист 1:1 надписи (v11 сверху, v10, v9) кадры 160-170 + яркость области + разница v11-v10 по всем кадрам.
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
V11="МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K + девочка 4K - фейд.mp4"
V10="../v10-final/МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K + девочка 4K.mp4"
V9="../v9-final/МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K.mp4"
W,H=3840,2160; YS=W*H; FS=YS*3//2
CX0,CX1,CY0,CY1=1330,2290,400,800        # кроп листа 1:1
BX0,BX1,BY0,BY1=1350,2260,430,765        # область надписи для средней яркости
def readY(p):
    pr=subprocess.Popen(["ffmpeg","-v","error","-i",p,"-map","0:v:0","-vsync","0","-f","rawvideo","-pix_fmt","yuv420p","-"],stdout=subprocess.PIPE)
    n=0
    while True:
        b=pr.stdout.read(FS)
        if len(b)<FS: break
        yield n,np.frombuffer(b[:YS],np.uint8).reshape(H,W); n+=1
NS=range(160,171)
crops={}; means={}
for name,p in (("v11",V11),("v10",V10),("v9",V9)):
    for n,y in readY(p):
        if n in NS:
            means[name,n]=float(y[BY0:BY1,BX0:BX1].mean())
    sel="+".join(f"eq(n\,{n})" for n in NS)
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"select='{sel}',crop={CX1-CX0}:{CY1-CY0}:{CX0}:{CY0},format=rgb24","-vsync","0","-f","rawvideo","-"],capture_output=True).stdout
    arr=np.frombuffer(raw,np.uint8).reshape(-1,CY1-CY0,CX1-CX0,3)
    for i,n in enumerate(NS): crops[name,n]=arr[i]
# разница v11-v10 по всем кадрам: второй проход попарно
def pairs():
    a=readY(V11); b=readY(V10)
    for (n,y1),(_,y0) in zip(a,b):
        d=np.abs(y1.astype(np.int16)-y0); yield n,float(d.mean()),int(d.max()),float(d[BY0-60:BY1+60,BX0-60:BX1+60].mean())
D=list(pairs())
font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",28)
cw,ch=CX1-CX0,CY1-CY0
img=Image.new("RGB",(cw*len(NS),ch*3),"black"); d=ImageDraw.Draw(img)
for r,name in enumerate(("v11","v10","v9")):
    for c,n in enumerate(NS):
        img.paste(Image.fromarray(crops[name,n]),(c*cw,r*ch))
        d.rectangle([c*cw,r*ch,c*cw+120,r*ch+36],fill="black"); d.text((c*cw+6,r*ch+3),f"{name} {n}",font=font,fill=(255,60,60))
img.save("nadpis-160-170-1to1.jpg",quality=92); print("лист",img.size)
print("средняя Y области надписи x%d-%d y%d-%d:"%(BX0,BX1,BY0,BY1))
for name in ("v11","v10","v9"): print(name,' '.join(f"{n}:{means[name,n]:.2f}" for n in NS))
print("v11-v10 |dY| по кадрам (ср, макс, ср в области надписи):")
for n,m,mx,mr in D:
    if m>0 or mx>0: print(n,round(m,4),mx,round(mr,3))
print("кадров всего",len(D),"идентичных",sum(1 for x in D if x[2]==0))
