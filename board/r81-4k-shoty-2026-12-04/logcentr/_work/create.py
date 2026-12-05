import subprocess,json,re
P='8936fd7a-66b6-419a-9e1f-925e40016e36'
M={'@video1':'3bbb9184-7295-47eb-b71d-91ac7e30ae1e','@image1':'f538b87f-a26b-4115-a5ea-1237bdca0d86','@image2':'654de75b-ddcb-43df-822a-54e64e6533ee','@image3':'4af0a137-a505-4ba5-9b3b-0a8c5dc199a4','@image4':'8539bff9-0930-461a-b264-9889a5a41d76'}
t=open('prompt-LC1.txt',encoding='utf-8').read()
for k,v in M.items(): t=t.replace(k,'{{res:'+v+'}}')
assert not re.search(r'@(image|video)',t)
open('prompt-LC1.res.txt','w',encoding='utf-8').write(t); print('len',len(t))
cmd=['dreamina-canvas','--format','json','--non-interactive','node','create','video','--project-id',P,'--node-id','node_kc81a00002','--title','LC1 logcentr G1 lineart+storyboard','--mode','m2v','--model','seedance_2.5','--ratio','16:9','--resolution','480p','--duration','4','--count','1','--prompt',t]
for v in M.values(): cmd+=['--ref','res:'+v]
o=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8'); print(o.returncode,o.stdout[:800],o.stderr[:500])
