# r59: отдалённые планы города, дома и въезда (правки 29.11), 6 драфтов по 5 с, один план на ролик.
# База описаний места и ровера - r49 (prompts/seedance.txt). Рефы: ROVER, CITY, ENTRY-зеркало.
import pathlib, json
D = pathlib.Path(__file__).parent.parent
ROVER = '7424f59f-21cd-470a-b74d-25477cffe563'
CITY = '5771ee0c-8b50-430e-bf87-848a62e784c4'
ENTRY = 'e684d557-fff3-4ce4-a976-3c96da3ac9f1'  # ENTRY в зеркале (r49): дорожка справа, арка слева

REF = (
    'reference_handling: "Three reference images, each with one job. '
    '{{res:' + ROVER + '}} is the appearance reference for the delivery rover only: body shape, champagne metal colour, '
    'proportions, the front with the black visor band and two red light strips; the one rover of the clip is this exact model; '
    'never copy its composition, no product sheet, no grey studio background. '
    '{{res:' + CITY + '}} is the approved embankment of the future city: the light stone embankment, the river, the flowing white '
    'buildings, the skyline of sculpted glass towers, the rover lane with two warm lines and the pale winter light; keep this place '
    'and this look, but the camera is much farther away and higher than in the image, so we see far more of the city. '
    '{{res:' + ENTRY + '}} is the approved residential building and its rover entrance: the curved white wave facade, the low arched '
    'rover opening at ground level, the dark rover lane with two warm lines coming in from the right and turning into the opening '
    'on the left; keep this building and this opening exactly, but seen from much farther away. None of the images is a frame to '
    'freeze: they show the place, the camera moves through it."'
)

STYLE = '''style: "Photorealistic live-action New Year commercial for MTS 5G in a city of the future, winter 2035; grounded realism, photographed not rendered, shot on a cinema camera with real lenses. Calm, precise and warm. The future is shown through quiet, exact details, never through spectacle."
visual_feel: "16:9 horizontal master for a building-scale outdoor LED facade; the image must read without sound. Matte real-world materials with micro-texture, satin metal, real concrete and stone; muted true-to-life colour, gentle highlight roll-off, fine 35mm film grain, natural motion blur, real lens behaviour, natural atmospheric haze that softens the far distance. No glossy CGI sheen, no plastic look, no mirror chrome, no HDR glow, no over-sharpening. No holograms, no screens with graphics, no interfaces, no readable text."
camera_language: "One continuous shot, no cuts. A living camera move with real inertia, smooth acceleration and deceleration and parallax between near and far layers; the camera is already moving in the first frame. A wide, distant point of view: the place is the hero of the frame and the rover is small in it."
duration: "5 seconds, one clip, one shot"
lighting: "A bright, clear winter day around two in the afternoon: low soft sun, pale pink-and-blue sky, a light dusting of snow only on hedges and tree branches; the pavement, the parapets and the lane clear and dry. Nothing glows except the rover's two red light strips, the warm guide lines of the rover lane and the softly lit rover opening in the facade. No neon, no bloom, no light trails, no night."'''

WORLD = '''world:
  city: "A city of the future in 2035, not any real city: only new architecture, nothing old. A wide embankment of light stone along a river, with flowing curved white residential buildings with big glass, terraces and trees on the land side; a skyline of tall sculpted glass towers of new shapes softened by winter haze. Along the embankment runs a dedicated rover lane on the pavement, marked by two thin warm lines set into the stone. Quiet rounded electric cars and a small driverless capsule bus on the road, people in warm coats walking. No old buildings, no boxy concrete blocks, no landmarks."
  building: "The residential building of the entrance reference: a smooth, flowing white facade of real stone-like concrete curved like a wave, several storeys of curved terraces with big glass and plants, standing right at the edge of the embankment pavement on the same side as the rover lane. At ground level, next to the people's entrance, a low arched rover opening, softly lit warm from inside. The opening is clearly taller and wider than the rover: the rover fits through it with room to spare."
character_modeling:
  rover:
    base: "A knee-high four-wheeled delivery rover, a rounded capsule body in champagne-coloured brushed metal, satin, not mirror-like; a wide black visor band across the front with two slim red light strips; a metal roof; four chunky dark tyres. Knee-high next to people, much smaller than the arched opening. Nothing is attached to its body."
    movement: "Rolls at a calm walking pace, always front first, always from the right of the frame toward the left, wheels turning; it never drives backwards and never travels in a column with other rovers. It is the only rover in the whole frame."'''

