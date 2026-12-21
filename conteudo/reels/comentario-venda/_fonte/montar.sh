#!/bin/bash
# ./montar.sh → ../reel-comentario-venda.mp4 (~21,8 s). Cenas em cenas.html (render.js), trilha própria (ElevenLabs Music),
# pops nas mensagens. Formato "linha do tempo de editor" (tendência dos Reels), cortes na batida (110 BPM).
set -e; cd "$(dirname "$0")"
node render.js
T=$(python3 -c "print(40*60/110)")
ffmpeg -v error -y -framerate 30 -i quadros/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium -t $T video.mp4
# trilha: 0–32 batidas + repete 16–... (mesma frase), corta em T e some no último 1,2 s
B=$(python3 -c "print(60/110)")
ffmpeg -v error -y -i trilha.mp3 -i trilha.mp3 -filter_complex "[0:a]atrim=0:$(python3 -c "print(32*60/110)"),asetpts=PTS-STARTPTS[a];[1:a]atrim=$(python3 -c "print(16*60/110)"):14,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.03:c1=tri:c2=tri,atrim=0:$T,afade=t=out:st=$(python3 -c "print($T-1.2)"):d=1.2,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000" musica.wav
# pops
python3 - <<'PY'
import json,subprocess
S=json.load(open('sons.json')); vol={'pop':0.55,'tique':0.45,'clique':0.35}
ins=[];f=[];i=1
for t,k in S:
    ins+=['-i',f'{k}.wav']; f.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol[k]},adelay={int(t*1000)}:all=1[s{i}]'); i+=1
mix=''.join(f'[s{j}]' for j in range(1,i))
fc=';'.join(f)+f';[0:a]{mix}amix=inputs={i}:normalize=0[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i','musica.wav',*ins,'-filter_complex',fc,'-map','[o]','mix0.wav'],check=True)
PY
G=$(ffmpeg -i mix0.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | awk "/I:/{print -14.3-\$2}")
echo "ganho $G dB"
ffmpeg -v error -y -i video.mp4 -i mix0.wav -filter_complex "[1:a]volume=${G}dB,alimiter=limit=0.84:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../reel-comentario-venda.mp4
ls -la ../reel-comentario-venda.mp4
