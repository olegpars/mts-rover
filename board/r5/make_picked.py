# Страница отобранного Олегом (picked.html). Берёт отметки из двух мест:
#  1) файлы _sheets/picks-*.txt (вставки «Скопировать выбор») + EXTRA;
#  2) живые отметки страницы pick.html в этом же браузере (localStorage 'mts-pick-r5', тот же адрес localhost).
# Пересобрать: python make_pick.py && python make_picked.py
import glob, json
R5 = 'D:/AI_main/Artifacts/mts-rover/site/board/r5'
ALL = {}
for g in json.load(open(f'{R5}/_sheets/all-items.json', encoding='utf-8')):
    for it in g['items']:
        ALL[it['id']] = {'g': g['title'], 'label': it['label'], 'src': it['src']}
# правки по ОС Олега 12.11 ночь (final-edits/run.sh) - добавляются, когда файл есть
EXTRA = [('apartment3/f2-hologram-panel-gpt-noholo.png', 'клиенту', 'правка: голограмма убрана; квартира - кандидат в основной реф'),
         ('apartment3/f2-hologram-panel-seedream-noholo.png', 'клиенту', 'правка: голограмма убрана; шкаф доставки - основной прибор'),
         ('apartment3/f2-main-apartment-cabinet-gpt.png', 'клиенту', 'вариант: квартира из GPT + шкаф доставки из Seedream')]
# комментарии Олега к кадрам (чат 12.11 ночь)
NOTES = {'apartment3/f2-hologram-panel-gpt.png': 'Олег: классная квартира, но голограмма висит в воздухе - убрать; квартиру взять чуть ли не основным референсом',
         'apartment3/f2-hologram-panel-nb.png': 'Олег: тут голограмма нормально - она как будто на стене',
         'apartment3/f2-hologram-panel-seedream.png': 'Олег: голограмму подарка убрать, но сам прибор отличный - добавить как основной в квартиру'}
FIXED = {}
for f in sorted(glob.glob(f'{R5}/_sheets/picks-*.txt')):
    for line in open(f, encoding='utf-8'):
        p = [x.strip() for x in line.rstrip('\n').split(' | ')]
        if len(p) == 4 and p[2] in ALL: FIXED[p[2]] = {'who': p[3]}
for pid, who, note in EXTRA:
    if pid in ALL and pid not in FIXED: FIXED[pid] = {'who': who, 'note': note}
for pid, note in NOTES.items():
    if pid in FIXED: FIXED[pid]['note'] = note
# старые версии, заменённые после приёмки: отметка переходит на новый файл
ALIAS = {'tech2/x1-bus-near-gpt.png': 'tech2/x1-bus-near-gpt-clean.png', 'tech2/x2-pod-and-hatch-mid-gpt.png': 'tech2/x2-pod-and-hatch-mid-gpt-clean.png',
         'tech2/x3-glass-shuttle-far-gpt.png': 'tech2/x3-glass-shuttle-far-gpt-clean.png', 'tech2/y3-lounge-car-far-grok.png': 'tech2/y3-lounge-car-far-grok-clean.png',
         'tech2/y4-robotaxi-near-grok.png': 'tech2/y4-robotaxi-van-crop.png'}
html = open(f'{R5}/picked.template.html', encoding='utf-8').read()
html = html.replace('/*ALL*/{}', json.dumps(ALL, ensure_ascii=False)).replace('/*FIXED*/{}', json.dumps(FIXED, ensure_ascii=False)).replace('/*ALIAS*/{}', json.dumps(ALIAS))
open(f'{R5}/picked.html', 'w', encoding='utf-8').write(html)
print(len(ALL), 'all,', len(FIXED), 'fixed picks')
