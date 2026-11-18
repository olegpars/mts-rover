# МТС 5G, раунд 6, пачка B: раскадровка 7 шотов. Цепочка рефов к каждому кадру (feedback_storyboard_series_consistency).
# Постоянные объекты: ровер = gpt/rv1-grok-metal.png, шарик = ../r5/ball-ref.png, город = gpt/ct4-avenue-brick.png + gpt/ct5-street-brick.png,
# логцентр = gpt/lg1-wide.png + gpt/lg2-ornament-case.png, квартира и девочка = gpt/hd1-glass-wall.png (шот 7 берём его как есть).
import pathlib
R = pathlib.Path(__file__).parent; P = R / "prompts"
NOTXT = "No text, no letters, no numbers, no logos, no brand emblems, no licence plates."
WORLD = ("Cinematic photoreal film still, 16:9, part of ONE storyboard: same world in every frame - a northern capital in about 2035, WINTER EVENING, dark moody blue sky, "
         "light snow falling, wet clean surfaces, NO snowdrifts, warm festive lights. ")
ROVER = ("The delivery rover must be EXACTLY the rover from the attached rover reference: graphite and brushed aluminium body, thin MTS-red light accents, six wheels "
         "with dark metal rims and deep-tread tyres, flat top lid that opens upward, white status light line, no lidar or bump on top; about 60 cm tall. ")
BALL = ("The hero character is EXACTLY the small golden ornament ball from the attached ball reference, with its golden cap and loop on top and PALE TRANSLUCENT GAUZY WINGS exactly as in the ball reference (not metal, not golden feathers); it is the warmest light in the frame. ")
S = {
 "s1-logcenter-wide": (WORLD + "Use the FIRST image as the reference for the hall and the camera. Same huge high-tech sorting centre, wide establishing shot from a high gallery: "
     "conveyors with light lines, robot arms, the spiral conveyor tower, golden garlands along the gallery, a glass wall with the snowy evening city outside. "
     "Replace every delivery rover in the hall with " + ROVER + "Several identical rovers of this design wait in a row at the loading line. " + NOTXT,
     ["gpt/lg1-wide.png", "gpt/rv1-grok-metal.png"]),
 "s2-ornament-case": (WORLD.replace("WINTER EVENING, dark moody blue sky, light snow falling, wet clean surfaces, NO snowdrifts, warm festive lights. ", "inside the sorting centre, cool white light with warm golden accents. ")
     + "Use the FIRST image as the reference for the composition: close-up of a premium brushed-aluminium case with dark-green velvet lining and rows of golden ornaments riding on the conveyor. "
     "Among them sits our hero ornament from the SECOND image - right now it is an ORDINARY TOY: wings folded flat and hidden against its body, motionless, only a faint warm glow inside it "
     "hints that it is special; it has the same golden cap and loop as the other ornaments. In the soft background a robot arm waits next to an EMPTY rover with its top lid CLOSED, nothing loaded yet. " + ROVER + NOTXT,
     ["gpt/lg2-ornament-case.png", "../r5/ball-ref.png", "gpt/rv1-grok-metal.png"]),
 "s3-wings-loading": ("Cinematic photoreal film still, 16:9, inside the high-tech sorting centre, cool white light with warm golden accents. "
     "Use the FIRST image as the reference for the place and light. Medium shot at the loading line: a white robot arm lowers a wrapped gift box (white with a red ribbon) "
     "from above into the open top lid of the rover. " + ROVER + "In the foreground the hero ornament rises out of the velvet case: its wings unfold for the first time, "
     "sparks of warm light, it comes alive and turns towards the rover. " + BALL + NOTXT,
     ["gpt/lg2-ornament-case.png", "gpt/rv1-grok-metal.png", "../r5/ball-ref.png"]),
 "s4-exit-gate": (WORLD + "Use the FIRST image as the reference for the sorting centre and its glass gate. Low camera outside the building looking back at the wide glass gate: "
     "the rover drives out of the warm-lit gate onto the snowy plaza towards the camera, its top lid closed. In the far background only the futuristic 2035 city: glass towers and white flowing buildings, no church spires, no old town. " + ROVER + "The hero ornament flies right behind it, following. " + BALL + NOTXT,
     ["gpt/lg1-wide.png", "gpt/rv1-grok-metal.png", "../r5/ball-ref.png"]),
 "s5-city-avenue": (WORLD + "Use the FIRST image as the reference for the avenue, the architecture and the camera: white organic building with sweeping arches and snowy greenery, "
     "slim glass towers, one classical stone building, flowing white towers in the distance, glass tram, varied autonomous vehicles - never identical rows. "
     "The rover drives in the lit sidewalk lane in the middle ground. " + ROVER + "The hero ornament flies just above and behind the rover, following it. " + BALL + NOTXT,
     ["gpt/ct4-avenue-brick.png", "gpt/rv1-grok-metal.png", "../r5/ball-ref.png"]),
 "s6-street-port": (WORLD + "Use the FIRST image as the reference for the place: the base of the white organic building with flowing curved facade and the low delivery port - "
     "a transparent glass gate in a thin metal frame sliding open with soft warm light, a lit platform visible inside. Use the SECOND image for the same street architecture. "
     "Camera BEHIND the rover: we see the rover from the back three-quarter view, its rear towards the camera, driving nose-first INTO the open port, away from us. " + ROVER + "The hero ornament flies BEHIND the rover, between the camera and the rover, following it inside. " + BALL + NOTXT,
     ["gpt/hd3-street-port.png", "gpt/ct5-street-brick.png", "gpt/rv1-grok-metal.png", "../r5/ball-ref.png"]),
}
for k, (prompt, refs) in S.items():
    (P / f"{k}.txt").write_text(prompt, encoding="utf-8")
    (P / f"{k}.refs").write_text("\n".join(refs), encoding="utf-8")
print(" ".join(S))
