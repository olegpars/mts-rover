# р10 (20.11, после созвона по монтажу A, refs olegpars/HQ#1943; разбор - HQ/operations/mts-5g/2026-11-20-feedback-r8-call.md)
# Олег 20.11: пачка новых вариантов и творческий поиск, в каждую модель СВОЙ промт (не один и тот же во все).
# Три сцены, у каждой модели 4 своих направления:
#   city  - город: без глянца и «мыльной» иллюстрации, реализм света как у сцены с девочкой; необычное здание на первом плане,
#           фантастичные высотки на втором; выделенная красная полоса для роверов (реф - скрин Олега lane-ref-oleg, ночной -> делаем день);
#           авто на первом плане; день, не жёлтый цветокор, не ночь с бликами (ОС Алена 19.11).
#   entry - въезд: полоса роверов ведёт к отдельному въезду-лифту для ровера в фасаде, не вращающаяся дверь.
#   home  - квартира: большая часть стены - матовое полупрозрачное стекло, за ним выделенный лифт заказов, виден поршень снизу,
#           голографические элементы на стене, открывается стеклянное окошко, девочка сама берёт подарок; роботов нет.
# Модели: codex (GPT Image, подписка), grok (Grok Imagine, подписка, без рефов), nanobanana / seedream / k3 (Krea, сессия в dep-media).
# Рефы - копии 2048 px в refs/edit9/. Запуск: py -3.11 write_r10.py
from pathlib import Path
from PIL import Image

F = Path(__file__).parent
P = F / "prompts"
REF = F / "refs" / "edit9"
REF.mkdir(parents=True, exist_ok=True)
MV = Path("D:/AI_main/Artifacts/copilot-v2-test/2026-11-19/mts-5var/refs")

SRC = {
    "rover-roof": F / "codex/r8-roof.png",
    "ball-ref": F / "refs/edit6/ball-ref.jpg",
    "girl-a": MV / "girl-a.jpg",
    "girl-b": MV / "girl-b.jpg",
    "room-day": MV / "room-day.jpg",
    "home-05": F / "refs/edit6/home-05.jpg",
    "city-12": F / "codex/r9-city-12.png",
    "port-st7-6": F / "nanobanana/st7-6-street-port.png",
    "lane-ref-oleg": REF / "lane-ref-oleg.jpg",
}

NOTEXT = " No text, no letters, no numbers, no logos, no brand emblems, no signage with characters, no watermarks."
LOOK = ("Photoreal, like a real photograph taken today with a full-frame camera: natural matte materials, true-to-life textures, "
        "soft realistic daylight, restrained contrast, NOT glossy, NOT plastic, NOT a shiny CGI render, NOT an illustration, no oversaturation. ")
WINTER_DAY = ("Winter daytime, bright overcast or soft low sun, neutral cool-white palette with natural colours - no yellow or golden colour grade, "
              "no night, no festive illumination, no fairy-light bokeh, dry or lightly snowy surfaces without mirror-like wet reflections. ")
ROVER_TXT = ("The small delivery rover: compact four-wheeled pod about knee height, brushed champagne-silver metal body with an opaque brushed metal roof lid, "
             "frosted softly glowing side panels, a dark visor band at the front with thin red light lines, red accents on the wheel arches, four chunky winter tyres. ")
ROVER_IMG = "The delivery rover is the rover from {n} - exactly its design, shape, materials and red light lines. "
LANE = ("A dedicated rover lane runs along the street: a narrow lane of deep red resin surface, clearly separated from cars and pedestrians by thin embedded light lines, "
        "only small delivery rovers use it. ")
ARCH_NO = "No Kremlin, no historic landmarks, no Soviet buildings, no cyberpunk, no aggressive neon, no flying vehicles, no holograms in the street. "
GIRL_TXT = "A girl of about eight with long light-brown hair in a braid, in a cream knitted sweater. "
GIRL_IMG = "The girl is the girl from {n} - same face, hair and cream knitted sweater. "
BALL_IMG = "The small golden Christmas ball with delicate translucent wings is the one from {n}. "
HOME_NO = ("No robots, no robot arms, no drones inside the apartment. The delivery point must NOT look like a fridge, a microwave, an oven, a cabinet, "
           "a shop display case or a glass column in the middle of the room - it is part of the architecture of the wall. ")

