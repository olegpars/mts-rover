# r72: перегенерация по видео-рефу (Олег 30.11): город 720p (люди идут лицом вперёд, колёса крутятся), вся квартира 1080p, солома 720p 8 с с уходом вверх. Без запуска.
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8'))
N['res'].setdefault('gorod-HQ-1080', '025b1016-9d11-489a-aa7b-9625f9b0c22b')
for k, f in [('kvartira-full', 'out/r72-kvartira-full-stitched.mp4'), ('solomka', 'out/r72-solomka.mp4')]:
    if k not in N['res']:
        u = run(['resource', 'upload', '--file', str(D / f)])
        if not u.get('ok'): print(json.dumps(u, ensure_ascii=False)[:800]); sys.exit(1)
        N['res'][k] = u['data']['resourceId']; NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
for k, pf, rk, rz, dur in [('regen-gorod-720', 'regen-gorod-720.txt', 'gorod-HQ-1080', '720p', '4'),
                           ('regen-kvartira-1080', 'regen-kvartira-1080.txt', 'kvartira-full', '1080p', '8'),
                           ('regen-solomka-720-8s', 'regen-solomka-720-8s.txt', 'solomka', '720p', '8')]:
    ref = N['res'][rk]
    p = 'Reference video: {{res:' + ref + '}}. ' + (D / 'prompts' / pf).read_text(encoding='utf-8').strip()
    if k not in N['nodes']:
        d = run(['node', 'create', 'video', '--mode', 'm2v', '--model', 'seedance_2.5', '--duration', dur, '--ratio', '16:9',
                 '--resolution', rz, '--count', '1', '--prompt', p, '--ref', 'res:' + ref, '--title', 'r72 ' + k])
        if not d.get('ok'): print(k, json.dumps(d, ensure_ascii=False)[:1200]); continue
        N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
    nid = N['nodes'][k]['node']
    g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
    q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
    N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds'),
                          'refs': [x.get('id') for x in g['references']], 'ptext': p, 'prompt_same': g.get('prompt') == p, 'prompt_len': len(p), 'quote': q})
    print(k, {x: y for x, y in N['nodes'][k].items() if x != 'ptext'})
    NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
