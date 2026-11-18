# Раскадровка р6 для МТС (ОС 16-17.11): шоты с описанием и обоснованием + ассеты мира. Формат - как r5/deck/build_deck.py.
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
R6 = 'D:/AI_main/Artifacts/mts-rover/site/board/r6'; D = R6 + '/deck'
RED = RGBColor(0xE3, 0x06, 0x11); INK = RGBColor(0x16, 0x16, 0x16); MUT = RGBColor(0x6b, 0x6b, 0x6b); WHITE = RGBColor(255, 255, 255)
E, H = 9144000, 5143500; M = 380000

def jpg(p, w=1800):
    os.makedirs(f'{D}/img', exist_ok=True)
    dst = f'{D}/img/{os.path.basename(p).rsplit(".", 1)[0]}.jpg'
    im = Image.open(f'{R6}/{p}').convert('RGBA'); bgc = Image.new('RGBA', im.size, (230, 230, 230, 255))
    im = Image.alpha_composite(bgc, im).convert('RGB'); im.thumbnail((w, w)); im.save(dst, quality=86); return dst

p = Presentation(); p.slide_width, p.slide_height = Emu(E), Emu(H); blank = p.slide_layouts[6]
def bg(s, c): f = s.background.fill; f.solid(); f.fore_color.rgb = c
def box(s, x, y, w, h, t, size, col, bold=False, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, line in enumerate(t.split('\n')):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align
        r = para.add_run(); r.text = line; r.font.size = Pt(size); r.font.color.rgb = col; r.font.bold = bold; r.font.name = 'Arial'
    return tb
def pic(s, path, x, y, w, h):
    im = Image.open(path); iw, ih = im.size; k = min(w / iw, h / ih); pw, ph = int(iw * k), int(ih * k)
    s.shapes.add_picture(path, Emu(x + (w - pw) // 2), Emu(y + (h - ph) // 2), Emu(pw), Emu(ph))

# Обложка
s = p.slides.add_slide(blank); bg(s, RED)
box(s, M, 1700000, E - 2 * M, 900000, 'РАСКАДРОВКА', 40, WHITE, True)
box(s, M, 2600000, E - 2 * M, 900000, 'Ролик «Доставка 5G» · по ОС 16-17.11\nСтиллы по шотам, обоснование мира и ассеты', 16, WHITE)

# Шоты: (файл, номер, хронометраж, что происходит, почему так)
SHOTS = [
 ('gpt/s1-logcenter-wide.png', '1', '0:00-0:01.5', 'Общий план логцентра. Заявляем локацию: конвейеры, роборуки, спиральная башня, роверы ждут погрузки.',
  'Клиент просил заявить общий план сортировочного центра. Высокая камера сразу показывает масштаб и технологичность.'),
 ('gpt/s2-ornament-case.png', '2', '0:01.5-0:02.5', 'Кейс с ёлочными шарами едет по конвейеру. Наш шарик пока обычная игрушка - крылья сложены.',
  'Кейс металлический, с бархатом - не пластиковый лоток. Шарик заявлен среди одинаковых, чтобы потом узнать его у девочки.'),
 ('gpt/s3-wings-loading.png', '3', '0:02.5-0:04', 'Роборука кладёт подарок в ровер сверху. Шарик расправляет крылья и оживает.',
  'Крышка сверху - подарок опускают рукой в логцентре и поднимают платформой в доме. Короткое действие шарика: игрушка -> крылья -> ожил.'),
 ('gpt/s4-exit-gate.png', '4', '0:04-0:05', 'Ровер выезжает из ворот логцентра в зимний вечер, шарик летит за ним.',
  'Связка между логцентром и городом: персонаж выбирает ровер и следует за подарком.'),
 ('gpt/s5-city-avenue.png', '5', '0:05-0:06.5', 'Общий план города: ровер едет по выделенной полосе, шарик летит следом.',
  'Город 2035: органическая архитектура в духе Захи Хадид, стеклянные башни, одно сохранённое историческое здание - город узнаётся как столица с историей. Транспорт - стекло и металл, без повторов.'),
 ('gpt/s6-street-port.png', '6', '0:06.5-0:08', 'Ровер заезжает в стеклянный порт у основания дома, шарик - за ним.',
  'На уровне улицы сохраняем те же формы, что на общем плане. Порт стеклянный - тот же материал, что стена доставки в квартире: одна система.'),
 ('gpt/hd1-glass-wall.png', '7', '0:08-0:10', 'Подарок поднимается по прозрачной шахте в стене и приезжает к девочке на платформе. Шарик вылетает вместе с подарком.',
  'Предложение клиента: часть стены прозрачная, подарок едет по ней на платформе. Квартира - основа со слайда 10, нейтральный свет, за окном тёмный вечер.'),
]
for f, n, t, what, why in SHOTS:
    if not os.path.exists(f'{R6}/{f}'): print('нет', f); continue
    s = p.slides.add_slide(blank); bg(s, WHITE)
    box(s, M, 200000, 3000000, 400000, f'ШОТ {n}', 22, RED, True); box(s, E - M - 2500000, 230000, 2500000, 400000, t, 12, MUT, align=PP_ALIGN.RIGHT)
    pic(s, jpg(f), M, 650000, 5600000, 3500000)
    box(s, M + 5750000, 650000, E - 2 * M - 5750000, 1500000, 'Что происходит\n' + what, 11, INK)
    box(s, M + 5750000, 2300000, E - 2 * M - 5750000, 2000000, 'Почему так\n' + why, 10, MUT)

# Мир и ассеты: (заголовок, текст, [(файл, подпись)])
WORLD = [
 ('Ровер: почему он такой',
  'Металл вместо белого пластика: выдерживает московскую зиму, реагенты и вандалов, служит годами. Шесть колёс с независимой подвеской - бордюры, слякоть, лёд. '
  'Без купола лидара на крыше: ровер видит через городскую сеть 5G, датчики спрятаны во фронтальную полосу. Крышка сверху - погрузка роборукой и подъём платформой в доме. '
  'Без «лица»: это инфраструктура, как лифт, доверие через точность. Красная световая линия - знак сети МТС.',
  [('gpt/rv1-grok-metal.png', 'Основной: отмеченный вариант в металле, новые колёса, красный МТС'), ('gpt/rv2-grok-graphite.png', 'Тот же, графит и стеклянная крышка'),
   ('gpt/rv4-soft-metal.png', 'Мягкий силуэт в металле'), ('gpt/rv3-pod-silver.png', 'Компактный, четыре колеса')]),
 ('Автопарк города', 'Стекло преобладает, металл, лёгкие лаконичные формы, ничего не летает. Это набор ассетов: в кадрах машины смешиваются, без одинаковых рядов.',
  [('gpt/tp1-lounge-car.png', 'Лаунж-автомобиль без водителя'), ('gpt/tp2-cargo-van.png', 'Грузовой фургон'), ('gpt/tp3-tram.png', 'Стеклянный трамвай'), ('gpt/tp4-bus.png', 'Беспилотный автобус')]),
 ('Город: варианты', 'Хай-тек и обтекаемые формы, частично в духе Захи Хадид; современная премиальная застройка. Тёмное вечернее небо, лёгкий снег без сугробов.',
  [('gpt/ct4-avenue-brick.png', 'Основной: органические арки, башни, одно историческое здание'), ('gpt/ct1-avenue.png', 'Проспект, больше футуризма'),
   ('gpt/ct3-avenue-stone.png', 'Спокойнее: башни как у премиальных застройщиков'), ('gpt/ct5-street-brick.png', 'Уровень улицы: те же формы')]),
 ('Доставка в дом', 'Одна система от улицы до квартиры: стеклянный порт в фасаде -> платформа -> прозрачная шахта в стене. Запасной вариант - голографическая панель.',
  [('gpt/hd3-street-port.png', 'Порт в фасаде'), ('gpt/hd1-glass-wall.png', 'Прозрачная шахта в стене'), ('gpt/hd2-holo-panel.png', 'Вариант: голографическая панель')]),
]
for title, text, frames in WORLD:
    s = p.slides.add_slide(blank); bg(s, WHITE)
    box(s, M, 200000, E - 2 * M, 400000, title.upper(), 22, INK, True); box(s, M, 620000, E - 2 * M, 700000, text, 10, MUT)
    n = len(frames); gap = 120000; cols = 2 if n == 4 else n; rows = (n + cols - 1) // cols
    top = 1350000; w = (E - 2 * M - gap * (cols - 1)) // cols; cell_h = min((H - top - 150000) // rows, int(w * 0.62) + 300000)
    for i, (f, cap) in enumerate(frames):
        if not os.path.exists(f'{R6}/{f}'): print('нет', f); continue
        x = M + (i % cols) * (w + gap); y = top + (i // cols) * cell_h
        pic(s, jpg(f), x, y, w, cell_h - 300000); box(s, x, y + cell_h - 290000, w, 260000, cap, 9, INK, align=PP_ALIGN.CENTER)
out = f'{D}/MTS-raskadrovka-r6-2026-11-17.pptx'; os.makedirs(D, exist_ok=True); p.save(out); print('ok', len(p.slides._sldIdLst), 'слайдов ->', out)
