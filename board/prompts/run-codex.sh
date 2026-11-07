#!/usr/bin/env bash
# Семь новых кадров доски через codex-image (квота подписки ChatGPT, 0 кредитов).
# ЗАПУСКАТЬ ТОЛЬКО С ЯВНОГО «ДА» ОЛЕГА. 7 промтов = ровно 7 генераций, без повторов.
# Кадры с ровером (2b, 3b, 4b) получают реф prompts/rover-ref.png.
set -u
cd "$(dirname "$0")/.."
codex login status | grep -q "Logged in" || { echo "Codex не залогинен - стоп"; exit 1; }
for id in 1a-near 1b-2035 1c-cinema 2b-logcenter 3b-rover-strict 4b-street 5b-apartment; do
  out="$(pwd)/new/$id.png"
  [ -f "$out" ] && { echo "есть $id - пропуск"; continue; }
  ref=(); case $id in 2b-*|3b-*|4b-*) ref=("--image=$(pwd)/prompts/rover-ref.png");; esac
  prompt="$(cat prompts/$id.txt) Generate exactly one image with the image_gen tool. After generation, MOVE the file to $out and print ONLY the absolute path on the final line."
  codex exec --skip-git-repo-check --sandbox workspace-write -C "$(pwd)/new" "${ref[@]}" \
    --output-last-message "$(pwd)/new/$id.codex.txt" "$prompt" || echo "ОСЕЧКА $id - стоп, без повтора"
done
ls -la new
