#!/bin/bash
# v12-final: v11-final, но кадры финала 0-67 (логцентр) - родной 4K LC3 (logcentr/LC3-4k-7bfc8d7b.mp4) вместо старой подложки
# (mezz 02.12: G1 OpenArt 1080 -> Astra Medium 4K + ручные полоски polosy.py).
# LC3: 97 кадров, метки на сетке 1/60 (шаги 3/60 и 2/60) -> setpts=N/24/TB. Склейка планов в LC3: последний кадр плана 1 = 47,
# первый кадр плана 2 = 48 (разница кадров 47|48 = 59,3 при фоне 14-18). Окно 27-94 (68 кадров): LC3 48 -> кадр финала 21.
# Вставок кадров нет: прыжок шага на LC3 72 (финал 45) есть, но вставка interp.py dis2e рвёт руку робота и захват - не поставлена
# (лист vstavki-logcentr-1to1.jpg). Остальное (город, въезд, девочка с фейдом) и кодирование - ровно как sborka-v11.sh;
# звук - дорожка v11 без перекодирования.
cd "$(dirname "$0")"
R80=../../r80-gorod-2026-12-04
LC3=../logcentr/LC3-4k-7bfc8d7b.mp4
GOROD=$R80/v7-4k/X4-4k-788a2fe0.mp4
DEV=../lift-devochka/LD1-4k-plavno-6-150-335-blur-fade.mp4
V11="../v11-final/МТС 5G - 14 с 4K - звук v14 - город X4 + въезд 4K + девочка 4K - фейд.mp4"
VEZD=../vezd/vezd3-sd1-glow-4k-7715599029391985926.mp4
OUT="МТС 5G - 14 с 4K - v12 - логцентр LC3 4K.mp4"
FC="[0:v]setpts=N/24/TB,trim=start_frame=27:end_frame=95,setpts=PTS-STARTPTS,setsar=0,format=yuv420p[a];\
[1:v]trim=start_frame=59:end_frame=97,setpts=PTS-STARTPTS,format=yuv420p[g];\
[4:v]trim=start_frame=0:end_frame=44,setpts=N/24/TB,setsar=0,format=yuv420p[e];\
[2:v]setpts=PTS-STARTPTS,setsar=0,format=yuv420p[d];[a][g][e][d]concat=n=4:v=1:a=0,fps=24[v]"
ffmpeg -v error -y -i "$LC3" -i "$GOROD" -i "$DEV" -i "$V11" -i "$VEZD" -filter_complex "$FC" -map "[v]" -map 3:a -t 14 \
  -c:v libx265 -crf 16 -preset medium -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a copy "$OUT"
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$OUT"
