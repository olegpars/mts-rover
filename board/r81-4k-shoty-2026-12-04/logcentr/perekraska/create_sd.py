import json,subprocess
P='8936fd7a-66b6-419a-9e1f-925e40016e36'; R='ae305def-fbb4-4056-a206-162ce67e84c9'
pr=json.load(open('prompts.json',encoding='utf-8'))
ids={'A_belyi':'node_kc81a0000a','B_belyi_polosa':'node_kc81a0000b','C_dvuhtonnyi':'node_kc81a0000c'}
for k,nid in ids.items():
    t='{{res:'+R+'}} '+pr['_common']+' '+pr[k]
    cmd=['dreamina-canvas','--format','json','--non-interactive','node','create','image','--project-id',P,'--node-id',nid,'--title','perekraska '+k+' seedream5.5','--mode','i2i','--model','seedream_5.5','--ratio','16:9','--resolution','2K','--count','2','--prompt',t,'--ref','res:'+R,'--x','1400','--y',str(100+list(ids).index(k)*500)]
    o=subprocess.run(cmd,capture_output=True,text=True,encoding='utf-8'); print(k,o.returncode,o.stdout[:150],o.stderr[:300])
    q=subprocess.run(['dreamina-canvas','--format','json','--non-interactive','node','quote','--node-id',nid,'--project-id',P],capture_output=True,text=True,encoding='utf-8'); print(' quote',q.stdout[:200])
