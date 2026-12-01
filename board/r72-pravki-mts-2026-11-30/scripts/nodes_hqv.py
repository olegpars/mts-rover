# r72: видео города 1080p и въезда 720p от стиллов Seedream HQ (выбор Олега 30.11), схема D2 как у одобренных 480p. Без запуска.
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'; ROVER = 'baf649d3-b627-4b10-9527-9f977953c54b'
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8'))
N['res'].setdefault('cityhq-sd','d8c81db4-13ae-480f-99ae-13b2a8b92cc0'); N['res'].setdefault('vezdhq-sd','2b21a820-513c-4fdb-b120-7d8ed0bb9d03')
for k, f in []:
    if k not in N['res']:
        u = run(['resource', 'upload', '--file', str(D / f)])
        if not u.get('ok'): print(json.dumps(u, ensure_ascii=False)[:800]); sys.exit(1)
        N['res'][k] = u['data']['resourceId']; NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
for k, pf, st, rz in [('gorod-HQ-1080', 'gorod-S.txt', 'cityhq-sd', '1080p'), ('vezd-HQ-720', 'vezd-S.txt', 'vezdhq-sd', '720p')]:
    img = N['res'][st]
    p = (D / 'prompts' / pf).read_text(encoding='utf-8').strip().replace('@image1', '{{res:' + img + '}}').replace('@image2', '{{res:' + ROVER + '}}')
    if k not in N['nodes']:
        d = run(['node', 'create', 'video', '--mode', 'm2v', '--model', 'seedance_2.5', '--duration', '4', '--ratio', '16:9',
                 '--resolution', rz, '--count', '1', '--prompt', p, '--ref', 'res:' + img, '--ref', 'res:' + ROVER, '--title', 'r72 ' + k])
        if not d.get('ok'): print(k, json.dumps(d, ensure_ascii=False)[:1200]); continue
        N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
    nid = N['nodes'][k]['node']
    g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
    q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
    N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds'),
                          'refs': [x.get('id') for x in g['references']], 'ptext': p, 'prompt_same': g.get('prompt') == p, 'prompt_len': len(p), 'quote': q})
    print(k, {x: y for x, y in N['nodes'][k].items() if x != 'ptext'})
    NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
