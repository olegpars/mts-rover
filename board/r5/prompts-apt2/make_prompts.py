# 12.11 ночь: 20 разных квартир (ОС Олега: скучно, собака не нужна, за окном без старых домов)
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BASE = ("Photoreal cinematic still frame, 16:9 landscape, about 2035. New Year's Eve at home. No text, no letters, no numbers, no logos, no screens with writing. "
        "No neon, no flying cars, no drones. NO robot dog, no pets. "
        "Any view outside the window shows ONLY contemporary and future residential towers in snow - no old buildings, no historic facades, "
        "no Stalin-era houses, no wooden window frames, no heavy curtains. "
        "The girl: about 8 years old, natural, {girl}, plain knit without patterns. She takes a white gift box with a red ribbon out of a home delivery {panel}. "
        "Natural relaxed pose, both hands on the box, correct fingers. "
        "A real Christmas tree or modest New Year decor with a warm garland, not overdone. "
        "Colour: slightly warmer than neutral daylight-white, clean and soft, NOT yellow, NOT tungsten, NOT orange lamp light. "
        "THE WINGED BALL (match the attached ball reference if given): a golden glass Christmas bauble the size of a walnut, small metal cap with a loop, "
        "two small translucent golden wings like a dragonfly, no feathers. A living creature that hides by pretending to be an ordinary decoration; "
        "in this frame it has unfolded its wings and is the brightest, sharpest warm accent of the frame. No eyes, no face, no legs. Exactly one winged ball. ")
Q = {
 'q01-loft': ("Space: a calm loft with warm concrete walls, light oak floor, big linen sofa, steel-framed kitchen in the background.", "loose shoulder-length hair", "wall panel with a thin light frame next to the kitchen", "The ball hovers above the sofa backrest at her eye level."),
 'q02-japandi': ("Space: japandi interior - pale wood slats, low furniture, paper lamp, ceramic vases, a small potted fir instead of a big tree.", "short bob", "flush wooden wall panel that slides up", "The ball sits on the fir among plain baubles, wings just opening."),
 'q03-highrise-bluehour': ("Space: apartment high up in a tower at blue hour, city lights below in snow, warm interior, curved white walls.", "low ponytail", "wall panel with a soft light frame", "The ball floats between her and the window, reflected faintly in the glass."),
 'q04-family-kitchen': ("Space: family kitchen-dining room, a parent softly out of focus cooking in the background, table set for the New Year dinner with tangerines.", "hair tucked behind ears", "built-in panel in the kitchen wall next to the fridge", "The ball hangs on a garland above the table and is just taking off."),
 'q05-kids-room': ("Space: the girl's own room - loft bed, desk with drawings pinned on a board, fairy lights over the bed, small tree on the desk.", "messy loose hair", "small wall panel beside her desk", "The ball circles above the desk lamp."),
 'q06-entrance': ("Space: the entrance hall of the apartment - coat rack with winter coats, boots on a mat, a fir wreath on the mirror, view to the living room with the tree.", "loose hair, socks on feet", "delivery niche in the wall by the front door", "The ball has just left the wreath and hovers at the mirror."),
 'q07-terracotta-arches': ("Space: arched doorways, terracotta and sage plaster walls, rattan chair, lots of plants, tree in the corner.", "one high bun", "rounded wall panel set into an arch", "The ball hovers among the branches of a plant next to the tree."),
 'q08-midcentury': ("Space: mid-century modern living room - walnut furniture, herringbone floor, wall shelves with records and books, tree by a big modern window.", "low braid over one shoulder", "wall panel with a brass light edge", "The ball sits on the top of the bookshelf, wings open."),
 'q09-two-levels': ("Space: two-level apartment with a floating staircase, camera from the upper landing looking down, tree in the double-height living room.", "loose hair", "wall panel at the stair landing", "The ball rises from the tree toward the camera."),
 'q10-window-seat': ("Space: cosy window seat with cushions and a blanket, books, snowy modern towers outside, tree to the side.", "hair in a clip", "a separate white delivery box-cabinet standing next to the window seat, lid open upward", "The ball hovers just inside the window, its reflection in the glass."),
 'q11-fabric-walls': ("Space: soft acoustic fabric walls in warm grey, a large wall display showing a calm snowy forest (no text), low modular sofa, tree with paper ornaments.", "short bob", "wall panel with a light frame", "The ball floats in front of the forest display, glowing warm against the cool image."),
 'q12-morning-jan1': ("Space: 1 January morning - soft daylight, wrapping paper on the floor, half-eaten breakfast, tree with unlit garland.", "cardigan over pyjamas, sleepy messy hair", "wall panel opening", "The ball sleeps on a branch and is just waking, one wing open."),
 'q13-pov-from-panel': ("Camera: point of view from inside the delivery panel looking out at the girl as she reaches in; the room and tree behind her slightly blurred.", "loose hair", "panel - its interior frames the shot", "The ball peeks over her shoulder."),
 'q14-hands-close': ("Camera: close medium shot, focus on her hands taking the gift and her delighted face, room blurred with garland bokeh.", "hair behind ears", "wall panel, its edge visible", "The ball is close to her cheek, in sharp focus."),
 'q15-velvet-blue': ("Space: white oak, deep blue velvet sofa, brass floor lamp, big abstract art print without text, tree with gold and blue ornaments.", "low ponytail", "wall panel with a light frame", "The ball hovers above the gift as she lifts it."),
 'q16-green-wall': ("Space: biophilic apartment - living plant wall, wooden ceiling, stone floor, small tree with dried orange slices.", "loose wavy hair", "wall panel set into the plant wall", "The ball flies out of the plant wall leaves."),
 'q17-piano': ("Space: refurbished family apartment - an upright piano with framed photos on it, modern lighting, fresh white walls, tree by the piano.", "hair half up", "wall panel next to the piano", "The ball sits on the piano among small ornaments, wings open."),
 'q18-open-plan': ("Space: open-plan living with kitchen island, modern towers and a lit tram line outside in snow, tree near the island.", "short bob", "panel built into the side of the kitchen island", "The ball hovers over the island."),
 'q19-low-angle': ("Camera: low angle from the floor, the girl kneels on a rug, tree towering behind, ceiling light lines above.", "loose hair", "low wall panel near the floor", "The ball descends toward her from above."),
 'q20-wide-room': ("Camera: wide shot of the whole living room, girl small in frame, the warm glow of the ball leads the eye from the tree to her.", "loose hair", "wall panel with a light frame", "The ball flies on a faint path of golden dust from the tree to the gift."),
}
for k, (space, girl, panel, ball) in Q.items():
    open(k + '.txt', 'w', encoding='utf-8').write(space + " " + BASE.format(girl=girl, panel=panel) + ball)
print(len(Q))
