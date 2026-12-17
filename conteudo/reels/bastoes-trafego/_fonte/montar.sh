#!/bin/bash
# ./montar.sh → ../reel-bastoes-trafego.mp4 (37,1 s)
# 0–7,3 s vídeo com o som original (sem a Carla até 5,9 s) · 7,3–8,0 volta (rebobina) · 8,0–16,8 replay em câmera lenta
# narrado · 16,8 congela, bastões ficam verdes em 22,3 · 32,1 tela final. Logos do pilar apagados por reconstrução.
set -e; cd "$(dirname "$0")"
M=/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3; SW=/home/user/test/conteudo/marca/sfx-swell-transicao.wav; CH=/home/user/test/conteudo/marca/sfx-chime.mp3
T=37.1
mkdir -p q-video && rm -f q-video/*; i=0
for f in quadros-proc/*.jpg quadros-cong/*.jpg; do ln -s "../$f" "q-video/$(printf %04d $i).jpg"; i=$((i+1)); done
ffmpeg -v error -y -framerate 30 -i q-video/%04d.jpg -framerate 30 -i quadros-sobre/%04d.png -framerate 30 -i quadros-fim/%04d.jpg -filter_complex \
 "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p,setsar=1,settb=AVTB[v0];[2:v]fps=30,format=yuv420p,setsar=1,settb=AVTB[v1];[v0][v1]xfade=transition=fade:duration=0.3:offset=32.1[vout]" \
 -map "[vout]" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -t $T video.mp4
ffmpeg -v error -y -i carla2.mp3 -af "aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.12:ratio=3:attack=8:release=180,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000" voz.wav
# som original: trecho normal, "rebobinar" (ao contrário e acelerado) e câmera lenta
ffmpeg -v error -y -i original.mp4 -vn -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-20:TP=-3,aresample=48000,asplit=3[x][y][z];\
[x]atrim=0:7.3,asetpts=PTS-STARTPTS,afade=t=out:st=7.1:d=0.2[a];\
[y]atrim=1.8:7.3,asetpts=PTS-STARTPTS,areverse,asetrate=48000*7.86,aresample=48000,volume=0.6,afade=t=in:d=0.05,afade=t=out:st=0.6:d=0.1[b];\
[z]atrim=1.8:6.22,asetpts=PTS-STARTPTS,atempo=0.5,lowpass=f=2500,volume=0.5,afade=t=out:st=8.6:d=0.24[c];[a][b][c]concat=n=3:v=0:a=1" orig.wav
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.6*sin(2*PI*(260*exp(-5*t))*t)*exp(-2.5*t)':s=48000:d=0.6" -ac 2 fita.wav
F="afade=t=in:d=0.04,afade=t=out:st=DUR:d=0.08"
ffmpeg -v error -y -i orig.wav -i voz.wav -i fita.wav -i $SW -i $CH -stream_loop -1 -i $M -filter_complex \
 "[1:a]asplit=6[v1][v2][v3][v4][v5][v6];\
 [v1]atrim=0:2.2,asetpts=PTS-STARTPTS,afade=t=out:st=2.1:d=0.1,adelay=5900:all=1[l1];\
 [v2]atrim=2.2:3.40,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=1.12:d=0.08,adelay=8300:all=1[l2];\
 [v3]atrim=3.40:4.66,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=1.18:d=0.08,adelay=9520:all=1[l3];\
 [v4]atrim=4.66:8.05,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=3.31:d=0.08,adelay=10900:all=1[l4];\
 [v5]atrim=8.05:10.02,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=1.89:d=0.08,adelay=15580:all=1[l5];\
 [v6]atrim=10.02:27.6,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,adelay=17350:all=1[l6];\
 [l1][l2][l3][l4][l5][l6]amix=inputs=6:normalize=0,apad=whole_dur=$T,asplit=3[k1][k2][vz];\
 [0:a]apad=whole_dur=$T[o];[o][k1]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=500[od];\
 [2:a]adelay=16750:all=1,volume=0.8,apad=whole_dur=$T[fx1];[3:a]aresample=48000,aformat=channel_layouts=stereo,adelay=21800:all=1,volume=0.45,apad=whole_dur=$T[fx2];\
 [4:a]aresample=48000,aformat=channel_layouts=stereo,adelay=22800:all=1,volume=0.12,apad=whole_dur=$T[fx3];\
 [5:a]atrim=0:$T,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume='0.08*min(1,max(0,(t-17.4)/1.0))':eval=frame,afade=t=out:st=35.5:d=1.5[m];[m][k2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[md];\
 [od][md][fx1][fx2][fx3][vz]amix=inputs=6:normalize=0[mix]" -map "[mix]" mix.wav
G=$(ffmpeg -i mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print -14-$2}')
ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 mixf.wav
ffmpeg -v error -y -i video.mp4 -i mixf.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $T -movflags +faststart ../reel-bastoes-trafego.mp4
rm -f mix.wav mixf.wav video.mp4; rm -rf q-video; echo "ganho $G dB"
