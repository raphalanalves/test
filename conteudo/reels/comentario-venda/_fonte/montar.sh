#!/bin/bash
# ./montar.sh → ../reel-comentario-venda.mp4 (~21,8 s). Cenas em cenas.html (render.js), trilha própria (ElevenLabs Music),
# pops nas mensagens. Formato "linha do tempo de editor" (tendência dos Reels), cortes na batida (110 BPM).
set -e; cd "$(dirname "$0")"
node render.js
T=22.5
ffmpeg -v error -y -framerate 30 -i quadros/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium -t $T video.mp4
# trilha "para e volta" (versão anúncio): estende no compasso, acerta para 112 BPM (grade do modelo) e fica muda nas pausas pretas
PAUSAS="1.07:2.07 3.17:3.5 5.43:6.43 7.57:8.57 9.7:10.7 11.83:12.43 17.37:18.37"
ENV=$(python3 -c "
p='$PAUSAS'.split();print('*'.join(f'if(between(t,{a.split(\":\")[0]},{a.split(\":\")[1]}),max(0.006,exp(-(t-{a.split(\":\")[0]})*9)),1)' for a in p))")
ffmpeg -v error -y -i trilha.mp3 -i trilha.mp3 -filter_complex "[0:a]atrim=0:$(python3 -c "print(32*60/110)"),asetpts=PTS-STARTPTS[a];[1:a]atrim=$(python3 -c "print(16*60/110)"):16,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.03:c1=tri:c2=tri,atempo=1.01818,atrim=0:$T,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000,volume='$ENV':eval=frame,afade=t=out:st=$(python3 -c "print($T-1.5)"):d=1.5" musica.wav
# pops (as duas versões)
python3 - <<'PY'
import json,subprocess
S=json.load(open('sons.json')); vol={'pop':0.55,'tique':0.45,'clique':0.35}
def mix(base,out):
    ins=[];f=[];i=1
    for t,k in S:
        ins+=['-i',f'{k}.wav']; f.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol[k]},adelay={int(t*1000)}:all=1[s{i}]'); i+=1
    m=''.join(f'[s{j}]' for j in range(1,i))
    subprocess.run(['ffmpeg','-v','error','-y',*base,*ins,'-filter_complex',';'.join(f)+f';[0:a]{m}amix=inputs={i}:normalize=0[o]','-map','[o]','-t','22.5',out],check=True)
mix(['-i','musica.wav'],'mix0.wav')
mix(['-f','lavfi','-t','22.5','-i','anullsrc=r=48000:cl=stereo'],'mix-pops.wav')
PY
for par in "mix0.wav:../reel-comentario-venda.mp4:-14.3" "mix-pops.wav:../reel-comentario-venda-sem-musica.mp4:-20"; do
 IFS=: read W OUT ALVO <<< "$par"
 G=$(ffmpeg -i $W -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | awk -v a=$ALVO '/I:/{print a-$2}')
 ffmpeg -v error -y -i video.mp4 -i $W -filter_complex "[1:a]volume=${G}dB,alimiter=limit=0.84:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $OUT
 echo "$OUT ganho $G"
done
