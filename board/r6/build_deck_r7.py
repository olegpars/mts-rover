# Чистовая раскадровка р7 для МТС (ОС агентства 18.11): 7 шотов из лайкнутых кадров, правки в Nano Banana / Seedream / Gemini, не в GPT.
# Город (шот 5) выбирает Олег: путь кадра - аргумент запуска. Без аргумента - слайд-заглушка «город на согласовании».
# Запуск: py -3.11 build_deck_r7.py [путь-к-кадру-города]
import os, sys
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
Image.MAX_IMAGE_PIXELS = None
R6 = 'D:/AI_main/Artifacts/mts-rover/site/board/r6'; S = R6 + '/search'; D = R6 + '/deck'
RED = RGBColor(0xE3, 0x06, 0x11); INK = RGBColor(0x16, 0x16, 0x16); MUT = RGBColor(0x6b, 0x6b, 0x6b); WHITE = RGBColor(255, 255, 255)
E, H = 9144000, 5143500; M = 380000
CITY = sys.argv[1] if len(sys.argv) > 1 else None

def jpg(p, w=2000):
    os.makedirs(f'{D}/img-r7', exist_ok=True)
    name = p.replace('\\', '/').split('/search/')[-1].replace('/', '__').rsplit('.', 1)[0]
    dst = f'{D}/img-r7/{name}.jpg'
    if not os.path.exists(dst):
        im = Image.open(p).convert('RGB'); im.thumbnail((w, w), Image.LANCZOS); im.save(dst, quality=90)
    return dst