ITEMS = {}


def add(id_, model, refs, prompt, cap, why):
    ITEMS[id_] = dict(models=model, refs=refs, prompt=prompt + NOTEXT, cap=cap, why=why)


WHY_CITY = "созвон 20.11: город без глянца и иллюстративности, необычное здание впереди, фантастичные высотки; ОС 19.11: день, не жёлтый, авто впереди; полоса - скрин Олега"
WHY_ENTRY = "созвон 20.11: вернуть выделенную полосу и отдельный въезд-лифт для ровера вместо вращающейся двери"
WHY_HOME = "созвон 20.11: матовая полупрозрачная стена с лифтом заказов, виден поршень, голо-элементы, окошко открывается, девочка берёт сама"

# ================= ГОРОД =================
# codex - длинный связный текст, рефы: ровер (+ местами база)
CITY_CODEX = [
    (["city-12", "rover-roof"], "Image 1 is our current shot of the embankment: keep its camera, composition, the promenade, river with ice and the people. "
     "Change the architecture and the look: the building in the left foreground becomes a truly unusual sculptural form - a cantilevered, softly twisting volume of matte white "
     "concrete and frosted glass lifted on slender legs over the promenade. The skyline behind becomes fantastic but believable: tall towers with "
     "lattice exoskeletons, sky bridges linking them high up, a tower that narrows in the middle like an hourglass. " + LANE + ROVER_IMG.format(n="Image 2"),
     "набережная из монтажа A: левое здание - консольный изогнутый объём на опорах, высотки с экзоскелетом и мостами между ними"),
    (["rover-roof"], "Eye-level street shot along a wide boulevard of a city of the near future. On the left in the foreground a building whose facade is made of "
     "large twisted vertical fins of pale stone that turn to follow the sun; further along, a building that steps back in huge rounded terraces with birch trees. "
     "In the distance, very tall slender towers with irregular voids cut through them and gardens inside the voids. A sleek glass-and-metal autonomous car "
     "in the near foreground on the road. " + LANE + "Several rovers move in the lane, ours is the nearest. " + ROVER_IMG.format(n="Image 1"),
     "бульвар: фасад из поворотных каменных рёбер, террасы с берёзами, башни со сквозными проёмами-садами, авто впереди"),
    (["rover-roof"], "Show a technology of the future, not just pretty buildings: it is snowing lightly and the whole street is covered in fresh snow - except the "
     "red rover lane, which is heated and perfectly clear and dry, a clean red line cutting through the white city. Rovers drive in it. Around: low wide "
     "buildings with organic rounded glass facades in matte frosted glass, and behind them a cluster of unusual towers of different heights joined by "
     "a ring-shaped sky bridge. Pedestrians in winter coats on the sidewalk. " + ROVER_IMG.format(n="Image 1"),
     "снег везде, кроме подогреваемой красной полосы роверов; кольцевой мост между башнями"),
    (["rover-roof"], "A crossroads seen from a slightly elevated corner. Cars, people and rovers move in their own lanes in perfect order: the red rover lanes "
     "cross the junction with their own small crossing, rovers waiting in a neat line. Corner building in the foreground is a smooth rounded matte-white "
     "form with a deep cut-out arcade at street level; behind, futuristic towers of unexpected shapes - one leaning, one split in two with a bridge in the gap. "
     "A glass capsule shuttle bus waits at a stop. " + ROVER_IMG.format(n="Image 1"),
     "перекрёсток сверху: свои полосы и переход для роверов, башня-наклон и башня, расколотая надвое"),
]
for i, (refs, d, cap) in enumerate(CITY_CODEX, 1):
    add(f"r10-city-cx-{i:02d}", "codex", refs, LOOK + WINTER_DAY + d + ARCH_NO, cap, WHY_CITY)

