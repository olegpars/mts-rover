# Промты city5: убрать Кремль и Красную площадь из трёх кадров, отобранных Олегом на согласование 18.11 (ОС Алена 18.11: «Давай красную площадь уберем? Написали в презе что сомнительно»).
# Основы: nanobanana/city4-01, nanobanana/city4-02, seedream/city4-04 (копии 2048 px в refs/edit5/). На каждую основу 3 замены Кремля: 1 - мост, 2 - новостройки на том берегу, 3 - парк.
# Один реф (сама основа, Image 1) - тот же для Codex (--image), Nano Banana (image_urls), Seedream (style_images).
# Запуск: py -3.11 write_city5.py
from pathlib import Path

F = Path(__file__).parent
P = F / "prompts"

NOTEXT = "No text, no letters, no numbers, no logos, no brand emblems, no licence plates with characters, no signage text, no watermarks."

HEAD = ("Edit Image 1. Keep Image 1 exactly as it is - the same camera, framing, composition, light, colours, snowfall, evening sky, "
        "every building on the left and in the middle, the delivery rover with its closed lid, the gold-and-pearl car, the other cars and the bus, "
        "the couple and all other people, the wet promenade with its lit lane, the stone parapet and the icy river in the foreground - "
        "and change only the far right part of the frame described below. The result must look like the same photograph. ")

NOKREMLIN = ("Remove the Kremlin completely: no red brick walls, no towers with spires or stars, no golden domes, no cathedrals, no bell tower, "
             "no churches and no other recognisable Moscow landmarks anywhere in the frame. ")

FIX = {
    "1": ("most", "мост",
          "On the right, where the Kremlin was, the river continues into the distance and an elegant modern pedestrian bridge crosses it: "
          "a slender white-and-steel arch with warm light lines along its deck and a few people walking on it; behind the bridge on the far bank "
          "stand low modern buildings with warm windows. The bridge is new architecture, not a copy of any existing bridge. "),
    "2": ("bereg", "новостройки на том берегу",
          "On the right, where the Kremlin was, the far bank of the river is built up with modern premium mid-rise buildings in the same spirit as the street: "
          "each with its own silhouette and material - one with soft rounded glass corners, one angular with dark glass, one with light stone and terraces - "
          "warm lit windows reflecting in the icy river, a lit embankment along the far bank. Nothing taller than the buildings on our side. "),
    "3": ("park", "парк на том берегу",
          "On the right, where the Kremlin was, the far bank of the river is a snowy city park: trees wrapped in warm string lights, lamp-lit paths, "
          "a low flowing glass pavilion glowing warm among the trees, and far behind it a distant soft skyline of modern towers in the evening haze. "),
}

BASES = {
    "a": ("city4-01-nanobanana", "01 Nano Banana (микс)"),
    "b": ("city4-02-nanobanana", "02 Nano Banana (Хадид)"),
    "c": ("city4-04-seedream", "04 Seedream (силуэты)"),
}

ITEMS = {}
for bk, (base, bcap) in BASES.items():
    for fk, (slug, fcap, text) in FIX.items():
        ITEMS[f"city5-{bk}{fk}"] = dict(refs=[base], prompt=HEAD + NOKREMLIN + text + NOTEXT,
                                       cap=f"{bcap}: вместо Кремля {fcap}")

def main():
    (F / "refs-edit5.tsv").write_text("".join(f"{k}\t{','.join(v['refs'])}\n" for k, v in ITEMS.items()), encoding="utf-8")
    for k, v in ITEMS.items():
        (P / f"{k}.txt").write_text(v["prompt"], encoding="utf-8")
    (F / "captions-city5.tsv").write_text("".join(f"{k}\t{v['cap']}\tОснова {v['refs'][0]}; убрать Кремль по ОС Алена 18.11.\n" for k, v in ITEMS.items()), encoding="utf-8")
    print(len(ITEMS), " ".join(ITEMS))

if __name__ == "__main__":
    main()
