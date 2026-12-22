#!/bin/bash
# usage: render.sh script frames out
set -e; N=$2; H=$((N/2))
python3 $1 r 0 $H a.mp4 & python3 $1 r $H $N b.mp4 & wait
printf "file a.mp4\nfile b.mp4\n" > cc.txt; ffmpeg -v error -y -f concat -i cc.txt -c copy v.mp4
D=$(python3 -c "print($N/30)")
ffmpeg -v error -y -i v.mp4 -i song.mp3 -af "loudnorm=I=-15:TP=-1.5,aresample=48000,apad" -t $D -c:v copy -c:a aac -b:a 256k -movflags +faststart $3
echo done > render.ok
