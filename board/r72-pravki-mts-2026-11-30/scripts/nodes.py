# r72: правки МТС по ОС Алена 30.11. Загрузка входов, узлы Dreamina, show + quote. Без запуска.
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8')) if NF.exists() else {'res': {}, 'nodes': {}}
for k, f in [('gorod', 'in/gorod-D2-480p.mp4'), ('vezd', 'in/vezd-V3-0.7-4.7.mp4'), ('first', 'in/devochka-first-frame.png')]:
    if k not in N['res']:
        u = run(['resource', 'upload', '--file', str(D / f)])
        if not u.get('ok'): print(json.dumps(u, ensure_ascii=False)[:800]); sys.exit(1)
        N['res'][k] = u['data']['resourceId']; NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
R = N['res']
PLAN = {
 'gorod':   ('m2v', 'gorod.txt', R['gorod'], 4, 'Reference video: '),
 'vezd':    ('m2v', 'vezd.txt', R['vezd'], 4, 'Reference video: '),
 'final-A': ('first_last_frame', 'final-A-vbok.txt', R['first'], 5, ''),
 'final-B': ('first_last_frame', 'final-B-vverh.txt', R['first'], 5, ''),
 'gorod-2': ('m2v', 'gorod-2.txt', R['gorod'], 4, 'Reference video: '),
 'final-C': ('first_last_frame', 'final-C-vverh.txt', R['first'], 6, ''),
}
for k, (mode, pf, ref, dur, pre) in PLAN.items():
    p = (D / 'prompts' / pf).read_text(encoding='utf-8').strip()
    if pre: p = pre + '{{res:' + ref + '}}. ' + p
    if k not in N['nodes']:
        d = run(['node', 'create', 'video', '--mode', mode, '--model', 'seedance_2.5', '--duration', str(dur), '--ratio', '16:9',
                 '--resolution', '480p', '--count', '1', '--prompt', p, '--ref', 'res:' + ref, '--title', 'r72 ' + k])
        if not d.get('ok'): print(k, json.dumps(d, ensure_ascii=False)[:1200]); continue
        N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
    nid = N['nodes'][k]['node']
    g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
    q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
    N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'dur': g.get('durationSeconds'),
                          'refs': [x.get('id') for x in g['references']], 'prompt_same': g.get('prompt') == p, 'prompt_len': len(p), 'quote': q})
    print(k, N['nodes'][k])
    NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