# nanobanana - короткие правки по картинкам
CITY_NB = [
    (["city-12", "rover-roof"], "Edit Image 1. Keep the camera, composition, river, promenade and people. Make it look like a real photograph, not a render: "
     "remove the gloss and plastic shine, matte real materials, natural overcast winter daylight, no golden tint. Replace the left foreground building with "
     "an unusual futuristic building - flowing, ribbon-like floors of white concrete wrapping around each other. Make the distant towers more fantastic: "
     "taller, sculptural, with sky bridges. Add a red rover lane along the promenade. " + ROVER_IMG.format(n="Image 2"),
     "правка набережной: снять глянец, левое здание - ленточные этажи, высотки фантастичнее, красная полоса"),
    (["lane-ref-oleg", "rover-roof"], "Use Image 1 as the reference for the street and the bright red rover lane. Make it daytime in winter: soft daylight, "
     "no night, no glowing windows, no festive lights. Keep the white organic terraced buildings, but behind them add a few unusual futuristic skyscrapers. "
     "Put a sleek autonomous car in the near foreground. Replace the rover with the rover from Image 2. Matte, realistic, photographic.",
     "реф Олега днём: белые террасы + необычные небоскрёбы позади, авто впереди, наш ровер"),
    (["rover-roof"], "High-angle view from a tall building over a futuristic winter city at midday: a network of thin red rover lanes threads through all the streets, "
     "with tiny rovers on them - the city clearly rebuilt for delivery rovers. Unusual building shapes everywhere, parks with snow, a frozen river. "
     "In the near foreground, one rover in sharp focus at the edge of a lane. " + ROVER_IMG.format(n="Image 1"),
     "вид сверху: сеть красных полос роверов по всему городу"),
    (["rover-roof"], "Street passes through a huge arch cut through the base of a futuristic tower - the tower stands over the road like a gate. "
     "Under the arch: sidewalk, road with a glass autonomous car, and the red rover lane with our rover approaching the camera. Matte stone and frosted glass, "
     "real daylight. " + ROVER_IMG.format(n="Image 1"),
     "улица проходит сквозь арку в основании башни"),
]
for i, (refs, d, cap) in enumerate(CITY_NB, 1):
    add(f"r10-city-nb-{i:02d}", "nanobanana", refs, d + " " + WINTER_DAY + ARCH_NO, cap, WHY_CITY)

# seedream - описательный, короткий; рефы - style_images
CITY_SD = [
    (["rover-roof", "lane-ref-oleg"], "Winter daytime street of a near-future city, white organic terraced buildings with trees on the terraces, between them "
     "a few bold futuristic towers of unusual silhouettes. Bright red dedicated rover lane along the sidewalk, delivery rovers in it, a glass capsule bus, "
     "people in coats. Documentary photo, matte, natural light.",
     "по рефу Олега: органические террасы днём + смелые башни"),
    (["rover-roof"], "A bridge over a frozen river in a near-future city, winter day. The bridge has a separate red lane for small delivery rovers next to "
     "the car lanes and pedestrian path. Ahead, a skyline of fantastic but realistic towers - spiral, stacked, with sky gardens. A glass-and-metal car in the foreground. "
     "Real photograph, overcast light, matte.",
     "мост через реку: отдельная красная полоса роверов, спиральные башни"),
    (["rover-roof"], "Rover hub on a city sidewalk: a small open pavilion where delivery rovers stop and recharge in a row along their red lane, one leaves. "
     "Behind, a building with a facade of hexagonal frosted glass cells and a tower that branches like a tree. Winter day, people pass by. "
     "Photographic, true colours, no gloss.",
     "станция роверов на тротуаре; фасад из сот, башня-дерево"),
    (["rover-roof"], "Low camera at the level of the red rover lane, the rover drives towards camera, shallow depth of field. Background: a calm winter street with "
     "kinetic facade panels, a long low building with a green roof and a very tall slender tower with a gentle twist. Overcast daylight, matte surfaces, realistic.",
     "низкая камера у полосы, ровер на нас, кинетические фасады"),
]
for i, (refs, d, cap) in enumerate(CITY_SD, 1):
    add(f"r10-city-sd-{i:02d}", "seedream", refs, d + " " + ROVER_TXT + ARCH_NO, cap, WHY_CITY)

