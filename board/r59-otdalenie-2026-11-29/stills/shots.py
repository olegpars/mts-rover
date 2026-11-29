# r59 стиллы: 9 отдалённых планов (город, дом, въезд по 3) для Codex (GPT Image) и Nano Banana (agy). Правки 29.11.
import json, pathlib
D = pathlib.Path(__file__).parent
B = pathlib.Path('D:/AI_main/Artifacts/mts-rover/site/board')
REFS = [str(B / 'r40-tri-shota-2026-11-27/src/CITY.jpg'),
        str(B / 'r49-vezd-soglasovannyi-2026-11-27/upload/ENTRY-mirror.jpg'),
        str(B / 'r40-tri-shota-2026-11-27/src/ROVER.jpg')]

COMMON = ("Photorealistic cinematic film still, 16:9 landscape (1536x864), a frame from a New Year commercial set in a city of the future, "
  "winter 2035. Bright clear winter day around 2 pm: low soft sun, pale pink-and-blue sky, a light dusting of snow only on hedges and tree "
  "branches, the pavement and the lane dry. Matte real materials, muted true-to-life colour, fine film grain, natural atmospheric haze in the "
  "distance, shot on a cinema camera with real lenses. Three reference images: image 1 (CITY.jpg) is the approved embankment of this city - keep "
  "the place, the flowing white buildings, the river, the skyline of sculpted glass towers and the rover lane on the pavement marked by two thin "
  "warm lines; image 2 (ENTRY-mirror.jpg) is the approved residential building - keep its curved white wave facade and the low arched rover "
  "opening at ground level exactly; image 3 (ROVER.jpg) is the delivery rover - keep its exact look: a knee-high rounded capsule in champagne "
  "satin metal, a black visor band with two slim red light strips, chunky dark tyres. Exactly one rover in the whole frame, small, heading from "
  "right to left, clearly much smaller than the arched opening. The camera is MUCH farther away than in the reference images: a wide, distant "
  "view where the place is the hero and the rover is small. No text, no captions, no logos, no neon, no holograms, no screens, no cyberpunk, "
  "no old or historic buildings, no boxy concrete blocks, no balloons, no flying objects. ")

SHOTS = {
 'G1-gorod-vysoko': "City, aerial: a high drone view far above the river showing the whole curve of the embankment, the river and the entire skyline of glass towers in one frame; far below on the rover lane the one rover is a tiny shape; tiny people walk along the embankment, a capsule bus and a few quiet cars on the road.",
 'G2-gorod-cherez-reku': "City, across the river: a long side view of the embankment from the opposite bank, the calm water in the foreground, the whole embankment with its parapet, people and the white buildings behind it stretched across the frame, towers in the haze; the rover small on the far embankment lane.",
 'G3-gorod-s-mosta': "City, from a bridge: a high view from a pedestrian bridge looking down the full length of the embankment in deep perspective, the lane with its two warm lines leading into the distance, the river on one side and the white buildings on the other; the rover small in the middle distance on the lane, people walking.",
 'D1-dom-celikom': "Building, whole: the entire curved white wave building from the pavement to the roof, seen from across the street, with the neighbouring white buildings, trees and the street around it; at the foot of the facade the rover, small, rolls along its lane toward the warm lit arched opening; a few passers-by.",
 'D2-dom-sverhu': "Building, high angle: a drone view at the height of the upper curved terraces with glass and plants, looking down along the whole wave facade to the street far below, where the small rover rolls along the lane toward the arched opening at the base.",
 'D3-dom-cherez-reku': "Building, from across the river: the white wave building as part of the riverside skyline, seen from the opposite bank, standing at the edge of the embankment among neighbouring buildings; the arched rover opening is a small warm lit point at ground level and the rover a tiny shape on the lane next to it.",
 'V1-vezd-dalniy': "Entrance, from far back: the same arched rover opening as in image 2 but seen from much farther away: the whole lower part of the wave facade, the wide pavement, bare trees and passers-by in one wide frame; the rover approaches along its lane from the right and is about to turn into the warm lit opening on the left, much smaller than the opening.",
 'V2-vezd-cherez-ploshchad': "Entrance, across the plaza: a long distant view across the open plaza in front of the building, people in warm coats and low hedges in the near foreground slightly out of focus, the curved white facade with the arched opening in the middle distance, the small rover rolling into the lit opening.",
 'V3-vezd-sverhu': "Entrance, high angle: a view from about third-floor height across the street, looking down at the pavement where the rover lane with two warm lines curves into the arched opening at the base of the wave facade; the rover small on the curve of the lane, people walking on the pavement around it.",
}

if __name__ == '__main__':
    out = {k: COMMON + v for k, v in SHOTS.items()}
    (D / 'prompts.json').write_text(json.dumps({'refs': REFS, 'prompts': out}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(out), 'prompts')
