# Финальная страница (final.html) по списку _sheets/final-*.txt: порядок как в списке, без живых отметок pick.html.
# Пометки берутся из make_picked (NOTES, EXTRA) и verdicts.json. Пересобрать: python make_pick.py && python make_final.py
import glob, json, os
R5 = 'D:/AI_main/Artifacts/mts-rover/site/board/r5'
ALL = {}
for g in json.load(open(f'{R5}/_sheets/all-items.json', encoding='utf-8')):
    for it in g['items']:
        ALL[it['id']] = {'g': g['title'], 'label': it['label'], 'src': it['src']}
NOTES = {'apartment3/f2-hologram-panel-gpt-noholo.png': 'основная квартира: голограмма убрана (правка Codex)',
         'apartment3/f2-main-apartment-cabinet-seedream.png': 'основная квартира + основной прибор - шкаф доставки (правка Seedream)',
         'apartment3/f2-hologram-panel-seedream-edit.png': 'шкаф доставки - основной прибор, голограмма убрана (правка Seedream)',
         'apartment3/f2-hologram-panel-nb.png': 'голограмма на стене - так работает'}
F, missing = [], []
for f in sorted(glob.glob(f'{R5}/_sheets/final-*.txt')):
    for line in open(f, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'): continue
        p = [x.strip() for x in line.split('|')]
        if p[0] not in ALL: missing.append(p[0]); continue
        F.append({'id': p[0], 'who': p[1] if len(p) > 1 else 'клиенту', 'note': NOTES.get(p[0], ''), **ALL[p[0]]})
html = open(f'{R5}/final.template.html', encoding='utf-8').read().replace('/*FINAL*/[]', json.dumps(F, ensure_ascii=False))
open(f'{R5}/final.html', 'w', encoding='utf-8').write(html)
print(len(F), 'кадров в финале; ещё нет файла:', missing)