p = Presentation(); p.slide_width, p.slide_height = Emu(E), Emu(H); blank = p.slide_layouts[6]
def bg(s, c): f = s.background.fill; f.solid(); f.fore_color.rgb = c
def box(s, x, y, w, h, t, size, col, bold=False, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, line in enumerate(t.split('\n')):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align
        r = para.add_run(); r.text = line; r.font.size = Pt(size); r.font.color.rgb = col; r.font.name = 'Arial'
        r.font.bold = bold or (i == 0 and line in ('Что происходит', 'Почему так'))
    return tb
def pic(s, path, x, y, w, h):
    im = Image.open(path); iw, ih = im.size; k = min(w / iw, h / ih); pw, ph = int(iw * k), int(ih * k)
    s.shapes.add_picture(path, Emu(x + (w - pw) // 2), Emu(y + (h - ph) // 2), Emu(pw), Emu(ph))

# Обложка
s = p.slides.add_slide(blank); bg(s, RED)
box(s, M, 1700000, E - 2 * M, 900000, 'РАСКАДРОВКА', 40, WHITE, True)
box(s, M, 2600000, E - 2 * M, 900000, 'Ролик «Доставка 5G» · по отметкам 18.11\nСемь шотов по порядку: что происходит и почему так', 16, WHITE)

# Шоты: (файл или None, номер, хронометраж, что происходит, почему так)
SHOTS = [
 (f'{S}/seedream/st7-1-logcenter-wide.png', '1', '0:00-0:01.5',
  'Общий план логцентра. Светлый стеклянный зал, вдоль линии работают роборуки, роверы ждут погрузки.',
  'Сначала заявляем место целиком: масштаб и технологичность сортировочного центра. Это зал, который вы отметили; игрушек на этом плане ещё нет.'),
 (f'{S}/nanobanana/st7-2-ornament-box.png', '2', '0:01.5-0:02.5',
  'Ближе: коробка с ёлочными шарами у линии погрузки. Среди них наш шарик - пока обычная игрушка, крылья сложены.',
  'Коробка и ракурс - те, что вы отметили. Шарик заявлен среди одинаковых, чтобы потом узнать именно его у девочки.'),
 ('GEMINI3', '3', '0:02.5-0:04',
  'Роборука опускает подарок в ровер через крышку сверху. Шарик расправляет крылья, оживает и поворачивается к роверу.',
  'Крышка сверху: в логцентре подарок кладёт рука, дома его поднимает платформа. Короткое действие шарика: игрушка -> крылья -> ожил.'),
 (f'{S}/nanobanana/st7-4-exit-gate.png', '4', '0:04-0:05',
  'Ровер выезжает из ворот логцентра в зимний вечер, шарик летит следом.',
  'Связка между логцентром и городом: шарик выбрал этот ровер и сопровождает подарок.'),
 (CITY, '5', '0:05-0:06.5',
  'Общий план города: ровер едет по выделенной полосе вдоль набережной, вокруг вечерняя зимняя Москва 2035 года.',
  'Разная архитектура в одном кадре: плавные формы, стекло, светлый камень, угловатые башни - чтобы город не читался как один большой ЖК. Без Кремля. Транспорт из отмеченного автопарка.'),
 (f'{S}/nanobanana/st7-6-street-port.png', '6', '0:06.5-0:08',
  'У дома ровер заезжает в стеклянный порт в основании фасада, шарик - за ним.',
  'Порт стеклянный, как колонна в квартире: одна прозрачная система от улицы до гостиной, без «мусорки» и «шкафа».'),
 (f'{S}/nanobanana/st7-7-home-girl.png', '7', '0:08-0:10',
  'В гостиной открывается стеклянная колонна с подарком, шарик вылетает к девочке.',
  'Квартира и лаконичная колонна - вариант, который вы отметили. Часть стены прозрачная: подарок приезжает по ней на платформе.'),
]
for f, n, t, what, why in SHOTS:
    if f == 'GEMINI3':
        f = f'{S}/gemini/st7-3-gemini-fix.jpg'
    s = p.slides.add_slide(blank); bg(s, WHITE)
    box(s, M, 200000, 3000000, 400000, f'ШОТ {n}', 22, RED, True); box(s, E - M - 2500000, 230000, 2500000, 400000, t, 12, MUT, align=PP_ALIGN.RIGHT)
    if f and os.path.exists(f):
        pic(s, jpg(f), M, 650000, 5600000, 3500000)
    else:
        box(s, M, 2000000, 5600000, 800000, 'ГОРОД - кадр на согласовании', 18, MUT, True, PP_ALIGN.CENTER)
    box(s, M + 5750000, 650000, E - 2 * M - 5750000, 1500000, 'Что происходит\n' + what, 11, INK)
    box(s, M + 5750000, 2300000, E - 2 * M - 5750000, 2300000, 'Почему так\n' + why, 10, MUT)

# Мир: ровер и автопарк
s = p.slides.add_slide(blank); bg(s, WHITE)
box(s, M, 200000, 5600000, 400000, 'РОВЕР: ПОЧЕМУ ОН ТАКОЙ', 22, INK, True)
pic(s, jpg(f'{S}/seedream/rover2-01.png'), M, 650000, 5600000, 3500000)
box(s, M + 5750000, 650000, E - 2 * M - 5750000, 4300000,
    'Почему так\nКорпус и днище - шлифованный металл цвета шампань: держит слякоть, реагенты и удары о бордюр. Морда и борта - матовое стекло с подсветкой изнутри: зимой темнеет к 16:00, а светящийся ровер видно на тротуаре издалека.\n'
    'Покатая крыша сама сбрасывает снег. Широкая крышка сверху: в логцентре подарок кладёт роборука, в доме его поднимает платформа. Красная линия - знак сети МТС.', 10, MUT)

FLEET = ['codex/fleet2-01', 'grok/fleet2-02', 'grok/fleet2-16', 'grok/fleet2-15', 'codex/fleet2-19', 'codex/fleet2-14',
         'grok/fleet2-17', 'k3/fleet2-07', 'nanobanana/fleet2-07', 'codex/fleet-05', 'codex/fleet-09']
s = p.slides.add_slide(blank); bg(s, WHITE)
box(s, M, 200000, E - 2 * M, 400000, 'АВТОПАРК ГОРОДА', 22, INK, True)
box(s, M, 620000, E - 2 * M, 400000, 'Машины, которые вы отметили. Набор уходит в генерацию: в кадрах они смешиваются, без одинаковых рядов; металл и стекло, ничего не летает.', 10, MUT)
cols, gap, top = 4, 100000, 1100000; w = (E - 2 * M - gap * (cols - 1)) // cols; ch = (H - top - 100000) // 3
for i, k in enumerate(FLEET):
    x = M + (i % cols) * (w + gap); y = top + (i // cols) * ch
    pic(s, jpg(f'{S}/{k}.png', 900), x, y, w, ch - 60000)

out = f'{D}/MTS-raskadrovka-r7-2026-11-19.pptx'; p.save(out); print('ok', len(p.slides._sldIdLst), 'слайдов ->', out, '| город:', CITY or 'заглушка')
