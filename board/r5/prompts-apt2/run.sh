#!/bin/bash
# 12.11 ночь, ОС Олега: квартиры скучные, нужно ~20 разных; собака не нужна; за окном без старых домов.
# Codex q01-q12 (реф шарика + цвет клиента), Grok q13-q20. Подписки, 0 кредитов, без повторов.
cd "$(dirname "$0")"
R=D:/AI_main/Artifacts/mts-rover/site/board; OUT=$R/r5/apartment2
BALL=$R/prompts/ball-ref.png; COL=$R/r5/prompts-ball/color-ref-client.jpg
TAIL="Attached images: first the winged ball reference; second a colour-grade reference from the client (use ONLY its light and colour, not its content or text). Landscape 1536x1024. You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure."
cx() { n=$1; w="w-$n"; mkdir -p "$w"; codex exec --skip-git-repo-check --sandbox workspace-write -C "$w" --output-last-message "$w/codex_final.txt" --image=$BALL --image=$COL \
  "$(cat $n.txt) $TAIL After generation, MOVE the file to $OUT/$n-gpt.png and print ONLY the absolute path on the final line." > "$w/log.txt" 2>&1; }
gk() { n=$1; g="g-$n"; mkdir -p "$g"; F=$(cygpath -w "$OUT/$n-grok.png")
  { echo "Сгенерируй изображение встроенным инструментом генерации картинок и сохрани результат в файл $F. Соотношение сторон 16:9."
    echo "Если инструмент принимает референсные изображения, приложи как референсы файлы $(cygpath -w $BALL) (крылатый шарик) и $(cygpath -w $COL) (только цвет и свет)."
    echo "Промт изображения: $(cat $n.txt)"
    echo "Не создавай и не изменяй никакие другие файлы ни в одном репозитории. Не вызывай gh и не пиши в GitHub."
    echo "По завершении ответь одной строкой: путь к файлу и его размер в пикселях."; } > "$g/prompt.md"
  "$USERPROFILE/.grok/bin/grok.exe" --prompt-file "$(cygpath -w "$(pwd)/$g/prompt.md")" --always-approve --output-format json > "$g/out.json" 2>&1; }
( for n in q01-loft q02-japandi q03-highrise-bluehour q04-family-kitchen q05-kids-room q06-entrance; do cx $n & done; wait
  for n in q07-terracotta-arches q08-midcentury q09-two-levels q10-window-seat q11-fabric-walls q12-morning-jan1; do cx $n & done; wait ) &
( for n in q13-pov-from-panel q14-hands-close q15-velvet-blue q16-green-wall; do gk $n & done; wait
  for n in q17-piano q18-open-plan q19-low-angle q20-wide-room; do gk $n & done; wait ) &
wait; ls $OUT | wc -l
