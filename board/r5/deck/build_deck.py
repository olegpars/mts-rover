# Презентация подбора раунда 5 для показа МТС 13.11.2026 (формат - как new/final/deck/build_deck.py).
# Источник кадров - финал Олега _sheets/final-2026-11-12.txt (страница final.html). Обязательная пометка: примерный подбор, не стайлфреймы.
import os
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
B = 'D:/AI_main/Artifacts/mts-rover/site/board'; R5 = B + '/r5'; D = R5 + '/deck'
RED = RGBColor(0xE3, 0x06, 0x11); INK = RGBColor(0x16, 0x16, 0x16); MUT = RGBColor(0x6b, 0x6b, 0x6b); WHITE = RGBColor(255, 255, 255)
E, H = 9144000, 5143500; M = 380000
NOTE = 'Примерный подбор: показываем элементы и настроение, это не кадры из ролика один в один'

def src(p):
    for b in (R5 + '/', B + '/new/', R5 + '/krea/'):
        if os.path.exists(b + p): return b + p
    raise FileNotFoundError(p)

def jpg(p, w=1800):
    dst = f'{D}/img/{p.replace("/", "_").rsplit(".", 1)[0]}.jpg'; os.makedirs(f'{D}/img', exist_ok=True)
    im = Image.open(src(p)).convert('RGBA'); bgc = Image.new('RGBA', im.size, (236, 236, 234, 255))
    im = Image.alpha_composite(bgc, im).convert('RGB'); im.thumbnail((w, w)); im.save(dst, quality=86); return dst

S = [  # (заголовок, подзаголовок, [(кадр, подпись)])
 ('Ровер', 'Крышка открывается сверху, без датчика на крыше. Разные силуэты - выбираем направление', [
   ('top-lid/r1-krea3-v1.png', 'Мягкий силуэт'), ('top-lid/r2-seedream-v1.png', 'Обтекаемый'),
   ('rovers2/n1-soft-gpt.png', 'Мягкий, высокий корпус'), ('rovers2/n2-modern-gpt.png', 'Современный, световая полоса')]),
 ('Ровер', 'Более технические варианты', [
   ('top-lid/r3-seedream-v2.png', 'Технический, шесть колёс'), ('rovers2/e-r3-grok-v1.png', 'Технический, без датчика сверху'),
   ('../deck/src/e-r3-nbpro-v1-bg.png', 'Технический, вариант'), ('rovers2/n4-cube-gpt.png', 'Кубический')]),
 ('Техника', 'Разные машины и разная степень футуристичности - по одной-две в кадре', [
   ('seedream/t1-transport-lineup-v1.png', 'Линейка городского транспорта'), ('tech2/x5-cargo-far-gpt.png', 'Беспилотный грузовой фургон'),
   ('tech2/y2-minibus-mid-grok.png', 'Беспилотный микроавтобус')]),
 ('Техника', 'Легковой беспилотный транспорт', [
   ('tech2/y3-lounge-car-far-grok-clean.png', 'Лаунж-автомобиль без водителя'), ('tech2/y4-robotaxi-van-crop.png', 'Робототакси'),
   ('tech2/x2-pod-and-hatch-mid-gpt-clean.png', 'Капсула и городская машина')]),
 ('Город', 'Город 2035: новая застройка, беспилотный транспорт, выделенные полосы', [
   ('nbpro/c1-city-tech-v1.jpg', 'Вариант 1'), ('seedream/c1-city-tech-v1.png', 'Вариант 2')]),
 ('Порт и улица', 'Ровер заезжает в отдельный порт в фасаде дома', [('seedream/s2-port-people-v1.png', 'Порт для ровера, прохожие')]),
 ('Шарик', 'Откуда берётся шарик: лежит в лотке среди украшений и маскируется под них', [('ball/b2-tray-conveyor-gpt-v1.png', 'Лоток на конвейере логцентра')]),
 ('Квартира', 'Основная квартира и прибор доставки', [
   ('apartment3/f2-hologram-panel-gpt-noholo.png', 'Основная квартира'), ('apartment3/f2-main-apartment-cabinet-seedream.png', 'Основная квартира со шкафом доставки'),
   ('apartment3/f2-hologram-panel-seedream-edit.png', 'Шкаф доставки - основной прибор'), ('apartment3/f2-hologram-panel-nb.png', 'Голограмма на стене у панели доставки')]),
 ('Квартира', 'Больше будущего: экраны и табло', [
   ('apartment3/f1-window-route-kitchen-gpt.png', 'Маршрут доставки на стекле окна'), ('apartment3/f3-family-board-living-gpt.png', 'Семейное табло на стене'),
   ('apartment3/f3-family-board-kitchen-grok.png', 'Остров-дисплей на кухне'), ('apartment3/f4-smart-glass-kids-seedream.png', 'Детская: умное стекло и стол-дисплей')]),
 ('Квартира', 'Дом-помощник', [
   ('apartment3/f5-helper-kitchen-seedream.png', 'Робот-помощник подвозит подарок'), ('apartment3/f5-home-helper-gpt.png', 'Робот-помощник и бокс доставки'),
   ('apartment3/f5-robot-arm-seedream.png', 'Роборука в панели подаёт подарок'), ('apartment2/q06-entrance-gpt.png', 'Прихожая с панелью доставки')]),
 ('Квартира', 'Вечерний свет и робособака', [
   ('seedream/h1-home-panel-v1.png', 'Панель доставки, робособака'), ('seedream/h2-home-box-v1.png', 'Бокс доставки, робособака')]),
]