# k3 - фотографический, с акцентом на объектив и момент
CITY_K3 = [
    (["rover-roof"], "Telephoto 200mm street photograph, compressed perspective: layers of futuristic towers stacked behind each other - perforated, curved, "
     "with bridges - and in front a busy winter street with a red rover lane and our rover in focus. Overcast, snowy air haze, natural colours.",
     "телевик: слои фантастических башен, ровер в фокусе"),
    (["rover-roof"], "35mm photograph, a pedestrian square in winter with a big Christmas tree, the red rover lane curves around the square, a rover passing "
     "a family. Around the square, buildings with soft rounded shapes in pale stone and frosted glass; behind, two very tall towers linked by a glass bridge. Daylight.",
     "площадь с ёлкой, полоса огибает площадь, две башни с мостом"),
    (["rover-roof"], "Wide 24mm shot of a residential street of the future: buildings with cascading balconies full of plants and snow, a cantilevered volume "
     "hanging over the street, the red rover lane along the sidewalk with two rovers, an autonomous glass car parked. Real photo, soft winter light.",
     "жилая улица: каскадные балконы, нависающий объём"),
    (["rover-roof"], "Photograph from a riverside promenade at midday: on the far bank a fantastic skyline - towers shaped like sails, a tower with a hole through "
     "the top, a stepped pyramid of glass; on our side, the red rover lane along the promenade with our rover close to camera, people walking. Matte, realistic.",
     "набережная: на том берегу башни-паруса и башня со сквозным проёмом"),
]
for i, (refs, d, cap) in enumerate(CITY_K3, 1):
    add(f"r10-city-k3-{i:02d}", "k3", refs, d + " " + ROVER_IMG.format(n="Image 1") + WINTER_DAY + ARCH_NO, cap, WHY_CITY)

# grok - только текст
CITY_GK = [
    ("Futuristic but real-looking winter city street, overcast daylight. Foreground left: a building like a stack of offset rounded white slabs. "
     "Background: sculptural towers with exoskeleton lattices and a sky bridge. A red rover lane with small delivery rovers, a sleek glass car in front.",
     "здание из смещённых плит, башни с решёткой"),
    ("Snowy boulevard in a city of 2035, documentary photo: double row of trees, a heated red rover lane free of snow with rovers, people walking, "
     "low organic buildings with frosted glass and very tall twisted towers behind.",
     "заснеженный бульвар, подогреваемая полоса"),
    ("Corner of two streets in a near-future city on a winter morning: a tall building with a huge diagonal void through it, trees growing inside the void; "
     "a red rover lane turning the corner with a rover; a capsule tram passing. Natural colours, matte, realistic.",
     "угловая башня со сквозной диагональной пустотой и деревьями"),
    ("Embankment in a near-future city, winter day, river with ice. Unusual futuristic buildings along the embankment - wave-shaped roofs, terraces, "
     "one building lifted on thin columns over the promenade. A red rover lane along the river with a rover in front, people in coats.",
     "набережная: волнистые крыши, здание на тонких опорах"),
]
for i, (d, cap) in enumerate(CITY_GK, 1):
    add(f"r10-city-gk-{i:02d}", "grok", [], LOOK + WINTER_DAY + d + " " + ROVER_TXT + ARCH_NO, cap, WHY_CITY)

# ================= ВЪЕЗД =================
ENTRY_CODEX = [
    (["port-st7-6", "rover-roof", "ball-ref"], "Image 1 is our old shot of the rover entering a building (evening). Redo it as a winter daytime shot. "
     "The red rover lane on the sidewalk leads straight into a dedicated rover entrance in the facade: a low portal sized only for rovers with a soft light frame, "
     "behind its glass a vertical glass lift shaft for rovers is visible going up the building. Our rover is entering, the golden winged ball flies right behind it. "
     "Next to it - the normal big entrance for people, so the scale difference reads instantly. " + ROVER_IMG.format(n="Image 2") + BALL_IMG.format(n="Image 3"),
     "старый кадр порта днём: полоса -> низкий портал для роверов, за стеклом шахта-лифт, рядом вход для людей, шарик следом"),
    (["rover-roof"], "On the facade of a modern residential building runs a transparent glass lift shaft built only for rovers, from the street to the upper floors. "
     "At street level the red rover lane ends on the lift platform; our rover has just driven onto it and the platform starts to rise behind the glass. "
     "Higher in the shaft another rover is already going up. " + ROVER_IMG.format(n="Image 1"),
     "наружная стеклянная шахта-лифт на фасаде, ровер на платформе"),
    (["rover-roof"], "View from inside a bright building lobby: two elevators side by side - a normal elevator for people and next to it a small glass elevator "
     "for rovers with its own floor marking in red leading from a small glass door in the facade. Our rover rolls into its elevator while a woman waits for hers. "
     + ROVER_IMG.format(n="Image 1"),
     "холл изнутри: лифт для людей и рядом маленький лифт для роверов"),
    (["rover-roof"], "The base of a building has a row of rover bays, like small garages, each with a frosted glass door and a thin light frame; red rover lanes lead "
     "to each. One door slides up and our rover drives in, inside a glass lift cabin is waiting. Snow on the sidewalk, the lanes are clear. " + ROVER_IMG.format(n="Image 1"),
     "ряд боксов для роверов в цоколе, одна дверь поднимается"),
]
for i, (refs, d, cap) in enumerate(ENTRY_CODEX, 1):
    add(f"r10-entry-cx-{i:02d}", "codex", refs, LOOK + WINTER_DAY + d + ARCH_NO, cap, WHY_ENTRY)

