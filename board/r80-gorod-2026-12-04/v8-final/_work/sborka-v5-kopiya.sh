#!/bin/bash
# r79 v5: сборка 14 с 4K: основа - утверждённая (mezz без надписи), ровер в городе - заплатка RGBA overlay (без перевода кадра в RGB), шот девочки 205-335 заменён.
# usage: bash sborka.sh <rover-var.mkv|none> <devochka.mp4> <out.mp4>
MEZZ="../../r76-sverka-os-2026-12-02/final-2026-12-02/_work/mezz-14s-4K-bez-nadpisi.mp4"
if [ "$1" = none ]; then
  FC="[0:v]trim=end_frame=205,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]"
  ffmpeg -v error -y -i "$MEZZ" -i "$2" -filter_complex "$FC" -map "[v]" -map 0:a -t 14 -c:v libx265 -crf 16 -preset medium -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a copy "$3"
else
  FC="[1:v]setpts=PTS-STARTPTS+68/24/TB[r];[0:v][r]overlay=1650:750:eof_action=pass:format=yuv420,format=yuv420p,trim=end_frame=205,setpts=PTS-STARTPTS[a];[2:v]setpts=PTS-STARTPTS,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v]"
  ffmpeg -v error -y -i "$MEZZ" -i "$1" -i "$2" -filter_complex "$FC" -map "[v]" -map 0:a -t 14 -c:v libx265 -crf 16 -preset medium -tag:v hvc1 -pix_fmt yuv420p -x265-params log-level=error -c:a copy "$3"
fi
ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$3"
