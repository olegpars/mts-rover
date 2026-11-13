#!/bin/bash
# 12.11 ночь: 10 промтов «больше будущего» - каждый через Codex и Grok (подписки, 0 кредитов), без повторов.
# Плюс снежно-дневные версии отмеченных Олегом квартир (правка Codex).
cd "$(dirname "$0")"
R=D:/AI_main/Artifacts/mts-rover/site/board; OUT=$R/r5/apartment3; A=$R/r5/apartment2
BALL=$R/prompts/ball-ref.png; COL=$R/r5/prompts-ball/color-ref-client.jpg
TAIL="Attached images: first the winged ball reference; second a colour-grade reference from the client (use ONLY its light and colour, not its content or text). Landscape 1536x1024. You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure."
DAY="EDIT the attached image. Keep EXACTLY the same room, furniture, girl, pose, hands, gift box, winged ball, delivery panel and camera angle. Change ONLY the weather and light: overcast winter day, it is snowing outside, soft diffuse grey-blue daylight from the windows, NOT sunny, no hard sun shadows; inside soft warm-white lights and the Christmas garland are on. Colour slightly warmer than neutral, NOT yellow. Outside only modern towers in falling snow. No text, no letters, no numbers. Landscape 1536x1024. You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure."
cx() { n=$1; w="w-$n"; mkdir -p "$w"; codex exec --skip-git-repo-check --sandbox workspace-write -C "$w" --output-last-message "$w/codex_final.txt" --image=$BALL --image=$COL \
  "$(cat $n.txt) $TAIL After generation, MOVE the file to $OUT/$n-gpt.png and print ONLY the absolute path on the final line." > "$w/log.txt" 2>&1; }
dx() { n=$1; w="w-day-$n"; mkdir -p "$w"; codex exec --skip-git-repo-check --sandbox workspace-write -C "$w" --output-last-message "$w/codex_final.txt" --image=$A/$n.png \
  "$DAY After generation, MOVE the file to $A/$n-snowday.png and print ONLY the absolute path on the final line." > "$w/log.txt" 2>&1; }
gk() { n=$1; g="g-$n"; mkdir -p "$g"; F=$(cygpath -w "$OUT/$n-grok.png")
  { echo "Сгенерируй изображение встроенным инструментом генерации картинок и сохрани результат в файл $F. Соотношение сторон 16:9."
    echo "Если инструмент принимает референсные изображения, приложи как референсы файлы $(cygpath -w $BALL) (крылатый шарик) и $(cygpath -w $COL) (только цвет и свет)."
    echo "Промт изображения: $(cat $n.txt)"
    echo "Не создавай и не изменяй никакие другие файлы ни в одном репозитории. Не вызывай gh и не пиши в GitHub."
    echo "По завершении ответь одной строкой: путь к файлу и его размер в пикселях."; } > "$g/prompt.md"
  "$USERPROFILE/.grok/bin/grok.exe" --prompt-file "$(cygpath -w "$(pwd)/$g/prompt.md")" --always-approve --output-format json > "$g/out.json" 2>&1; }
mkdir -p $OUT
( for n in q02-japandi-gpt q04-family-kitchen-gpt q06-entrance-gpt q03-highrise-bluehour-seedream; do dx $n & done
  for n in f1-window-route-living f1-window-route-kitchen; do cx $n & done; wait
  for n in f2-hologram-table f2-hologram-panel f3-family-board-living f3-family-board-kitchen f4-light-path f4-smart-glass-kids; do cx $n & done; wait
  for n in f5-robot-arm f5-home-helper; do cx $n & done; wait ) &
( for n in f1-window-route-living f1-window-route-kitchen f2-hologram-table f2-hologram-panel f3-family-board-living; do gk $n & done; wait
  for n in f3-family-board-kitchen f4-light-path f4-smart-glass-kids f5-robot-arm f5-home-helper; do gk $n & done; wait ) &
wait; ls $OUT | wc -l; ls $A/*snowday*
