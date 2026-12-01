# r72: стилл города в высоком качестве (буквальный повтор CITY-codex-2, лица прорисованы). Узлы без запуска + quote.
import json, subprocess, re, pathlib, sys
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); sys.exit(1)
    return json.loads(r.stdout)
NF = D / 'nodes.json'; N = json.loads(NF.read_text(encoding='utf-8'))
img = N['res']['vezd2-still']
p = (D / 'prompts' / 'vezd-hq.txt').read_text(encoding='utf-8').strip()
for k, model, res in [('vezdhq-seedream55', 'seedream_5.5', '3K'), ('vezdhq-nbpro', 'gemini_3_image_pro', '4K')]:
    if k not in N['nodes']:
        d = run(['node', 'create', 'image', '--mode', 'i2i', '--model', model, '--ratio', '16:9', '--resolution', res, '--count', '1',
                 '--prompt', p, '--ref', 'res:' + img, '--title', 'r72 ' + k])
        if not d.get('ok'): print(k, json.dumps(d, ensure_ascii=False)[:1200]); continue
        N['nodes'][k] = {'node': re.search(r'"node_?[iI]d":\s*"(node_\w+)"', json.dumps(d)).group(1)}
    nid = N['nodes'][k]['node']
    g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
    q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
    N['nodes'][k].update({'mode': g['mode'], 'model': g['model'], 'res': g['resolution'], 'refs': [x.get('id') for x in g['references']],
                          'ptext': p, 'prompt_same': g.get('prompt') == p, 'quote': q})
    print(k, {x: y for x, y in N['nodes'][k].items() if x != 'ptext'})
    NF.write_text(json.dumps(N, indent=1, ensure_ascii=False), encoding='utf-8')
