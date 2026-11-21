# р12 (21.11, комментарии Олега на странице отбора р11; refs olegpars/HQ#1943)
#   E5  (r10-entry-nb-01) - взять оригинал, уменьшить ТОЛЬКО ровер: в 2 раза и в 1,5 раза; шарик остаётся. Плюс вариант с уменьшенной дверцей.
#   V2  (r11-entry-co-02) - логичный вариант: ровер меньше и как наш; перед человеком должна читаться дверь, а не окно.
#   V5  (r11-entry-co-05) - диафрагма хороша: вариации на ту же тему, здание должно читаться жилым (сейчас «не похоже на жилое»);
#        дверь для людей и женщина рядом с дверью ровера - оставить.
#   V11 (r11-entry-se-11) - фон заменить на футуристичные здания, как в кадрах города; переднее здание норм; ровер и дверцу чуть меньше.
#   V8  (r11-entry-na-08) - ровер меньше, дверцу меньше.
# Модели: правки - Nano Banana Pro (Krea) и GPT Image (codex, бесплатно), свой текст для каждой; V5 - codex, NB, Seedream.
# Рефы - копии 2048 px в refs/edit11/. Запуск: py -3.11 write_r12.py
from pathlib import Path
from PIL import Image

F = Path(__file__).parent
P = F / "prompts"
REF = F / "refs" / "edit11"
REF.mkdir(parents=True, exist_ok=True)
E9 = F / "refs" / "edit9"

SRC = {
    "e5": F / "nanobanana/r10-entry-nb-01.png",
    "v2": F / "codex/r11-entry-co-02.png",
    "v5": F / "codex/r11-entry-co-05.png",
    "v8": F / "nanobanana/r11-entry-na-08.png",
    "v11": F / "seedream/r11-entry-se-11.png",
    "city": F / "codex/r11-ed-c5-cx.png",
    "rover-roof": E9 / "rover-roof.jpg",
    "ball-ref": E9 / "ball-ref.jpg",
}

NOTEXT = " No text, no letters, no numbers, no logos, no brand emblems, no licence plates with characters, no signage with characters, no watermarks."
SIZE = ("The rover is SMALL: about 70 cm tall - its roof reaches just above an adult's knee - and about 60 cm wide, "
        "clearly smaller than a car and much smaller than a person. ")
ROVER = ("It is the rover from {n} - exactly its design: brushed champagne-silver metal body, opaque brushed metal roof lid, frosted softly glowing side panels, "
         "dark front visor band with thin red light lines, red accents on the wheel arches, four chunky winter tyres. ")
LOOK = ("Photoreal, like a real photograph: matte true-to-life materials, soft natural winter daylight, neutral cool-white palette, "
        "no yellow tint, no gloss, no plastic CGI look. ")
ARCH_NO = "No Kremlin, no Stalinist skyscrapers, no historic buildings, no cyberpunk, no neon. "
INTO = ("The rover is DRIVING INTO the building: we see it from behind or three-quarter rear, its back towards the camera, "
        "its front already entering the doorway. ")
RESID = ("The building must clearly read as a modern RESIDENTIAL apartment building where families live: above the street level there are floors of apartments "
         "with balconies, large apartment windows with curtains, a few windows with warm light, plants and a little snow on the balconies. ")

ITEMS = {}


def add(id_, model, refs, prompt, cap, why):
    ITEMS[id_] = dict(models=model, refs=refs, prompt=prompt + NOTEXT, cap=cap, why=why)


WHY = "Олег 21.11, страница отбора р11"

