# р11 (20.11, отбор Олега по листам р10: C4, C5, C9, C10, C18, E1, E2, E5, H1, H4, H12; refs olegpars/HQ#1943)
# Правки (Олег голосом 20.11):
#   C4  city-cx-04  - один ровер на переднем плане, остальные убрать;
#   C5  city-nb-01  - ровер нормального размера;
#   C9  city-sd-01  - наш золотой ровер поменьше, остальное как есть;
#   C18 city-gk-02  - ровер заменить на наш, правильного размера, задние роверы убрать;
#   E5  entry-nb-01 - ширина дорожки как в городских кадрах, ровер не крупнее (направление - потом);
#   E1  entry-cx-01 - ровер слишком большой, уменьшить;
#   H12 home-sd-04  - показать, как подарок приезжает в дымчатой панели (Олег не видит, как он там появляется).
#   C10 - ничего; E2 - снят («слишком геморройный кадр»).
# Новое: ещё варианты квартиры с девочкой (по мотивам H1, H4, H12) и ещё варианты въезда - разные технологии,
#   современное здание, как в E5. Ровер заезжает, мы видим его со спины.
# Модели: правки - Nano Banana Pro (Krea) и GPT Image (codex, бесплатно); новое - codex, Nano Banana, Seedream, у каждой свои промты.
# Рефы - копии 2048 px в refs/edit10/. Запуск: py -3.11 write_r11.py
from pathlib import Path
from PIL import Image

F = Path(__file__).parent
P = F / "prompts"
REF = F / "refs" / "edit10"
REF.mkdir(parents=True, exist_ok=True)
E9 = F / "refs" / "edit9"

SRC = {
    "c4": F / "codex/r10-city-cx-04.png",
    "c5": F / "nanobanana/r10-city-nb-01.png",
    "c9": F / "seedream/r10-city-sd-01.png",
    "c18": F / "grok/r10-city-gk-02.png",
    "e5": F / "nanobanana/r10-entry-nb-01.png",
    "e1": F / "codex/r10-entry-cx-01.png",
    "h12": F / "seedream/r10-home-sd-04.png",
    "h1": F / "codex/r10-home-cx-01.png",
    "h4": F / "codex/r10-home-cx-04.png",
    "rover-roof": E9 / "rover-roof.jpg",
    "ball-ref": E9 / "ball-ref.jpg",
    "girl-a": E9 / "girl-a.jpg",
    "girl-b": E9 / "girl-b.jpg",
}

NOTEXT = " No text, no letters, no numbers, no logos, no brand emblems, no licence plates with characters, no signage with characters, no watermarks."
SIZE = ("The rover is SMALL: about 70 cm tall - its roof reaches just above an adult's knee - and about 60 cm wide, "
        "clearly smaller than a car and much smaller than a person. ")
ROVER = ("It is the rover from {n} - exactly its design: brushed champagne-silver metal body, opaque brushed metal roof lid, frosted softly glowing side panels, "
         "dark front visor band with thin red light lines, red accents on the wheel arches, four chunky winter tyres. ")
LOOK = ("Photoreal, like a real photograph: matte true-to-life materials, soft natural winter daylight, neutral cool-white palette, "
        "no yellow tint, no gloss, no plastic CGI look. ")
ARCH_NO = "No Kremlin, no Stalinist skyscrapers, no historic buildings, no cyberpunk, no neon. "
HOME_NO = ("No robots inside the apartment. The delivery point is part of the wall - not a fridge, not a cabinet door, not a shop display case, "
           "not a separate glass booth or column standing in the room. The view outside the windows is a modern futuristic city, no Stalinist towers. ")
INTO = ("The rover is DRIVING INTO the building: we see it from behind or three-quarter rear, its back and rear lights towards the camera, "
        "its front already entering the doorway. ")

ITEMS = {}


def add(id_, model, refs, prompt, cap, why):
    ITEMS[id_] = dict(models=model, refs=refs, prompt=prompt + NOTEXT, cap=cap, why=why)


