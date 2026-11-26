# D2-1 (9 картинок, с FLY) и D2-2 (8, без FLY): узлы без запуска, сверка, цена.
import json,subprocess,re,pathlib
D=pathlib.Path(__file__).parent; P='16a50e72-58d5-4e6d-b991-b364403081f4'
M=json.loads((D/'res.json').read_text())
t=(D/'prompts/D2.txt').read_text(encoding='utf-8')
ALL=['ROVER','HUB','LOAD','FLY','CITY','ENTRY','ROOM-CLOSED','ROOM-OPEN','GIRL']
V={'D2-1':(ALL,t.replace('@KEYS','[HUB], [LOAD], [FLY], [CITY], [ENTRY], [ROOM-CLOSED], [ROOM-OPEN]').replace('@ORN ','[FLY] shows the ball in a close-up only; in every other shot it is far smaller in frame. ').replace('@FLYF','[FLY]')),
   'D2-2':([n for n in ALL if n!='FLY'],t.replace('@KEYS','[HUB], [LOAD], [CITY], [ENTRY], [ROOM-CLOSED], [ROOM-OPEN]').replace('@ORN ','').replace('@FLYF','[LOAD]'))}
run=lambda a:json.loads(subprocess.run(['dreamina-canvas']+a+['--project-id',P,'--format','json','--non-interactive'],capture_output=True,text=True,encoding='utf-8').stdout)
out={}
for k,(names,p) in V.items():
    (D/f'prompts/{k}.txt').write_text(p,encoding='utf-8')
    assert '@' not in p
    for n in names: p=p.replace(f'[{n}]','{{res:'+M[n]+'}}')
    left=re.findall(r'\[[A-Z-]{3,}\]',p); assert not left,(k,left)
    a=['node','create','video','--mode','m2v','--model','seedance_2.5','--duration','10','--ratio','16:9','--resolution','480p','--count','1','--prompt',p,'--title',f'mts-rolik-{k}']
    for n in names: a+=['--ref','res:'+M[n]]
    d=run(a); m=re.search(r'"node_?[iI]d":\s*"(node_\w+)"',json.dumps(d))
    if not m: print(k,json.dumps(d)[:600]); continue
    n=out[k]=m.group(1)
    g=run(['node','show','--node-id',n])['data']['nodes'][0]['node']['generation']
    q=run(['node','quote','--node-id',n])
    print(k,n,'промт совпал' if g['prompt'].strip()==p.strip() else 'ПРОМТ ИНОЙ',len(p),'рефы ок' if sorted(x['id'] for x in g['references'])==sorted(M[x] for x in names) else 'РЕФЫ ИНЫЕ',len(names),g['mode'],g['model'],g['ratio'],g['resolution'],g['durationSeconds'],g['outputCount'],json.dumps(q.get('data',q))[:120])
(D/'nodes2.json').write_text(json.dumps(out,indent=1))
