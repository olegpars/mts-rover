import os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for d in ('refs', 'prompts', 'out', 'work', '_acceptance'):
    os.makedirs(d, exist_ok=True)
B = r'D:/AI_main/Artifacts/mts-rover/site/board/'
# основа - исходный кадр K4 (вариант 3), без надписи, байт в байт
open('refs/base.png', 'wb').write(open(B + 'r6/search/codex/r11-h12-co-04.png', 'rb').read())
lc = Image.open(B + 'r19-2026-11-25/final/1-logcentr.png').convert('RGB')
g = lc.crop((668, 364, 936, 532))
g.resize((g.width * 4, g.height * 4), Image.LANCZOS).save('refs/gift.png')
Image.open(r'D:/AI_main/Claude-Data/tmp/claude/7ed0c0e29faa0aa5/80ddcf8f-5b18-47e8-aaf7-3cc310b3c5aa/images/3.png').convert('RGB').resize((1048, 720), Image.LANCZOS).save('refs/gift-oleg.png')
Image.open(B + 'r19-2026-11-25/out/log2-a-mix.png').convert('RGB').crop((400, 290, 720, 630)).resize((960, 1020), Image.LANCZOS).save('refs/ball.png')
Image.open(B + 'r20-tube-2026-11-25/refs/pedestal.png').save('refs/pedestal.png')
HEAD = """Edit of Image 1, the original photograph. Keep the room, window, snow, city, tree, sofa, table, plant, lamp, floor, wall, the rounded metal frame in the wall, light, colour, camera, framing and crop exactly as in Image 1. Keep the same girl: same face, hair, knitted sweater, trousers, socks. Photoreal, like a real photograph, clean natural materials, fine real texture, no plastic CGI look, no noise, no smudges. No text, no logos, no interface.

Moment: the delivery has arrived and the doors have opened.

1. DOORS. The frosted glass pane of Image 1 is now two halves, split by one vertical seam, like elevator doors. They have slid apart LEFT and RIGHT into the wall and are almost fully open: only a narrow straight vertical strip of the same frosted glass, equal in width, is left at the left and at the right edge of the opening. No hinges, no handles.

2. SHAFT. Inside is a simple smooth empty shaft of warm light-grey plaster, deep enough for the cylinder, softly and evenly lit; plain back wall and side walls, a plain floor flush with the bottom of the frame. No shelves, no panels, no machinery.

3. CYLINDER. The gift stands on a lift cylinder that has risen from below: one wide, perfectly vertical, seamless cylinder of brushed silver steel, satin, with soft wide vertical reflections like the pedestal in Image 3. It has ONE constant diameter from top to bottom, with no disc, no flange, no rim, no flare, no base, and it passes through a round hole of the same diameter in the shaft floor, with only a hair-thin dark gap around it: the whole cylinder can sink straight down through that hole and take the gift with it. The cylinder is centred in the opening and stands in the middle of the shaft, with clear empty air between it and the glass strips on both sides, and clear shaft floor visible in front of it. It is clearly WIDER than the gift: the whole bottom of the box, with all four corners, lies inside the flat round top, and a margin of steel is visible all around the box, also in front of it.
A thin line of cool white-blue light runs around the upper edge of the cylinder: the same cold icy blue-white glow and the same height as the luminous ring in Image 1. It casts a soft blue-white glow on the steel just below and on the bottom of the box. Not yellow, not warm.

4. GIFT. The gift box is the one from Images 2 and 4: matte warm-beige paper box, lower than wide, a single satin GOLD ribbon over the top and down the front and the side, and a loose GOLD bow with round loops. Nothing red on the gift. Sharp and clear, it stands at the height where the gift is in Image 1, a little smaller than the cylinder top.

5. BALL. Remove the golden winged bauble near the girl's hair; her hair and shoulder are clean there. The only winged bauble is the RED one from Image 5: glossy deep-red glass, gold crown cap with a loop, and exactly TWO thin translucent golden wings of the same kind as the wing in Image 1, one on each side of the cap. Its diameter is about one quarter of the box width. It has just flown out of the open shaft and hangs in the air in front of the wall, above the girl's hands, a bit higher than her eyes, clearly separate from her and from the frame, with a faint thin golden trail curving back into the shaft.

6. GIRL. She stands in the same place, side view, her face joyful and full of wonder, looking at the gift. """
TAIL = """ Her feet stay on the floor outside the frame. Natural child anatomy: two arms, two hands, each hand with exactly five fingers, natural wrists and elbows; the sleeves keep the same knit. She does not touch the gift yet.

Image roles: Image 1 - the photograph to edit. Image 2 and Image 4 - the gift box only. Image 3 - the metal of the cylinder only. Image 5 - the red ball only (its golden motion-blur streaks are not needed). Do not copy their surroundings."""
P = {
    'S1-two-hands': "She is already reaching for the gift: both arms are stretched forward at chest height towards the opening, elbows slightly bent, palms facing each other as if about to take the box, fingers just before the frame.",
    'S2-one-hand': "She is already reaching for the gift: her right arm, the one nearer to the camera, is stretched forward towards the opening, open hand with relaxed fingers just before the frame; the other hand is held against her chest.",
    'S3-step': "She has taken a small step forward towards the opening, weight on the front foot, leaning slightly; both arms are stretched forward, her hands are just entering the opening on both sides of the box, about to take it, with a small gap of air left between her fingers and the box.",
    'S4-two-hands-b': "She is already reaching for the gift: both arms are stretched forward and a little up at the height of the box, body leaning slightly forward on tiptoe of one foot, hands open towards the box, fingers just before the frame.",
}
for k, v in P.items():
    with open(f'prompts/{k}.txt', 'w', encoding='utf8') as f:
        f.write(HEAD + v + TAIL)
