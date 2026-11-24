// r18: квартира с девочкой. ChatGPT с рефом (20), ChatGPT без рефа (20), Seedream (10), Krea 3 (10), Nano Banana (10). node make-jobs.mjs
// Отправная точка: Олег отметил home17-gpt-12 «Шлюз с двумя дверцами», основной кадр сцены - home-gpt-06.
import fs from 'node:fs';
const REF = 'D:/AI_main/Artifacts/mts-rover/site/board/r15-2026-11-23/pick/full/home-gpt-06.jpg';
const LOCK = 'D:/AI_main/Artifacts/mts-rover/site/board/r17-home-2026-11-23/images/home17-gpt-12.png';
const INFO = {
  none: 'No text and no on-screen graphics anywhere in the frame.',
  light: 'The only interface is light built into the device itself: a thin cold blue-white progress line or ring shows the delivery arriving. No text.',
  text: 'The single word «Доставка» glows as thin cold white light built into the device surface itself (not a sticker, not a sign, not a floating panel), with a thin progress line under it. No other text.',
};
const TAIL = 'No logos, no brand names, no stickers, no labels, no embossed or engraved markings on any part of the mechanism. No floating labels, badges or sticker-like UI plates. Premium realistic materials, cold accent light only on the device, the room stays warm and cosy. Natural child hands with five fingers each.';

// [название, механизм, действие девочки, info, кадр-камера, рефы: 'k2' | 'lock']
const WITH_REF = [
  ['Шлюз: девочка забирает подарок', 'the same compact two-door airlock chamber built into the wall as in image 2: the inner smoked-glass door has slid fully aside, the outer hatch at the back is closing, the chamber light has turned warm white', 'lifts the gift out of the chamber with both hands', 'text', 'medium shot from the side, the chamber and the girl fill the right half of the frame', 'lock'],
  ['Шлюз: прибытие, синий свет', 'the two-door airlock chamber from image 2 at the moment of arrival: the outer hatch at the back is open and the gift slides in on a lit tray, the inner smoked-glass door still closed and glowing cold blue along its edge', 'waits in front of the closed glass door, palms on her knees, leaning forward', 'light', 'wide shot, the room and the Christmas tree on the left, the airlock on the right', 'lock'],
  ['Шлюз в колонне на всю высоту', 'a tall vertical airlock built into a white column: the gift descends from the ceiling through a sealed glass tube into a chamber at child height, then the inner glass door slides up', 'steps toward the column as the door rises', 'text', 'three-quarter view, low camera at the girl eye level', 'lock'],
  ['Шлюз с поворотным столом', 'a two-door airlock chamber in the wall whose inner round platform turns the gift 180 degrees to face the room before the smoked-glass door slides open', 'watches the gift turn toward her', 'light', 'close medium shot, shallow depth of field, the apartment softly blurred behind', 'lock'],
  ['Шлюз у панорамного окна', 'an airlock chamber built into the panoramic window wall: through its outer glass hatch a delivery carriage on the facade outside is visible docking against the building, the inner door opens into the warm room', 'stands at the window chamber holding out her hands', 'text', 'wide shot facing the window, snowy city outside', 'lock'],
  ['Шлюз с конвейером из фасада', 'a deep airlock tunnel in the wall with a short lit conveyor coming from the outside facade; the gift rides through two sequential glass gates, the inner one opening', 'kneels at the mouth of the tunnel', 'none', 'frontal shot looking down the lit tunnel', 'lock'],
  ['Стыковка капсулы в окне', 'a round docking port set into the floor-to-ceiling window: a white delivery capsule from outside has docked against the glass, a glowing seal ring locks, and the port petals open into the room with the gift', 'presses her palms to the glass next to the port', 'light', 'wide shot, the capsule and the snowy city outside', 'k2'],
  ['Фасадный лифт у балкона', 'a slim delivery lift carriage glides along a rail on the building facade and stops at a sealed balcony port; the glass port slides open and the gift is pushed into the room', 'runs to the balcony door', 'none', 'wide shot through the glass balcony door', 'k2'],
  ['Роботизированный склад за стеклом', 'a narrow floor-to-ceiling glass wall behind which a miniature robotic storage system works: a tiny carriage runs up a vertical rail, picks the gift from a slot and brings it to a small sliding door at child height', 'watches the carriage with her nose almost at the glass', 'text', 'medium shot, the mechanism visible behind glass', 'k2'],
  ['Ламели раздвигаются', 'a wall of tall vertical matte white lamellas that rotate open in sequence, revealing a lit recess where a platform pushes the gift forward', 'steps between the opening lamellas', 'light', 'wide symmetrical shot', 'k2'],
  ['Лепестки сферы', 'a large matte white sphere half-sunk into the wall that opens like petals, the gift resting on a glowing pedestal inside', 'reaches into the opened sphere', 'none', 'medium shot, low angle', 'k2'],
  ['Кухонный остров-лифт', 'a kitchen island whose stone top has a seamless square section that rises on a precise lift, carrying the gift up from below', 'stands on tiptoes at the island', 'text', 'kitchen part of the apartment, Christmas tree in background', 'k2'],
  ['Элеватор у ёлки', 'a square section of the floor right beside the Christmas tree lowers, and comes back up as a lit platform with the gift', 'sits on the floor by the tree watching the platform rise', 'light', 'low camera close to the floor, tree lights in bokeh', 'k2'],
  ['Шлюз во входной двери', 'the apartment entrance door has a built-in delivery airlock: a small glass chamber in the door panel with a sliding inner shutter, the gift inside', 'opens the inner shutter of the door chamber', 'text', 'hallway view toward the entrance, living room behind', 'k2'],
  ['Стекло становится прозрачным', 'a large wall of matte smart glass that turns transparent in a circle, revealing the delivery mechanism behind it lowering the gift on a lit arm, then a hatch opens', 'looks at the clearing glass in amazement', 'light', 'wide shot', 'k2'],
  ['Подоконник-шлюз', 'a deep window sill with a built-in airlock: its lid slides back and a lit tray rises with the gift, the outside hatch visible beneath the window', 'kneels on the window seat', 'none', 'medium shot by the window, snowy city', 'k2'],
  ['Портал вместо камина', 'a modern minimal fireplace-like portal in the wall that, instead of fire, holds a softly lit delivery chamber; a smoked-glass screen slides down to reveal the gift', 'sits cross-legged in front of the portal', 'text', 'cosy wide shot with the Christmas tree beside the portal', 'k2'],
  ['Телескопическая труба', 'a cylindrical telescopic tube extends horizontally from the wall in three precise segments, the end cap irises open to present the gift', 'holds out her hands to the tube end', 'light', 'side medium shot', 'k2'],
  ['Детская: низкий шлюз', 'a low airlock chamber at child height in the wall of a bright children room, a sliding round door and a lit tray with the gift', 'sits on the floor and pulls the tray', 'text', 'children room with soft toys, snow outside', 'k2'],
  ['Маятник с потолка', 'a ceiling hatch opens and a slim articulated white arm lowers the gift on a lit cradle down to the girl level', 'looks up and reaches toward the descending cradle', 'none', 'wide shot, high ceiling', 'k2'],
];

