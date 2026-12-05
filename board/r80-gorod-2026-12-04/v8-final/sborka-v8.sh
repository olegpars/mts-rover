#!/bin/bash
# v8-final: V2 (r79 v5 sborka + звук v14 вариант 1), город заменён на X4 4K, кадры 59-96 -> кадры сборки 68-105.
# Видео из тех же исходников, что V2 (mezz + девочка Astra Low), одно кодирование; звук V2 без перекодирования.
cd "$(dirname "$0")"
R79=../../r79-palcy-2026-12-03
MEZZ="../../r76-sverka-os-2026-12-02/final-2026-12-02/_work/mezz-14s-4K-bez-nadpisi.mp4"
GOROD=../v7-4k/X4-4k-788a2fe0.mp4
DEV=$R79/v5/devochka-astraLow-4k-blur.mp4
V2="$R79/v14-zvuk-skleika/МТС 5G - OLEG PARS 4K V2.mp4.mp4"
OUT="МТС 5G - 14 с 4K - astraLow - звук v14 - новый город X4.mp4"
FC="[0:v]split=2[m1][m2];[m1]trim=end_frame=68,setpts=PTS-STARTPTS,format=yuv420p[a];\
[1:v]trim=start_frame=59:end_frame=97,setpts=PTS-STARTPTS,format=yuv420p[g];\
[m2]trim=start_frame=106:end_frame=205,setpts=PTS-STARTPTS,format=yuv420p[c];\
[2:v]setpts=PTS-STARTPTS,format=yuv420p[d];[a][g][c][d]concat=n=4:v=1:a=0,fps=24[v]"
ffmpeg -v error -y -i "$MEZZ" -i "$GOROD" -i "$DEV" -i "$V2" -filter_complex "$FC" -map "[v]" -map 3:a -t 14 \
  -c:v libx265 -crf 16 -preset medium -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a copy "$OUT"
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$OUT"
