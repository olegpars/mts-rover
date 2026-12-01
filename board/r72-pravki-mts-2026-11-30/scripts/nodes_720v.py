# r72: город gorod-S в 720p - видео-реф «повтори в лучшем качестве» (Seedance 2.5 m2v). Без запуска.
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8'))
if 'vezd-S2' not in N['res']:
    u = run(['resource', 'upload', '--file', str(D / 'out/r72-vezd-S2.mp4')])
    if not u.get('ok'): print(json.dumps(u, ensure_ascii=False)[:800]); sys.exit(1)
    N['res']['vezd-S2'] = u['data']['resourceId']; NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
ref = N['res']['vezd-S2']; k = 'vezd-S2-720'
p = 'Reference video: {{res:' + ref + '}}. ' + (D / 'prompts/vezd-S2-720.txt').read_text(encoding='utf-8').strip()
if k not in N['nodes']:
    d = run(['node', 'create', 'video', '--mode', 'm2v', '--model', 'seedance_2.5', '--duration', '4', '--ratio', '16:9',
             '--resolution', '720p', '--count', '1', '--prompt', p, '--ref', 'res:' + ref, '--title', 'r72 ' + k])
    if not d.get('ok'): print(json.dumps(d, ensure_ascii=False)[:1200]); sys.exit(1)
    N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
nid = N['nodes'][k]['node']
g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds'),
                      'refs': [x.get('id') for x in g['references']], 'ptext': p, 'prompt_same': g.get('prompt') == p, 'prompt_len': len(p), 'quote': q})
print(k, {x: y for x, y in N['nodes'][k].items() if x != 'ptext'})
NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