ENTRY_NB = [
    (["port-st7-6", "rover-roof", "ball-ref"], "Edit Image 1: make it a winter day with natural light, remove the evening glow and wet reflections. Add a red rover lane on the "
     "pavement leading into the portal. The portal becomes a dedicated rover lift: through its glass we see a lift platform and a vertical shaft. "
     + ROVER_IMG.format(n="Image 2") + BALL_IMG.format(n="Image 3") + "The ball flies in after the rover.",
     "правка старого порта: день, красная полоса, внутри платформа-лифт, шарик влетает"),
    (["rover-roof"], "Wide shot of an apartment building entrance in winter: the people's entrance in the middle, and to the side a small separate rover entrance with "
     "its own red lane coming from the street. A person walks in through the main door while our rover goes into its small door at the same moment. "
     + ROVER_IMG.format(n="Image 1"),
     "два входа рядом: человек в свою дверь, ровер - в свою"),
    (["rover-roof"], "Our rover stands on a round glass platform set into the sidewalk at the end of the red rover lane; the platform is lowering it underground into "
     "the building's delivery level, the glass ring glows softly. Building facade behind with a frosted glass plinth. " + ROVER_IMG.format(n="Image 1"),
     "круглая стеклянная платформа в тротуаре опускает ровер вниз"),
    (["rover-roof"], "The rover passes through a glass airlock vestibule of the rover entrance: a gentle air curtain blows the snow off its body, thin light lines "
     "scan along the frame, a glass lift is open ahead. " + ROVER_IMG.format(n="Image 1"),
     "стеклянный шлюз: воздушная завеса сдувает снег с ровера"),
]
for i, (refs, d, cap) in enumerate(ENTRY_NB, 1):
    add(f"r10-entry-nb-{i:02d}", "nanobanana", refs, LOOK + WINTER_DAY + d + " " + ARCH_NO, cap, WHY_ENTRY)

ENTRY_SD = [
    (["rover-roof", "ball-ref"], "Street level, winter day: the red rover lane turns off the sidewalk into a low glowing portal in a curved stone facade - a doorway made only "
     "for rovers. The rover enters, a small golden winged Christmas ball flies just behind it. Realistic photo, matte.",
     "полоса сворачивает в низкий портал в изогнутом фасаде, шарик следом"),
    (["rover-roof"], "Courtyard of a residential block, winter: the red rover lane runs across the courtyard to a rover hub door with a glass lift visible inside, "
     "kids play in the snow nearby. Natural daylight, real photo.",
     "двор: полоса через двор к двери-хабу с лифтом"),
    (["rover-roof"], "Glass atrium of a residential building seen from the ground floor: a transparent lift shaft only for rovers rises through the atrium, our rover "
     "goes up inside it with a gift, residents below. Daylight from the glass roof.",
     "атриум: прозрачная шахта для роверов, ровер едет вверх"),
    (["rover-roof"], "Close low angle at the threshold of a dedicated rover entrance: the frosted glass shutter slides up, the red lane continues inside onto a "
     "lift platform, our rover rolls in. Snowflakes, soft daylight, matte materials.",
     "низкий ракурс у порога: шторка поднимается, полоса заходит на платформу"),
]
for i, (refs, d, cap) in enumerate(ENTRY_SD, 1):
    add(f"r10-entry-sd-{i:02d}", "seedream", refs, d + " " + ROVER_TXT + ARCH_NO, cap, WHY_ENTRY)