p = Presentation(); p.slide_width, p.slide_height = Emu(E), Emu(H); blank = p.slide_layouts[6]
def box(s, x, y, w, h, text, size, color=INK, bold=False, align=PP_ALIGN.LEFT):
    tf = s.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h)).text_frame; tf.word_wrap = True
    for i, line in enumerate(text.split('\n')):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align
        r = para.add_run(); r.text = line; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = 'Arial'
def bg(s, c):
    f = s.background.fill; f.solid(); f.fore_color.rgb = c
def fit(s, path, x, y, w, h):  # вписать в рамку, по центру
    im = Image.open(path); r = im.width / im.height
    iw, ih = (w, int(w / r)) if w / h < r else (int(h * r), h)
    s.shapes.add_picture(path, Emu(x + (w - iw) // 2), Emu(y + (h - ih) // 2), Emu(iw), Emu(ih)); return y + (h - ih) // 2 + ih

s = p.slides.add_slide(blank); bg(s, RED)
box(s, M, 1650000, E - 2 * M, 800000, 'ПОДБОР ПО ОС 11.11', 36, WHITE, True, PP_ALIGN.CENTER)
box(s, M, 2500000, E - 2 * M, 500000, 'Pars · 13.11 · ровер, техника, город, квартира', 16, WHITE, False, PP_ALIGN.CENTER)
s = p.slides.add_slide(blank); bg(s, WHITE)
box(s, M, M, E - 2 * M, 500000, 'КАК ЧИТАТЬ', 28, INK, True)
box(s, M, 1200000, E - 2 * M, 3200000,
    'Это примерный подбор, а не стайлфреймы из ролика.\n\n'
    'Кадры в ролике не будут один в один. Здесь мы вместе отбираем, что нравится и что нет, какие элементы подходят: '
    'ровер, техника, город, квартира, приборы и детали.\n\n'
    'Ролик собирается уже из выбранного. Отметьте по слайдам, что берём и что убрать.', 16, INK)
TOP, BOT, CAP = 1000000, 330000, 230000
for title, sub, frames in S:
    s = p.slides.add_slide(blank); bg(s, WHITE)
    box(s, M, 230000, E - 2 * M, 420000, title.upper(), 24, INK, True)
    box(s, M, 640000, E - 2 * M, 300000, sub, 12, MUT)
    box(s, M, H - BOT + 40000, E - 2 * M, 250000, NOTE, 9, MUT)
    n = len(frames); cols = 2 if n in (2, 4) else n; rows = 2 if n == 4 else 1; gap = 140000
    cw = (E - 2 * M - gap * (cols - 1)) // cols; ch = (H - TOP - BOT - rows * CAP - gap * (rows - 1)) // rows
    for i, (f, cap) in enumerate(frames):
        cx, cy = M + (i % cols) * (cw + gap), TOP + (i // cols) * (ch + CAP + gap)
        yb = fit(s, jpg(f), cx, cy, cw, ch); box(s, cx, yb + 10000, cw, CAP, cap, 11, INK, False, PP_ALIGN.CENTER)
out = f'{D}/MTS-podbor-r5-2026-11-13.pptx'; p.save(out); print('ok', len(p.slides._sldIdLst), 'слайдов ->', out)
