import os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for d in ('refs', 'prompts', 'out', 'work', '_acceptance'):
    os.makedirs(d, exist_ok=True)
I = r'D:/AI_main/Claude-Data/tmp/claude/7ed0c0e29faa0aa5/80ddcf8f-5b18-47e8-aaf7-3cc310b3c5aa/images/'
Image.open('../r19-2026-11-25/out/home-B-sides.png').save('refs/base.png')
a = Image.open(I + '1.webp').convert('RGB')
w, h = a.size
a.crop((0, int(h * .33), int(w * .6), int(h * .87))).save('refs/bollard.png')
b = Image.open(I + '2.webp').convert('RGB')
w, h = b.size
b.crop((int(w * .21), int(h * .465), int(w * .75), int(h * .775))).save('refs/pedestal.png')
HEAD = """This is a precise edit of Image 1. Change ONLY what is under the gift box inside the delivery opening in the wall on the right. Keep everything else pixel-faithful to Image 1: the girl (same face, smile, pose, hands with five fingers each, hair, clothes, feet), the room, window, snow, tree, sofa, plant, floor, wall, the rounded niche frame, the two narrow strips of frosted glass left and right (the glass halves have slid apart sideways), the red winged bauble with its golden trail, the light, camera, framing and crop. Photoreal, like a real photograph with natural materials, no plastic CGI look. No text, no logos, no screws, no shelves, no extra objects.

What to change: the gift box no longer floats on a ring of light. It stands on the flat round top of a beautiful futuristic METAL TUBE: a perfectly vertical cylinder that goes straight down from under the gift and disappears into the floor of the niche, like a retractable lift column that has risen from below and carries the gift. The tube passes into the floor through an exactly round, flush, thin metal collar plate with a hair-thin dark gap around the tube, so it is clear that the tube slides up and down. The tube is centred in the opening, fully inside the niche, in front of the back wall, never in front of the niche frame or the glass. Its top is an ellipse with the same perspective as the ring in Image 1, its base ellipse on the niche floor has matching, slightly rounder perspective. The gift box keeps exactly the same place, size, height and red ribbon as in Image 1 and its bottom rests fully on the top of the tube with a soft contact shadow. The metal reflects the warm beige niche, the frosted glass strips and a soft hint of the red ribbon; the tube casts a soft shadow on the niche floor. The rest of the niche is plain smooth warm-grey plaster, softly lit. Elegant, quiet, expensive, precise engineering; not a street bollard, not a trash bin, not a pipe, no rivets, no warning stripes.

Images 2 and 3 are only references of idea and metal: Image 2 - steel posts that rise out of a flush floor plate; Image 3 - a wide polished metal cylinder pedestal with soft vertical reflections. Do not copy their surroundings.

This tube: """
V = {
    'T1-pedestal': "wide, as wide as the ring of light in Image 1, slightly wider than the gift box. Brushed cool silver steel with soft wide vertical reflections, satin, seamless, exactly like the pedestal in Image 3. A hair-thin warm white line of light runs around the very top edge, where the ring used to be.",
    'T2-lightband': "the diameter is a little wider than the gift box, about the width of the box diagonal. Finely brushed stainless steel, crisp bevelled top rim. A little below the top, in the place where the posts in Image 2 have a yellow stripe, there is one flush inlaid band of soft warm white light encircling the tube, glowing evenly and gently lighting the metal. A second, much thinner light line glows in the gap of the floor collar.",
    'T3-telescope': "telescopic lift column of three nested cylinders, each a little narrower than the one below: the widest rises from the floor, the narrowest carries a thin round steel disc on which the gift stands. Satin champagne-silver metal, each step has a precise polished ring edge with a hair-thin warm white light line. Smooth, no bolts, jewellery-like precision.",
    'T4-mirror': "mirror-polished chrome, liquid, flawless, the diameter about equal to the width of the gift box, the top softly flares into a thin round disc as wide as the ring in Image 1, one continuous sculptural curve, like a trumpet turned upward. It mirrors the warm niche and the glass strips in stretched vertical reflections. The edge of the disc carries a hair-thin line of warm white light.",
    'T5-champagne': "the diameter is slightly wider than the gift box. Warm champagne-coloured anodised metal, satin, with very fine regular vertical fluting around the whole cylinder that catches the light as delicate vertical highlights; plain polished rim at the top and a plain polished collar at the floor. A thin warm white light ring under the rim.",
    'T6-redline': "the diameter is slightly wider than the gift box. Satin champagne metal, seamless, smooth, with soft vertical reflections, and one thin flush inlaid line of pure saturated red light encircling the tube just below its top rim, the same red as the ribbon; the red line is thin, calm, not neon, with only a faint red glow on the metal. The collar at the floor is plain polished metal.",
}
for k, v in V.items():
    with open(f'prompts/{k}.txt', 'w', encoding='utf8') as f:
        f.write(HEAD + v)