# ---------- правки: один и тот же замысел, но свой текст для NB и для codex ----------
EDITS = [
    ("c4", "C4: один ровер на переднем плане, остальные убраны",
     "Edit Image 1. Keep everything as it is - camera, crossroads, buildings, people, light. Remove all the rovers waiting in the queue and in the lanes; "
     "keep only ONE rover, the one in the foreground, on the red lane. ",
     "Image 1 is a finished frame of a city crossroads. Reproduce it faithfully - same camera, buildings, crossing, people, tram and daylight - "
     "with one change: there must be only a single delivery rover, in the near foreground on the red rover lane; the queue of other rovers is gone. "),
    ("c5", "C5: ровер нормального размера",
     "Edit Image 1. Keep everything - the embankment, buildings, people, river, light. Only make the rover much smaller and keep it on the red lane in the foreground. ",
     "Image 1 is a finished frame of a winter embankment. Reproduce it faithfully - same camera, architecture, people, river and light - but the rover on the red lane "
     "must be at a realistic small size, compared with the people walking next to it. "),
    ("c9", "C9: наш ровер поменьше, остальное как есть",
     "Edit Image 1. Keep everything exactly as it is. Only make the champagne-silver rover in the foreground smaller, in the same place on the red lane. ",
     "Image 1 is a finished street frame. Reproduce it faithfully - same buildings, terraces, bus, people, light - with one change: the champagne-silver rover "
     "on the red lane is noticeably smaller, a realistic size next to the people. "),
    ("c18", "C18: наш ровер правильного размера, задние роверы убраны",
     "Edit Image 1. Keep the snowy boulevard, trees, buildings, people and light. Replace the rover on the red lane with our rover, at a realistic small size, "
     "and remove all the other rovers further down the lane. ",
     "Image 1 is a finished frame of a snowy boulevard with a red rover lane. Reproduce it faithfully - same camera, trees, buildings, people, light - "
     "but put our rover on the lane instead of the one there, small and realistic, and no other rovers behind it. "),
    ("e5", "E5: дорожка как в городе, ровер не крупнее",
     "Edit Image 1. Keep the modern curved building, the portal, the glass door, the lift platform inside and the light. Make the red rover lane narrower, about 1.2 metres wide, "
     "like a bike lane, and make the rover smaller so it fits the lane and the portal opening is clearly bigger than the rover. ",
     "Image 1 is a finished frame of a rover entrance in a modern curved building. Reproduce it faithfully - same building, portal, lift platform, light - "
     "but the red lane is a narrow lane about 1.2 metres wide, and the rover is small, with lots of free space around it inside the portal. "),
    ("e1", "E1: ровер меньше",
     "Edit Image 1. Keep everything - the facade, the low rover portal, the glass shaft, the people's entrance, the golden winged ball, the light. Only make the rover smaller "
     "so it sits comfortably inside the low portal with space above it. ",
     "Image 1 is a finished frame of a building with a low rover portal next to the people's entrance. Reproduce it faithfully - same facade, portal, glass shaft, "
     "golden winged ball and light - but the rover is small, clearly lower than the portal opening. "),
]
for key, cap, nb, cx in EDITS:
    add(f"r11-ed-{key}-nb", "nanobanana", [key, "rover-roof"], nb + SIZE + ROVER.format(n="Image 2") + ARCH_NO, cap + " (правка Nano Banana)", "правка по отбору Олега 20.11")
    add(f"r11-ed-{key}-cx", "codex", [key, "rover-roof"], LOOK + cx + SIZE + ROVER.format(n="Image 2") + ARCH_NO, cap + " (GPT Image)", "правка по отбору Олега 20.11")

# ---------- H12: как подарок приезжает в дымчатой панели ----------
H12 = [
    ("nanobanana", ["h12", "girl-b", "ball-ref"], "Edit Image 1. Keep the apartment, the light and the tall smoky frosted glass panel in the wall. Show the moment the gift arrives: "
     "behind the frosted glass, a softly lit platform rises from below carrying the gift box with a red ribbon - we see its blurred silhouette through the smoke-like glass, "
     "and a soft glow grows around it. The girl from Image 2 stands in front of the panel, waiting, hands together. The golden winged ball from Image 3 hovers near the panel.",
     "H12: силуэт подарка поднимается за дымчатым стеклом, девочка ждёт"),
    ("nanobanana", ["h12", "girl-b"], "Edit Image 1. Keep the apartment and the tall smoky frosted panel. The gift has arrived: the middle of the frosted panel has turned clear like glass "
     "clearing from mist, revealing the gift box with a red ribbon standing on a slim platform inside; the edges of the panel stay smoky. "
     "The girl from Image 2 steps towards it.", "H12: середина панели становится прозрачной, видно подарок"),
    ("nanobanana", ["h12", "girl-b"], "Edit Image 1. Keep the apartment and the tall smoky frosted panel. The panel's glass slides open sideways into the wall, "
     "the gift box with a red ribbon is on a slim platform inside, mist slowly drifting out; the girl from Image 2 reaches in to take it.",
     "H12: створка панели уезжает в стену, девочка тянется за подарком"),
    ("codex", ["h12", "girl-b", "ball-ref"], LOOK + "Image 1 is a finished frame of a bright apartment with a tall smoky frosted glass panel in the wall. Reproduce the room faithfully and show "
     "how the gift arrives inside the panel: a sequence moment where a glowing ring of light rises up behind the frosted glass, lifting the gift box with a red ribbon from below; "
     "through the smoke-like glass the box is a soft silhouette that is becoming sharper. The girl from Image 2 watches with excitement. The golden winged ball from Image 3 sits on her shoulder.",
     "H12 в GPT: светящееся кольцо поднимает подарок за стеклом"),
]
for i, (m, refs, d, cap) in enumerate(H12, 1):
    add(f"r11-h12-{m[:2]}-{i:02d}", m, refs, d + " " + HOME_NO, cap, "Олег: «посмотрел бы, как будет выглядеть, когда подарок приезжает»")

