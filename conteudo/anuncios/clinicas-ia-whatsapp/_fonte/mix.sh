#!/bin/bash
# ./mix.sh a|b|c  → aud-X.m4a, ../anuncio-X.mp4, ../capa-X.jpg
set -e; x=$1; cd "$(dirname "$0")"
M=/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3; C=/home/user/test/conteudo/marca/sfx-chime.mp3
declare -A DUR=([a]=26 [b]=25 [c]=20) CH=([a]=8900 [b]=15400 [c]=7950)
D=${DUR[$x]}; K=${CH[$x]}
node render.js $x | tail -1
ffmpeg -v error -y -i voz-$x.mp3 -i $M -i $C -filter_complex "[0:a]adelay=300|300,apad=pad_dur=8,atrim=0:$D,asplit=2[vo1][vo2];[1:a]atrim=0:$D,afade=t=in:d=0.3,afade=t=out:st=$((D-2)):d=2,volume=0.2[mu];[mu][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=50:release=400[md];[2:a]adelay=$K|$K,volume=0.15[ch];[md][vo2][ch]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]" -map "[out]" -c:a aac -b:a 192k aud-$x.m4a
ffmpeg -loglevel error -y -framerate 30 -i frames-$x/%04d.jpg -i aud-$x.m4a -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -c:a copy -shortest -movflags +faststart ../anuncio-$x.mp4
cp frames-$x/0045.jpg ../capa-$x.jpg
echo $x $(ffprobe -v error -show_entries format=duration -of csv=p=0 ../anuncio-$x.mp4)
