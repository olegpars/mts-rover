# МТС 5G, раунд 6. ОС агентства 16.11 + клиента 17.11 (TG 140-170) + созвон с Аленом 17.11.
# Пачка A: ассеты и ключевые решения. Канал - GPT Image через Codex по подписке, 0 кредитов, без повторов.
import pathlib
R = pathlib.Path(__file__).parent
P = R / "prompts"; P.mkdir(exist_ok=True)
C = "../r6/client-2026-11-17/photos/"
def ph(n):
    return next((R / "client-2026-11-17" / "photos").glob(f"photo_{n}@*.jpg")).as_posix()

NOTXT = "No text, no letters, no numbers, no logos, no brand emblems or badges anywhere, no licence plates."
BG = ("BACKGROUND: a perfectly flat, even, pure light grey #E6E6E6 seamless studio background with no gradient, no floor line, no props. "
      "Keep at least 10% empty margin around the object. Photoreal 3D product render, shot like an automotive press photo. " + NOTXT)
RED = "MTS red (#E30611)"
ROVER = ("Product design ASSET: a single autonomous sidewalk delivery rover, isolated, front three-quarter view from slightly above "
         "(camera about 1 m high, rover turned 30 degrees to the left), whole rover in frame, centred, landscape 16:9. Soft studio light, subtle contact shadow. "
         "Direction from the client: LESS PLASTIC, MORE METAL - white plastic looks cheap. Brushed and bead-blasted aluminium, satin metallic paint, "
         "dark tinted glass, black rubber seals, precise panel gaps, machined details. Accent colour is " + RED + " used sparingly (thin lines, small details), NO orange anywhere. "
         "A real engineered product of about 2030, NOT a cartoon: no eyes, no face, no cute proportions. About 60 cm tall. "
         "Winter-capable: real deep-tread tyres, good ground clearance. The CARGO LID IS ON THE TOP and opens upward (a hand places a gift in from above); "
         "the lid seam is visible around the top. NO lidar puck, NO dome, NO lamp or bump on the top - the top is a clean lid. "
         "Sensors are flush in a thin dark-glass band. One slim white status light line. ")
