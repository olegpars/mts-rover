# r72: запуск узлов. Сверка show (модель, режим, 480p, длина, реф, промт) и quote = потолок, затем confirm + run, ждёт и качает.
# Повторно не платит: submitId в run.json. Аргументы - ключи узлов.
import json, subprocess, pathlib, uuid, sys, re
D = pathlib.Path(__file__).parent.parent; P = '16a50e72-58d5-4e6d-b991-b364403081f4'; O = D / 'out'; O.mkdir(exist_ok=True)
def run(a):
    r = subprocess.run(['dreamina-canvas'] + a + ['--project-id', P, '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.strip(): print('ОШИБКА', a[:3], r.stderr[:1500]); return {}
    return json.loads(r.stdout)
N = json.loads((D / 'nodes.json').read_text(encoding='utf-8'))
RJ = D / 'run.json'; RUN = json.loads(RJ.read_text(encoding='utf-8')) if RJ.exists() else {}
PF = {'gorod': 'gorod.txt', 'vezd': 'vezd.txt', 'final-A': 'final-A-vbok.txt', 'final-B': 'final-B-vverh.txt', 'gorod-2': 'gorod-2.txt', 'final-C': 'final-C-vverh.txt'}
for k in sys.argv[1:]:
    if k in RUN: print(k, 'уже запущен', RUN[k]['submitId']); continue
    n = N['nodes'][k]; nid = n['node']
    if 'ptext' in n: p = n['ptext']
    else:
        p = (D / 'prompts' / PF[k]).read_text(encoding='utf-8').strip()
        if n['mode'] == 'm2v': p = 'Reference video: {{res:' + n['refs'][0] + '}}. ' + p
    g = run(['node', 'show', '--node-id', nid])['data']['nodes'][0]['node']['generation']
    q = run(['node', 'quote', '--node-id', nid])['data']['totalMaxCredits']
    ok = (g['model'] == 'seedance_2.5' and g['mode'] == n['mode'] and g['resolution'] == n['res'] and g.get('durationSeconds') == n['dur']
          and [x.get('id') for x in g['references']] == n['refs'] and g.get('prompt') == p and q == n['quote'])
    print(k, 'show ok:', ok, 'quote', q)
    if not ok: print(k, 'РАСХОЖДЕНИЕ - не запускаю'); continue
    c = run(['node', 'confirm', '--node-id', nid, '--credit-ceiling', str(q)])
    tok = c['data']['creditConfirmationToken']; sid = str(uuid.uuid4())
    r = run(['node', 'run', '--node-id', nid, '--credit-token', tok, '--submit-id', sid])
    RUN[k] = {'node': nid, 'submitId': sid, 'quote': q, 'run': r}; RJ.write_text(json.dumps(RUN, indent=1, ensure_ascii=False), encoding='utf-8')
    print(k, sid, json.dumps(r, ensure_ascii=False)[:300])
for k in sys.argv[1:]:
    if k not in RUN or (O / f'r72-{k}.mp4').exists(): continue
    sid = RUN[k]['submitId']
    for _ in range(4):
        w = subprocess.run(['dreamina-canvas', 'operation', 'wait', sid, '--timeout', '25m', '--interval', '15s', '--project-id', P,
                            '--format', 'json', '--non-interactive'], capture_output=True, text=True, encoding='utf-8').stdout
        if '"succeeded"' in w or '"failed"' in w: break
    print(k, w[:400])
    m = re.search(r'"resourceId":\s*"([0-9a-f-]{36})"', json.dumps(RUN[k]['run']))
    if not m: print(k, 'нет resourceId'); continue
    T = O / ('tmp-' + k); T.mkdir(exist_ok=True)
    subprocess.run(['dreamina-canvas', 'resource', 'download', m.group(1), '-o', str(T), '--project-id', P, '--format', 'json', '--non-interactive'])
    f = list(T.glob('*.mp4'))
    if f: f[0].replace(O / f'r72-{k}.mp4'); print(k, 'скачан', f'out/r72-{k}.mp4')
    else: print(k, 'файла нет - смотри serviceCode (20114 модерация, 20046 unusual activity)')
