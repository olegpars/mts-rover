# state r40, 27.11.2026 - ролик в три шота, 12 с, три модели
Просьба Олега 27.11: перестроить в три шота с пролётами, убрать пластиковый блеск, сгенерировать в MAGI-2 (Higgsfield), Kling и Seedance. Ролик 11-12 с, поток и руку интро не используем. ОС - HQ/operations/mts-5g/2026-11-27-feedback-r12-show.md.

Шоты: 1 логцентр 0-4 (кран HUB -> LOAD, шарики лежат), 2 город -> въезд 4-7,5 (трекинг CITY -> ENTRY), 3 квартира 7,5-12 (дуга ROOM-CLOSED -> ROOM-OPEN -> FINAL, с 10,3 спокойное удержание под аутро).

Кадры: src/ - вход (r38 upload), out/ - переработка GPT Image (Codex, подписка, 0 кредитов), лист do-posle.jpg. FINAL - новый кадр (девочка открывает подарок).
Промты: prompts/seedance.txt, kling.txt, magi2.txt.

Seedance 2.5 (Dreamina CLI, проект 16a50e72), рефы res.json, узлы без запуска nodes.json: 720p node_d6g82bsyyp quote 1056; 1080p node_6dm6jw84av quote 3276. Бюджет задачи 3 000 исчерпан (4 355) -> запуск только по «да» Олега.
Kling (кабинет kling.ai, 27.11): svip-monthly осталось 2 130 из 3 000, сгорают 02.12; Kling 4.0 1080p 15 кр/с -> 12 с = 180. Kling 4.0 есть и на Higgsfield.
MAGI-2 (Higgsfield, только 1080p, 4-30 с, рефы до 10 картинок): цена на кнопке Generate в кабинете не видна на лендинге; API $0.08/с. MCP Higgsfield подключён только в dep-media.
Запусков: 0.
да#1 (Олег 27.11: «давай все сначала на минималках - сиденс 480, клинг 720, маги минимум»): Seedance 480p node_6j29p13tsb, submitId 7c1e40a2-5b8d-4f31-9a2e-40c27e9d1b01, ceiling 612, count 1; итого в задаче 4355 + 612 = 4967
Kling 4.0 (кабинет kling.ai, 27.11): Omni reference, 9 рефов Image1-9, 720p · 12s · 16:9 · 1, промт prompts/kling.txt (3233 симв., сверен из DOM), цена 120 -> запущен, «Task submitted», остаток 2.1k -> 2k (около 2 010).
Итог 27.11: Seedance 480p скачан out/r40-seedance-480p.mp4 (854x480, 60 к/с, 12,0 с), склейки по детектору 1,1 / 3,7 / 5,7 / 7,05 с - пять планов вместо трёх; лист out/kontakt-seedance-480p.jpg.
Kling 720p скачан out/r40-kling-720p.mp4 (1280x720, 24 к/с, 12,0 с), склейки 1,5 / 4,1 / 8,1 с - четыре плана, близко к плану 4,0 / 7,5; лист out/kontakt-kling-720p.jpg. Сравнение один над другим: out/sravnenie-seedance-vverhu-kling-vnizu.mp4 (звук Kling).
MAGI-2: Higgsfield при первой загрузке картинки требует принять Media upload agreement - не принято, ждёт «да» Олега; цена 2,5 кр/с, 12 с = 30 кр.
