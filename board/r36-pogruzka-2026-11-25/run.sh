#!/usr/bin/env bash
# r36, GPT Image по подписке (codex exec): bash run.sh <промт-id> <номер> ref1 [ref2...]
W=D:/AI_main/Artifacts/mts-rover/site/board/r36-pogruzka-2026-11-25
R=/d/AI_main/Artifacts/mts-rover/site/board/r36-pogruzka-2026-11-25
id=$1; n=$2; shift 2; D="$R/work/gen/$id-$n"
mkdir -p "$D"
refs=(); for r in "$@"; do refs+=("--image=$W/$r"); done
p="$(cat "$R/prompts/$id.txt")
You MUST call the image generation tool (edit of Image 1) and produce a PNG - a text-only answer is a failure. Generate exactly one image, landscape 16:9. After generation COPY the original PNG (no re-encoding, no resizing) to $W/work/gen/$id-$n/out.png and print ONLY the absolute path on the final line."
codex exec -m gpt-6-astra --skip-git-repo-check --sandbox workspace-write -C "$W/work/gen/$id-$n" "${refs[@]}" \
  --output-last-message "$W/work/gen/$id-$n/final.txt" "$p" > "$D/log.txt" 2>&1 </dev/null
if [ ! -f "$D/out.png" ]; then
  sid=$(grep -m1 -i 'session id' "$D/log.txt" | grep -oE '[0-9a-f]{8}-[0-9a-f-]{27}')
  f=""; [ -n "$sid" ] && f=$(ls -t "$HOME/.codex/generated_images/$sid/"*.png 2>/dev/null | head -1)
  [ -n "$f" ] && cp "$f" "$D/out.png"
fi
[ -f "$D/out.png" ] && echo "ok $id-$n" || { echo "НЕТ $id-$n"; tail -5 "$D/log.txt"; }
