import os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
im = Image.open(r'D:/AI_main/Claude-Data/tmp/claude/7ed0c0e29faa0aa5/80ddcf8f-5b18-47e8-aaf7-3cc310b3c5aa/images/4.webp').convert('RGB')
print(im.size)
k = im.width / 1280
c = im.crop([int(v * k) for v in (822, 236, 1128, 640)])
c.resize((c.width * 3, c.height * 3), Image.LANCZOS).save('refs/light.png')
px = im.resize((1280, 714))
for n, b in {'стекло верх': (900, 130, 1080, 170), 'стекло середина': (870, 420, 930, 560), 'стекло низ': (900, 560, 1080, 600), 'кольцо': (960, 392, 1040, 396)}.items():
    r = px.crop(b).resize((1, 1), Image.BOX).getpixel((0, 0)); print(n, r)
src = open('mk4.py', encoding='utf8').read()
ns = {'__file__': os.path.abspath('mk4.py')}
exec(src[:src.rindex('COMMON = ')], ns)
H, T, P = ns['H'], ns['T'], ns['P']


def cut(a, b, new):
    global H
    assert H.count(a) == 1 and H.count(b) == 1, (a, b)
    i, j = H.index(a), H.index(b)
    H = H[:i] + new + H[j:]


cut('one wide, perfectly vertical', 'It has ONE constant diameter', 'one wide, perfectly vertical, seamless cylinder of satin brushed stainless steel, neutral pearl-grey silver with soft wide vertical reflections of the white softbox; neither blue nor golden. ')
cut('A thin line of WARM WHITE light', '4. GIFT.', 'A thin line of soft WHITE light runs around the upper edge of the cylinder, the same light as the luminous ring in Image 5 and at the same height: pure white core, very soft milky halo. It casts a gentle white glow on the steel just below and on the bottom of the box. Not yellow, not cream, and no saturated blue neon either.\n\n')
a = 'The glass is milky frosted, warm white, without a blue or green tint.'
assert H.count(a) == 1
H = H.replace(a, 'The glass is milky frosted, the same as the pane in Image 5.')
COMMON = ' THE LIGHT is the light of the frosted pane in Image 5: soft, even, milky, neutral white with a light pearl-grey fall-off towards the edges and the floor, calm and airy, like daylight through frosted glass. It is not yellow, not cream, not blue. No hot spots, no visible lamps; it is dim enough that the gift, the bow and the edge of the cylinder are seen sharp against it and the surface is not burnt out. The same soft white light falls on the gift, the steel and the inside of the frame; the gift keeps its own natural beige paper and gold ribbon. The shaft is deep enough for the cylinder, has a plain floor flush with the bottom of the frame, no shelves, no machinery. The exposure and the colours of the room stay as in Image 1.'
S = {
    'back': '2. SHAFT. The whole BACK WALL of the shaft is one large softbox: a smooth seamless luminous surface like stretched translucent fabric, lit evenly from inside. The side walls and the ceiling are plain light plaster that catch this glow.' + COMMON,
    'all': '2. SHAFT. The walls of the shaft are softboxes: the back wall, both side walls and the ceiling are smooth seamless luminous surfaces like stretched translucent fabric, lit evenly from inside. The corners where the panels meet are thin and clean, a little darker, so the depth of the shaft is readable.' + COMMON,
}
T += ' Image 5 - the colour and softness of the white light only (its gift, ring position and glass door are not copied).'
N = {'X1-back': ('back', 'S1-two-hands'), 'X2-all': ('all', 'S1-two-hands'), 'X3-back-step': ('back', 'S3-step'), 'X4-back-b': ('back', 'S1-two-hands')}
for k, (s, p) in N.items():
    open(f'prompts/{k}.txt', 'w', encoding='utf8').write(H.replace('@@SHAFT@@', S[s]) + P[p] + T)
