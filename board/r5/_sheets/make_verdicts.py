# Сводит вердикты приёмки раунда 5 в verdicts.json для build_sheets.py (подпись под плиткой - коротко)
import json, os
OUT = 'D:/AI_main/Artifacts/mts-rover/site/board/r5/_sheets'
# GPT/Codex - из r5/gpt/_acceptance/ACCEPTANCE-r5-gpt.md
V = {'gpt/r1-rover-soft.png': 'PASS', 'gpt/r2-rover-modern.png': 'PASS', 'gpt/r3-rover-technical.png': 'PASS',
     'gpt/r4-rover-rugged.png': 'FAIL: нет полей', 'gpt/t1-transport-lineup.png': 'FAIL: эмблемы',
     'gpt/c1-city-tech.png': 'FAIL: клоны людей, эмблемы, буквы', 'gpt/s1-street-edit.png': 'FAIL: эмблемы',
     'gpt/s2-port-people.png': 'PASS', 'gpt/h1-home-panel.png': 'FAIL: лицо у робособаки',
     'gpt/h2-home-box.png': 'PASS', 'gpt/h3-home-ball-close.png': 'PASS'}
# Сцены t1/c1/s1/s2 - короткая причина; полная - verdicts-scenes.tsv
SHORT = {
 'seedream/t1-transport-lineup-v1.png': 'надпись AI, значок', 'seedream/t1-transport-lineup-v2.png': 'эмблема, узнаваемая Tesla',
 'krea3/t1-transport-lineup-v1.png': 'псевдобуквы на табличках', 'krea3/t1-transport-lineup-v2.png': 'эмблемы',
 'nbpro/t1-transport-lineup-v1.png': 'два ряда-клона', 'nbpro/t1-transport-lineup-v2.png': 'два ряда-клона',
 'gptflare/t1-transport-lineup-v1.png': 'эмблемы', 'gptflare/t1-transport-lineup-v2.png': 'эмблемы',
 'grok/t1-transport-lineup-v1.png': 'шахматка, машины наезжают',
 'seedream/c1-city-tech-v1.png': 'текст, эмблемы, номера', 'seedream/c1-city-tech-v2.png': 'псевдобуквы, номера',
 'seedream/s1-street-edit-v1.png': 'эмблема, номера', 'seedream/s1-street-edit-v2.png': 'эмблемы, номера',
 'krea3/c1-city-tech-v1.png': 'номера, купол со шпилем', 'krea3/c1-city-tech-v2.png': 'псевдобуквы, клоны машин',
 'krea3/s1-street-edit-v1.png': 'эмблемы, старые фасады', 'krea3/s1-street-edit-v2.png': 'эмблемы, старые фасады',
 'krea3/s2-port-people-v1.png': 'эмблема, лицо ребёнка',
 'nbpro/c1-city-tech-v1.jpg': 'номера, клоны шаттлов', 'nbpro/c1-city-tech-v2.jpg': 'буквы, клоны шаттлов',
 'nbpro/s1-street-edit-v1.jpg': 'эмблема Mercedes', 'nbpro/s1-street-edit-v2.jpg': 'Tesla со значком',
 'nbpro/s2-port-people-v1.jpg': 'нет стеклянной шахты', 'nbpro/s2-port-people-v2.png': 'лого на сумке, ровер вне порта',
 'grok/c1-city-tech-v1.png': 'искажённые люди, эмблемы', 'grok/s1-street-edit-v1.png': 'номер, эмблема',
 'grok/s2-port-people-v1.png': 'две одинаковые женщины'}
for name in ('verdicts-rovers.tsv', 'verdicts-scenes.tsv', 'verdicts-home.tsv'):
    p = f'{OUT}/{name}'
    if not os.path.exists(p): continue
    for line in open(p, encoding='utf-8'):
        parts = line.rstrip('\n').split('\t')
        if len(parts) < 2: continue
        f, tag = parts[0], parts[1]; why = SHORT.get(f) or (parts[2] if len(parts) > 2 else '')
        if len(why) > 34: why = why[:33].rsplit(' ', 1)[0].rstrip(',') + '…'
        V[f] = tag if (tag == 'PASS' or not why) else f'{tag}: {why}'
json.dump(V, open(f'{OUT}/verdicts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(V), 'verdicts')
