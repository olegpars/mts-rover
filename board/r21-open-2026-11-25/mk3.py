import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('mk2.py', encoding='utf8').read()
ns = {'__file__': os.path.abspath('mk2.py')}
exec(src[:src.index('N = {')], ns)
H, T, P = ns['H'], ns['T'], ns['P']


def rep(a, b):
    global H
    assert H.count(a) == 1, a
    H = H.replace(a, b)


a = H.index('SIZE: take the clear width')
b = H.index('Shaft floor is visible all around')
H = H[:a] + ("SIZE, measured on the full image width (0 % = left edge, 100 % = right edge): the opening between the glass strips runs from 68 % to 86 %. The cylinder runs only from 71 % to 82.5 %: its left edge at 71 %, its right edge at 82.5 %. So a wide band of the plain shaft wall, more than 3 % of the image width, stays visible to the RIGHT of the cylinder, about as wide as the band on its left. It is a noticeably slimmer cylinder than the opening, and it never touches or overlaps the glass. ") + H[b:]
rep('The visible width of the box (front face plus side face) is 46 units, so it is clearly smaller than the cylinder top.',
    'The box runs from 72.8 % to 80.6 % of the image width, so it is clearly smaller than the cylinder top, and it is low: the front face is twice as wide as it is high, as in Image 2.')
rep('No hinges, no handles.',
    'No hinges, no handles. Each strip is a plain straight vertical strip from the very top to the very bottom of the opening, its inner edge is one straight vertical line. There is NO glass along the top, NO glass along the bottom and no rounded glass corners: the rest of the opening is empty air. The glass is milky frosted, like the pane in Image 1.')
T = T.replace('Natural child anatomy: two arms, two hands, each hand with exactly five fingers, natural wrists and elbows; the sleeves keep the same knit.',
              'Natural child anatomy: two arms, two hands, natural wrists and elbows. The two hands are apart, with clear air between them, and do not overlap. On each hand the thumb and four fingers are all seen separately, relaxed, slightly curved, gently spread: thumb on top, then index, middle, ring and little finger; no extra bumps. The sweater keeps exactly the same fine knit pattern as in Image 1, the sleeves too.')
assert 'do not overlap' in T
rep('and exactly TWO thin translucent golden wings of the same kind as the wing in Image 1, one on each side of the cap.',
    'and exactly TWO thin translucent golden wings of the same kind as the wing in Image 1, one on each side of the cap, equal in length, mirrored, with clean edges.')
N = {'V1-two-hands': P['S1-two-hands'], 'V2-two-hands': P['S1-two-hands'], 'V3-step': P['S3-step'], 'V4-step': P['S3-step']}
for k, v in N.items():
    open(f'prompts/{k}.txt', 'w', encoding='utf8').write(H + v + T)
print('ok')
