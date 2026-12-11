#!/bin/bash
# compose.sh <프레임폴더> <저장.mp4>
M=/tmp/claude-0/s/603521563650/scratchpad/m
T=(0.3 2.4 2.7 5.0 5.3 7.7 8.0 10.7 11.0 13.7 14.0 16.0)
IN="-framerate 30 -i $1/%04d.jpg"; F="[0:v]format=yuv420p[v0];"
for i in 0 1 2 3 4 5; do s=${T[$((i*2))]}; e=${T[$((i*2+1))]}; IN="$IN -loop 1 -t 16 -i $M/t$((i+1)).png"
 fo=$(python3 -c "print(round($e-0.45,2))")
 F="$F[$((i+1)):v]format=rgba,fade=t=in:st=$s:d=0.45:alpha=1,fade=t=out:st=$fo:d=0.45:alpha=1[t$i];[v$i][t$i]overlay=0:0:shortest=0[v$((i+1))];"
done
ffmpeg -y -loglevel error $IN -i $M/music.wav -filter_complex "${F%;}" -map "[v6]" -map 7:a -t 16 -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $2
