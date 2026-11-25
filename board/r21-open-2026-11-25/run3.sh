#!/usr/bin/env bash
# r21: шот с открытыми дверцами от исходного кадра K4 (r11-h12-co-04). GPT Image по подписке, 1 промт = 1 генерация.
export R=/d/AI_main/Artifacts/mts-rover/site/board/r21-open-2026-11-25 W=D:/AI_main/Artifacts/mts-rover/site/board/r21-open-2026-11-25
one() {
  id=$1
  [ -f "$R/out/$id.png" ] && { echo "есть $id"; return; }
  mkdir -p "$R/work/$id"
  refs=("--image=$W/refs/base.png" "--image=$W/refs/gift.png" "--image=$W/refs/pedestal.png" "--image=$W/refs/gift-oleg.png" "--image=$W/refs/ball.png")
  [ -f "$R/prompts/$id.base" ] && refs=("--image=$W/$(cat "$R/prompts/$id.base")")
  p="$(cat "$R/prompts/$id.txt")
You MUST call the image generation tool (edit of Image 1) and produce a PNG - a text-only answer is a failure. Generate exactly one image, landscape 16:9. After generation COPY the original PNG (no re-encoding, no resizing) to $W/work/$id/$id.png and print ONLY the absolute path on the final line."
  codex exec -m gpt-6-astra --skip-git-repo-check --sandbox workspace-write -C "$W/work/$id" "${refs[@]}" \
    --output-last-message "$W/work/$id/final.txt" "$p" > "$R/work/$id/log.txt" 2>&1 </dev/null
  if [ -f "$R/work/$id/$id.png" ]; then
    cp "$R/work/$id/$id.png" "$R/out/$id.png"
  else
    sid=$(grep -m1 -i 'session id' "$R/work/$id/log.txt" | grep -oE '[0-9a-f]{8}-[0-9a-f-]{27}')
    f=""
    [ -n "$sid" ] && f=$(ls -t "$HOME/.codex/generated_images/$sid/"*.png 2>/dev/null | head -1)
    [ -n "$f" ] && cp "$f" "$R/out/$id.png"
  fi
  if [ -f "$R/out/$id.png" ]; then echo "ok $id $(date +%H:%M)"; else echo "НЕТ $id"; fi
}
export -f one
ls "$R/prompts" | grep "^V.*txt$" | sed "s/.txt$//" | xargs -P 6 -I{} bash -c "one {}"
echo "ВСЕГО: $(ls "$R/out" | wc -l) из $(ls "$R/prompts" | grep -c '\.txt$')"
