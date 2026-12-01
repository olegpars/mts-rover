# r72: продление открытия коробки по видео-хвосту (m2v, правило feedback_continuation_tail_not_first_frame). Без запуска.
# python scripts/nodes_extend.py <ключ> <файл-хвост> <длина выхода>
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'
k, tail, dur = sys.argv[1], sys.argv[2], sys.argv[3]
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8'))
rk = 'tail-' + k
if rk not in N['res']:
    u = run(['resource', 'upload', '--file', str(D / tail)])
    if not u.get('ok'): print(json.dumps(u, ensure_ascii=False)[:800]); sys.exit(1)
    N['res'][rk] = u['data']['resourceId']; NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
ref = N['res'][rk]
p = 'Extend {{res:' + ref + '}}: ' + (D / 'prompts' / __import__('os').environ.get('EXT_PROMPT', 'solomka-extend.txt')).read_text(encoding='utf-8').strip()
if k not in N['nodes']:
    d = run(['node', 'create', 'video', '--mode', 'm2v', '--model', 'seedance_2.5', '--duration', dur, '--ratio', '16:9',
             '--resolution', '480p', '--count', '1', '--prompt', p, '--ref', 'res:' + ref, '--title', 'r72 ' + k])
    if not d.get('ok'): print(json.dumps(d, ensure_ascii=False)[:1500]); sys.exit(1)
    N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
nid = N['nodes'][k]['node']
g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
qq = run(['node', 'quote', '--node-id', nid]); print(json.dumps(qq, ensure_ascii=False)[:600])
q = qq['data']['totalMaxCredits']
N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds'),
                      'refs': [x.get('id') for x in g['references']], 'ptext': p, 'prompt_same': g.get('prompt') == p, 'prompt_len': len(p), 'quote': q})
print(k, {x: y for x, y in N['nodes'][k].items() if x != 'ptext'})
NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