TAIL = '''physics_lock: "Real mass, gravity and friction: tyres grip the dry pavement, the rover's body settles on turns, people keep walking naturally and do not vanish, cars keep their lanes. Nothing floats, flies, teleports, morphs or multiplies. The rover keeps its knee-high size relative to people and to the arched opening for the whole shot."
production_notes:
  audio_design: "Natural city sound only: distant traffic, soft wind, footsteps, tyres on stone. No music, no voices."
  critical_constraint: "Exactly one rover, always the same champagne rover with red light strips, always smaller than the arched opening it heads for, always moving from right to left. Wide distant framing for the whole shot."
  avoid: "title text, captions, logos, readable text, several rovers, rows of rovers, rovers in a column, rover driving backwards, rover larger than the arched opening, rover lifting or rising inside the opening, static camera, still frame, zoom-only shot, close-up, glossy CGI look, plastic sheen, mirror chrome, HDR glow, flying objects, drones in frame, balloons, wings, neon, holograms, screens with graphics, cyberpunk, night, heavy snow, snow on the pavement, old buildings, historic architecture, boxy concrete blocks, Soviet apartment blocks, landmarks, readable license plates, people vanishing, jitter, temporal flicker"'''

SHOTS = {
 'G1-gorod-vysoko': ('A wide, high aerial view of the whole embankment district.',
   "Already in motion: a high drone shot far above the river, the whole curve of the embankment, the river and the skyline of glass towers in one frame; the camera slowly descends and drifts left, following the lane from a great height, with deep parallax between the near white buildings and the far towers.",
   "Far below, the one champagne rover is a small shape rolling along the rover lane between its two warm lines from the right of the frame toward the left; tiny people walk along the embankment, a capsule bus and a few quiet cars move on the road; the city lives calmly.",
   '24 deg wide, aerial, high above the river'),
 'G2-gorod-cherez-reku': ('A long side view of the embankment from across the river.',
   "Already in motion: a distant side shot from the opposite bank or a low bridge across the river, the whole embankment and the white buildings behind it in one long frame, the water in the foreground; the camera pans and tracks slowly to the left with the rover, gentle parallax between the water, the embankment and the towers behind.",
   "The one champagne rover is small in the frame, rolling along the rover lane on the far embankment from the right of the frame toward the left; small figures of people walk along the parapet, a capsule bus and quiet cars glide on the road; light ripples on the river.",
   '50 deg, distant, eye level across the water'),
 'D1-dom-celikom': ('The whole residential building seen from across the street.',
   "Already in motion: a wide shot from across the street showing the whole curved white building from the pavement to the roof, with the street, trees, people and the neighbouring white buildings around it; a slow steady push-in toward the base of the building, foreground trees and passers-by sliding past.",
   "At the foot of the facade the one champagne rover, small in the frame, rolls along its lane from the right of the frame toward the left and heads for the warm lit arched rover opening at ground level; people walk past, a quiet car passes on the street.",
   '28 deg, wide, slightly low from across the street'),
 'D2-dom-sverhu-vniz': ('A crane move down the curved facade of the building.',
   "Already in motion: a crane or drone shot that starts high at the upper curved terraces with glass and plants and glides smoothly down along the wave facade, revealing the whole height of the building, until the ground floor, the pavement and the rover lane come into view.",
   "As the camera reaches the street level, the one champagne rover, small next to the facade, rolls from the right of the frame toward the left along the lane toward the warm lit arched rover opening; a couple walks by on the pavement.",
   '30 deg, high to street level'),
 'V1-vezd-dalniy': ('The arched rover entrance seen from much farther away.',
   "Already in motion: the place of the entrance reference, but the camera is much farther back: the whole lower part of the wave facade, the pavement, the trees and passers-by in one wide frame; the camera drifts very slowly to the left, almost still, with a gentle parallax of the bare trees in front.",
   "The one champagne rover comes along its lane from the right of the frame, makes a short turn and rolls front first into the warm lit arched opening on the left; it is clearly much smaller than the opening and disappears inside on the level floor; people walk past on the pavement.",
   '28 deg, wide, standing height, far from the wall'),
 'V2-vezd-cherez-ploshchad': ('The arched rover entrance seen across the open plaza in front of the building.',
   "Already in motion: a long distant shot across the plaza in front of the building, people and low hedges passing in the near foreground; the camera tracks slowly sideways to the left, the curved white facade with the arched opening in the middle distance.",
   "The one champagne rover, small in the frame, rolls from the right toward the left along its lane across the plaza and drives front first into the warm lit arched opening, much smaller than the opening; passers-by in warm coats cross the foreground.",
   '40 deg, long distant view across the plaza'),
}

out = {}
for k, (place, cam, act, fov) in SHOTS.items():
    t = '\n'.join([
        REF, STYLE, WORLD,
        'story_logic: "One gift travels from the hub across the winter city to a home; this shot shows the place from afar, so the viewer sees the whole city or the whole building and the small rover on its way. ' + place + '"',
        'cinematic_storyboard:',
        '  00.0_05.0_single_shot:',
        '    camera: "' + cam + '"',
        '    action: "' + act + '"',
        '    fov: "' + fov + '"',
        TAIL, ''])
    (D / 'prompts' / (k + '.txt')).write_text(t, encoding='utf-8')
    out[k] = len(t)
print(json.dumps(out, ensure_ascii=False))
