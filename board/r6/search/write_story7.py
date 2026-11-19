# Раскадровка р7 (ОС агентства 18.11, презентация «комм mosaic» + голосовые Алена): правки лайкнутых кадров под утверждённый ровер.
# Утверждено лайками: ровер seedream/rover2-01; логцентр codex/logcenter2-05 («коробка, ракурс, логцентр») и codex/logcenter2-01 («логцентр»);
# квартира codex/home-05 («наполненная квартира, лифт лаконичный»). Город (шот 5) выбирает Олег из city4/city5 - здесь его нет.
# Правки делаем в Nano Banana Pro и Seedream 5 Pro (Krea), не в GPT: у GPT-правок свой шум (просьба Олега 18.11).
# Рефы: Image 1 - основа кадра, дальше ровер и шарик. Копии 2048 px - refs/edit6/.
# Запуск: py -3.11 write_story7.py
from pathlib import Path
from PIL import Image

F = Path(__file__).parent
P = F / "prompts"
B = F.parent  # r6
REF = F / "refs" / "edit6"

SRC = {
    "logcenter2-01": F / "codex/logcenter2-01.png",
    "logcenter2-05": F / "codex/logcenter2-05.png",
    "home-05": F / "codex/home-05.png",
    "s4-exit-gate": B / "gpt/s4-exit-gate.png",
    "s6-street-port": B / "gpt/s6-street-port.png",
    "rover2-01": F / "seedream/rover2-01.png",
    "ball-ref": B.parent / "r5/ball-ref.png",
}

NOTEXT = "No text, no letters, no numbers, no logos, no brand emblems, no licence plates with characters, no signage text, no watermarks."
CLEAN = ("Photoreal cinematic film still, clean high-end commercial render quality: crisp detail, smooth clean surfaces, no grain, no noise, "
         "no blotchy texture, no AI artefacts. ")
ROVER = ("The delivery rover must be EXACTLY the rover from the rover reference image: a compact rounded capsule about 70 cm tall, body of brushed champagne-coloured metal, "
         "frosted glass front and side panels glowing soft warm white from inside, a dark visor strip across the nose with a thin MTS-red light line running along the nose and both sides, "
         "four large wheels with deep winter tread and brushed silver hub discs, a wide top lid hinged at the back that lifts upward. "
         "Not white plastic, not a box on wheels, no lidar, no sensor bump on top, no face. ")
BALL = ("The hero character is EXACTLY the small golden Christmas ornament ball from the ball reference image: golden ball with a golden cap and loop on top "
        "and two PALE TRANSLUCENT GAUZY WINGS exactly as in the ball reference (not metal, not feathers); it is the warmest light in the frame. ")

