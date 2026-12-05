# листы v10 (верх) против v9 (низ). usage: python listy-v10.py
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
V10="МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K + девочка 4K.mp4"
V9="../v9-final/МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K.mp4"
W,H=640,360
def frames(p,ns):
    sel="+".join(f"eq(n\,{n})" for n in ns)
    raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"select='{sel}',scale={W}:{H}:flags=lanczos,format=rgb24","-vsync","0","-f","rawvideo","-"],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3); assert len(a)==len(ns),(p,len(a)); return a
font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",24)
def sheet(ns,out):
    rows=[frames(V10,ns),frames(V9,ns)]
    img=Image.new("RGB",(W*len(ns),H*2),"black"); d=ImageDraw.Draw(img)
    for r,(name,a) in enumerate(zip(("v10","v9"),rows)):
        for c,n in enumerate(ns):
            img.paste(Image.fromarray(a[c]),(c*W,r*H))
            d.rectangle([c*W,r*H,c*W+150,r*H+32],fill="black"); d.text((c*W+6,r*H+3),f"{name} {n}",font=font,fill=(255,60,60))
    img.save(out,quality=88); print(out,img.size)
sheet([148,149,150,151,203,204,205,206],"list-styki-v10.jpg")
sheet([150,165,172,186,202,206,222,255,300,335],"list-devochka-v9-vs-v10.jpg")
sheet([290,300,310,320,330,335],"konec-v9-vs-v10.jpg")
