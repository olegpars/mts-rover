#!/bin/bash
# 12.11 ночь, просьба Олега: промты «будущего» - ещё и Nano Banana через Antigravity (подписка Google AI Pro, 0 денег).
# Канал agy image-generator = gemini-3.1-flash-image (Nano Banana 2 Flash), ~8 картинок за 5-часовое окно, потом 429. Без повторов.
# v2: --add-dir папки шарика (иначе read_file реф отказан headless), картинку берём из brain/<conversation_id>/; f1 отложен Олегом.
cd "$(dirname "$0")"
R=D:/AI_main/Artifacts/mts-rover/site/board; OUT=$R/r5/apartment3
BALL=$(cygpath -w $R/prompts/ball-ref.png); BALLDIR=$(cygpath -w $R/prompts)
AGY=/d/AI_main/tools/agy/bin/agy.exe; BRAIN="$USERPROFILE/.gemini/antigravity-cli/brain"
PY="C:/Users/Super Oleg/AppData/Local/Programs/Python/Python311/python.exe"
mkdir -p a-logs
for n in f2-hologram-table f5-robot-arm f2-hologram-dog f5-helper-kitchen f3-family-board-living f4-light-path \
         f5-home-helper f3-family-board-kitchen f4-smart-glass-kids; do
  [ -f "$OUT/$n-nb.png" ] && continue
  P="Use your image generation tool to generate exactly ONE photoreal image, aspect ratio 16:9 landscape. Pass this file as the input/reference image for the winged ball only: $BALL . Image prompt: $(cat $n.txt) Do NOT run any shell/terminal commands, do NOT create or edit any other files. When done, answer with the absolute path of the generated image."
  "$AGY" --mode accept-edits --add-dir "$BALLDIR" --output-format json -p "$P" < /dev/null > "a-logs/$n.json" 2>&1
  id=$(grep -o '"conversation_id":"[^"]*"' "a-logs/$n.json" | cut -d'"' -f4)
  f=$(ls -t "$BRAIN/$id"/*.{png,jpg,jpeg,webp} 2>/dev/null | head -1)
  if [ -n "$id" ] && [ -n "$f" ]; then
    "$PY" -c "import sys;from PIL import Image;Image.open(sys.argv[1]).convert('RGB').save(sys.argv[2])" "$f" "$OUT/$n-nb.png"; echo "OK $n <- $f"
  else
    echo "NOFILE $n $(grep -o '"denied_actions":[^]]*]' a-logs/$n.json)"
    grep -qE 'RESOURCE_EXHAUSTED|HTTP 429|"code": ?429' "a-logs/$n.json" && { echo "STOP: 429, квота окна"; break; }
  fi
done
ls $OUT/*-nb.png 2>/dev/null | wc -l
