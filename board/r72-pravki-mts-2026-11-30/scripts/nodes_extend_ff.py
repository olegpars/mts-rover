# r72: продление по видео-хвосту + последний кадр хвоста как первый кадр нового видео (m2v: видео + картинка). Без запуска.
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'; k = 'extend-3ff'
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8'))
for rk, f in [('hvost-last', 'in/hvost-last.png')]:
    if rk not in N['res']:
        u = run(['resource', 'upload', '--file', str(D / f)])
        if not u.get('ok'): print(json.dumps(u, ensure_ascii=False)[:800]); sys.exit(1)
        N['res'][rk] = u['data']['resourceId']; NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
vid = N['nodes']['extend-3']['refs'][0]; img = N['res']['hvost-last']
body = (D / 'prompts' / 'solomka-extend.txt').read_text(encoding='utf-8').strip()
p = ('Extend {{res:' + vid + '}}. The new video starts exactly on {{res:' + img + '}}: this image is the first frame of the new video - it is the exact last frame of the reference video, same framing, same position of the girl and the box, no jump. ' + body)
if k not in N['nodes']:
    d = run(['node', 'create', 'video', '--mode', 'm2v', '--model', 'seedance_2.5', '--duration', '4', '--ratio', '16:9',
             '--resolution', '480p', '--count', '1', '--prompt', p, '--ref', 'res:' + vid, '--ref', 'res:' + img, '--title', 'r72 ' + k])
    if not d.get('ok'): print(json.dumps(d, ensure_ascii=False)[:1500]); sys.exit(1)
    N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
nid = N['nodes'][k]['node']
g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds'),
                      'refs': [x.get('id') for x in g['references']], 'ptext': p, 'prompt_same': g.get('prompt') == p, 'prompt_len': len(p), 'quote': q})
print(k, {x: y for x, y in N['nodes'][k].items() if x != 'ptext'})
NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
