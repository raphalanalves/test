#!/bin/bash
# ./mix.sh → refaz só o áudio do ../reel-toldo-recesso.mp4: voz da Carla na frente (-14 LUFS), vídeo original
# a -20 LUFS nos 3 s iniciais e depois ~15 dB abaixo da voz, abaixando mais quando ela fala (sidechain).
set -e; cd "$(dirname "$0")"; M=/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3; T=34.5
ffmpeg -v error -y -i carla3.wav -af "aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.12:ratio=3:attack=8:release=180,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000" voz.wav
ffmpeg -v error -y -i original.mp4 -vn -af "atrim=0:26.3,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-20:TP=-3:LRA=11,aresample=48000" orig-norm.wav
ffmpeg -v error -y -i orig-norm.wav -i voz.wav -stream_loop -1 -i $M -filter_complex "[0:a]volume='1.0-0.75*min(1,max(0,(t-2.8)/0.5))':eval=frame,afade=t=out:st=25.4:d=0.9,apad=whole_dur=$T[o];[1:a]adelay=3000:all=1,apad=whole_dur=$T,asplit=3[vk1][vk2][vz];[o][vk1]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=500[od];[2:a]atrim=0:$T,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume='0.08*min(1,max(0,(t-2.9)/0.8))':eval=frame,afade=t=out:st=33:d=1.5[m];[m][vk2]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[md];[od][md][vz]amix=inputs=3:normalize=0[mix]" -map "[mix]" mix.wav
G=$(ffmpeg -i mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print -14-$2}')
ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 mixf.wav
ffmpeg -v error -y -i ../reel-toldo-recesso.mp4 -i mixf.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $T -movflags +faststart ../r3.mp4
mv ../r3.mp4 ../reel-toldo-recesso.mp4; rm -f mix.wav mixf.wav; echo "ganho $G dB"
