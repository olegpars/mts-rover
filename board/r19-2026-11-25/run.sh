#!/usr/bin/env bash
# r19: стиллы по правкам клиента 25.11, GPT Image по подписке (codex exec). 1 промт = 1 генерация, без повторов.
R=/d/AI_main/Artifacts/mts-rover/site/board/r19-2026-11-25
W=D:/AI_main/Artifacts/mts-rover/site/board/r19-2026-11-25
export R W
one() {
  id=$1
  [ -f "$R/out/$id.png" ] && { echo "есть $id"; return; }
  mkdir -p "$R/work/$id"
  case $id in
    home3-A*) refs=("--image=$W/refs/home2-F.png");;
    home3-D*) refs=("--image=$W/refs/home2-D.png");;
    home3-E*) refs=("--image=$W/refs/home2-E.png");;
    home2-*) refs=("--image=$W/refs/home-closed.png" "--image=$W/refs/ball-wings.png");;
    city-A5*) refs=("--image=$W/refs/city-A4.png");;
    home-*)  refs=("--image=$W/refs/5-home.png" "--image=$W/refs/4-entry.png");;
    city-A3*) refs=("--image=$W/refs/city-A-base.png" "--image=$W/refs/ball-wings.png");;
    city-*)  refs=("--image=$W/refs/3-city.png" "--image=$W/refs/city-our-dry.png" "--image=$W/refs/4-entry.png");;
    entry-*) refs=("--image=$W/refs/4-entry.png");;
    log1-m3*) refs=("--image=$W/refs/log1-m2.png" "--image=$W/refs/1-logcenter.png");;
    log1-m1*) refs=("--image=$W/refs/log1-a-mix.png" "--image=$W/refs/log2-a-mix.png");;
    log1-m2*) refs=("--image=$W/refs/1-logcenter.png" "--image=$W/refs/log2-a-mix.png");;
    log1-*)  refs=("--image=$W/refs/1-logcenter.png");;
    log2-*)  refs=("--image=$W/refs/2-sharik.png");;
  esac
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
{ ls "$R/prompts" | grep '^home'; ls "$R/prompts" | grep -v '^home'; } | sed 's/\.txt$//' | xargs -P 6 -I{} bash -c 'one {}'
echo "ВСЕГО: $(ls "$R/out" | wc -l) из $(ls "$R/prompts" | wc -l)"