# ---------- новая квартира с девочкой (по мотивам H1, H4, H12) ----------
HOME = [
    ("codex", ["h1", "girl-a", "ball-ref"], LOOK + "Use Image 1 as the style and idea: a frosted glass wall section with a window from which the girl takes a gift. New camera: "
     "a wider shot from behind the sofa - we see the whole living room, the Christmas tree, big windows on the snowy modern city, and on the side wall the frosted glass delivery wall "
     "with its window open; the girl from Image 2 lifts the gift out, the golden winged ball from Image 3 flutters above it.", "по H1: общий план комнаты, окошко в матовой стене"),
    ("codex", ["h1", "girl-b"], LOOK + "Use Image 1 as the style and idea. Close medium shot from the side of the wall: the girl from Image 2 in profile, her face lit by the soft glow from the open "
     "glass window in the frosted wall, she pulls the gift with a red ribbon towards her; behind the frosted glass the slim lift shaft is faintly visible.", "по H1: профиль девочки в свете окошка"),
    ("codex", ["h4", "girl-a", "ball-ref"], LOOK + "Use Image 1 as the idea: a round glass hatch that opens like an iris. But the hatch must be set INTO a large frosted semi-transparent glass wall section "
     "(not an opaque wall): behind the frosted glass the vertical lift shaft is softly visible. The girl from Image 2 takes the gift out of the round opening; the golden winged ball from Image 3 flies out with it.",
     "по H4: круглый люк-диафрагма, но в матовой стеклянной стене"),
    ("codex", ["h12", "girl-a"], LOOK + "Use Image 1 as the style: bright apartment and a tall smoky frosted glass panel in the wall. The girl from Image 2 sits on the floor in front of the panel "
     "with the gift in her lap, just opened the lid, a soft glow from the panel behind her; snow outside.", "по H12: девочка сидит у панели с подарком"),
    ("nanobanana", ["h1", "girl-b", "ball-ref"], "Use Image 1 as the style. The girl from Image 2 holds the gift with a red ribbon and turns to the camera smiling, the frosted glass wall with the open "
     "window behind her, the golden winged ball from Image 3 sitting on the box. Daylight apartment, Christmas tree.", "по H1: девочка повернулась к камере с подарком"),
    ("nanobanana", ["h4", "girl-b"], "Use Image 1 as the idea, but the round iris hatch is set into a wall of frosted semi-transparent glass with a softly visible lift behind it. "
     "View from slightly above: the girl from Image 2 looks into the opening where the gift has just risen.", "по H4: круглый люк в матовом стекле, вид чуть сверху"),
    ("seedream", ["h12", "girl-a", "ball-ref"], "Bright modern apartment in winter daylight, Christmas tree, tall smoky frosted glass panel in the wall with a soft glow inside, "
     "the gift box with a red ribbon appearing through the mist on a slim platform, a girl with a long braid in a cream knitted sweater watching, a small golden Christmas ball with wings near her.",
     "по H12: подарок проступает сквозь дымку"),
    ("seedream", ["h1", "girl-b"], "Living room in daylight, a wall section of frosted translucent glass with an open glass window at child height, a girl in a cream sweater "
     "taking out a gift with a red ribbon, faint holographic light frame around the window, snowy modern city outside.", "по H1: окошко на уровне ребёнка, голо-рамка"),
]
for i, (m, refs, d, cap) in enumerate(HOME, 1):
    add(f"r11-home-{m[:2]}-{i:02d}", m, refs, d + " " + HOME_NO, cap, "Олег 20.11: ещё варианты с девочками в квартире")