ITEMS = {
    "st7-1-logcenter-wide": dict(
        refs=["logcenter2-01", "rover2-01"],
        cap="Шот 1. Общий план логцентра: основа logcenter2-01, лоток с переднего плана убран, роверы заменены на утверждённый",
        prompt=CLEAN + "Edit Image 1. Keep the same high-tech sorting centre exactly: the long bright glass hall, the white robot arms along the conveyor, the cream gift boxes with gold ribbons, "
        "the potted trees, the glass walls and the light. Make it a clean ESTABLISHING wide shot: remove the tray of golden ornaments from the foreground completely and reveal the clean "
        "polished floor and the start of the conveyor line there, the camera a bit higher so the whole length of the hall reads. "
        "Replace EVERY white plastic delivery robot in the hall with the rover from Image 2 (lid closed), several identical rovers of this design waiting in a row along the loading line. "
        + ROVER + NOTEXT),
    "st7-2-ornament-box": dict(
        refs=["logcenter2-05", "rover2-01", "ball-ref"],
        cap="Шот 2. Лоток с шарами: основа logcenter2-05 (лайк: коробка и ракурс), роверы заменены, среди шаров наш шарик",
        prompt=CLEAN + "Edit Image 1. Keep Image 1 as it is - the same low camera angle, the same kraft-and-paper box with golden ornaments in the foreground, the same hall with robot arms, "
        "conveyor, cream gift boxes and warm garland lights, the same light and colours. Change only two things. "
        "1) Replace EVERY white plastic delivery robot along the conveyor with the rover from Image 2, lids closed. " + ROVER +
        "2) In the box, in the front row, one of the ornaments is our hero ball from Image 3 - right now it is still an ORDINARY TOY: its gauzy wings are folded flat against its body, "
        "motionless, only a faint warm glow from inside hints that it is special; same golden cap and loop as the others. " + NOTEXT),
    "st7-3-loading-wings": dict(
        refs=["logcenter2-05", "rover2-01", "ball-ref"],
        cap="Шот 3. Погрузка: рука опускает подарок в открытую крышку ровера, шарик раскрывает крылья",
        prompt=CLEAN + "Use Image 1 as the reference for the place, materials and light: the same bright sorting hall, white robot arms, conveyor, cream gift boxes with gold ribbons, "
        "the box of golden ornaments. New camera: medium shot at the loading line. A white robot arm lowers a cream gift box with a gold ribbon from above into the OPEN top lid of the rover from Image 2. "
        + ROVER + "In the foreground, at the edge of the ornament box, the hero ball rises out of the box: its wings unfold for the first time, a few sparks of warm light, it comes alive and turns towards the rover. "
        + BALL + NOTEXT),
    "st7-4-exit-gate": dict(
        refs=["s4-exit-gate", "rover2-01", "ball-ref"],
        cap="Шот 4. Выезд из ворот логцентра: основа s4, ровер заменён на утверждённый, шарик летит следом",
        prompt=CLEAN + "Edit Image 1. Keep Image 1 as it is - the same low camera, the glass gate of the sorting centre with warm light, the wet snowy plaza, the garlands, "
        "the dark blue winter evening sky with light snow, the futuristic skyline far away, the flying ornament ball. "
        "Replace ONLY the dark six-wheeled delivery robot with the rover from Image 2, in the same place and direction, driving out towards the camera, lid CLOSED, wet reflections under it. "
        + ROVER + "The hero ball flies right behind and above it, following. " + BALL + NOTEXT),
    "st7-6-street-port": dict(
        refs=["s6-street-port", "rover2-01", "ball-ref"],
        cap="Шот 6. Ровер заезжает в стеклянный порт у основания дома: основа s6, ровер заменён на утверждённый",
        prompt=CLEAN + "Edit Image 1. Keep Image 1 as it is - the white flowing facade of the building, the low arched delivery port with the glass doors sliding open and warm light inside, "
        "the wet street, the snowy evening, the warm garlands, the flying ornament ball. "
        "Replace ONLY the dark six-wheeled delivery robot with the rover from Image 2, lid CLOSED, seen from behind in three-quarter view, driving nose-first INTO the open port, away from the camera. "
        + ROVER + "The hero ball flies behind the rover, following it inside. " + BALL + NOTEXT),
    "st7-7-home-girl": dict(
        refs=["home-05", "ball-ref"],
        cap="Шот 7. Девочка и стеклянная колонна: основа home-05 (лайк), из колонны к девочке вылетает шарик",
        prompt=CLEAN + "Edit Image 1. Keep Image 1 exactly as it is - the same cosy apartment, the Christmas tree, the window with the evening city, the girl in the cream knitted sweater "
        "with her face, hair and pose, the slim glass elevator column with the gift box with a red ribbon on its platform, the light and colours. "
        "Change only one thing: the glass door of the column is sliding open and the hero ball from Image 2 flies out of the column towards the girl, at the height of her face, "
        "she looks at it in delight. " + BALL + NOTEXT),
}


def main():
    REF.mkdir(parents=True, exist_ok=True)
    for k, p in SRC.items():
        im = Image.open(p).convert("RGB")
        im.thumbnail((2048, 2048))
        im.save(REF / f"{k}.jpg", quality=92)
    (F / "refs-edit6.tsv").write_text("".join(f"{k}\t{','.join(v['refs'])}\n" for k, v in ITEMS.items()), encoding="utf-8")
    for k, v in ITEMS.items():
        (P / f"{k}.txt").write_text(v["prompt"], encoding="utf-8")
    (F / "captions-story7.tsv").write_text("".join(f"{k}\t{v['cap']}\n" for k, v in ITEMS.items()), encoding="utf-8")
    print(len(ITEMS), " ".join(ITEMS))


if __name__ == "__main__":
    main()
