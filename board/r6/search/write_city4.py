# Промты, рефы и подписи city4-01..04: разнообразие зданий на основе codex/city3-03 (ОС клиента 17.11: город однотипный, «один большой ЖК»; нужны угловатые и обтекаемые формы, хай-тек, частично Заха Хадид, Stone).
# Порядок картинок: Image 1 - основной кадр city3-03 (его правим), дальше доноры зданий. Тот же порядок уходит в Codex (--image), NB (image_urls), Seedream (style_images), Krea-3.
# Запуск: py -3.11 write_city4.py
from pathlib import Path

F = Path(__file__).parent
P = F / "prompts"

NOTEXT = "No text, no letters, no numbers, no logos, no brand emblems, no licence plates with characters, no signage text, no watermarks."

EDIT_HEAD = ("Edit Image 1. Keep Image 1 exactly as it is - the same camera, framing, composition, light, colours, snowfall, evening sky - "
             "and change only the buildings as listed below. The result must look like the same photograph with different architecture, not a new scene. ")

KEEP = ("Keep untouched: the delivery rover in the foreground with its closed lid, the gold-and-pearl futuristic car on the left of the road, the silver sedan, "
        "the glass capsule bus and the cars in the distance, the couple walking in the centre and all other people, the wet promenade with its lit lane and planters, "
        "the stone parapet, the icy river, the warm string lights in the trees, and the Kremlin on the right exactly as in Image 1. Do not add other Moscow landmarks. ")

DIVERSITY = ("The goal: the street must stop looking like one big housing complex. Every building gets its own silhouette, height, material and roofline, "
             "so no two neighbours repeat each other - a premium, believable Moscow of the next ten years, high-tech but real, not sci-fi skyscrapers, no Soviet slabs, "
             "no repeated identical towers, no uniform plain facades. Keep the warm evening light in the windows and the same scale of the street. ")

ITEMS = {
 "city4-01": dict(
    refs=["city3-03", "city2-05", "city-09", "client-22"],
    prompt=EDIT_HEAD + KEEP + DIVERSITY +
     "Changes: keep the big curved glass-and-bronze building on the far left in the foreground. Replace the row of similar curved glass towers behind it with a mix of different buildings: "
     "(1) a sharp angular building of stacked, cantilevered white-and-glass volumes with dramatic overhangs, like the left half of Image 4; "
     "(2) a mid-rise building with a faceted copper-bronze diamond-grid facade and deep angled window frames, like Image 2; "
     "(3) a low flowing pavilion of matte frosted glass that glows warm from inside like a lantern, like Image 3; "
     "(4) keep one or two of the curved glass towers in the distance, but make them different heights. " + NOTEXT,
    cap="Микс доноров: угловатый, медь в ромб, дом-фонарь",
    why="Здания из наших же шотов: медный фасад-ромб из city2-05, дома-фонари из city-09, угловатые консоли с фото клиента 22. Левое здание и весь передний план - как в city3-03."),
 "city4-02": dict(
    refs=["city3-03", "client-17", "client-09", "client-12"],
    prompt=EDIT_HEAD + KEEP + DIVERSITY +
     "Changes: keep the big curved glass-and-bronze building on the far left in the foreground. Replace the row of similar curved glass towers behind it with a mix in the spirit of Zaha Hadid: "
     "(1) a long flowing white building of smooth horizontal bands and ribbon windows that curve around its corners, like Image 2; "
     "(2) a twisted tower of mirror glass with a sculpted opening through its body, like Image 3; "
     "(3) a tower made of stacked oval white rings, each ring outlined with a warm light line, like Image 4; "
     "(4) between them one strictly angular glass building with sharp chamfered corners, so smooth and angular forms alternate. " + NOTEXT,
    cap="Заха Хадид: ленты, кручёное стекло, кольца",
    why="Обтекаемые формы по рефам клиента (фото 9, 12, 17) и одно угловатое здание между ними - клиент просил «не только угловатое, но и обтекаемое»."),
 "city4-03": dict(
    refs=["city3-03", "brickspacer", "city2-01"],
    prompt=EDIT_HEAD + KEEP + DIVERSITY +
     "Changes: keep the big curved glass-and-bronze building on the far left in the foreground. Replace the row of similar curved glass towers behind it with: "
     "(1) a white organic building with a row of tall sculpted arches at street level and snowy terraces with small trees, like the white building in Image 2; "
     "(2) a tall slim tower with vertical fluted glass fins, like the glass towers in Image 2; "
     "(3) one old noble Moscow building of the late 19th century - light stone facade, tall windows, cornice and decorative details - standing between the modern ones, warmly lit; "
     "(4) a soft-brutalist building of light concrete with rounded corners and deep glazed recesses, like Image 3. " + NOTEXT,
    cap="BRICKSPACER: белые арки, стекло, один старый дом",
    why="Направление с экрана Алена (реф BRICKSPACER) и опция со старым «благородным» домом, которую клиент разрешил; мягкий брутализм из city2-01."),
 "city4-04": dict(
    refs=["city3-03"],
    prompt=EDIT_HEAD + KEEP + DIVERSITY +
     "Changes: keep the big curved glass-and-bronze building on the far left in the foreground. Rebuild only the skyline behind it so that every building differs from its neighbours: "
     "a sharp faceted angular block of dark glass; a round drum-shaped building with horizontal white bands; a twisted glass tower; "
     "a stepped building with green snowy terraces; a slender tower with a pointed crown; a low building of light stone and glass. "
     "Mix materials: dark glass, white panels, warm bronze, light stone. Vary the heights strongly. " + NOTEXT,
    cap="Мягкая правка: только силуэты на фоне",
    why="Без доноров, только кадр city3-03: передний план не трогаем, на фоне каждое здание своей формы, высоты и материала. Самый безопасный вариант по консистентности."),
}

def main():
    (F / "refs-edit4.tsv").write_text("".join(f"{k}\t{','.join(v['refs'])}\n" for k, v in ITEMS.items()), encoding="utf-8")
    for k, v in ITEMS.items():
        (P / f"{k}.txt").write_text(v["prompt"], encoding="utf-8")
        assert len(v["cap"]) <= 60, v["cap"]
    (F / "captions-city4.tsv").write_text("".join(f"{k}\t{v['cap']}\t{v['why']} Рефы: {', '.join(v['refs'])}.\n" for k, v in ITEMS.items()), encoding="utf-8")
    print(len(ITEMS))

if __name__ == "__main__":
    main()
