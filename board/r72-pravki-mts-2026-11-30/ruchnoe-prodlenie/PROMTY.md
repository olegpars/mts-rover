# Промты продления девочки (Dreamina, Seedance 2.5, режим Omni reference / m2v, 480p, 16:9, 4 с)

Входы: 1-devochka-solomka-polnyi-4s.mp4 - весь шот с соломой (4,07 с); 2-hvost-3s.mp4 - хвост, который подавали (1,065-4,065 с шота, внутри склейка ниша -> крупный план на 1,43 с); 3-poslednii-kadr.png - последний кадр хвоста.

В CLI ссылка на референс пишется {{res:ID}}; в кабинете вместо неё ставь тег загруженного файла (@Video 1 / @Image 1).

## Попытка 1 - самая ровная (хвост 3 с)
Узел node_h94h0g0xbe, цена 294 кредитов.

```
Extend @Video 1 (2-hvost-3s.mp4): continue this exact shot seamlessly from its last frame - the same girl with long light hair in the cream knit sweater holding the open cream gift box full of matte red crinkle-cut paper straw, the same apartment, the Christmas tree and the large window with the snowy city, the same soft winter daylight, the same lens and the same smooth motion.
0-1 s: she keeps looking down into the box at the red straw and smiles softly; the straw stays inside the box.
1-4 s: the camera cranes up smoothly and steadily and tilts up, leaving her below: by 2.5 s she has left the bottom of the frame completely. The camera keeps rising past the top of the Christmas tree to the upper part of the tall window with the snowy city and the soft winter sky - a calm clean background - still rising slowly in the last frame.
One continuous shot, no cuts. Must not: light or glow from the box, fairy lights in the box, kraft or brown paper, tissue paper, the girl looking at the camera, a second girl, a new gift, the camera returning to her.
No on-screen text, labels, stickers or signs.
```

## Попытка 2 - короткий «Extend this video» (хвост 3 с), хуже: засветка, наезд на макушку
Узел node_aqsddfer06, цена 294 кредитов.

```
Extend @Video 1 (2-hvost-3s.mp4): Extend this video. The camera slowly and smoothly cranes up and tilts up, leaving the girl below, rising to the upper part of the tall window with the snowy city and the soft winter sky. Everything else stays the same. One continuous shot, no cuts. No light or glow from the box.
No on-screen text, labels, stickers or signs.
```

## Попытка 3 - хвост 3 с + последний кадр первым кадром, стык ближе всего
Узел node_gae157ems7, цена 294 кредитов.

```
Extend @Video 1 (2-hvost-3s.mp4). The new video starts exactly on @Image 1 (3-poslednii-kadr.png): this image is the first frame of the new video - it is the exact last frame of the reference video, same framing, same position of the girl and the box, no jump. continue this exact shot seamlessly from its last frame - the same girl with long light hair in the cream knit sweater holding the open cream gift box full of matte red crinkle-cut paper straw, the same apartment, the Christmas tree and the large window with the snowy city, the same soft winter daylight, the same lens and the same smooth motion.
0-1 s: she keeps looking down into the box at the red straw and smiles softly; the straw stays inside the box.
1-4 s: the camera cranes up smoothly and steadily and tilts up, leaving her below: by 2.5 s she has left the bottom of the frame completely. The camera keeps rising past the top of the Christmas tree to the upper part of the tall window with the snowy city and the soft winter sky - a calm clean background - still rising slowly in the last frame.
One continuous shot, no cuts. Must not: light or glow from the box, fairy lights in the box, kraft or brown paper, tissue paper, the girl looking at the camera, a second girl, a new gift, the camera returning to her.
No on-screen text, labels, stickers or signs.
```