# ---------- новые въезды: разные технологии ----------
ENTRY_TECH = [
    ("codex", "A light gate: the red rover lane leads to a slim arch of thin white light lines at the building entrance that scans the rover as it passes; "
     "behind the arch, a frosted glass door for rovers parts in the middle. Modern building with a facade of pale fins.", "световая арка сканирует ровер, матовая дверь раздвигается"),
    ("codex", "An underground route: at the end of the red lane the sidewalk gently ramps down into a softly lit rover tunnel under a modern glass building; "
     "the rover goes down the ramp, glowing edge lines guide it.", "пандус вниз, подземный тоннель для роверов под зданием"),
    ("codex", "A rover turntable: in front of a sleek modern building a round turntable is set into the sidewalk at the end of the red lane; "
     "the rover has rolled onto it and a low curved glass door in the facade is sliding open in front of it.", "поворотный круг у фасада, низкая стеклянная дверь"),
    ("codex", "A glass rover vestibule: a small transparent glass box attached to the base of a modern building, only knee-high and long like a corridor, "
     "the red lane runs into it; the rover drives inside the glass corridor towards a small lift.", "низкий стеклянный коридор-вестибюль у основания здания"),
    ("codex", "An aperture door: a round iris door in a smooth curved white facade opens its blades as the rover approaches along the red lane; "
     "inside, a softly lit lift cabin sized for the rover. A tall door for people is next to it.", "круглая дверь-диафрагма в изогнутом фасаде"),
    ("codex", "A glowing threshold: the red rover lane becomes a strip of light right before a minimalist glass entrance; a frosted glass shutter rises like a curtain; "
     "the golden winged ball follows the rover inside.", "светящийся порог, матовая шторка поднимается, шарик следом"),
    ("nanobanana", "Modern building with a soft curved facade, like Image 1's architecture. A dedicated rover airlock: two transparent sliding doors with a short glass chamber between them; "
     "the outer door has opened, the rover enters the chamber.", "двойной стеклянный шлюз для ровера"),
    ("nanobanana", "Modern building like in Image 1. Along the facade runs a low glass rover gallery at street level; rovers enter it from the red lane through a small portal and move to the lift; "
     "our rover is entering, seen from behind.", "низкая стеклянная галерея вдоль фасада"),
    ("nanobanana", "Modern building like in Image 1. In the pavement in front of the rover portal, a section of the red lane lowers as a platform with the rover on it "
     "into a glowing slot under the building; glass railings around.", "секция полосы опускается платформой под здание"),
    ("seedream", "A modern minimalist residential building on a winter day, its base has a slim rover entrance - a horizontal slot of light with a frosted glass shutter rising; "
     "the red rover lane leads to it; a small delivery rover drives in, seen from behind.", "горизонтальная щель-портал со шторкой"),
    ("seedream", "Winter street, modern building with a curved glass corner, a small rover door with a soft light frame next to the main entrance, "
     "a holographic-free light line on the pavement guiding the rover in, rover seen from behind.", "маленькая дверь у главного входа, световая линия ведёт ровер"),
    ("seedream", "A curved modern building with a long canopy; under the canopy the red rover lane passes through a soft air curtain of light into the building's delivery hall; "
     "the rover drives in from the street, seen three-quarter rear.", "под козырьком полоса уходит сквозь световую завесу"),
]
for i, (m, d, cap) in enumerate(ENTRY_TECH, 1):
    refs = ["e5", "rover-roof", "ball-ref"] if m == "nanobanana" else (["rover-roof", "ball-ref"] if "ball" in d else ["rover-roof"])
    rover_n = "Image 2" if m == "nanobanana" else "Image 1"
    ball = " The golden winged ball is the one from Image 3." if m == "nanobanana" else (" The golden winged ball is the one from Image 2." if "ball" in d else "")
    lead = LOOK if m == "codex" else ""
    add(f"r11-entry-{m[:2]}-{i:02d}", m, refs, lead + "Winter daytime. " + d + " " + INTO + SIZE + ROVER.format(n=rover_n) + ball + " A narrow red rover lane about 1.2 metres wide. " + ARCH_NO,
        cap, "Олег 20.11: ещё въезды, разные технологии, современное здание как в E5")

# ---------- запись ----------
for name, src in SRC.items():
    im = Image.open(src).convert("RGB")
    im.thumbnail((2048, 2048))
    im.save(REF / f"{name}.jpg", quality=92)
P.mkdir(exist_ok=True)
with open(F / "captions-r11.tsv", "w", encoding="utf-8") as cap, open(F / "refs-edit10.tsv", "w", encoding="utf-8") as rf:
    for id_, it in ITEMS.items():
        (P / f"{id_}.txt").write_text(it["prompt"], encoding="utf-8")
        cap.write(f"{id_}\t{it['cap']}\t{it['models']}\t{it['why']}\n")
        rf.write(f"{id_}\t{','.join(it['refs'])}\n")
by = {}
for it in ITEMS.values():
    by[it["models"]] = by.get(it["models"], 0) + 1
print(len(ITEMS), by)