const GIRL = 'a girl about 7 years old with a long blond braid, a cream cable-knit sweater, light pants and white socks';
const ROOM = 'a bright minimal apartment of 2035 with floor-to-ceiling windows on a snowy winter city at dusk, a decorated Christmas tree, warm soft light';
const NOREF = [
  ['Шлюз с двумя дверцами', 'a compact airlock chamber built into the wall: an outer hatch at the back and an inner smoked-glass door that slides aside; inside on a lit tray the gift', 'text', 'medium wide shot from the side'],
  ['Шлюз в колонне', 'a tall white column with a sealed glass tube through which the gift descends into a chamber at child height', 'light', 'three-quarter view'],
  ['Капсула стыкуется к окну', 'a white delivery capsule from outside docks to a round port in the panoramic window, the seal ring glows and the port opens into the room', 'light', 'wide shot facing the window'],
  ['Фасадный лифт', 'a delivery lift carriage on the building facade stops at a sealed balcony port and pushes the gift inside', 'none', 'wide shot through glass'],
  ['Диафрагма в стене', 'a circular iris of brushed pale-metal blades opens in a seamless wall and a lit tray slides out with the gift', 'light', 'frontal medium shot'],
  ['Вращающийся барабан', 'a tall cylindrical drum in the wall rotates to reveal a lit compartment with the gift', 'text', 'medium shot'],
  ['Подвес с потолка', 'a small carrier pod glides along a transparent ceiling channel and lowers the gift on thin cables', 'light', 'wide shot, high ceiling'],
  ['Платформа из пола', 'a circular floor hatch opens like an aperture and a glowing pedestal rises with the gift', 'none', 'low camera'],
  ['Пневмокапсула', 'transparent tubes run along the wall; a clear capsule arrives at a docking station and its shell splits open around the gift', 'text', 'medium shot'],
  ['Стена ячеек', 'a wall of flush white cells, one cell glows and pushes its tray forward with the gift', 'light', 'wide symmetrical shot'],
  ['Робот-рука', 'a slender white robotic arm unfolds from a horizontal slot in a seamless wall and hands over the gift', 'none', 'medium shot'],
  ['Роботизированный склад', 'a glass wall behind which a miniature robotic storage system with a vertical rail carriage picks the gift and brings it to a small door', 'text', 'medium shot'],
  ['Ламели', 'tall vertical matte lamellas rotate open in sequence revealing a lit recess with the gift', 'light', 'wide shot'],
  ['Лепестки сферы', 'a matte white sphere half-sunk in the wall opens like petals with the gift on a glowing pedestal', 'none', 'low angle medium shot'],
  ['Кухонный остров', 'a section of a stone kitchen island rises on a precise lift carrying the gift', 'text', 'kitchen view'],
  ['Элеватор у ёлки', 'a square section of floor beside the Christmas tree rises as a lit platform with the gift', 'light', 'low camera, tree bokeh'],
  ['Мини-ровер из порта', 'a small white indoor delivery rover rolls out of a low port in the wall carrying the gift on its back', 'none', 'low camera'],
  ['Телескопическая труба', 'a telescopic tube extends from the wall in three segments and its end irises open with the gift', 'light', 'side shot'],
  ['Портал вместо камина', 'a minimal fireplace-like portal with a softly lit delivery chamber, a smoked-glass screen sliding down to reveal the gift', 'text', 'cosy wide shot'],
  ['Складная панель', 'a large flush wall panel folds down on precise hinges into a lit surface with the gift on it', 'light', 'medium shot'],
];

