#!/bin/bash
# fotos.py → base.py → render.js; cena-placas.js → ceu-vazio.py → render-final.js; depois este script. Gera reel-retrospectiva-2026.mp4
set -e
cd "$(dirname "$0")"
OUT=../reel-retrospectiva-2026.mp4
./voz.sh carla-take1.mp3 voz.wav
# música: abaixa sozinha quando a Carla fala; cresce na montagem só com música (31,5 a 38 s) e no fecho
ffmpeg -v error -y -i voz.wav -i trilha-a-cinematica.mp3 -i voz.wav -filter_complex "
[0:a]highpass=f=90,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume=1.7[v];
[2:a]volume=1.7[sc];
[1:a]atrim=0:62,aformat=sample_rates=48000:channel_layouts=stereo,volume='0.6+0.4*between(t,31.4,38)+0.35*between(t,38,45.4)+0.7*min(1,max(0,(t-55.4)/0.7))':eval=frame,afade=t=out:st=60.4:d=1.6[m];
[m][sc]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=450[md];
[md][v]amix=inputs=2:normalize=0[o]" -map "[o]" -t 62 mix0.wav
I=$(ffmpeg -hide_banner -i mix0.wav -af ebur128 -f null - 2>&1 | grep -E '^\s+I:' | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-14-($I),2))")
ffmpeg -v error -y -i mix0.wav -af "volume=${G}dB,alimiter=limit=0.84:level=0" mix.wav
ffmpeg -v error -y -i base.mp4 -framerate 30 -i quadros/%04d.png -i mix.wav -framerate 30 -i quadros-final/%04d.jpg -filter_complex "[3:v]format=yuva420p,fade=t=in:st=0:d=0.4:alpha=1,setpts=PTS+55.54/TB[f];[0:v][1:v]overlay[a];[a][f]overlay=eof_action=pass,format=yuv420p[v]" \
 -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 19 -maxrate 9M -bufsize 18M -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 62 $OUT
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $OUT
ffmpeg -hide_banner -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I|Peak):' | tail -2
