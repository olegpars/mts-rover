#!/bin/bash
# r41: 10 раскадровок-листов (вся история на одном листе) в GPT Image через Codex по подписке.
# Решение Олега 27.11: уйти от покадрового следования; один лист -> Seedance как свободный ориентир.
R=/d/AI_main/Artifacts/mts-rover/site/board/r41-raskadrovki-2026-11-27
U=/d/AI_main/Artifacts/mts-rover/site/board/r40-tri-shota-2026-11-27/upload
GEN="$USERPROFILE/.codex/generated_images"
BASE="Create ONE storyboard sheet image for a 12-second photorealistic New Year commercial (Moscow, 2035). Landscape 1536x1024. Layout: 3 rows x 3 columns of 16:9 panels on a plain dark grey sheet, thin white borders, a small white number 1-9 in the corner of each panel; simple white arrows drawn over a panel show where the camera moves. No other text anywhere: no title, no captions, no labels. Every panel is a photorealistic film still from a cinema camera: matte real-world materials with micro-texture, brushed metal, muted true-to-life colour, soft natural winter daylight, fine film grain; no glossy CGI look, no plastic sheen.
STORY. Row 1 = shot 1 (0-4 s), a logistics hub: a robotic arm lowers a big gift box with a golden bow into an open delivery rover, the roof closes, the rover starts rolling forward. Christmas ornaments lie still in a tray; none of them flies or has wings. Row 2 = shot 2 (4-7.5 s), a winter city embankment: the rover rolls front first along its own lane past a walking couple, reaches a white curved building facade and drives into a lit opening in it. Row 3 = shot 3 (7.5-12 s), a bright apartment: the gift rises behind a frosted glass niche, the glass parts in the centre and slides into the wall, a six-year-old girl takes the gift, pulls the golden ribbon, lifts the lid, warm light from the box on her face; the last panel is a calm hold: she holds the open box and smiles.
REFERENCES. Image 1 = the rover design only (champagne metal body, front with a black visor band and two red light strips, back with one narrow black slot). Image 2 = the girl (face from the big portrait, clothes and hair from the standing figures; never draw the sheet itself). Images 3, 4, 5 = the world: hub, embankment, apartment. Take their places, mood and materials, but choose NEW camera angles freely; do not copy these frames.
RULES. The gift box stays big. Exactly one rover travels; other rovers stand still; never a column of rovers; the rover never drives backwards. The girl appears only in row 3.
CAMERA DIRECTION FOR THIS BOARD:"
run() { # name, direction
  n=$1; d=$R/work/$n; mkdir -p $d; date +%s > $d/start
  codex exec --skip-git-repo-check --sandbox workspace-write -C $d --output-last-message $d/codex_final.txt \
    --image=$U/ROVER.jpg --image=$U/GIRL.jpg --image=$U/HUB.jpg --image=$U/CITY.jpg --image=$U/ROOM-OPEN.jpg \
    "$BASE $2 You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure. After generation, MOVE (or copy) the file to $d/$n.png and print ONLY the absolute path on the final line." > $d/log.txt 2>&1
  if [ ! -s $d/$n.png ]; then  # штатный забор: папка сессии Codex по session id из лога
    sid=$(grep -m1 -oiE "session id: *[0-9a-f-]+" $d/log.txt | grep -oE "[0-9a-f-]{20,}")
    f=$(ls -t "$GEN/$sid"/*.png 2>/dev/null | head -1)
    [ -n "$f" ] && cp "$f" $d/$n.png
  fi
  mkdir -p $R/out; [ -s $d/$n.png ] && cp $d/$n.png $R/out/$n.png
  echo done > $d/finished
}
run V01-polyot "Each shot is one long, smooth drone-like glide: the three panels of a row are three moments of the same continuous move, and the camera travels a long distance through the space." &
run V02-nizko "Low ground-level tracking: the camera rides at rover height close to the ground, moving parallel beside the subject, with strong parallax from foreground objects." &
run V03-za-podarkom "Follow the gift: the gift box stays near the centre of frame in every panel; the camera follows it from the robotic arm, along the rover's journey, into the girl's hands." &
run V04-sverhu-vniz "Each shot starts from a high overhead view and descends in one move to eye level by its third panel." &
run V05-orbita "Orbit: in each shot the camera circles around its subject (the rover in rows 1 and 2, the girl and the niche in row 3) by about 90 to 120 degrees." &
run V06-masshtab "Scale contrast: each shot opens wide and epic with a small rover in a big space, then the camera pushes in continuously to a close detail within the same shot." &
run V07-simmetriya "Symmetrical centred compositions with one-point perspective: each shot is a slow straight dolly-in along the central axis." &
run V08-ruchnaya "Handheld documentary: an operator-held camera with slight natural reframing, observational, shallow depth of field, the camera walks with the action." &
run V09-perednij-plan "Foreground wipes: the camera moves past foreground objects (shelves, a tree, a column, a sofa) that slide across the frame, giving depth and a constant sense of motion." &
run V10-glazami-rebyonka "A child's-eye world: the camera height is low throughout, the rover feels like a friendly character, and row 3 is close, warm and intimate at the girl's eye level." &
wait
ls -la $R/out
