# Страница отбора раунда 5: все картинки по кадрам, две отметки («мне», «клиенту»), выгрузка выбора.
# Пересобрать после новых генераций: python make_pick.py
import glob, os, json
R5 = 'D:/AI_main/Artifacts/mts-rover/site/board/r5'
V = json.load(open(f'{R5}/_sheets/verdicts.json', encoding='utf-8'))
TL = {'r1-krea3-v1': 'PASS', 'r1-seedream-v1': 'PASS', 'r2-seedream-v1': 'спорно: крыша выросла', 'r2-gpt': 'PASS',
      'r3-gptflare-v1': 'PASS', 'r3-seedream-v2': 'PASS', 'r2-seedream-v1-r2a': 'PASS', 'r2-seedream-v1-r2b': 'PASS'}
FR = [('r1-rover-soft', 'Ровер 1 - мягкий'), ('r2-rover-modern', 'Ровер 2 - современный'), ('r3-rover-technical', 'Ровер 3 - технический'),
      ('r4-rover-rugged', 'Ровер 4 - гусеницы (снят)'), ('t1-transport-lineup', 'Техника'), ('c1-city-tech', 'Город'),
      ('s1-street-edit', 'Улица'), ('s2-port-people', 'Порт и прохожие'), ('h1-home-panel', 'Дом - панель'),
      ('h2-home-box', 'Дом - бокс'), ('h3-home-ball-close', 'Дом - шарик крупно')]
MOD = [('gpt', f'{R5}/gpt', 'GPT (Codex)'), ('gptflare', f'{R5}/krea/gptflare', 'GPT Flare'), ('nbpro', f'{R5}/krea/nbpro', 'Nano Banana Pro'),
       ('seedream', f'{R5}/krea/seedream', 'Seedream'), ('krea3', f'{R5}/krea/krea3', 'Krea 3'), ('grok', f'{R5}/krea/grok', 'Grok')]
groups = []
# роверы с крышкой - первым блоком
tl = [{'id': f'top-lid/{n}.png', 'src': f'top-lid/{n}.png', 'label': f'с крышкой: {n}', 'v': v} for n, v in TL.items()
      if os.path.exists(f'{R5}/top-lid/{n}.png')]
# новое 12.11 - выше старого
for extra, title in [('apartment3', 'НОВОЕ 12.11 ночь: квартира - больше будущего (экраны, голограмма, роборука)'), ('apartment2', 'НОВОЕ 12.11 ночь: квартира - 20 разных'), ('rovers2', 'НОВОЕ 12.11: роверы без датчика, крышка сверху'), ('tech2', 'НОВОЕ 12.11: техника - разные машины по одной-две'),
                     ('ball', 'НОВОЕ 12.11: шарик - откуда берётся'), ('apartment', 'НОВОЕ 12.11: квартира - новые варианты')]:
    fs = sorted(glob.glob(f'{R5}/{extra}/*.png') + glob.glob(f'{R5}/{extra}/*.jpg'))
    fs = [f for f in fs if not os.path.basename(f).startswith('_')]
    if fs:
        groups.append({'title': title, 'items': [{'id': f'{extra}/{os.path.basename(f)}', 'src': f'{extra}/{os.path.basename(f)}',
                                                  'label': os.path.splitext(os.path.basename(f))[0], 'v': V.get(f'{extra}/{os.path.basename(f)}', '')} for f in fs]})
groups.append({'title': 'Роверы с крышкой сверху, без датчика (11.11 вечер)', 'items': tl})
for p, title in FR:
    items = []
    for key, d, name in MOD:
        for f in sorted(glob.glob(f'{d}/{p}.png') + glob.glob(f'{d}/{p}-v*.*')):
            b = os.path.basename(f); v = os.path.splitext(b)[0].replace(p, '').strip('-') or 'v1'
            items.append({'id': f'{key}/{b}', 'src': os.path.relpath(f, R5).replace('\\', '/'), 'label': f'{name} {v}', 'v': V.get(f'{key}/{b}', '')})
    groups.append({'title': title, 'items': items})
json.dump([{'title': g['title'], 'items': [{k: it[k] for k in ('id', 'src', 'label')} for it in g['items']]} for g in groups], open(f'{R5}/_sheets/all-items.json', 'w', encoding='utf-8'), ensure_ascii=False)
html = open(f'{R5}/pick.template.html', encoding='utf-8').read().replace('/*DATA*/[]', json.dumps(groups, ensure_ascii=False))
open(f'{R5}/pick.html', 'w', encoding='utf-8').write(html)
print(sum(len(g['items']) for g in groups), 'images')