ENTRY_K3 = [
    (["rover-roof"], "Photograph, 35mm: a modern building on a winter day with a narrow vertical glass strip running up its facade - a rover lift; at the bottom the red "
     "rover lane ends at its door and the rover is entering.", "узкая стеклянная полоса-лифт по фасаду"),
    (["rover-roof"], "Photograph, 50mm, eye level: two doors in one facade - a tall door for people and a small rover door beside it with a light frame and a red lane; "
     "the rover enters, a man with a dog watches.", "две двери в одном фасаде, человек с собакой смотрит"),
    (["rover-roof"], "Photograph, 24mm, wide: building plinth with three rover entrances side by side, red lanes lead from the street to each, one rover entering, "
     "another leaving empty. Snow, winter daylight.", "три въезда для роверов, один заезжает, другой выезжает"),
    (["rover-roof", "ball-ref"], "Photograph, 85mm, shallow focus: the rover disappears into its glowing rover portal, in sharp focus in the foreground the golden "
     "winged Christmas ball flies after it. Winter daylight.", "крупно шарик летит за ровером в портал"),
]
for i, (refs, d, cap) in enumerate(ENTRY_K3, 1):
    ball = BALL_IMG.format(n="Image 2") if "ball-ref" in refs else ""
    add(f"r10-entry-k3-{i:02d}", "k3", refs, d + " " + ROVER_IMG.format(n="Image 1") + ball + WINTER_DAY + ARCH_NO, cap, WHY_ENTRY)

ENTRY_GK = [
    ("Winter day, residential street of the near future: a red rover lane on the sidewalk leads to a small dedicated rover entrance in the building - a low glass portal "
     "with a light frame and a visible glass lift inside. A delivery rover is driving in.", "низкий стеклянный портал с лифтом внутри"),
    ("A building facade with an external transparent elevator shaft just for delivery rovers, several rovers going up and down inside it like beads, the red lane at "
     "its foot on the street. Daylight, winter.", "наружная шахта, роверы как бусины"),
    ("Side by side: a normal lift for people and a small lift for delivery rovers in a bright lobby, a rover entering its lift, a red line on the floor guides it from the street door.",
     "в холле лифт людей и лифт роверов"),
    ("Snowy sidewalk, the red rover lane is clear of snow and ends at a frosted glass door in the building base that slides upward as the rover approaches.",
     "дверь из матового стекла поднимается перед ровером"),
]
for i, (d, cap) in enumerate(ENTRY_GK, 1):
    add(f"r10-entry-gk-{i:02d}", "grok", [], LOOK + d + " " + ROVER_TXT + ARCH_NO, cap, WHY_ENTRY)

# ================= КВАРТИРА =================
HOME_LIGHT = ("Bright winter daytime in a spacious modern apartment: big windows with a snowy futuristic city outside, a decorated Christmas tree, "
              "light warm-neutral interior, soft natural light. ")
