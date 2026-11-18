#!/usr/bin/env bash
# МТС, раунд 6: генерации GPT Image через codex по подписке, 0 кредитов, без повторов. Отдельный cwd на каждый прогон.
# Использование: bash run.sh [имя-промта ...]  (без аргументов - все из prompts/)
set -u
F=/d/AI_main/Artifacts/mts-rover/site/board/r6
W="D:/AI_main/Artifacts/mts-rover/site/board/r6"
codex login status 2>&1 | grep -q "Logged in" || { echo "Codex не залогинен - стоп"; exit 1; }
one() {
  id=$1; out="$W/gpt/$id.png"; mkdir -p "$F/work/$id"
  [ -f "$F/gpt/$id.png" ] && { echo "есть $id"; return; }
  args=()
  while IFS= read -r r; do [ -n "$r" ] || continue; case $r in /*|?:*) p="$r";; *) p="$W/$r";; esac; args+=("--image=$p"); done < "$F/prompts/$id.refs"
  start=$(date +%s)
  prompt="$(cat $F/prompts/$id.txt)
Generate exactly one image with the image_gen tool, landscape 16:9 (1536x1024 or wider), using the attached images as described. You MUST call the image generation tool and produce a PNG file - a text-only answer is a failure. After generation, COPY the original PNG file (do not re-encode or resize) to $out and print ONLY the absolute path on the final line."
  codex exec --skip-git-repo-check --sandbox workspace-write -C "$W/work/$id" "${args[@]}" \
    --output-last-message "$W/gpt/$id.codex.txt" "$prompt" > "$F/gpt/$id.log" 2>&1 < /dev/null || echo "ОСЕЧКА $id"
  if [ ! -f "$F/gpt/$id.png" ]; then
    # штатный забор по mtime из generated_images: свежайший PNG, созданный после старта прогона и упомянутый в логе сессии
    sid=$(grep -o 'session id: [0-9a-f-]*' "$F/gpt/$id.log" | head -1 | awk '{print $3}')
    [ -n "$sid" ] && f=$(ls -t "/c/Users/Super Oleg/.codex/generated_images/$sid"/*.png 2>/dev/null | head -1) && [ -n "$f" ] && cp "$f" "$F/gpt/$id.png" && echo "забрал $id из generated_images"
  fi
  echo "done $id $(date +%T) $([ -f $F/gpt/$id.png ] && echo OK || echo НЕТ)"
}
export -f one; export F W
if [ $# -gt 0 ]; then printf '%s\n' "$@"; else ls $F/prompts/*.txt | xargs -n1 basename | sed 's/\.txt$//'; fi | xargs -P 4 -I{} bash -c 'one {}'
ls $F/gpt/*.png
