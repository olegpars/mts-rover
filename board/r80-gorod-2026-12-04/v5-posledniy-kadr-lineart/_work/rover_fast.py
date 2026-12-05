# реф лайн-арт fast: старый ровер стёрт (чёрным внутри полосы), новая капсула по быстрой траектории
import numpy as np, json
from PIL import Image, ImageDraw
KEYS=[(0,1076,356,32),(32,1055,416,38),(52,1035,460,45),(72,1006,510,52),(95,964,570,62)]
def lerp_keys(K,i):
    for (a,*va),(b,*vb) in zip(K,K[1:]):
        if a<=i<=b: t=(i-a)/(b-a); return [x+(y-x)*t for x,y in zip(va,vb)]
LINE=[(0,935,0.525),(48,937,0.60),(95,940,0.69)]   # правая линия полосы: x на y=700 и наклон
def xr(i,y): x7,s=lerp_keys(LINE,i); return x7-s*(y-700)
Y0=128; KW=0.14
Y48=780; Y95=1000
Z48=1/(Y48-Y0); Z95=1/(Y95-Y0); v=(Z48-Z95)/47; Z0=Z48+48*v
traj=[]
for i in range(96):
    Z=Z0-v*i; cy=Y0+1/Z; w=KW*(cy-Y0); cx=xr(i,cy)-w
    traj.append((i,round(cx,1),round(cy,1),round(w,1)))
json.dump(traj,open('traj-fast.json','w'))
K=4
for i in range(96):
    im=np.asarray(Image.open(f'la/f{i:03d}.png').convert('L')).astype(float)
    ocx,ocy,ow=lerp_keys(KEYS,i)
    er=Image.new('L',(1920,1080),0); ImageDraw.Draw(er).rectangle([ocx-0.62*ow,ocy-0.7*ow,ocx+0.62*ow,ocy+0.68*ow],fill=255)
    im=im*(1-np.asarray(er)/255.)
    _,cx,cy,w=traj[i]; bw=1.08*w
    box=[(cx-bw/2)*K,(cy-0.57*w)*K,(cx+bw/2)*K,(cy+0.55*w)*K]
    m=Image.new('L',(1920*K,1080*K),0); ImageDraw.Draw(m).rounded_rectangle(box,radius=0.3*w*K,fill=255)
    o=Image.new('L',(1920*K,1080*K),0); do=ImageDraw.Draw(o)
    do.rounded_rectangle(box,radius=0.3*w*K,outline=255,width=int(3*K))
    vy=(cy-0.12*w)*K; do.line([(cx-0.4*w)*K,vy,(cx+0.4*w)*K,vy],fill=255,width=int(3*K))
    mm=np.asarray(m.resize((1920,1080),Image.LANCZOS))/255.; oo=np.asarray(o.resize((1920,1080),Image.LANCZOS)).astype(float)
    out=im*(1-mm)+oo*mm
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(f'la3/f{i:03d}.png')
print(traj[0],traj[48],traj[95])
