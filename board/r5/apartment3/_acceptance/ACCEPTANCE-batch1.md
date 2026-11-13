# Приёмка batch1 - МТС 5G, Новый год ~2035

Приёмка: FAIL (брак: 10)

Итог: PASS 7, спорно 2, FAIL 10 (19 файлов). Кропы: `_acceptance/crops/`. Обзорные листы: `crops/sheetA1..A3.png`, `crops/sheetB-q02/q03/q04/q06.png`.

Общее для группы А (Grok): у 7 из 10 кадров шарик с 4 крыльями (две пары, как у настоящей стрекозы), в задании ровно 2. Во всех Grok-кадрах шарик сильно больше грецкого ореха (размером с голову девочки). Погода во всех 12 кадрах верная: пасмурный снежный день. За окнами только современные дома, животных нет.

## Группа А - «больше будущего» (apartment3)

| файл | вердикт | причина | кроп |
|---|---|---|---|
| f1-window-route-kitchen-gpt.png | спорно | всё по заданию (карта на стекле без букв, ровер-пиктограмма, панель открыта, шарик 2 крыла на раме); на руке видны большой + 3 пальца, мизинец скрыт под коробкой | [crops/f1k-gpt-hands2.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f1k-gpt-hands2.png) |
| f1-window-route-living-gpt.png | PASS | маршрут, ровер, кольцо с домиком на стекле без текста; рука 5 пальцев; шарик 2 крыла; панель со световой рамкой | [crops/f1l-gpt-route.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f1l-gpt-route.png) |
| f1-window-route-kitchen-grok.png | FAIL | у шарика 4 крыла; доставочной панели в кадре нет (девочка просто стоит с коробкой); шарик огромный | [crops/f1k-grok-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f1k-grok-ball.png) |
| f1-window-route-living-grok.png | FAIL | на настенном экране слева надпись-каша («Tmeer?»); панели нет; вместо пиктограммы на стекле реальный ровер на улице; шарик огромный | [crops/f1l-grok-display.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f1l-grok-display.png) |
| f2-hologram-panel-grok.png | FAIL | голограмма - плоская панель-чертёж с непонятной фигурой, а не двойник подарочной коробки (FUTURE TECH не выполнен); на дверце панели столбец знаков, похожих на текст; крылья шарика перьевые; не прихожая (нет пальто и обуви) | [crops/f2p-holo.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f2p-holo.png), [crops/f2p-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f2p-ball.png) |
| f2-hologram-table-grok.png | FAIL | у шарика 4 крыла; панели в кадре нет; в голограмме домики с трубами вместо района башен; штрихи на панели голограммы похожи на буквы | [crops/f2t-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f2t-ball.png), [crops/f2t-holo-left.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f2t-holo-left.png) |
| f3-family-board-kitchen-grok.png | FAIL | у шарика 4 крыла (2 больших + 2 малых снизу); остальное в порядке: остров-дисплей с иконками и кольцом без текста, люк в острове, трамвай, рука 5 пальцев | [crops/f3k-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f3k-ball.png) |
| f3-family-board-living-grok.png | спорно | крыльев 2, но они перьевые, непрозрачные, многослойные (в промте «no feathers», как у стрекозы); шарик огромный; дашборд без текста, панель под экраном открыта | [crops/f3l-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f3l-ball.png) |
| f4-light-path-grok.png | FAIL | у шарика 4 крыла; доставочной панели со световой рамкой нет (девочка стоит в дверном проёме); световые линии в стенах есть | [crops/f4l-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f4l-ball.png), [crops/f4l-door.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f4l-door.png) |
| f4-smart-glass-kids-grok.png | FAIL | у шарика 4 крыла; на мониторе серые строки, похожие на текст, и логотип на рамке (спорно); панели у стола не видно; стол-дисплей с точками и линиями в порядке | [crops/f4s-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f4s-ball.png), [crops/f4s-monitor.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f4s-monitor.png) |
| f5-home-helper-grok.png | FAIL | у робота на визоре два синих глаза (по заданию без глаз и лица); у шарика 4 крыла | [crops/f5h-robot.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f5h-robot.png), [crops/f5h-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f5h-ball.png) |
| f5-robot-arm-grok.png | FAIL | у шарика 4 крыла; рука-робот стоит отдельно на полу, а не в открытой панели, захват пустой и поднят к шарику, подарок не подаёт (FUTURE TECH сломан); на экране строки, похожие на текст; с руками девочки не сливается | [crops/f5a-ball.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f5a-ball.png), [crops/f5a-arm-hands.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/f5a-arm-hands.png) |

## Группа Б - снежный день (apartment2)

| файл | вердикт | причина | кроп |
|---|---|---|---|
| q02-japandi-gpt-snowday.png | PASS | тот же кадр: идёт снег, пасмурно, фонарь и гирлянда на ёлке горят; руки, коробка, шарик, панель как в оригинале | [crops/q02-hands-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q02-hands-cmp.png) |
| q04-family-kitchen-gpt-snowday.png | PASS | тот же кадр, снег за окном, свет мягкий; руки, коробка, шарик, мужчина у плиты не изменились | [crops/q04-hands-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q04-hands-cmp.png) |
| q06-entrance-gpt-snowday.png | PASS | тот же кадр, снег за окном; на венке появились тёплые огоньки (в рамках задания «гирлянда горит»); руки, коробка, шарик как в оригинале | [crops/q06-hands-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q06-hands-cmp.png) |
| q03-highrise-bluehour-seedream-snowday.png | FAIL | изменено больше, чем погода: формат 16:9 стал 3:2 (1920x1080 -> 1536x1024), кадр расширен (больше пола, справа появилось кресло), рамы окон из тёмных стали белыми, девочка перерисована (другое лицо, светлее волосы), руки перерисованы; у шарика 4 крыла, как и в оригинале | [crops/q03-face-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q03-face-cmp.png), [crops/q03-ball-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q03-ball-cmp.png), [crops/sheetB-q03.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/sheetB-q03.png) |

## Группа В - вечер (apartment2)

| файл | вердикт | причина | кроп |
|---|---|---|---|
| q02-japandi-gpt-evening.png | PASS | тот же кадр, за окном синий вечер с горящими окнами; руки, коробка, шарик без изменений | [crops/q02-ball-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q02-ball-cmp.png) |
| q04-family-kitchen-gpt-evening.png | PASS | тот же кадр, вечер за окном; руки, коробка, шарик без изменений | [crops/q04-ball-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q04-ball-cmp.png) |
| q06-entrance-gpt-evening.png | PASS | тот же кадр, вечер в окне, огоньки на венке; руки, коробка, шарик без изменений | [crops/q06-ball-cmp.png](D:/AI_main/Artifacts/mts-rover/site/board/r5/apartment3/_acceptance/crops/q06-ball-cmp.png) |
