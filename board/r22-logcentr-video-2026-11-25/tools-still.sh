#!/usr/bin/env bash
# стиллы r22, GPT Image по подписке (codex exec), 1 промт = 1 генерация
R=/d/AI_main/Artifacts/mts-rover/site/board/r22-logcentr-video-2026-11-25
W=D:/AI_main/Artifacts/mts-rover/site/board/r22-logcentr-video-2026-11-25
id=$1
[ -f "$R/stills/$id.png" ] && { echo "есть $id"; exit; }
mkdir -p "$R/work/$id" "$R/stills"
case $id in
  s2-start-d*) refs=("--image=$W/refs/2-vzlet.png" "--image=$W/refs/box-s1.png" "--image=$W/refs/v5-1.40.png");;
  s1*) refs=("--image=$W/refs/1-logcentr.png");;
  *) refs=("--image=$W/refs/2-vzlet.png" "--image=$W/refs/1-logcentr.png");;
esac
p="$(cat "$R/prompts/still-$id.txt")
You MUST call the image generation tool (edit of Image 1) and produce a PNG - a text-only answer is a failure. Generate exactly one image, landscape 16:9. After generation COPY the original PNG (no re-encoding, no resizing) to $W/work/$id/$id.png and print ONLY the absolute path on the final line."
codex exec -m gpt-6-astra --skip-git-repo-check --sandbox workspace-write -C "$W/work/$id" "${refs[@]}" \
  --output-last-message "$W/work/$id/final.txt" "$p" > "$R/work/$id/log.txt" 2>&1 </dev/null
if [ -f "$R/work/$id/$id.png" ]; then
  cp "$R/work/$id/$id.png" "$R/stills/$id.png"
else
  sid=$(grep -m1 -i 'session id' "$R/work/$id/log.txt" | grep -oE '[0-9a-f]{8}-[0-9a-f-]{27}')
  f=""
  [ -n "$sid" ] && f=$(ls -t "$HOME/.codex/generated_images/$sid/"*.png 2>/dev/null | head -1)
  [ -n "$f" ] && cp "$f" "$R/stills/$id.png"
fi
[ -f "$R/stills/$id.png" ] && echo "ok $id" || echo "НЕТ $id"