// Seedream, Krea 3, Nano Banana - один набор из 10 концептов, реф home-gpt-06 (+ home17-gpt-12 для шлюза)
const OTHER = [WITH_REF[0], WITH_REF[1], WITH_REF[2], WITH_REF[4], WITH_REF[6], WITH_REF[8], WITH_REF[12], WITH_REF[14], WITH_REF[16], WITH_REF[19]];

function refPrompt([ru, concept, action, info, cam, ref]) {
  const lock = ref === 'lock';
  return `Cinematic photoreal still for a telecom commercial set in 2035, 16:9 landscape. ${cam}.
Use image 1 only as reference for the girl (about 7 years old, long blond braid, cream cable-knit sweater, light pants, white socks), the bright minimal apartment, the snowy winter city in the windows, the Christmas tree and the soft daylight. Keep that girl and that apartment.${lock ? '\nUse image 2 only as reference for the delivery airlock design.' : ''}
Do not use the wall niche, shelf, badge or round widget from image 1. Show this home delivery system: ${concept}.
It must read as advanced engineering of 2035 with a clear mechanism and precise motion, not a cabinet shelf, not a glass showcase, not an oven and not a shower door.
The delivered parcel is one white gift box with a red ribbon. The girl ${action}.
${INFO[info]}
${TAIL}`;
}
function noRefPrompt([ru, concept, info, cam]) {
  return `Cinematic photoreal still for a telecom commercial about 5G home delivery, set in 2035, 16:9 landscape. ${cam}.
${ROOM}. In the room ${GIRL} receives a delivered gift through an advanced built-in home delivery system: ${concept}.
It must read as precise engineering of the near future with a clear mechanism, not a cabinet shelf, not a glass showcase, not an oven.
The parcel is one white gift box with a red ribbon. The girl is amazed and happy, her pose natural.
${INFO[info]}
${TAIL}`;
}
const pad = n => String(n).padStart(2, '0');
const refsOf = r => (r[5] === 'lock' ? [REF, LOCK] : [REF]);
const namesOf = r => (r[5] === 'lock' ? ['Квартира', 'Шлюз'] : ['Квартира']);
const jobs = [
  ...WITH_REF.map((r, i) => ({ id: 'home18-gpt-' + pad(i + 1), scene: 'home', model: 'ChatGPT', title: r[0], info: r[3], refnames: namesOf(r), refs: refsOf(r), prompt: refPrompt(r) })),
  ...NOREF.map((r, i) => ({ id: 'home18-gx-' + pad(i + 1), scene: 'home', model: 'ChatGPT', title: r[0] + ' (без рефа)', info: r[2], refnames: [], refs: [], prompt: noRefPrompt(r) })),
  ...OTHER.map((r, i) => ({ id: 'home18-sd-' + pad(i + 1), scene: 'home', model: 'Seedream', title: r[0], info: r[3], refnames: namesOf(r), refs: refsOf(r), prompt: refPrompt(r) })),
  ...OTHER.map((r, i) => ({ id: 'home18-k3-' + pad(i + 1), scene: 'home', model: 'Krea 3', title: r[0], info: r[3], refnames: namesOf(r), refs: refsOf(r), prompt: refPrompt(r) })),
  ...OTHER.map((r, i) => ({ id: 'home18-nb-' + pad(i + 1), scene: 'home', model: 'Nano Banana', title: r[0], info: r[3], refnames: namesOf(r), refs: refsOf(r), prompt: refPrompt(r) })),
];
fs.writeFileSync(new URL('./jobs.json', import.meta.url), JSON.stringify(jobs, null, 1));
const by = {}; for (const j of jobs) by[j.model] = (by[j.model] || 0) + 1;
console.log(jobs.length, JSON.stringify(by));
