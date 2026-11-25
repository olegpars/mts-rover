import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src = open('mk.py', encoding='utf8').read()
ns = {}
exec(src[src.index('HEAD = '):src.index('for k, v in P.items()')], ns)
H, T, P = ns['HEAD'], ns['TAIL'], ns['P']


def rep(a, b):
    global H
    assert H.count(a) == 1, a
    H = H.replace(a, b)


rep("The cylinder is centred in the opening and stands in the middle of the shaft, with clear empty air between it and the glass strips on both sides, and clear shaft floor visible in front of it.",
    "SIZE: take the clear width between the two glass strips as 100 units. The cylinder is 68 units wide and is exactly centred: 16 units of empty air with the plain back wall visible between the cylinder and the glass strip on the LEFT, and the same 16 units of empty air on the RIGHT. It never touches, overlaps or goes behind the glass strips. Shaft floor is visible all around its foot, also in front of it and to the right of it.")
rep("it stands at the height where the gift is in Image 1, a little smaller than the cylinder top.",
    "it stands at the height where the gift is in Image 1. The visible width of the box (front face plus side face) is 46 units, so it is clearly smaller than the cylinder top. One solid wrapped box like in Images 2 and 4: smooth paper, no separate lid, no lid line.")
rep("It has just flown out of the open shaft and hangs in the air in front of the wall, above the girl's hands, a bit higher than her eyes, clearly separate from her and from the frame, with a faint thin golden trail curving back into the shaft.",
    "It has already flown OUT of the shaft into the room: it hovers in the room, in front of the plain grey wall to the LEFT of the metal frame, in the empty space between the girl's face and the frame, above her arms, a bit higher than her forehead; the whole ball with both wings is seen against the plain wall, not against the opening, clearly separate from the girl, her hands and the frame. A faint thin golden trail curves from the ball to the right, into the open shaft, towards the gift. There is no ball inside the shaft.")
N = {
    'U1-two-hands': P['S1-two-hands'],
    'U2-one-hand': P['S2-one-hand'],
    'U3-step': P['S3-step'],
    'U4-two-hands-b': P['S4-two-hands-b'],
}
for k, v in N.items():
    with open(f'prompts/{k}.txt', 'w', encoding='utf8') as f:
        f.write(H + v + T)
print('ok')
