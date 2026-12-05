import subprocess,json,re
P='8936fd7a-66b6-419a-9e1f-925e40016e36'
M={'@video1':'82cd61e0-b10d-41e5-aef4-65c281da6be9','@image1':'f274ee8d-efe8-4f49-a7ee-43fe32a7f1ce','@image2':'f4ff275d-ec62-47aa-82cc-76c1bfd79dbd','@image3':'4af0a137-a505-4ba5-9b3b-0a8c5dc199a4','@image4':'b62e989e-8ef3-4595-8deb-f2f8f71c33cc'}
t=open('prompt-LC3.txt',encoding='utf-8').read()
for k,v in M.items(): t=t.replace(k,'{{res:'+v+'}}')
assert not re.search(r'@(image|video)',t)
open('prompt-LC3.res.txt','w',encoding='utf-8').write(t); print('len',len(t))
cmd=['dreamina-canvas','--format','json','--non-interactive','node','create','video','--project-id',P,'--node-id','node_kc81a00005','--title','LC3 logcentr: plan1 B (no rover leftover), plan2 A (far rover back per sheet)','--mode','m2v','--model','seedance_2.5','--ratio','16:9','--resolution','480p','--duration','4','--count','1','--x','0','--y','3400','--prompt',t]
for v in M.values(): cmd+=['--ref','res:'+v]
o=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8'); print(o.returncode,o.stdout[:800],o.stderr[:500])
