// r16: город, набережная монтажа A. Меняем только левое переднее здание и 2-3 белых волнистых здания в середине.
import fs from 'node:fs';
const R = {
  plate: 'D:/AI_main/Artifacts/copilot-v2-test/2026-11-19/mts-5var/out/edit/scenes/scene-3.png',
  rover: 'D:/AI_main/Artifacts/mts-rover/site/board/r6/search/refs/edit9/rover-roof.jpg',
  car1: 'D:/AI_main/Artifacts/mts-rover/site/board/r14-council/refs/fleet-car1.jpg',
  car2: 'D:/AI_main/Artifacts/mts-rover/site/board/r14-council/refs/fleet-car2.jpg',
  bus: 'D:/AI_main/Artifacts/mts-rover/site/board/r14-council/refs/fleet-bus.jpg',
};
const FRONT = [
  'a carved pale limestone arcade with a deep recessed public atrium behind it',
  'a single asymmetrical shell roof sheltering a two-level glazed civic atrium',
  'a softly folded light ceramic facade over a ground-floor cafe with a long window',
  'a stepped library of light stone terraces descending toward the street, reading rooms visible behind glass',
  'a white ceramic lattice skin wrapping a heated winter garden, people visible inside',
  'a concert hall foyer cantilevered over a fully glazed ground floor',
  'a facade of deep bronze-tinted vertical fins over a covered pedestrian arcade',
  'a building lifted on a few sculpted stone columns, with a public passage underneath',
  'a faceted pale concrete market hall with large roof skylights and open stalls inside',
  'a rounded facade of warm terracotta tiles with deep window niches',
  'a curved double-skin glass hall with an exposed laminated timber structure',
  'a low museum with a folded matte metal roof and a long glazed street front',
  'a colonnade of thin tapered white columns carrying a floating light roof',
  'a sawtooth facade of solar glass louvres over a lively ground floor',
  'a sculpted stone building with one large circular portal entrance',
  'stacked frosted-glass volumes with a public transit lobby at street level',
  'a sweeping white composite canopy over the entrance of a sports center',
  'a diagrid tower base with a three-storey glazed corner atrium',
  'a smooth light stone building with horizontal bands of deep-set windows and a rooftop terrace',
  'a perforated pale metal screen facade glowing softly from within over a bookshop',
];
const FAR = [
  ['a slim twisted tower', 'an inhabited bridge-building'],
  ['a stepped pyramid office block', 'a leaning wedge tower'],
  ['twin towers linked by a sky bridge', 'a low oval office ring'],
  ['a perforated white cylinder tower', 'a cascading terraced block'],
  ['a tower with an open sky-garden gap halfway up', 'a slender ribbed stone tower', 'a low glass pavilion'],
  ['a split tower of two offset halves', 'a curved ceramic slab'],
  ['a tapering needle tower', 'a stacked-box residential tower', 'a domed civic hall'],
  ['a hexagonal honeycomb-facade tower', 'a low arched exhibition hall'],
  ['a stepped stone tower', 'a lens-shaped glass office'],
  ['a cantilevered L-shaped tower', 'a terraced residential block with winter gardens'],
];
const CARS = [
  'Keep the low champagne coupe on the left exactly as in image 1. Add one vehicle styled like image 3 farther back on the carriageway.',
  'Keep the low champagne coupe on the left exactly as in image 1. Replace the far car with one vehicle styled like image 3 and add one small different car farther back.',
  'Keep the low champagne coupe on the left exactly as in image 1. Replace the other cars with one or two distinct vehicles styled like image 3, at realistic distances.',
];
const STOP = 'Only in this frame: a small sculptural tourist transit shelter on a curbside boarding island at the edge of the car carriageway. Its open boarding side faces the road and the stopped capsule bus from image 4, whose doors open toward the shelter. A marked crossing leads to it. The shelter must not cross the rover lane.';
function prompt(i, model) {
  const f = FRONT[i % FRONT.length];
  const far = FAR[(i * 3 + (model === 'nb' ? 1 : model === 'sd' ? 2 : model === 'k3' ? 5 : 0)) % FAR.length];
  const car = CARS[i % CARS.length];
  const stop = i % 4 === 1;
  const localLead = model === 'nb'
    ? 'Local continuity edit of image 1. Change as little as possible outside the parts named below.'
    : 'Photoreal image edit. Use image 1 as a locked production plate.';
  const text = [
    localLead,
    'Moscow river embankment in 2035, same winter daytime, same camera, lens, horizon and composition as image 1.',
    'Keep the river with ice, the arched bridge, the quay and granite parapet on the right, the walking couple and the other pedestrians, the car carriageway on the left and the rover lane between the cars and the people.',
    'The client approved this city: keep the tall glass towers on the skyline and every other building as it is, except the parts named next.',
    `Change 1: replace the large foreground building on the left with ${f}. Show how people use it at street level.`,
    `Change 2: replace ${far.length === 3 ? 'three' : 'two'} of the white curved ribbon buildings in the middle distance with ${far.join(', ').replace(/, ([^,]*)$/, ' and $1')}. Each building has its own shape and proportions.`,
    'All architecture is contemporary 2035. No historic, Stalin-era, classical or old apartment buildings anywhere in the frame.',
    'Keep the champagne satin metal delivery rover from image 2 on its lane: closed metal lid, thin red lamps, about knee high.',
    'Rover lane: matte dry charcoal-black surface with one fine warm-white diode line along its edge, low sheen, clearly not a running track.',
    car,
    stop ? STOP : 'No transit stop in this frame.',
    'Restore subtle warm LED inserts along the granite parapet on the right. Keep the low service bollards.',
    'Clean all loose snow off the pavement, rover lane, planter and parapet; winter reads in bare trees, warm clothes and river ice.',
    'No benches next to the rover lane. No tall light masts. No text, logos or labels.',
    'Brighter natural neutral daylight with soft shadows. Reduce the overall gloss: no wet mirror reflections, no bloom, no CG haze.',
    'Deliver one full-bleed landscape 16:9 photograph.',
  ].join(' ');
  const refs = [R.plate, R.rover, i % 2 ? R.car1 : R.car2];
  const refnames = ['Монтаж A', 'Ровер', i % 2 ? 'Авто 1' : 'Авто 2'];
  if (stop) { refs.push(R.bus); refnames.push('Автобус'); }
  return { text, refs, refnames, stop, front: f, far };
}
const plan = { gpt: 20, nb: 10, sd: 10, k3: 10 };
const MODEL = { gpt: 'ChatGPT', nb: 'Nano Banana', sd: 'Seedream', k3: 'Krea 3' };
const jobs = [];
for (const [m, n] of Object.entries(plan)) {
  for (let k = 0; k < n; k++) {
    const i = m === 'gpt' ? k : m === 'nb' ? k * 2 : m === 'sd' ? k * 2 + 1 : (k * 7 + 3);
    const p = prompt(i, m);
    jobs.push({ id: `city16-${m}-${String(k + 1).padStart(2, '0')}`, scene: 'city', model: MODEL[m], label: `${p.front.split(' ').slice(0, 6).join(' ')}…`, front: p.front, far: p.far, stop: p.stop, refnames: p.refnames, refs: p.refs, prompt: p.text });
  }
}
fs.writeFileSync(new URL('./jobs.json', import.meta.url), JSON.stringify(jobs, null, 1));
console.log(jobs.length, jobs.filter(j => j.stop).map(j => j.id).join(' '));
