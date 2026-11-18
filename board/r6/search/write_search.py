# МТС р6, творческий поиск по ОС 16-17.11. Один набор направлений на все модели (Codex, Grok, Seedream, Nano Banana) - чтобы сравнивать модели,
# направления 1-10 - всем моделям, 11-20 - только Krea 3 (K3 по 20 на пункт). Без рефов: поиск открытый.
# Выход: prompts/<пункт>-<nn>.txt, plan.tsv (id, пункт, кратко по-русски).
import pathlib
R = pathlib.Path(__file__).parent; P = R / "prompts"; P.mkdir(exist_ok=True)
NOTXT = " No text, no letters, no numbers, no logos, no brand emblems, no licence plates, no watermarks."
STYLE = "Photoreal concept-design image, cinematic, 16:9 landscape, high detail. "

BASE = {
 "rover": STYLE + ("Design exploration of a small autonomous ground delivery rover for the streets of Moscow in 2035, about 60 cm tall, about knee-high to an adult. "
   "Practical and believable, built for Moscow winter: slush, curbs, ice, road salt. Mostly metal (brushed aluminium, anodised graphite, titanium), very little plastic, no glossy white plastic. "
   "A top lid that opens upward so a gift can be placed in from above. NO lidar dome or sensor bump on the roof - sensors hidden in a slim front band. No face, no eyes, not cartoonish. "
   "Thin MTS-red light accents. Three-quarter front view, whole rover in frame, on a clean light-grey studio floor with soft studio light. Design direction: "),
 "fleet": STYLE + ("Design exploration of the city vehicle fleet of Moscow in 2035. The vehicle drives on the ground, it never flies. Glass dominates the body, with a thin brushed-metal frame; "
   "light, laconic, flowing forms; autonomous, no driver needed. Not a cyberpunk wedge, not a Cybertruck, not a blue minibus. "
   "Three-quarter front view, whole vehicle in frame, on a clean light-grey studio floor with soft studio light. Vehicle: "),
 "city": STYLE + ("A northern capital like Moscow in about 2035, WINTER EVENING, dark moody blue sky, light snow falling, wet clean surfaces, NO snowdrifts, warm festive lights. "
   "High-tech premium architecture, both angular and flowing, partly in the spirit of Zaha Hadid and of today's premium residential developers - believable for ten years from now, not sci-fi megatowers. "
   "Varied and alive, never monotonous: no Soviet panel blocks, no repetitive rectilinear grid facades. Grounded glass-and-metal autonomous vehicles of different types, never identical rows, nothing flies. "
   "A small dark-metal delivery rover rides in a lit lane. People walking. Scene: "),
 "logcenter": STYLE + ("Establishing wide shot of a huge high-tech sorting centre of a 5G delivery network in 2035: conveyors with thin light lines, white robot arms, "
   "small dark-metal delivery rovers with top lids waiting at the loading line, wrapped gifts, golden festive garlands; cool white light with warm golden accents, clean and premium. Scene: "),
 "case": STYLE + ("Close-up product shot in a high-tech sorting centre: a premium case holding a set of golden Christmas ornaments - glass balls with golden caps and loops - riding on a conveyor. "
   "It must look expensive and crafted, NOT a plastic tray, not a candy box. One ornament in the set glows slightly warmer from inside. Soft background with a robot arm. Case design: "),
 "home": STYLE + ("Interior of a premium Moscow apartment in 2035, cozy festive evening, neutral warm interior light, dark evening sky and city lights outside the window, a Christmas tree. "
   "A girl of about eight in a cream knit sweater. A delivery point built into the wall where a wrapped gift (white box, red ribbon) arrives from the city delivery network. "
   "It must NOT look like a trash chute, a cupboard, a safe or an oven. Design of the delivery point: "),
}
D = {
 "rover": [
  "monolithic brushed-aluminium block with softly chamfered edges, six wheels with independent swing-arm suspension and deep winter tyres",
  "rugged anodised graphite body with exposed titanium skid plates and visible bolts, six wheels, industrial workhorse",
  "low wide stance, satin silver upper shell over a dark graphite chassis, the top lid is tinted glass so the gift compartment is visible",
  "rocker-bogie six-wheel suspension inspired by planetary rovers, a clean rectangular cargo module in brushed steel",
  "corrugated ribbed aluminium body like premium aluminium luggage, four large wheels with metal fenders",
  "soft pebble form machined from a single block of bead-blasted aluminium, six small wheels half hidden under skirts",
  "visible metal exoskeleton frame around a dark cargo box, like a roll cage, utilitarian high-tech",
  "faceted angular body in dark titanium with a red light seam running along the lid edge, six wheels",
  "heritage of the Soviet Lunokhod moon rover reimagined as a modern city machine: round lid, eight thin-spoked metal wheels, polished aluminium",
  "winter-proof workhorse: heated glass sensor band, small brushes in front of the wheels, graphite and aluminium, mud flaps",
  "Dieter Rams minimalism: perfect rectangular aluminium box with tiny radius, one red line, six flush wheels",
  "automotive-grade finish like a premium electric car: deep graphite metallic paint with chrome trim",
  "cast magnesium body with a subtle honeycomb texture, six wheels with aero covers",
  "carbon-fibre side panels on an aluminium frame, racing-inspired but practical",
  "vandal-proof: thick rubber-and-steel corner bumpers, armoured lid hinges, stainless body",
  "two modules: a detachable cargo pod sitting on a separate six-wheel rolling base",
  "transparent polycarbonate side windows in a metal frame reveal the suspension and battery inside",
  "very low profile with short rubber tracks combined with wheels, tank-like grip on ice",
  "tall and narrow for crowded sidewalks, stainless steel, lid opens like a jewellery box, red status ring on top edge",
  "Scandinavian calm: matte warm-grey anodised aluminium, felt-lined compartment visible through the open lid",
 ],
 "fleet": [
  "driverless lounge car - a glass canopy capsule with facing lounge seats inside, silver lower body",
  "compact two-seat city pod with a glass bubble cabin on a brushed aluminium base",
  "electric cargo van: glass cabin flowing into a seamless brushed-aluminium cargo body",
  "glass tram: long, panoramic glass from floor to roof, thin metal ribs, low floor",
  "autonomous city bus with panoramic glass sides and rounded ends, white and silver",
  "premium robotaxi sedan: long and low, full glass roof, champagne metal body",
  "small autonomous delivery truck with a side dock where delivery rovers roll out",
  "municipal snow-clearing autonomous machine with a glass cab and aluminium body - clean, not industrial",
  "private family car: tall glass greenhouse over a dark graphite metal body, flowing silhouette",
  "luxury autonomous limousine-lounge with sliding glass doors and a warm interior",
  "compact hatchback with a glass upper half and a silver aluminium lower half",
  "long-wheelbase lounge van for families, glass sides, rotating seats",
  "double-deck glass city bus, flowing roofline",
  "short two-section neighbourhood tram, glass and white metal",
  "large autonomous logistics truck for the 5G delivery network, glass cab, aluminium trailer",
  "taxi pod with gull-wing glass doors opening upward",
  "low two-door electric coupe in liquid silver with a glass canopy",
  "estate car with a long glass roof and dark metal body",
  "municipal maintenance van, glass cab, satin white body",
  "small street-sweeping pod with a glass dome, compact and friendly but not cartoonish",
 ],
 "city": [
  "a river embankment with dark bronze-and-glass towers with curved crowns, the river partly frozen",
  "Russian constructivist avant-garde reborn: bold angular cantilevers and cylinders in glass and oxidised copper",
  "towers wrapped in flowing ribbons of stacked white balconies, like layered ice, Zaha Hadid spirit",
  "minimal black-glass monolith towers with warm interior glow, deep street canyons of light",
  "warm timber-and-glass high-rises, Nordic calm, wooden soffits glowing",
  "a historic boulevard ring: renovated classical buildings with bold new glass volumes inserted between them",
  "mirror-glass curved towers reflecting each other and the snowfall",
  "faceted copper and terracotta facades in warm tones, crystalline geometry",
  "translucent buildings glowing from within like paper lanterns, whole facades of frosted glass",
  "soft brutalism: sculpted concrete with rounded edges and huge glass openings",
  "a canal quarter with low flowing buildings and illuminated footbridges over dark water",
  "a skyline where golden church domes stand between slender new glass needles, seen from a hill",
  "a dramatic arched megabridge over a wide avenue, the city continues under and above it",
  "a heated pedestrian street with a continuous undulating glass canopy over it",
  "spiralling twisted towers in dark metal around a round plaza",
  "a quarter of stacked cubic volumes with deep loggias and warm wood interiors visible",
  "a district on a winter river island with flowing low pavilions and one tall shining spire tower",
  "a street of perforated metal facades that cast patterns of light onto the snow",
  "a hillside of terraced glass houses stepping down to a frozen river, aerial view",
  "an intimate old lane with nineteenth-century stone houses meeting one sweeping futuristic building at its end",
 ],
 "logcenter": [
  "seen from a high gallery down a cathedral-like hall with a spiral conveyor tower in the centre",
  "a hall with a full glass wall opening onto a snowy evening city",
  "vertical automated storage walls with robotic shuttles, rovers below",
  "a round hub with radial conveyors and a central glass core",
  "clean white minimalism, a long perspective of loading bays",
  "glulam timber beams with steel, warm premium eco architecture",
  "a dark hall lit mostly by the light lines of the conveyors and warm garlands",
  "ground-level wide: rovers lined up, robot arms in the foreground",
  "multi-level mezzanines with conveyors crossing in the air",
  "exit gates where rovers leave into the snowy evening",
  "a symmetrical axial composition down the main conveyor line",
  "a glass control room overlooking the hall",
  "overhead top-down view of conveyor patterns like a circuit board",
  "a curved hall roof with skylights and snow on the glass",
  "a mezzanine where robot arms pack gifts into rovers in a long row",
  "a vast hall in warm amber light with golden gift boxes on belts",
  "an atrium with a giant festive tree made of conveyor light lines",
  "a loading dock with rovers charging on glowing pads",
  "dramatic low angle under a conveyor bridge",
  "the hall at shift change, people in clean uniforms among robots",
 ],
 "case": [
  "brushed aluminium case with dark-green velvet lining",
  "walnut wood box with cream felt and brass corners",
  "black leather jewellery case with gold stitching",
  "frosted glass case in a thin metal frame, softly lit from inside",
  "matte graphite metal case with deep red velvet lining",
  "cherry wood chest with brass latches, a modern take on a family heirloom ornament box",
  "carbon-fibre and aluminium flight case with precision foam",
  "a glass cloche dome over a metal tray",
  "a round rotating brass tray with individual glass domes",
  "a multi-drawer metal chest opened by a robot arm",
  "a white ceramic-like case with gold inlay",
  "a navy blue lacquered box with a gold interior",
  "an anodised champagne-gold aluminium case",
  "a premium watch-winder style case with each ornament on its own cushion",
  "a stainless steel case with a transparent lid and soft white light",
  "a case of dark smoked glass and graphite metal",
  "a wooden case with hand-painted folk ornament patterns, premium",
  "a case shaped like a stylised snowflake with ornaments in its arms",
  "a minimalist white felt and oak tray",
  "a case of brushed titanium with an MTS-red inner edge light",
 ],
 "home": [
  "a vertical transparent glass shaft in the wall; the gift rises on a lit circular platform",
  "a floor-to-ceiling glass strip in the wall; the gift glides along a glowing rail",
  "a smart-glass wall panel that turns from frosted to clear when the gift arrives",
  "a holographic membrane door: the gift passes through a soft curtain of light",
  "a glass column in the corner of the living room, like a tiny elevator",
  "a wall niche with a glass tube; the gift descends from above",
  "a transparent wall section next to the window, city lights visible through the shaft",
  "a glass wall with an iris aperture that opens, a platform extends out",
  "the street level: a glass port in the building facade, the rover drives onto a lit platform",
  "a cutaway view: the rover at street level hands the gift to a glass lift going up the facade to the apartment",
  "a glass display wall built into a bookshelf, the gift arrives behind it on a turntable",
  "a transparent tube spiralling down from the ceiling",
  "a glass floor hatch near the window, the gift rises from below",
  "a minimalist white wall with a glowing seam that becomes transparent",
  "a glass partition between the hall and the living room with a lift inside",
  "a golden light column next to the Christmas tree that delivers the gift",
  "a kitchen-island-level glass pod rising from the floor",
  "an illuminated glass vitrine in the hallway, the gift appears on a shelf",
  "a wall of glass bricks with one transparent channel",
  "a glass bay in the window wall, the gift arrives from the outside facade",
 ],
}
rows = []
for k, dirs in D.items():
    assert len(dirs) == 20, k
    for i, d in enumerate(dirs, 1):
        idn = f"{k}-{i:02d}"
        (P / f"{idn}.txt").write_text(BASE[k] + d + "." + NOTXT, encoding="utf-8")
        rows.append(f"{idn}\t{k}\t{d}")
(R / "plan.tsv").write_text("\n".join(rows), encoding="utf-8")
print(len(rows), "промтов")