HOME_CODEX = [
    (["room-day", "girl-a", "ball-ref"], "Interior like Image 1. A large part of the living-room wall is made of matte, semi-transparent frosted glass. Behind the "
     "frosted glass the silhouette of a dedicated delivery lift is visible: a slim vertical shaft and a piston-like column below a platform that has just lifted a "
     "gift box with a red ribbon up from below. At the girl's chest height a clear glass window in the wall slides open and the girl takes the gift out herself. "
     "Faint holographic light lines on the frosted glass frame the window. " + GIRL_IMG.format(n="Image 2") + BALL_IMG.format(n="Image 3") + "The ball sits on top of the box.",
     "матовая стена, силуэт шахты и поршня, окошко открылось, девочка достаёт подарок, шарик на коробке"),
    (["home-05", "girl-b"], "Use Image 1 only for the style of the apartment (warm, full, cosy), but in daylight and WITHOUT the glass column. Instead, the wall beside "
     "the tree is a floor-to-ceiling panel of frosted glass with a soft gradient - frosted at top and bottom, a clear band in the middle at the height of a child. "
     "Inside the clear band a platform carrying a gift has just stopped; below it we see the polished piston that lifted it from the floor below. "
     + GIRL_IMG.format(n="Image 2") + "She reaches towards the glass as a small pane opens.",
     "стена с градиентом матовости, прозрачная полоса на уровне ребёнка, виден поршень"),
    (["room-day", "girl-a"], "The moment before: the girl stands in front of a wide frosted-glass wall section; behind the glass, blurred, a gift box is rising on a "
     "piston platform from below, and a soft holographic ring of light on the glass shows where it will stop. Light snow behind the windows. "
     + GIRL_IMG.format(n="Image 2"),
     "момент до: за матовым стеклом поднимается коробка, голо-кольцо показывает, где остановится"),
    (["room-day", "girl-b", "ball-ref"], "Hallway of the apartment by the front door: a section of the wall is a frosted-glass delivery panel with a thin vertical lift "
     "shaft visible behind it. A clear glass hatch has opened like an iris; the girl in socks takes out a gift box with a red ribbon. "
     + GIRL_IMG.format(n="Image 2") + BALL_IMG.format(n="Image 3") + "The ball flies out after the box.",
     "прихожая: стеклянный люк открывается диафрагмой, шарик вылетает следом"),
]
for i, (refs, d, cap) in enumerate(HOME_CODEX, 1):
    add(f"r10-home-cx-{i:02d}", "codex", refs, LOOK + HOME_LIGHT + d + " " + HOME_NO, cap, WHY_HOME)

HOME_NB = [
    (["room-day", "girl-a", "ball-ref"], "Edit Image 1: add into the right wall a large frosted semi-transparent glass panel from floor to ceiling. Through it we see the "
     "shadow of a lift shaft and a piston below a platform with a gift box. A glass window in the panel is open, the girl from Image 2 holds the gift with a red ribbon. "
     + BALL_IMG.format(n="Image 3") + "The ball is perched on the box. Delicate holographic outline around the window.",
     "правка дневной квартиры: матовая панель во всю высоту, окошко открыто, девочка с подарком"),
    (["room-day", "girl-b"], "Use the apartment from Image 1. Side view along the wall: the frosted glass wall has a narrow clear slot, and we see in profile the whole "
     "mechanism behind it - a vertical shaft, a telescopic piston pushing a platform up with the gift. The girl from Image 2 waits, hands on the glass.",
     "вид сбоку вдоль стены: весь механизм в профиль, девочка ждёт"),
    (["home-05", "girl-a"], "Keep the cosy style of Image 1, make it daylight, remove the glass column. Put the delivery point into the wall next to the bookshelves: "
     "a vertical strip of frosted glass with softly glowing holographic markers; a small clear glass door is sliding open with the gift inside. "
     + GIRL_IMG.format(n="Image 2"),
     "вертикальная полоса матового стекла у стеллажа, голо-метки, дверца открывается"),
    (["room-day", "girl-b"], "Close-up: the girl's hands taking a gift with a red ribbon out of an open glass window in a frosted glass wall; behind, out of focus, the "
     "piston and shaft. Daylight. " + GIRL_IMG.format(n="Image 2"),
     "крупно руки девочки забирают подарок из окошка"),
]
for i, (refs, d, cap) in enumerate(HOME_NB, 1):
    add(f"r10-home-nb-{i:02d}", "nanobanana", refs, LOOK + d + " " + HOME_NO, cap, WHY_HOME)

HOME_SD = [
    (["room-day", "girl-a", "ball-ref"], "Daylight apartment, Christmas tree. A whole wall section is frosted translucent glass with a dedicated delivery lift behind; "
     "a glass window opens and the girl takes the gift box with a red ribbon herself; a golden winged ball sits on the box. Real photo.",
     "стена из матового стекла целиком, окно, девочка, шарик"),
    (["room-day", "girl-b"], "Living room with frosted glass wall, behind it a lit shaft; the gift rises on a slim piston, its silhouette clearly readable through the frost. "
     "The girl watches with joy. Natural colours.", "силуэт подарка на поршне сквозь матовое стекло"),
    (["home-05", "girl-a"], "Cosy full apartment by day, the delivery wall is milky glass with thin holographic lines drawing a window shape; the window slides aside, gift inside, "
     "girl reaches in. No glass column, no robots.", "голо-линии рисуют окно на молочном стекле"),
    (["room-day", "girl-b", "ball-ref"], "Wide shot of the apartment: on the far wall a tall frosted glass panel glows softly, the open glass hatch, the girl walking away from it "
     "holding the gift, the winged golden ball flying beside her.", "общий план: девочка уходит с подарком, шарик рядом"),
]
for i, (refs, d, cap) in enumerate(HOME_SD, 1):
    add(f"r10-home-sd-{i:02d}", "seedream", refs, d + " " + GIRL_TXT + HOME_NO, cap, WHY_HOME)

