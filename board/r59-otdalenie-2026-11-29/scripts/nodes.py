# r59: 6 узлов Seedance 2.5 m2v 480p 5 с 16:9, рефы ROVER/CITY/ENTRY-зеркало, БЕЗ запуска.
# Модель в CLI - seedance_2.5 (драфта в CLI нет); перед Generate в кабинете переключается на «Dreamina Seedance 2.5 Draft».
import json, subprocess, re, pathlib
D = pathlib.Path(__file__).parent.parent
P = '16a50e72-58d5-4e6d-b991-b364403081f4'
REFS = ['7424f59f-21cd-470a-b74d-25477cffe563', '5771ee0c-8b50-430e-bf87-848a62e784c4', 'e684d557-fff3-4ce4-a976-3c96da3ac9f1']
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    return json.loads(r.stdout)
f = D / 'nodes.json'
nodes = json.loads(f.read_text()) if f.exists() else {}
for pf in sorted((D / 'prompts').glob('*.txt')):
    k = pf.stem
    if k in nodes:
        continue
    p = pf.read_text(encoding='utf-8')
    a = ['node', 'create', 'video', '--mode', 'm2v', '--model', 'seedance_2.5', '--duration', '5', '--ratio', '16:9', '--resolution', '480p', '--count', '1', '--prompt', p]
    for r in REFS:
        a += ['--ref', 'res:' + r]
    d = run(a + ['--title', 'mts-r59-' + k])
    nid = re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)
    g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
    q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
    ok_p = g['prompt'].strip() == p.strip()
    ok_r = sorted(x['id'] for x in g['references']) == sorted(REFS)
    nodes[k] = {'node': nid, 'quote_std': q, 'prompt_ok': ok_p, 'refs_ok': ok_r, 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds')}
    print(k, nodes[k])
    f.write_text(json.dumps(nodes, indent=1, ensure_ascii=False))
