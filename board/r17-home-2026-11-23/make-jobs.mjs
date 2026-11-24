// r17: творческий раунд системы доставки в квартире. node make-jobs.mjs
import fs from 'node:fs';
const REF = 'D:/AI_main/Artifacts/mts-rover/site/board/r15-2026-11-23/pick/full/home-gpt-06.jpg';
const ROVER = 'D:/AI_main/Artifacts/mts-rover/site/board/r6/search/refs/edit9/rover-roof.jpg';
const INFO = {
  none: 'No text and no on-screen graphics anywhere in the frame.',
  light: 'The only interface is light built into the device itself: a thin cold blue-white progress line or ring shows the delivery arriving. No text.',
  text: 'The single word «Доставка» glows as thin cold white light built into the device surface itself (not a sticker, not a sign, not a floating panel), with a thin progress line under it. No other text.',
};
const C = [
  ['Стеклянная шахта-лифт в колонне', 'a slim floor-to-ceiling glass shaft built into a white column; the gift descends inside it on a glowing platform guided by visible precision rails, then the front glass slides sideways', 'watches the gift arrive with her hands ready', 'light'],
  ['Робот-рука из щели в стене', 'a slender white robotic arm unfolds from a narrow horizontal slot in a seamless wall and gently hands the gift to the girl', 'reaches up to take the gift from the robotic hand', 'none'],
  ['Диафрагма в стене', 'a large circular iris aperture of overlapping brushed pale-metal blades opening in a seamless matte wall; a lit tray slides out of the round opening with the gift', 'steps toward the opening iris in wonder', 'light'],
  ['Диафрагма с надписью', 'a circular iris aperture of overlapping matte white ceramic blades in the wall, half open, the gift glides out on a thin lit tongue', 'takes the gift with both hands', 'text'],
  ['Кинетическая стена из плиток', 'a wall made of small rectangular matte tiles that rotate and retract in a wave pattern, forming an opening from which the gift is pushed forward on a platform', 'watches the rippling wall with delight', 'light'],
  ['Платформа из пола', 'a circular hatch in the floor opens and a slim glowing pedestal rises with the gift on top, the floor segments retracting like an aperture', 'kneels down beside the rising pedestal', 'none'],
  ['Потолочный канал и подвес', 'a transparent channel runs along the ceiling; a small white carrier pod has glided along it and now lowers the gift on thin cables toward the girl', 'looks up with raised hands to catch the gift', 'light'],
  ['Вращающийся барабан', 'a tall cylindrical drum built into the wall rotates around a vertical axis, its curved white shell turning to reveal a lit compartment with the gift', 'leans toward the rotating compartment', 'none'],
  ['Пневмокапсула', 'a network of transparent tubes runs neatly along the wall; a large clear capsule has just arrived at a docking station and its shell splits open around the gift', 'reaches into the opening capsule', 'text'],
  ['Выдвижной ящик из каменной колонны', 'a monolithic pale stone column stands in the room; a long drawer slides out of it horizontally with a soft glowing interior holding the gift', 'pulls the gift out of the drawer', 'none'],
  ['Световая трасса вдоль стены', 'a long horizontal glass slot runs the length of the wall; inside, the gift travels along a lit conveyor track from far away toward the girl, motion streaks of light behind it', 'runs along the wall following the gift', 'light'],
  ['Шлюз с двумя дверцами', 'a compact airlock chamber in the wall with an inner sliding door of smoked glass and a visible outer hatch behind; the light inside turns from cold blue to white as the inner door opens on the gift', 'stands in front of the chamber as the door opens', 'text'],
  ['Стена ячеек', 'a wall-sized grid of identical flush white cells; one cell glows and pushes its tray forward with the gift while the others stay closed', 'picks the gift off the extended tray', 'light'],
  ['Остров посреди комнаты', 'a low sculpted white console in the middle of the living room whose top surface splits in two and a platform lifts the gift up', 'stands at the console as it opens', 'none'],
  ['Левитирующий поднос', 'a slim tray levitates and glides out of a hairline slot in the wall along an almost invisible light rail across the room toward the girl', 'reaches out to the gliding tray', 'light'],
  ['Домашний мини-ровер', 'a small indoor delivery rover from the same design family as the street rover in image 2 has rolled out of a low port in the wall and carries the gift on its back to the girl', 'crouches to take the gift from the little rover', 'none'],
  ['Лифт за книжной стеной', 'a wall of bookshelves where a section of shelves slides apart and a hidden lit lift cabin presents the gift', 'watches the shelves slide apart', 'none'],
  ['Спиральный спуск', 'a transparent vertical cylinder with a glowing spiral ramp inside; the gift has spiralled down and rests at the open bottom gate', 'opens the little gate at the bottom', 'light'],
  ['Порт у ёлки', 'a low port in the floor next to the Christmas tree slides open and a platform rolls the gift out under the tree', 'sits on the floor by the tree pulling the gift', 'none'],
  ['Складная панель-стол', 'a large flush wall panel folds down on precise hinges into a lit horizontal surface, revealing the gift resting on it', 'takes the gift from the folded-down panel', 'text'],
];
const jobs = C.map(([ru, concept, action, info], i) => {
  const id = 'home17-gpt-' + String(i + 1).padStart(2, '0');
  const rover = /rover in image 2/.test(concept);
  const prompt = `Cinematic photoreal still for a telecom commercial set in 2035, 16:9 landscape.
Use image 1 only as reference for the girl (about 7 years old, long blond braid, cream cable-knit sweater, light pants, white socks), the bright minimal apartment, the snowy winter city in the windows, the Christmas tree and the soft daylight. Keep that girl and that apartment.
Completely remove the wall niche, the «Доставка» badge and the round widget from image 1. Instead show a new home delivery system: ${concept}.
It must read as advanced engineering of 2035 with a clear mechanism and precise motion, not a cabinet shelf, not a glass showcase and not a shower door.
The delivered parcel is a white gift box with a red ribbon. The girl ${action}.
${INFO[info]}
No logos, no brand names. No floating labels, badges or sticker-like UI plates. Premium realistic materials, cold accent light only on the device, the room stays warm and cosy.`;
  return { id, scene: 'home', model: 'ChatGPT', title: ru, info, refnames: rover ? ['Квартира', 'Ровер'] : ['Квартира'], refs: rover ? [REF, ROVER] : [REF], prompt };
});
fs.writeFileSync(new URL('./jobs.json', import.meta.url), JSON.stringify(jobs, null, 1));
console.log(jobs.length);
