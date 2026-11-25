#!/usr/bin/env bash
# проба одного кадра; при успехе run.sh его пропустит
R=/d/AI_main/Artifacts/mts-rover/site/board/r19-2026-11-25
W=D:/AI_main/Artifacts/mts-rover/site/board/r19-2026-11-25
id=home-D-lower
mkdir -p "$R/work/$id"
p="$(cat "$R/prompts/$id.txt")
You MUST call the image generation tool (edit of Image 1) and produce a PNG - a text-only answer is a failure. Generate exactly one image, landscape 16:9. After generation COPY the original PNG (no re-encoding, no resizing) to $W/work/$id/$id.png and print ONLY the absolute path on the final line."
timeout 560 codex exec -m gpt-6-astra --skip-git-repo-check --sandbox workspace-write -C "$W/work/$id" \
  "--image=$W/refs/5-home.png" "--image=$W/refs/4-entry.png" --output-last-message "$W/work/$id/final.txt" "$p" > "$R/work/$id/log.txt" 2>&1 </dev/null
echo "код $?"
ls -la "$R/work/$id"
tail -6 "$R/work/$id/log.txt" | cut -c1-400
[ -f "$R/work/$id/$id.png" ] && cp "$R/work/$id/$id.png" "$R/out/$id.png"
