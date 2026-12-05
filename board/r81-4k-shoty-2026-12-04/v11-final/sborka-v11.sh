#!/bin/bash
# v11-final: v10-final + ровный фейд надписи «ВАМ ДОСТАВКА» на кадрах финала 162-165 (0,8/0,6/0,4/0,2), с 166 надписи нет, как в v10.
# Было (v9): mezz 150-204 + девочка Astra Low с размытием (r79/v5/devochka-astraLow-4k-blur.mp4).
# Стало: LD1-4k-plavno-6.mp4 кадры 2-187 с размытием конца как в devochka4k.py (тот же sigma blur11b x2, тот же тайминг по кадрам сборки).
# Шаг 1 (достройка, 6 вставок: 44 dis2s, 92/116/140/164/188 dis2e; 20 и 68 убраны) - interp.py, см. ниже.
# Шаг 2 - ld1-150-335-blur-fade.py (как v10 ld1-150-335-blur.py + фейд надписи 162-165 через fade_patch.py, патч из 10-битных кадров) (срез 2 кадров в начале: первый кадр второго плана = кадр сборки 205, как в v9).
# Шаг 3 - та же формула и параметры, что sborka-v9.sh: одно кодирование x265 crf 16 preset medium; звук - дорожка v9 без перекодирования.
cd "$(dirname "$0")"
PY="C:/Users/Super Oleg/AppData/Local/Programs/Python/Python310/python.exe"
LD=../lift-devochka
if [ ! -f "$LD/LD1-4k-plavno-6.mp4" ]; then
  (cd "$LD/_work/plavno" && "$PY" interp.py ../../LD1-4k-105ed0a8.mp4 ../../LD1-4k-plavno-6.mp4 44:dis2s,92:dis2e,116:dis2e,140:dis2e,164:dis2e,188:dis2e)
fi
if [ ! -f "$LD/LD1-4k-plavno-6-150-335-blur-fade.mp4" ]; then
  "$PY" ld1-150-335-blur-fade.py "$LD/LD1-4k-plavno-6.mp4" "$LD/LD1-4k-plavno-6-150-335-blur-fade.mp4" 2
fi
R80=../../r80-gorod-2026-12-04
MEZZ="../../r76-sverka-os-2026-12-02/final-2026-12-02/_work/mezz-14s-4K-bez-nadpisi.mp4"
GOROD=$R80/v7-4k/X4-4k-788a2fe0.mp4
DEV=$LD/LD1-4k-plavno-6-150-335-blur-fade.mp4
V9="../v9-final/МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K.mp4"
VEZD=../vezd/vezd3-sd1-glow-4k-7715599029391985926.mp4
OUT="МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K + девочка 4K - фейд.mp4"
FC="[0:v]trim=end_frame=68,setpts=PTS-STARTPTS,format=yuv420p[a];\
[1:v]trim=start_frame=59:end_frame=97,setpts=PTS-STARTPTS,format=yuv420p[g];\
[4:v]trim=start_frame=0:end_frame=44,setpts=N/24/TB,setsar=0,format=yuv420p[e];\
[2:v]setpts=PTS-STARTPTS,setsar=0,format=yuv420p[d];[a][g][e][d]concat=n=4:v=1:a=0,fps=24[v]"
ffmpeg -v error -y -i "$MEZZ" -i "$GOROD" -i "$DEV" -i "$V9" -i "$VEZD" -filter_complex "$FC" -map "[v]" -map 3:a -t 14 \
  -c:v libx265 -crf 16 -preset medium -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a copy "$OUT"
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$OUT"
