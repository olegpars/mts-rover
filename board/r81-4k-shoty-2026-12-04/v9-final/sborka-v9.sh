#!/bin/bash
# v9-final: v8-final (город X4 4K), шот въезда кадры сборки 106-149 заменён на родной 4K:
# vezd3-sd1-glow-4k кадры 0-43 (44 кадра, сдвиг 0). Остальное - те же исходники и та же формула, что sborka-v8.sh.
# Одно кодирование x265 crf 16 preset medium (как v8); звук - дорожка v8 без перекодирования (-c:a copy).
# Отличия графа от v8: въезд взят не из mezz 106-149, а из VEZD; у VEZD неровные метки времени (сетка 60 к/с),
# поэтому setpts=N/24/TB (кадр в кадр, без выпадений/повторов); setsar=0 - чтобы SAR совпал с остальными кусками для concat;
# format=yuv420p переводит 10 бит VEZD в 8 бит (как у остальных кусков).
cd "$(dirname "$0")"
R79=../../r79-palcy-2026-12-03
R80=../../r80-gorod-2026-12-04
MEZZ="../../r76-sverka-os-2026-12-02/final-2026-12-02/_work/mezz-14s-4K-bez-nadpisi.mp4"
GOROD=$R80/v7-4k/X4-4k-788a2fe0.mp4
DEV=$R79/v5/devochka-astraLow-4k-blur.mp4
V8="$R80/v8-final/МТС 5G - 14 с 4K - astraLow - звук v14 - новый город X4.mp4"
VEZD=../vezd/vezd3-sd1-glow-4k-7715599029391985926.mp4
OUT="МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K.mp4"
FC="[0:v]split=2[m1][m2];[m1]trim=end_frame=68,setpts=PTS-STARTPTS,format=yuv420p[a];\
[1:v]trim=start_frame=59:end_frame=97,setpts=PTS-STARTPTS,format=yuv420p[g];\
[4:v]trim=start_frame=0:end_frame=44,setpts=N/24/TB,setsar=0,format=yuv420p[e];\
[m2]trim=start_frame=150:end_frame=205,setpts=PTS-STARTPTS,format=yuv420p[c];\
[2:v]setpts=PTS-STARTPTS,format=yuv420p[d];[a][g][e][c][d]concat=n=5:v=1:a=0,fps=24[v]"
ffmpeg -v error -y -i "$MEZZ" -i "$GOROD" -i "$DEV" -i "$V8" -i "$VEZD" -filter_complex "$FC" -map "[v]" -map 3:a -t 14 \
  -c:v libx265 -crf 16 -preset medium -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a copy "$OUT"
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$OUT"
