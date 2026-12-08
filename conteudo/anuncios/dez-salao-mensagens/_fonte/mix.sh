#!/bin/bash
# ./mix.sh N  → voz-gN.mp3, aud-gN.m4a, ../anuncio-gN.mp4, ../capa-gN.jpg (gancho gN.mp3 + corpo.mp3)
set -e; g=$1; cd "$(dirname "$0")"
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 g$g.mp3)
M=/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3; C=/home/user/test/conteudo/marca/sfx-chime.mp3
node render.js $g | tail -1
ffmpeg -v error -y -i g$g.mp3 -i corpo.mp3 -filter_complex "[0:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur=0.25[a];[1:a]aresample=44100,aformat=channel_layouts=mono[b];[a][b]concat=n=2:v=0:a=1[o]" -map "[o]" -c:a libmp3lame -q:a 2 voz-g$g.mp3
D=$(python3 -c "print(round(0.3+$L+0.25+18.913+1.2,2))")
ffmpeg -v error -y -i voz-g$g.mp3 -i $M -i $C -filter_complex "[0:a]adelay=300|300,apad=pad_dur=3,atrim=0:$D,asplit=2[vo1][vo2];[1:a]atrim=0:$D,afade=t=in:d=0.3,afade=t=out:st=$(python3 -c "print($D-1.5)"):d=1.5,volume=0.2[mu];[mu][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=50:release=400[md];[2:a]volume=0.5[ch];[md][vo2][ch]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]" -map "[out]" -c:a aac -b:a 192k aud-g$g.m4a
ffmpeg -loglevel error -y -framerate 30 -i frames-g$g/%04d.jpg -i aud-g$g.m4a -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -c:a copy -shortest -movflags +faststart ../anuncio-g$g.mp4
cp frames-g$g/0045.jpg ../capa-g$g.jpg
echo g$g $(ffprobe -v error -show_entries format=duration -of csv=p=0 ../anuncio-g$g.mp4)
