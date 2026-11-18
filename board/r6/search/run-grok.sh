#!/usr/bin/env bash
# Творческий поиск р6 в Grok Imagine headless (подписка SuperGrok): bash run-grok.sh id...; пропускает готовые, 3 параллельно.
set -u
F=/d/AI_main/Artifacts/mts-rover/site/board/r6/search
G="/c/Users/Super Oleg/.grok/bin/grok.exe"
one() {
  id=$1; mkdir -p "$F/work/grok/$id" "$F/grok"
  [ -f "$F/grok/$id.png" ] && return
  out=$(cygpath -w "$F/grok/$id.png"); pf=$(cygpath -w "$F/work/grok/$id/prompt.md")
  { echo "Сгенерируй изображение встроенным инструментом генерации картинок и сохрани результат в файл $out. Соотношение сторон 16:9."
    echo "Промт изображения: $(cat "$F/prompts/$id.txt")"
    echo "Не создавай и не изменяй никакие другие файлы ни в одном репозитории. Не вызывай gh и не пиши в GitHub."
    echo "По завершении ответь одной строкой: путь к файлу и его размер в пикселях."; } > "$F/work/grok/$id/prompt.md"
  (cd "$F/work/grok/$id" && "$G" --prompt-file "$pf" --always-approve --output-format json > out.json 2>&1 < /dev/null)
  echo "grok $id $(date +%T) $([ -f "$F/grok/$id.png" ] && echo OK || echo НЕТ)"
}
export -f one; export F G
printf '%s\n' "$@" | xargs -P 3 -I{} bash -c 'one {}'
