# r60 (29.11, ОС Stance + Олег): въезд - чуть общее с захватом дома, фон футуристичнее, деревья не графичные;
# город - средний план не с нижней точки, ровер дальше по полосе, ближе к людям. Codex + Nano Banana, правка от исходника.
import json, pathlib, shutil
D = pathlib.Path(__file__).parent
B = pathlib.Path('D:/AI_main/Artifacts/mts-rover/site/board')
ENTRY = str(D / 'src/ENTRY-mirror-full.jpg')
CITY = str(B / 'r40-tri-shota-2026-11-27/src/CITY.jpg')
ROVER = str(B / 'r40-tri-shota-2026-11-27/src/ROVER.jpg')

LOOK = ("Photorealistic cinematic film still, 16:9 landscape, the same bright winter day and the same pale pink-and-blue light, colour and matte "
  "real materials as the source image, fine film grain. No text, no logos, no neon, no holograms, no screens. ")
FIX = ("Background fix: replace the plain blue glass office block and any generic boxy buildings behind the trees with architecture of the same "
  "city of the future - flowing curved white residential buildings with terraces and sculpted glass towers softened by winter haze, clear and "
  "readable, not chaotic. Trees fix: the trees must not look graphic, straight and repeated in an even row - make them a natural mix of bare "
  "winter trees of different heights, trunk thickness and branching, irregular spacing, some birches, a few low conifers, real and not generated-looking. "
  "Snow only as a light dusting on shrubs and branches, the pavement and the lane dry. ")
KEEP = ("Keep exactly from the source image (image 1): the curved white wave facade, the low arched rover opening with its warm light line and the "
  "lifting platform inside, the dark rover lane with two warm lines that comes in from the right and turns into the opening on the left, the "
  "paving, the bollard lights and the flowering shrubs. This is the approved shot: change only the framing and the fixes below, nothing else. ")

VEZD = {
 'E1-chut-dalshe': "Pull the camera back only a little - about one and a third times wider than the source - so a bit more of the facade above "
   "the arch, more pavement and more of the street on the right are in frame. Same camera height and angle. The arch stays a large, clear subject in the left third.",
 'E2-chut-vyshe': "Pull the camera back about one and a half times and raise it slightly, to about 2.5 m, looking a little down at the lane, so the "
   "lane curving into the arch reads clearly and more of the building is visible. Still a medium-wide view of the entrance, not a far shot.",
 'E3-s-domom': "Pull back about one and a third times and tilt slightly up so that the first two curved terraces with big glass and plants above "
   "the arch come into frame - the viewer understands this is the entrance of a residential building. The arch stays clearly visible at the bottom left.",
 'E4-s-roverom': "Pull the camera back only a little - about one and a third times wider than the source. Add the delivery rover from image 2 "
   "(knee-high champagne satin metal capsule, black visor band with two red light strips) on the lane on the right side, rolling toward the arch "
   "from right to left, much smaller than the opening.",
 'E5-maks': "Pull back about one and two thirds times - the widest of the series, but still a medium-wide shot of the entrance, not a view of the "
   "whole building: the lower two storeys of the facade, the arch, the lane, the pavement and the street with trees. Add the small delivery rover "
   "from image 2 on the lane on the right, rolling toward the arch from right to left, much smaller than the opening.",
}
GOROD = {
 'C1-rover-u-lyudey': "Keep the approved embankment of image 1 - the same place, buildings, river, towers, lane and light. Change only the "
   "rover position: the delivery rover is no longer in the near foreground; it is further along the lane, in the middle distance, close to the "
   "walking couple, rolling ahead along the lane. The camera is at standing eye height (about 1.7 m), not low to the ground.",
 'C2-sredniy-plan': "The same embankment of image 1, a medium-wide shot from standing eye height, slightly wider than image 1, so the street, the "
   "road with the car, the walking couple and the rover are all readable. The rover rolls along its lane in the middle of the frame next to the couple, "
   "clearly visible but not a close-up.",
 'C3-chut-sverhu': "The same embankment of image 1 seen from slightly above - about 3 m high, like from a low balcony - a medium-wide view along the "
   "lane: the rover in the lane in the middle distance near the walking couple, the road with a car on the left, the river and the towers ahead.",
}

def write(sub, refs, shots, head):
    d = D / sub; d.mkdir(exist_ok=True)
    pr = {k: head + v for k, v in shots.items()}
    (d / 'prompts.json').write_text(json.dumps({'refs': refs, 'prompts': pr}, ensure_ascii=False, indent=1), encoding='utf-8')
    shutil.copy(B / 'r59-otdalenie-2026-11-29/stills/run.py', d / 'run.py')

write('vezd', [ENTRY, ROVER], VEZD, LOOK + "Image 1 (ENTRY-mirror-full.jpg) is the approved entrance shot - the source to edit; image 2 (ROVER.jpg) is the delivery rover. " + KEEP + FIX)
write('gorod', [CITY, ROVER], GOROD, LOOK + "Image 1 (CITY.jpg) is the approved embankment shot - the source to edit; image 2 (ROVER.jpg) is the delivery rover - keep its exact look, knee-high next to people. No old buildings. ")
print('ok')
