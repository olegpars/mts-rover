import pathlib
D=pathlib.Path(__file__).parent/'prompts'
s=(D/'rolik.txt').read_text(encoding='utf-8')
def r(t,a,b):
    assert t.count(a)==1,(t.count(a),a); return t.replace(a,b)
s=r(s,'[LOAD] for the gift being lowered, [FLY] for the moment the red ornament flies, ','@L')
s=r(s,'One small living red ornament, approximately like the flying one in [FLY]: a deep red mirror-glass Christmas ball the size of a small apple with a gold cap and loop on top; it is the red ball nearest to the rover in the tray.','One small living red ornament: the red ball nearest to the rover in the tray of [HUB], a deep red mirror-glass Christmas ball the size of a small apple with a gold cap and loop on top.')
s=r(s,'A large cream gift box tied with a golden ribbon and a golden bow, almost as wide as the rover, the same size in every shot of the hub.','A cream gift box tied with a golden ribbon and a golden bow.')
s=r(s,'beside the tray of ornaments, like [LOAD], then like [FLY].','beside the tray of ornaments@C.')
s=r(s,'holds the large cream box','holds the cream box')
s=r(s,' The gift in the hub is large and never shrinks.','')
s=r(s,'small gift box, ','')
(D/'A.txt').write_text(s.replace('@L','').replace('@C',''),encoding='utf-8')
(D/'C.txt').write_text(s.replace('@L','[LOAD] for the gift being lowered into the rover, ').replace('@C',', like [LOAD]'),encoding='utf-8')
(D/'B.txt').write_text('''A 10-second photorealistic live-action New Year commercial, 16:9, a bright winter day in Moscow a few years ahead. Six short shots with hard cuts. The references show how places and characters look; the action is written here. [ROVER] is every rover. [GIRL] is the girl, her face only from the large portrait; never show the sheet or its grey background.

The one living thing that flies: a red mirror-glass Christmas ball from the tray in [HUB], with two translucent golden wings of fine rays growing from its gold cap. It flies like a hummingbird, wings beating fast, dipping between beats. Only one such ball in the whole clip, the same in every shot.

Shot 1 (0-1.2 s), the hub as in [HUB]: wide, the camera glides forward along the conveyor. Robotic arms place gifts, each in its own rhythm; all rovers stand still, only the nearest rolls toward us.
Shot 2 (1.2-2.7 s), close on that rover beside the tray: its roof is lifted, a robotic arm holds the gift by its golden bow, lowers it inside and lets go. The nearest red ball unfolds its wings, rises out of its compartment, leaving it empty, and hovers above the rover as the roof closes.
Shot 3 (2.7-4.6 s), the embankment as in [CITY]: wide, gliding beside the rover. It rolls toward us in its lane between two thin warm lines; the red ball flies just above it.
Shot 4 (4.6-5.9 s), the entrance as in [ENTRY]: static. The rover, seen from behind, rolls away from us into the lit opening and onto the lifting platform; the red ball darts in after it.
Shot 5 (5.9-7.6 s), the apartment as in [ROOM-CLOSED]: steady, at child height. Behind the frosted glass with the white words the blurred gift rises from below. The girl runs up from the left and stops before the glass, beaming.
Shot 6 (7.6-10 s), the same view, then a slow push-in on the girl: the words go out, the two frosted panels slide sideways into the wall, left and right, and the gift stands on the metal cylinder as in [ROOM-OPEN]. The red ball flies out from behind the gift and hovers before the girl at arm's length. She laughs and reaches with both hands to the gift.

Rovers move at walking pace, front first. Soft natural daylight. Real weight and friction. Sound: soft servos, tires, a quick flutter of wings, glass sliding, a child's laugh; no music, no voices. No other text, no logos, no drones, no second flying ball, no night, no neon.
''',encoding='utf-8')
(D/'D.txt').write_text('''format: "10 s, 16:9, one clip, hard cuts, photorealistic live-action New Year commercial, bright winter day, natural light, fine film grain"
references:
  characters: "[ROVER] every rover: front with a black visor band and two red light strips, back with one narrow black slot. [GIRL] the girl: face only from the large portrait, clothes and hair from the standing figures; never show the sheet itself."
  keyframes: "[HUB], [LOAD], [FLY], [CITY], [ENTRY], [ROOM-CLOSED], [ROOM-OPEN] are the frames of the story in order. Each shot passes through its frame: same place, same camera side, same light. Between the frames everything moves naturally."
  ornament: "The red ball with golden wings of fine rays, seen flying in [FLY]: one living ball in the whole clip, flies like a hummingbird, wings beating fast, dipping between beats; no eyes, no face, no glow."
timeline:
  - {time: "0.0-1.2", frame: "[HUB]", camera: "wide, slow glide forward", action: "robotic arms place gifts, each in its own rhythm; all rovers stand still, only the nearest rolls toward us; nothing flies yet"}
  - {time: "1.2-2.0", frame: "[LOAD]", camera: "close, steady", action: "the arm holds the gift by its golden bow, lowers it into the open rover, the fingers let go"}
  - {time: "2.0-2.7", frame: "[FLY]", camera: "same close view, no cut", action: "the nearest red ball unfolds its wings, rises out of its compartment, leaving it empty, and hovers over the rover; the roof closes"}
  - {time: "2.7-4.6", frame: "[CITY]", camera: "wide, gliding beside the rover", action: "the rover rolls toward us between the two thin warm lines, past the car and the walking couple; the red ball flies in from above and stays just over the roof"}
  - {time: "4.6-5.9", frame: "[ENTRY]", camera: "static", action: "the rover, seen from behind, rolls away from us into the lit opening onto the lifting platform; the red ball darts in after it"}
  - {time: "5.9-7.6", frame: "[ROOM-CLOSED]", camera: "steady, at child height", action: "behind the frosted glass the blurred gift rises from below on one wide cylinder; the girl runs up from the left and stops before the glass, hands pressed together, beaming; no red ball yet"}
  - {time: "7.6-10.0", frame: "[ROOM-OPEN]", camera: "same view, then slow push-in on the girl", action: "the white words go out, the two panels slide sideways into the wall, left and right; the red ball flies out from behind the gift and hovers before the girl at arm's length; she laughs and reaches with both hands to the gift"}
physics: "Real weight, gravity and friction; rovers move at walking pace, front first; panels slide on tracks; nothing morphs, teleports or multiplies."
sound: "Soft servos, tires, distant traffic, a quick flutter of small wings, glass sliding, a child's laugh. No music, no voices."
avoid: "second flying ball, drones, rovers in a moving column, rover driving backwards, extra text, logos, night, neon, holograms, grey studio background, distorted hands, identity drift, frozen frames"
''',encoding='utf-8')
for k in 'ABCD': print(k,len((D/f'{k}.txt').read_text(encoding='utf-8')))
