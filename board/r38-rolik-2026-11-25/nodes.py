# Создаёт узлы БЕЗ запуска и берёт бесплатную цену.
import json,subprocess,re,pathlib
D=pathlib.Path(__file__).parent; P='16a50e72-58d5-4e6d-b991-b364403081f4'
M=json.loads((D/'res.json').read_text())
BASE=['ROVER','HUB','CITY','ENTRY','ROOM-CLOSED','ROOM-OPEN','GIRL']
V={'A':BASE,'B':BASE,'C':BASE[:2]+['LOAD']+BASE[2:],'D':BASE[:2]+['LOAD','FLY']+BASE[2:]}
run=lambda a:json.loads(subprocess.run(['dreamina-canvas']+a+['--project-id',P,'--format','json','--non-interactive'],capture_output=True,text=True,encoding='utf-8').stdout)
out={}
for k,names in V.items():
    p=(D/f'prompts/{k}.txt').read_text(encoding='utf-8')
    for n in names: p=p.replace(f'[{n}]','{{res:'+M[n]+'}}')
    left=re.findall(r'\[[A-Z-]{3,}\]',p); assert not left,(k,left)
    refs=[M[n] for n in names]
    a=['node','create','video','--mode','m2v','--model','seedance_2.5','--duration','10','--ratio','16:9','--resolution','480p','--count','1','--prompt',p,'--title',f'mts-rolik-{k}']
    for r in refs: a+=['--ref',f'res:{r}']
    d=run(a); m=re.search(r'"node_?[iI]d":\s*"(node_\w+)"',json.dumps(d))
    if not m: print(k,json.dumps(d)[:600]); continue
    n=out[k]=m.group(1)
    g=run(['node','show','--node-id',n])['data']['nodes'][0]['node']['generation']
    q=run(['node','quote','--node-id',n])
    print(k,n,'промт совпал' if g['prompt'].strip()==p.strip() else 'ПРОМТ ИНОЙ',len(p),'рефы ок' if [x['id'] for x in g['references']]==refs else 'РЕФЫ ИНЫЕ',len(refs),g['mode'],g['model'],g['ratio'],g['resolution'],g['durationSeconds'],g['outputCount'],json.dumps(q.get('data',q))[:200])
(D/'nodes.json').write_text(json.dumps(out,indent=1))
