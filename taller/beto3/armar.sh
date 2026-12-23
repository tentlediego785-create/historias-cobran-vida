#!/bin/bash
# une un capitulo y le pega la portada al final (0.2 s): armar.sh carpeta_del_capitulo cuadros total portada salida temporal python
set -e
cd "$1"; F=$2;T=$3;P=$4;O=$5;W=$6;PY=$7; mkdir -p "$W"
N=$(python3 -c "import math;print(math.ceil($T*12-1e-6))"); falta=0; for i in $(seq 0 $((N-1))); do [ -s "$F/$(printf %05d $i).jpg" ] || { echo "falta $i"; falta=1; }; done; [ $falta = 0 ]
pids=(); for k in 0 1 2 3; do read a b < <(python3 -c "T=$T;n=int(T*30);c=[round(n*i/4)/30 for i in range(5)];print('%.6f %.6f'%(c[$k]+(1e-4 if c[$k] else 0),c[$k+1]+1e-4))"); "$PY" montar.py "$F" "$W/w$k.mp4" $a $b & pids+=($!); done; for p in "${pids[@]}"; do wait $p; done
ffmpeg -v error -y -loop 1 -framerate 30 -i "$P" -frames:v 6 -vf "scale=1080:1920,format=bgr24" -f rawvideo - | ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$W/w4.mp4"
for k in 0 1 2 3 4; do ffmpeg -v error -y -i "$W/w$k.mp4" -an -c copy "$W/v$k.mp4"; echo "file v$k.mp4"; done > "$W/l.txt"
ffmpeg -v error -y -f concat -i "$W/l.txt" -i mix.wav -filter_complex "[1:a]apad=pad_dur=0.3[a]" -map 0:v -map "[a]" -shortest -c:v copy -c:a aac -b:a 192k -movflags +faststart "$O"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 "$O"
