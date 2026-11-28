# r47 "повтори один в один": видео r47 480p референсом в Seedance 2.5 m2v. Только create/show/quote, без запуска.
# Олег 27.11: «взять ролик, прикрепить его как видеофайл и сказать: повтори один в один, только в 1080p».
import json,subprocess,re,pathlib,sys
D=pathlib.Path(__file__).parent.parent; P='16a50e72-58d5-4e6d-b991-b364403081f4'
def run(a):
    r=subprocess.run(['dreamina-canvas']+a+['--project-id',P,'--format','json','--non-interactive'],capture_output=True,text=True,encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА',r.stderr[:1200]); sys.exit(1)
    return json.loads(r.stdout)
res=sys.argv[1] if len(sys.argv)>1 else '480p'
VID='d9d1f974-9d53-4d84-9a3c-056daf3fea30'  # r47 480p, выход node_zxq4zdxd9y
p=(D/'prompts/v2v-remaster.txt').read_text(encoding='utf-8').replace('@VID','{{res:'+VID+'}}')
a=['node','create','video','--mode','m2v','--model','seedance_2.5','--duration','12','--ratio','16:9','--resolution',res,'--count','1','--prompt',p,'--ref','res:'+VID,'--title','mts-r47-v2v-'+res]
d=run(a)
nid=re.search(r'"node_?[iI]d":\s*"(node_\w+)"',json.dumps(d)).group(1)
g=run(['node','show','--node-id',nid])['data']['nodes'][0]['node']['generation']
q=run(['node','quote','--node-id',nid])['data']['totalMaxCredits']
got=[x['id'] for x in g['references']]
print(nid,len(p),g['mode'],g['model'],g['ratio'],g['resolution'],g.get('durationSeconds'),'refs:',got,'quote',q)
n=json.loads((D/'nodes.json').read_text()) if (D/'nodes.json').exists() else {}
n['r47-v2v-'+res]={'node':nid,'resolution':g['resolution'],'quote':q,'hold':'ждёт да Олега'}
(D/'nodes.json').write_text(json.dumps(n,indent=1))
