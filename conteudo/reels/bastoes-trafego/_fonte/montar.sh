#!/bin/bash
# ./montar.sh → ../reel-bastoes-trafego.mp4 (31,5 s): vídeo (normal 0,6x + câmera lenta) com logos cobertos, congelamento
# com bastões ficando verdes, camada de textos, tela final; voz da Carla na frente, original baixo e efeitos.
set -e; cd "$(dirname "$0")"
M=/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3; SW=/home/user/test/conteudo/marca/sfx-swell-transicao.wav; CH=/home/user/test/conteudo/marca/sfx-chime.mp3
T=31.5
mkdir -p q-video && rm -f q-video/*; i=0
for f in quadros-proc/*.jpg quadros-cong/*.jpg; do ln -s "../$f" "q-video/$(printf %04d $i).jpg"; i=$((i+1)); done
ffmpeg -v error -y -framerate 30 -i q-video/%04d.jpg -framerate 30 -i quadros-sobre/%04d.png -framerate 30 -i quadros-fim/%04d.jpg -filter_complex \
 "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p,setsar=1,settb=AVTB[v0];[2:v]fps=30,format=yuv420p,setsar=1,settb=AVTB[v1];[v0][v1]xfade=transition=fade:duration=0.3:offset=26.5[vout]" \
 -map "[vout]" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -t $T video.mp4
ffmpeg -v error -y -i carla.mp3 -af "aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.12:ratio=3:attack=8:release=180,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000" voz.wav
ffmpeg -v error -y -i original.mp4 -vn -filter_complex "[0:a]atrim=0:3.3,asetpts=PTS-STARTPTS,atempo=0.6[a];[0:a]atrim=3.3:4.9,asetpts=PTS-STARTPTS,atempo=0.5,atempo=0.744,lowpass=f=2500[b];[a][b]concat=n=2:v=0:a=1,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-20:TP=-3,aresample=48000,afade=t=out:st=9.5:d=0.25" orig.wav
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.6*sin(2*PI*(260*exp(-5*t))*t)*exp(-2.5*t)':s=48000:d=0.6" -ac 2 fita.wav
ffmpeg -v error -y -i orig.wav -i voz.wav -i fita.wav -i $SW -i $CH -stream_loop -1 -i $M -filter_complex \
 "[0:a]volume=0.55,apad=whole_dur=$T[o];[1:a]apad=whole_dur=$T,asplit=3[k1][k2][vz];[o][k1]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=500[od];\
 [2:a]adelay=9650:all=1,volume=0.8,apad=whole_dur=$T[fx1];[3:a]aresample=48000,aformat=channel_layouts=stereo,adelay=15900:all=1,volume=0.45,apad=whole_dur=$T[fx2];\
 [4:a]aresample=48000,aformat=channel_layouts=stereo,adelay=16900:all=1,volume=0.12,apad=whole_dur=$T[fx3];\
 [5:a]atrim=0:$T,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume='0.08*min(1,max(0,(t-10.6)/1.0))':eval=frame,afade=t=out:st=30:d=1.5[m];[m][k2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[md];\
 [od][md][fx1][fx2][fx3][vz]amix=inputs=6:normalize=0[mix]" -map "[mix]" mix.wav
G=$(ffmpeg -i mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print -14-$2}')
ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 mixf.wav
ffmpeg -v error -y -i video.mp4 -i mixf.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $T -movflags +faststart ../reel-bastoes-trafego.mp4
rm -f mix.wav mixf.wav video.mp4; rm -rf q-video; echo "ganho $G dB"