HOME_K3 = [
    (["room-day", "girl-a"], "Photograph, 35mm, daylight interior: a frosted glass wall section with a clear window that has just opened, a gift box on a platform raised by a "
     "visible piston behind the glass, the girl taking it out.", "35 мм: окно открыто, виден поршень"),
    (["room-day", "girl-b"], "Photograph, 50mm, over the girl's shoulder: in front of her a wall of matte translucent glass with a softly glowing holographic outline; "
     "behind the frost the platform with the gift arrives from below.", "через плечо девочки: подарок приезжает снизу"),
    (["home-05", "girl-a"], "Photograph, 24mm, full cosy apartment by day without any glass column: in the wall by the tree a large frosted panel with a lift inside; "
     "the girl holds the gift, light snow outside.", "общий 24 мм: панель у ёлки, девочка с подарком"),
    (["room-day", "girl-b", "ball-ref"], "Photograph, 85mm, shallow focus: the girl smiling, the gift in her hands, the golden winged ball landing on the ribbon; "
     "behind her, soft, the frosted glass wall with the open window.", "85 мм: улыбка, шарик садится на бант"),
]
for i, (refs, d, cap) in enumerate(HOME_K3, 1):
    girl = GIRL_IMG.format(n="Image 2")
    ball = BALL_IMG.format(n="Image 3") if "ball-ref" in refs else ""
    add(f"r10-home-k3-{i:02d}", "k3", refs, d + " Apartment style from Image 1. " + girl + ball + HOME_NO, cap, WHY_HOME)

HOME_GK = [
    ("Bright modern apartment in winter daylight, Christmas tree, big windows on a futuristic snowy city. A section of the wall is frosted semi-transparent glass with a "
     "delivery lift inside; through it you see a piston lifting a gift box. A small glass window opens and a girl takes the gift.",
     "матовая стена, поршень, окно открывается"),
    ("A girl stands in front of a milky glass wall in her living room; a soft holographic ring glows on the glass where the gift is arriving from below on a slim lift.",
     "голо-кольцо на молочном стекле"),
    ("Kitchen-free minimalist living room: the delivery lift is built into the wall as a vertical frosted glass strip from floor to ceiling, open window with the gift, "
     "a girl takes it, winter daylight.", "вертикальная стеклянная полоса от пола до потолка"),
    ("Close-up of a girl's hands lifting a gift with a red ribbon from an opened glass niche in a frosted wall, the lift mechanism softly visible behind.",
     "крупно руки и окошко"),
]
for i, (d, cap) in enumerate(HOME_GK, 1):
    add(f"r10-home-gk-{i:02d}", "grok", [], LOOK + d + " " + GIRL_TXT + HOME_NO, cap, WHY_HOME)

# ================= запись =================
for name, src in SRC.items():
    dst = REF / f"{name}.jpg"
    if dst.exists() and name == "lane-ref-oleg":
        continue
    im = Image.open(src).convert("RGB")
    im.thumbnail((2048, 2048))
    im.save(dst, quality=92)

P.mkdir(exist_ok=True)
with open(F / "captions-r10.tsv", "w", encoding="utf-8") as cap, open(F / "refs-edit9.tsv", "w", encoding="utf-8") as rf:
    for id_, it in ITEMS.items():
        (P / f"{id_}.txt").write_text(it["prompt"], encoding="utf-8")
        cap.write(f"{id_}\t{it['cap']}\t{it['models']}\t{it['why']}\n")
        if it["refs"]:
            rf.write(f"{id_}\t{','.join(it['refs'])}\n")
by = {}
for it in ITEMS.values():
    by[it["models"]] = by.get(it["models"], 0) + 1
print(len(ITEMS), by)
