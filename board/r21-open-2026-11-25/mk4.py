import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('mk3.py', encoding='utf8').read()
ns = {'__file__': os.path.abspath('mk3.py')}
exec(src[:src.rindex('N = {')], ns)
H, T, P = ns['H'], ns['T'], ns['P']


def cut(a, b, new):
    global H
    assert H.count(a) == 1 and H.count(b) == 1, (a, b)
    i, j = H.index(a), H.index(b)
    H = H[:i] + new + H[j:]


cut('2. SHAFT.', '3. CYLINDER.', '@@SHAFT@@\n\n')
a = 'one wide, perfectly vertical, seamless cylinder of brushed silver steel, satin, with soft wide vertical reflections like the pedestal in Image 3.'
assert H.count(a) == 1
H = H.replace(a, 'one wide, perfectly vertical, seamless cylinder of satin brushed steel in a WARM tone, like stainless steel seen in warm evening light: warm silver with soft wide vertical reflections of cream and beige, no blue and no cold grey in it, not gold, not copper.')
cut('A thin line of cool white-blue light', '4. GIFT.', 'A thin line of WARM WHITE light, like a 3000K lamp, soft and creamy, runs around the upper edge of the cylinder at the same height as the luminous ring in Image 1. It casts a gentle warm white glow on the steel just below and on the bottom of the box. No blue light anywhere in the opening: not on the steel, not on the glass strips, not on the frame. Not orange, not yellow: warm white.\n\n')
a = 'The glass is milky frosted, like the pane in Image 1.'
assert H.count(a) == 1
H = H.replace(a, 'The glass is milky frosted, warm white, without a blue or green tint.')
H = H.replace('Images 2 and 4', 'Images 2 and 3').replace('Image 5', 'Image 4')
T = T.replace('Image 2 and Image 4 - the gift box only. Image 3 - the metal of the cylinder only. Image 5', 'Image 2 and Image 3 - the gift box only. Image 4')
assert 'Image 5' not in H + T and 'Image 4 - the red ball' in T
COMMON = ' The shaft is deep enough for the cylinder, has a plain floor flush with the bottom of the frame, no shelves, no machinery, no visible lamps or bulbs. The light is even and soft, with no hot spots, and it is dim enough that the gift, the bow and the edge of the cylinder are seen sharp against it and the wall keeps its cream colour, not burnt out to pure white. It casts a soft warm glow on the inside of the frame, on the gift, on the steel and gently on the girl. The exposure and the colours of the room stay as in Image 1.'
S = {
    'back': "2. SHAFT. The whole BACK WALL of the shaft is one large softbox: a smooth seamless luminous surface like a stretched translucent fabric light panel, lit evenly from inside with warm white light (about 3000K, cream). The side walls and the ceiling are plain warm light plaster that catch this glow." + COMMON,
    'all': "2. SHAFT. The walls of the shaft are softboxes: the back wall, both side walls and the ceiling are smooth seamless luminous surfaces like stretched translucent fabric light panels, lit evenly from inside with warm white light (about 3000K, cream). The corners where the panels meet are thin and clean, a little darker, so the depth of the shaft is readable." + COMMON,
    'top': "2. SHAFT. The CEILING of the shaft is a softbox: one flat seamless luminous panel of warm white light (about 3000K, cream), as in an elegant boutique fitting room, and a band of the same luminous panel goes down the upper part of the back wall. The light falls softly down on the gift; the rest of the walls is plain warm light plaster, brighter at the top and calmer towards the floor." + COMMON,
    'edge': "2. SHAFT. The back wall of the shaft is a light panel set slightly away from the side walls: its smooth surface glows evenly and softly from inside with warm white light (about 3000K, cream), and a thin brighter halo of warm light runs around its edges onto the side walls, the ceiling and the floor." + COMMON,
}
N = {'W1-back': ('back', 'S1-two-hands'), 'W2-all': ('all', 'S1-two-hands'), 'W3-top': ('top', 'S1-two-hands'),
     'W4-edge': ('edge', 'S1-two-hands'), 'W5-back-step': ('back', 'S3-step'), 'W6-all-step': ('all', 'S3-step')}
for k, (s, p) in N.items():
    open(f'prompts/{k}.txt', 'w', encoding='utf8').write(H.replace('@@SHAFT@@', S[s]) + P[p] + T)
print(H.replace('@@SHAFT@@', S['back'])[:400])