A = {
 # --- Ровер: база - отмеченный клиентом e-r3-grok («технический, без датчика сверху», слайд 4) ---
 "rv1-grok-metal": (ROVER + "EDIT the attached rover: keep EXACTLY its silhouette, proportions, six-wheel layout and top lid. Change the materials: "
     "all white plastic panels become brushed aluminium / satin silver metal, the dark parts become graphite anodised metal, every orange detail becomes thin " + RED + " accents. "
     "Change the WHEELS to a different, more premium design: dark machined metal rims with aero covers and slim tyres with deep winter tread. " + BG, ["../r5/rovers2/e-r3-grok-v1.png"]),
 "rv2-grok-graphite": (ROVER + "Use the attached rover as the base for the silhouette and six-wheel layout. Re-design it in a DIFFERENT COLOUR: deep graphite / dark titanium metallic body, "
     "a top lid of smoked dark glass in a thin aluminium frame, " + RED + " thin light line around the lower body, brushed aluminium wheel covers. Premium and serious. " + BG, ["../r5/rovers2/e-r3-grok-v1.png"]),
 "rv3-pod-silver": (ROVER + "Use the attached reference photos (client references) for the MOOD only - compact metal delivery pods with big glass front and big tyres. "
     "Design a NEW four-wheel rover: a compact rounded box of satin silver aluminium, a large dark glass front panel with the sensor band inside, "
     "big all-terrain tyres in flush arches, a flat aluminium top lid, " + RED + " thin accent line. Light, laconic, premium. Not a copy of any reference, no logos. " + BG,
     [ph(15), ph(14)]),
 "rv4-soft-metal": (ROVER + "Use the attached rover as the base for the soft tall silhouette only (the agency likes soft forms). Make it NOT cartoonish by materials: "
     "satin silver metallic body, dark glass sensor band instead of a face, graphite lower body, dark metal wheels with winter tyres, " + RED + " thin accents, flat metal top lid. " + BG,
     ["../r5/rovers2/n1-soft-gpt.png"]),
 # --- Техника: стекло преобладает, металл, легко и лаконично, не летает ---
 "tp1-lounge-car": ("Product design ASSET: a single autonomous driverless LOUNGE car of about 2032, isolated, front three-quarter view, whole car in frame, landscape 16:9. "
     "Use the FIRST attached image as the base design (the client liked it) and the SECOND as the mood: GLASS DOMINATES - a huge panoramic glass canopy, "
     "light laconic body of pearl white and satin silver metal, flush wheels, thin light lines, inside facing lounge seats, no steering wheel. Light, elegant. Drives on wheels, never flies. " + BG,
     ["../r5/tech2/y3-lounge-car-far-grok-clean.png", ph(1)]),
 "tp2-cargo-van": ("Product design ASSET: a single autonomous electric cargo van of about 2032, isolated, front three-quarter view, whole van in frame, landscape 16:9. "
     "Use the attached image as the base design (the client liked it), but lighter and more premium: brushed aluminium and pearl metal instead of beige plastic, "
     "large dark glass front and a glass strip along the side, thin light lines, no driver cabin, flush wheels. " + BG, ["../r5/tech2/x5-cargo-far-gpt.png"]),
 "tp3-tram": ("Product design ASSET: a single modern city tram of about 2032, isolated, side three-quarter view, the whole tram (three articulated sections) in frame, landscape 16:9. "
     "Use the attached client references for the mood: GLASS DOMINATES - floor-to-roof glass sides, a smooth glass nose, a thin satin silver and white metal frame, "
     "very light and laconic, low floor. Not a copy of the references, no route boards with text. " + BG, [ph(2), ph(3)]),
 "tp4-bus": ("Product design ASSET: a single autonomous electric city bus of about 2032, isolated, front three-quarter view, whole bus in frame, landscape 16:9. "
     "GLASS DOMINATES: a rounded glass front, glass sides and a glass roof strip, a slim pearl white and satin silver metal frame, soft streamlined form, no driver cabin, flush wheels. "
     "Must NOT look like an ordinary minibus or marshrutka. " + BG, [ph(2)]),
 "tp5-private-cars": ("Product design ASSET: two DIFFERENT private electric cars of about 2032 side by side with a gap, isolated, three-quarter view, both whole in frame, landscape 16:9. "
     "Left: a low sleek coupe in pearl white with a full glass canopy and flowing body (mood of the first reference). Right: a faceted angular car in raw brushed stainless steel "
     "with dark glass (mood of the second reference). Different silhouettes, both light and laconic, glass and metal. Not copies of the references. " + BG, [ph(1), ph(6)]),
 # --- Город: за основу вариант 1 (слайд 7), архитектура в духе Хадид частично, застройщик Stone; на уровне улицы те же формы ---
 "ct1-avenue": ("Use the FIRST attached image as the reference for camera height, angle and avenue layout. Use the OTHER attached images as references for the ARCHITECTURE. "
     "Create a NEW photoreal photo of a wide avenue in a northern capital of about 2035: futuristic flowing architecture in the spirit of Zaha Hadid integrated PARTIALLY - "
     "several landmark buildings with sweeping white curved facades, horizontal flowing bands and glass, mixed with sleek contemporary glass towers with dynamic angled facades "
     "and light stone mid-rise buildings; every building different, rich roof details, terraces with snowy greenery; NOT monotone blocks, NOT Soviet or prefab panel buildings. "
     "Street: a glass tram, an autonomous glass bus, a driverless lounge car, a cargo van, private EVs - every vehicle different, NEVER rows of identical vehicles, all driving on the ground in correct lanes. "
     "Small metal delivery rovers in a lit sidewalk lane. Many diverse pedestrians. Winter evening, the sky DARK and moody blue, light snow falling, wet clean asphalt, NO snowdrifts, "
     "warm window light and festive garlands, the architecture clearly readable. " + NOTXT + " No flying cars, no drones, no neon, no Kremlin, no Stalinist buildings.",
     ["../r5/krea/nbpro/c1-city-tech-v1.jpg", ph(17), ph(10), ph(22)]),
 "ct2-street": ("Use the attached images as references for the ARCHITECTURE. Create a NEW photoreal photo at SIDEWALK LEVEL in the same futuristic city: right next to the camera "
     "a building in the spirit of Zaha Hadid - a sweeping white curved facade with flowing horizontal bands and glass, a warm lit lobby; the futuristic forms continue down to street level, "
     "the sidewalk itself follows the curves. A dedicated lit lane for small delivery rovers; one brushed-metal rover about 60 cm tall with a top lid drives in it. "
     "Diverse pedestrians, every person different. On the street a glass tram and different autonomous cars. Winter evening, DARK moody blue sky, light snow, NO snowdrifts, "
     "wet reflections, warm festive garlands. " + NOTXT, [ph(10), ph(17), ph(18)]),
 "ct3-avenue-stone": ("Use the FIRST attached image as the reference for camera height, angle and avenue layout, the OTHERS for architecture. Create a NEW photoreal photo of the avenue "
     "as a CALMER option: premium contemporary towers like those of a top Moscow developer - tall glass towers with dynamic angled and rippled facades, white curved accents, "
     "one flowing Hadid-like landmark in the middle distance; all buildings different. Glass tram, varied autonomous vehicles (no identical rows), metal delivery rovers in a lit lane, "
     "diverse pedestrians. Winter evening, DARK blue sky, light snow, NO snowdrifts, warm windows and garlands. " + NOTXT + " No flying cars, no Stalinist buildings.",
     ["../r5/krea/nbpro/c1-city-tech-v1.jpg", ph(22), ph(9)]),
 # Реф Алена с созвона 17.11 (презентация BRICKSPACER, «в эту сторону нужно идти»): белые органические арки с зеленью, стеклянные башни, одно старое здание
 "ct4-avenue-brick": ("Use the FIRST attached image as the main reference for the ARCHITECTURAL STYLE and street mood (the agency's direction), the SECOND for flowing Hadid-like forms. "
     "Create a NEW photoreal photo of a wide avenue in a northern capital of about 2035, camera at human eye level in the middle of the avenue looking along it: on one side a long "
     "white organic building with sweeping arched openings, terraces with snowy greenery and warm-lit glass shops at street level; on the other side slim glass towers with soft vertical "
     "fins and one restored noble classical building in light stone; flowing white sculptural towers in the distance; every building different. Street: a white glass autonomous pod shuttle, "
     "a driverless lounge car, a glass tram line, different vehicles, never identical rows; a brushed-metal delivery rover with a top lid in a lit sidewalk lane; diverse pedestrians. "
     "WINTER evening: DARK moody blue sky, light snow falling, wet clean asphalt, NO snowdrifts, warm window light, festive garlands. " + NOTXT + " No flying cars, no drones.",
     ["client-2026-11-17/screen/city-ref-brickspacer-v1.png", ph(18)]),
 "ct5-street-brick": ("Use the FIRST attached image as the main reference for the ARCHITECTURAL STYLE. Create a NEW photoreal photo at SIDEWALK LEVEL, low camera close to the ground: "
     "along a white organic building with sweeping arched openings, snowy greenery on its terraces and warm-lit glass shops, a dedicated lit sidewalk lane where a brushed-metal delivery rover "
     "about 60 cm tall with a top lid drives towards the camera; the curved white arches tower above it so the futuristic architecture is read right at street level. "
     "Diverse pedestrians, every person different. WINTER evening, DARK blue sky, light snow, NO snowdrifts, wet reflections, warm garlands. " + NOTXT,
     ["client-2026-11-17/screen/city-ref-brickspacer-v1.png", "../r5/rovers2/e-r3-grok-v1.png"]),
 # --- Логцентр: общий план, коробка для шариков не пластиковая ---
 "lg1-wide": ("Use the attached images as references for the technology style of the robot arms and conveyor units. Create a NEW photoreal WIDE ESTABLISHING shot of a huge "
     "high-tech sorting centre of about 2032, high camera looking across the hall so the location reads at once: long lines of white and aluminium conveyors with glowing light lines, "
     "rows of robot arms, a spiral conveyor tower, a loading line where robot arms place gift boxes from above into small brushed-metal delivery rovers with top lids, "
     "rovers driving out through a wide glass gate. Clean, precise, cool white light with a few warm golden garlands along the gallery, no Christmas tree. "
     "Behind a tall glass wall - a dark winter evening city with light snow. Serious and real, not a toy factory. " + NOTXT,
     ["../client-pins/logcenter-2-helix-units.jpg", "../client-pins/logcenter-1-arm-closeup.jpg"]),
 "lg2-ornament-case": ("Use the attached image as the reference for the scene and composition. Create a NEW photoreal close-up of the same moment on the conveyor of a high-tech sorting centre, "
     "but the container with the golden ornaments is NOT plastic: a premium case of brushed aluminium with a dark-green velvet lining and individual cradles for each ornament, "
     "a thin warm light line along its edge, like a jewellery case. Among identical golden ornaments ONE ornament ball has just grown small golden wings and lifts out of its cradle - "
     "it is clearly our character. A robot arm in the background places a gift box into the top lid of a brushed-metal delivery rover. " + NOTXT,
     ["../r5/ball/b2-tray-conveyor-gpt-v1.png", "../r5/ball-ref.png"]),
 # --- Стена доставки: часть стены прозрачная, подарок приезжает по ней на платформе (предложение клиента); голо-дверь - вариант Олега ---
 "hd1-glass-wall": ("Use the FIRST attached image as the reference for the apartment, the girl, her clothes and the camera (the client chose this apartment). Use the SECOND for the small golden winged ball. "
     "Create a NEW photoreal photo of the same apartment and girl: a vertical part of the wall is a TRANSPARENT GLASS SHAFT built flush into the wall, framed in thin brushed metal; "
     "inside it a wrapped gift box rides up on a small glowing platform and arrives at the girl's chest height, a glass panel slides aside and the girl reaches for the gift, delighted. "
     "The small golden winged ball flies near the gift. Neutral soft light in the room (the client prefers daylight-neutral light), a Christmas tree and garland, a robot dog lies far in the background, "
     "outside the window a DARKER moody winter evening city with futuristic curved buildings, light snow. No floating holograms. " + NOTXT,
     ["../r5/apartment3/f2-hologram-panel-gpt-noholo.png", "../r5/ball-ref.png"]),
 "hd2-holo-panel": ("Use the FIRST attached image as the reference for the apartment, the girl, her clothes and the camera. Use the SECOND for the small golden winged ball. "
     "Create a NEW photoreal photo of the same apartment and girl: in the wall a waist-high delivery opening closed by a HOLOGRAPHIC PANEL - a flat vertical plane of a fine glowing "
     "cyan-white grid of light lines, dissolving into tiny particles as a gift box slides out on a thin metal shelf; the girl reaches for it, the golden winged ball flies out with it. "
     "Neutral soft light, Christmas tree and garland, outside a DARKER winter evening city with futuristic curved buildings. Only the flat grid panel, no floating objects. " + NOTXT,
     ["../r5/apartment3/f2-hologram-panel-gpt-noholo.png", "../r5/ball-ref.png"]),
 "hd3-street-port": ("Use the FIRST attached image only as the reference for the delivery rover design and the OTHERS for architecture. Create a NEW photoreal photo at street level at the base "
     "of a futuristic residential building with a flowing white curved facade and glass: at ground level a low delivery port - a section of the facade is a TRANSPARENT GLASS gate in a thin metal frame "
     "that slides open with a soft light; the brushed-metal rover with a top lid drives into it. Through the glass you see a lit platform inside that will lift the parcel up. "
     "Winter evening, DARK blue sky, light snow, NO snowdrifts, wet reflections, warm garlands. " + NOTXT,
     ["../r5/rovers2/e-r3-grok-v1.png", ph(10), ph(18)]),
}
for k, (prompt, refs) in A.items():
    (P / f"{k}.txt").write_text(prompt, encoding="utf-8")
    (P / f"{k}.refs").write_text("\n".join(refs), encoding="utf-8")
print(len(A), "промтов")