# ---------- E5: только уменьшить ровер ----------
E5 = [
    ("x2", "E5: ровер в 2 раза меньше, больше ничего",
     "Edit Image 1. Make the rover TWO TIMES SMALLER - half of its current height, width and length - standing on the same spot on the red lane, "
     "facing the same way. After the change the rover's roof is at about one third of the doorway's height. "
     "Change NOTHING else: the same building, the same doorway and glass door, the same golden winged ball in the air, the same lane, pavement, snow, camera and light.",
     "Image 1 is a finished frame of a rover entrance in a modern building. Reproduce it exactly - same building, same doorway, same glass door, "
     "same golden winged ball floating at the doorway, same red lane, pavement, snow, camera and daylight - with exactly one change: "
     "the rover is half its current size (two times smaller in height, width and length), on the same spot of the lane. "
     "Its roof reaches only about one third of the doorway's height. Keep the golden winged ball."),
    ("x15", "E5: ровер в 1,5 раза меньше, больше ничего",
     "Edit Image 1. Make the rover 1.5 TIMES SMALLER - two thirds of its current height, width and length - on the same spot of the red lane, facing the same way. "
     "After the change the rover's roof is a little below half of the doorway's height. "
     "Change NOTHING else: the same building, doorway, glass door, golden winged ball, lane, pavement, snow, camera and light.",
     "Image 1 is a finished frame of a rover entrance in a modern building. Reproduce it exactly - same building, doorway, glass door, "
     "golden winged ball, red lane, pavement, snow, camera and daylight - with exactly one change: the rover is 1.5 times smaller "
     "(two thirds of its current size), on the same spot. Its roof is a little below half of the doorway's height. Keep the golden winged ball."),
    ("door", "E5: ровер в 2 раза меньше и дверца под его размер",
     "Edit Image 1. Make the rover TWO TIMES SMALLER, on the same spot. Make the rover doorway smaller to match the small rover: "
     "a low opening about 1 metre high and 1.2 metres wide in the same facade, with the same thin light frame and glass door, the lift visible inside; "
     "the wall above the opening is continued with the same smooth facade. The red lane narrows to the width of the opening. "
     "Keep everything else: the building above, the golden winged ball, pavement, snow, camera and light.",
     "Image 1 is a finished frame of a rover entrance. Reproduce it - same building, golden winged ball, pavement, snow, camera and daylight - "
     "with two changes: the rover is half its current size; and the rover doorway is rebuilt to fit it - a low opening about 1 metre high "
     "and 1.2 metres wide set into the same smooth facade, with the same thin light frame, glass door and a small lift inside. "
     "The red lane leading to it is about 1.2 metres wide. Keep the golden winged ball near the doorway."),
]
for key, cap, nb, cx in E5:
    add(f"r12-e5-{key}-nb", "nanobanana", ["e5"], nb, cap + " (Nano Banana)", WHY + ": E5 «уменьши ровер в 2 раза и в 1,5 раза, больше ничего»")
    add(f"r12-e5-{key}-cx", "codex", ["e5"], cx, cap + " (GPT Image)", WHY + ": E5 «уменьши ровер в 2 раза и в 1,5 раза, больше ничего»")

# ---------- V2, V8, V11: правки ----------
EDITS = [
    ("v2", ["v2", "rover-roof"], "V2: ровер меньше и как наш, у человека дверь, а не окно",
     "Edit Image 1. Keep the ramp, the rover tunnel, the building, snow, light and the walking man. Change two things: "
     "1) the rover is much smaller - " + SIZE + ROVER.format(n="Image 2") +
     "2) right in front of the walking man there is a clearly readable entrance DOOR for people, not a window: a glass door in a dark metal frame "
     "with a long vertical handle, a small canopy above it and a short path to it; the man walks towards that door.",
     "Image 1 is a finished frame: a rover ramp going down into a tunnel under a modern building, a man walking by. Reproduce it faithfully - "
     "same camera, ramp, tunnel, building, snow and light - with two changes. First, the rover going down the ramp is small: " + SIZE +
     ROVER.format(n="Image 2") + "Second, the man is walking towards an obvious entrance door for people - a framed glass door with a vertical handle "
     "and a canopy above - so it reads as a door, not as a window in the glass wall."),
    ("v8", ["v8", "rover-roof"], "V8: ровер меньше, дверца меньше",
     "Edit Image 1. Make the rover TWO TIMES SMALLER, on the same red lane, and make the rover doorway smaller to fit it - a low opening about 1 metre high, "
     "the same frame light and glass door, the facade continued above. Keep everything else: the glass gallery, building, golden winged ball, pavement, snow, camera, light. "
     "The rover keeps the design of Image 2.",
     "Image 1 is a finished frame of a modern building with a low glass gallery and a rover doorway. Reproduce it - same building, gallery, golden winged ball, "
     "pavement, snow, camera, light - with two changes: the rover is small, " + SIZE + ROVER.format(n="Image 2") +
     "and the rover doorway is rebuilt low and narrow to fit it, about 1 metre high, same light frame and glass door. " + INTO),
    ("v11", ["v11", "city", "rover-roof"], "V11: футуристичный фон как в городе, ровер и дверца чуть меньше",
     "Edit Image 1. Keep the front building with the curved glass corner and the small rover door, the pavement, the red lane and light. "
     "Replace the background buildings (the plain panel apartment blocks) with futuristic white architecture like in Image 2 - parametric towers with curved terraces. "
     "Make the rover a little smaller and the rover door a little smaller in proportion. The rover keeps the design of Image 3.",
     "Image 1 is a finished street frame with a modern building and a small rover door. Reproduce the front building, curved glass corner, pavement and red lane, "
     "but replace the plain panel blocks in the background with futuristic white parametric towers like in Image 2. The rover door is a little smaller; "
     "the rover is small, " + SIZE + ROVER.format(n="Image 3") + INTO + ARCH_NO),
]
for key, refs, cap, nb, cx in EDITS:
    add(f"r12-{key}-nb", "nanobanana", refs, nb, cap + " (Nano Banana)", WHY + ": " + key.upper())
    add(f"r12-{key}-cx", "codex", refs, LOOK + cx, cap + " (GPT Image)", WHY + ": " + key.upper())

