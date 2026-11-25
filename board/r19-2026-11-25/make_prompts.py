import pathlib, shutil
R = pathlib.Path('D:/AI_main/Artifacts/mts-rover/site/board/r19-2026-11-25')
for d in ('prompts', 'out', 'work', 'refs'):
    (R / d).mkdir(parents=True, exist_ok=True)
S = pathlib.Path('D:/AI_main/Artifacts/mts-rover')
for f in (S / 'feedback-2026-11-25/selected').glob('*.png'):
    shutil.copy(f, R / 'refs' / f.name)
shutil.copy(S / 'presentation/stills-2026-11-23/2 Город/2 Альтернативы/02.png', R / 'refs/city-our-dry.png')

BALL = "The ball is ONE small Christmas bauble: glossy deep red glass (pure saturated red), gold cap, two thin translucent golden dragonfly-like wings. Red ball, golden wings."
KEEP = "This is a precise edit of Image 1. Keep the camera, framing, composition, light, materials, people, architecture and everything not mentioned exactly as in Image 1. Photoreal, like a real photograph, natural materials, no plastic CGI look. No other text, no logos, no watermarks."
HOME = KEEP + " Remove the golden winged ball that hovers beside the girl's hair; her hair and shoulder there are clean. The delivery window is built flush into the wall, like a small home elevator for parcels: not a swinging door, no hinges, no handle, not a shop display case, not a fridge, not a shower. Behind the glass is a simple shallow empty cabin of the same warm-grey matte plaster as the wall, softly lit, with a thin round luminous-ring platform carrying the gift; no shelves, no machinery, no robots."
TXT = "On the frosted glass, the glowing cold-white inscription must read exactly, in Russian Cyrillic capitals, on two lines: 'ВАМ' / 'ДОСТАВКА', in the same thin font and at the same place as the old inscription, replacing it."
FLY = BALL + " It is flying out of the opening into the room, in the air between the window and the girl, with a faint golden trail. The same girl, same face, same clothes, same spot on the floor, looks at the ball with delight, hands slightly opening. The gift with the red ribbon is now clearly and sharply visible on its ring platform in the opening. Image 2 is only a reference for the shape of the wings."
CITY = KEEP + " Change the ground: the road and the embankment pavement are completely DRY, matte, light-to-mid grey, with no wet shine, no puddles, no reflections of people or cars, no meltwater, no snow - like the dry paving in Image 2 and Image 3. The rover drives along its own dedicated rover lane that runs in perspective from the foreground into the distance between the bushes and the pedestrian pavement, about 1.5 rover widths wide, clearly visible at first glance. Next to the rover, slightly above and ahead of its lid, flies the ball, small but clearly readable. " + BALL + " Shape and wings as in Image 3, colour red."
L1 = KEEP + " Restore this frame in high resolution with crisp clean detail. The Christmas balls in the tray on the left are no longer all gold:"
L2 = KEEP + " Restore this frame in high resolution with crisp clean detail. The flying ball with motion-blurred golden wings becomes glossy deep red glass (pure saturated red) with a gold cap; its wings stay golden. The other balls in the tray are no longer all gold:"
MIX = "a mix of gold, deep fir green and deep red balls, matte and glossy, gold caps."
ONE = "a mix of gold, champagne and deep fir green balls, matte and glossy, gold caps"
ONE1 = f"{ONE}, and exactly ONE glossy deep red ball in the front compartment - the only red ball in the frame."
ONE2 = f"{ONE}; the flying ball is the only red ball."

P = {
 'home-0-start': f"{HOME} {TXT} The glass is fully closed. Start of the delivery: the gift box with red ribbon is only just rising from below, its blurred silhouette is at the very bottom of the glass, half hidden below the lower frame edge, with the glowing ring platform under it; the middle and top of the glass behind the inscription are empty. The girl looks at the glass in anticipation, hands clasped. There is no ball visible anywhere.",
 'home-1-closed': f"{HOME} {TXT} The glass is fully closed. The gift stands on the ring at the same height as in Image 1, a soft blurred silhouette behind the frosted glass; on top of its bow sits a blurred round red spot with golden shimmer - the red ball waiting inside behind the glass. No ball in the room.",
 'home-A-up': f"{HOME} Opening variant: the whole frosted glass pane slides straight UP into the top of the frame, like a lifting window. Right now it is two thirds raised: the lower two thirds of the opening are open, the remaining pane at the top still carries the fading glowing inscription 'ВАМ ДОСТАВКА' (Russian Cyrillic capitals). {FLY}",
 'home-B-sides': f"{HOME} Opening variant: the frosted glass is split by one vertical seam into two equal halves that slide apart LEFT and RIGHT into the wall, like elevator doors. Right now they are mostly apart: a narrow strip of frosted glass remains at each side of the opening. The inscription has already gone out: no text. {FLY}",
 'home-C-updown': f"{HOME} Opening variant: the frosted glass is split by one horizontal seam into two halves: the upper half slides UP and the lower half slides DOWN. Right now they are apart: a strip of frosted glass at the top still carries the glowing inscription 'ВАМ ДОСТАВКА' (Russian Cyrillic capitals), a strip of frosted glass remains at the bottom, and between them is a wide open gap with the gift. {FLY}",
 'home-D-lower': f"{HOME} Opening variant: the frosted glass consists of two panels one above the other. The UPPER panel (top 40 percent) is fixed and stays closed, with the crisp glowing inscription in Russian Cyrillic capitals, exactly 'ВАМ ДОСТАВКА'. The LOWER panel has slid up and is hidden behind the upper one, so only the lower part of the window is open, around the gift. {FLY}",
 'home-E-down': f"{HOME} Opening variant: the whole frosted glass pane slides straight DOWN into the wall, like a car window. Right now its straight upper edge has lowered to the level of the ring platform: above that edge the opening is open, below it the frosted glass still covers and hides everything under the platform. The inscription has already gone out: no text. {FLY}",
 'home-F-pocket': f"{HOME} Opening variant: the whole frosted glass pane slides sideways to the RIGHT into the wall, like a pocket sliding panel. Right now three quarters of the opening are open and a quarter of the frosted pane remains at the right side. The inscription has already gone out: no text. {FLY}",
 'city-A-light': f"{CITY} The lane: smooth dark graphite band with two thin continuous warm-white luminous edge lines, exactly the same lane as in front of the building in Image 3, contrasting with the light dry paving.",
 'city-B-red': f"{CITY} The lane: matte surface in a muted deep brick-red colour, smooth premium mineral coating (not a rubber running track, no track markings), with two thin continuous warm-white luminous edge lines.",
 'city-C-rededge': f"{CITY} The lane: light smooth stone-coloured band, with two thin continuous luminous RED edge lines (pure saturated red light) and a soft white light trace on the surface just ahead of the rover.",
 'entry-red': f"{KEEP} Change only one thing: the winged golden ball in the portal becomes red. {BALL} Same place, size and wing pose. Nothing else changes.",
 'log1-a-mix': f"{L1} {MIX}",
 'log1-b-one': f"{L1} {ONE1}",
 'log1-c-one-ribbon': f"{L1} {ONE1} The nearest gift box on the conveyor has a red ribbon and bow instead of gold; the other boxes keep gold ribbons.",
 'log2-a-mix': f"{L2} {MIX}",
 'log2-b-one': f"{L2} {ONE2}",
 'log2-c-one-ribbon': f"{L2} {ONE2} The bow on the gift inside the rover is red instead of gold.",
}
for k, v in P.items():
    (R / 'prompts' / f'{k}.txt').write_text(v, encoding='utf-8')
print(len(P), max(map(len, P.values())))
