#!/bin/bash
# ./montar.sh → ../reel-ferias-cliente.mp4 (~34,4 s). Filmagem de drone autorizada (título original recortado),
# pausas com zoom nos guarda-sóis (base.py), camadas em overlay.html, narração da Carla, trilha e praia próprias (ElevenLabs).
set -e; cd "$(dirname "$0")"
python3 base.py
node render.js
ffmpeg -v error -y -framerate 30 -i quadros-base/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 base.mp4
NQ=$(ls quadros-base | wc -l); DV=$(python3 -c "print($NQ/30)"); OFF=$(python3 -c "print($NQ/30-0.3)"); T=$(python3 -c "print($NQ/30-0.3+5.0)")
ffmpeg -v error -y -f lavfi -i "color=c=#0B0B13:s=1080x1920:r=30:d=$DV" -i base.mp4 -framerate 30 -i quadros-sobre/%04d.png -framerate 30 -i quadros-fim/%04d.jpg -filter_complex \
 "[0:v][1:v]overlay=0:330:shortest=1[b];[b][2:v]overlay=0:0:format=auto,format=yuv420p,setsar=1,settb=AVTB[v0];[3:v]fps=30,format=yuv420p,setsar=1,settb=AVTB[v1];[v0][v1]xfade=transition=fade:duration=0.3:offset=$OFF[vout]" \
 -map "[vout]" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -t $T video.mp4
ffmpeg -v error -y -i carla.mp3 -af "aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.12:ratio=3:attack=8:release=180,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000" voz.wav
# Carla: "Hmm… mas peraí… deixa eu ver uma coisa" enquanto o drone desacelera (5,8 s) e o resto depois da volta (10,34 s)
ffmpeg -v error -y -i carla-perai.mp3 -af "aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.12:ratio=3:attack=8:release=180,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000" voz1.wav
ffmpeg -v error -y -i voz1.wav -i voz.wav -filter_complex "[0:a]adelay=5800:all=1[a];[1:a]atrim=1.82,asetpts=PTS-STARTPTS,adelay=10336:all=1[b];[a][b]amix=inputs=2:normalize=0" voz-pos.wav
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.6*sin(2*PI*(260*exp(-5*t))*t)*exp(-2.5*t)':s=48000:d=0.6" -ac 2 fita.wav
python3 - <<'PY'
import json,subprocess
import os;T=len(os.listdir('quadros-base'))/30-0.3+5.0
S=json.load(open('sons.json')); vol={'notif':0.55,'pop':0.35,'tique':0.4}; arq={'notif':'notif.mp3','pop':'pop.wav','tique':'tique.wav'}
ins=['-i','voz-pos.wav','-stream_loop','-1','-i','trilha.mp3','-stream_loop','-1','-i','praia.mp3','-i','/home/user/test/conteudo/marca/sfx-swell-transicao.wav']
f=['[0:a]apad=whole_dur=%.2f,asplit=3[vz][k1][k2]'%T,
   '[1:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-20:TP=-3,aresample=48000,volume=0.85,afade=t=out:st=%.2f:d=1.8[m]'%(T,T-1.8),
   '[m][k1]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=450[md]',
   '[2:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=out:st=33.2:d=1.0[p]'%T,
   '[p][k2]sidechaincompress=threshold=0.03:ratio=3:attack=40:release=450[pd]',
   '[3:a]aresample=48000,aformat=channel_layouts=stereo,areverse,atrim=0:1.8,asetpts=PTS-STARTPTS,afade=t=in:d=0.3,volume=0.35,adelay=8450:all=1,apad=whole_dur=%.2f[fx]'%T]
mix='[vz][md][pd][fx]'; i=4
for t,k in S:
    ins+=['-i',arq[k]]; f.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol[k]},adelay={int(t*1000)}:all=1,apad=whole_dur={T:.2f}[s{i}]'); mix+=f'[s{i}]'; i+=1
f.append(f'{mix}amix=inputs={i}:normalize=0,atrim=0:{T:.2f}[o]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(f),'-map','[o]','mix0.wav'],check=True)
PY
G=$(ffmpeg -i mix0.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | awk '/I:/{print -14.3-$2}'); echo "ganho $G"
ffmpeg -v error -y -i video.mp4 -i mix0.wav -filter_complex "[1:a]volume=${G}dB,alimiter=limit=0.84:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../reel-ferias-cliente.mp4
ls -la ../reel-ferias-cliente.mp4