# ---------- V5: вариации диафрагмы, здание жилое ----------
V5 = [
    ("codex", "A curved white residential building on a winter day. At street level, a round iris door for rovers opens its blades; next to it a tall door for residents "
     "with a canopy, and a woman with a shopping bag stands at it. The red rover lane leads to the iris door.", "диафрагма в цоколе жилого дома, рядом подъезд и женщина"),
    ("codex", "The corner of a modern residential tower with glass balconies. In the light stone base, a round iris rover door is open, a lift inside; "
     "to the right, the glass entrance of the residents' lobby, a woman in a winter coat walks in.", "угол жилой башни, диафрагма в каменном цоколе"),
    ("codex", "A low-rise modern residential block with terraces and snowy planters. A round iris rover door in the curved base wall next to the residents' entrance, "
     "a woman waits by the entrance; the camera is a little further back so we see three floors of apartments above.", "малоэтажный жилой дом с террасами, камера дальше"),
    ("nanobanana", "Keep the idea and camera of Image 1 - the round iris rover door with blades, the residents' door next to it and the woman standing there - "
     "but the building is clearly residential: change the facade above the doors into floors of apartments.", "как V5, но фасад жилой"),
    ("nanobanana", "Wider view of a modern residential building like the one in Image 1, the whole facade visible: at its base the round iris rover door and the residents' door, "
     "a woman at the door.", "общий план жилого дома с диафрагмой"),
    ("seedream", "Winter day, a modern residential building with balconies, at its base a round iris door for delivery rovers, its blades open, "
     "next to it a residents' entrance with a woman standing; a narrow red lane leads to the iris door.", "жилой дом с диафрагмой (Seedream)"),
]
for i, (m, d, cap) in enumerate(V5, 1):
    if m == "nanobanana":
        refs, rn = ["v5", "rover-roof"], "Image 2"
    elif m == "codex":
        refs, rn = ["v5", "rover-roof"], "Image 2"
        d = "Use Image 1 only as the idea of the iris door, not as a copy. " + d
    else:
        refs, rn = ["rover-roof"], "Image 1"
    lead = LOOK if m == "codex" else ""
    add(f"r12-v5-{m[:2]}-{i:02d}", m, refs, lead + d + " " + RESID + INTO + SIZE + ROVER.format(n=rn) + "A narrow red rover lane about 1.2 metres wide. " + ARCH_NO,
        "по V5: " + cap, WHY + ": V5 «вариации на ту же тему», здание должно читаться жилым")

# ---------- запись ----------
for name, src in SRC.items():
    im = Image.open(src).convert("RGB")
    im.thumbnail((2048, 2048))
    im.save(REF / f"{name}.jpg", quality=92)
P.mkdir(exist_ok=True)
with open(F / "captions-r12.tsv", "w", encoding="utf-8") as cap, open(F / "refs-edit11.tsv", "w", encoding="utf-8") as rf:
    for id_, it in ITEMS.items():
        (P / f"{id_}.txt").write_text(it["prompt"], encoding="utf-8")
        cap.write(f"{id_}\t{it['cap']}\t{it['models']}\t{it['why']}\n")
        rf.write(f"{id_}\t{','.join(it['refs'])}\n")
by = {}
for it in ITEMS.values():
    by[it["models"]] = by.get(it["models"], 0) + 1
print(len(ITEMS), by)
