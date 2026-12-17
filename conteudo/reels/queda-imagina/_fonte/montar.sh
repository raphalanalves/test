#!/bin/bash
# ./montar.sh → ../reel-queda-imagina.mp4 (~41 s): 0–9,3 vídeo com som original · 9,3 congela na queda (Carla) ·
# 33,95 o vídeo volta de trás para frente ("imagina") · 34,95 pulo em câmera lenta · 36,6 tela final.
# Moldura da página original trocada pela da Malvora (só a filmagem é usada, recortada). Som do início: trilha
# própria (ElevenLabs Music) com a Carla cantarolando; o áudio do vídeo original não é usado.
set -e; cd "$(dirname "$0")"
M=/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3; SW=/home/user/test/conteudo/marca/sfx-swell-transicao.wav; CH=/home/user/test/conteudo/marca/sfx-chime.mp3
T=41.05
ffmpeg -v error -y -framerate 30 -i quadros-cong/%04d.jpg -vf "scale=1080:1136,setsar=1,format=yuv420p" -c:v libx264 -crf 16 seg-2.mp4
ffmpeg -v error -y -i seg-1.mp4 -i seg-2.mp4 -i seg-3.mp4 -i seg-4.mp4 -framerate 30 -i quadros-sobre/%04d.png -framerate 30 -i quadros-fim/%04d.jpg -filter_complex \
 "[0:v][1:v][2:v][3:v]concat=n=4:v=1:a=0,setpts=PTS-STARTPTS[f];color=c=#0B0B13:s=1080x1920:r=30:d=36.87[bg];[bg][f]overlay=0:392:shortest=1[b];[b][4:v]overlay=0:0:format=auto,format=yuv420p,setsar=1,settb=AVTB[v0];\
 [5:v]fps=30,format=yuv420p,setsar=1,settb=AVTB[v1];[v0][v1]xfade=transition=fade:duration=0.3:offset=36.55[vout]" -map "[vout]" -c:v libx264 -pix_fmt yuv420p -crf 20 -preset medium -t $T video.mp4
ffmpeg -v error -y -i carla.mp3 -af "aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,acompressor=threshold=0.12:ratio=3:attack=8:release=180,loudnorm=I=-14:TP=-2:LRA=7,aresample=48000" voz.wav
# início: trilha nossa (gerada) + a Carla cantarolando ao fundo, no lugar do som do vídeo original
ffmpeg -v error -y -i trilha-inicio.mp3 -i cantarola.mp3 -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-20:TP=-3,aresample=48000,atrim=0:9.3,asetpts=PTS-STARTPTS[m];[1:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=120,loudnorm=I=-22:TP=-4,aresample=48000,atrim=0:9.25,asetpts=PTS-STARTPTS,adelay=150:all=1,volume=0.9[h];[m][h]amix=inputs=2:normalize=0,afade=t=in:d=0.15,afade=t=out:st=9.05:d=0.25" orig.wav
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.6*sin(2*PI*(260*exp(-5*t))*t)*exp(-2.5*t)':s=48000:d=0.6" -ac 2 fita.wav
ffmpeg -v error -y -i orig.wav -i voz.wav -i fita.wav -i $SW -i $CH -stream_loop -1 -i $M -filter_complex \
 "[0:a]volume=1.25,apad=whole_dur=$T[o];[1:a]adelay=9450:all=1,apad=whole_dur=$T,asplit=2[k][vz];\
 [2:a]adelay=9250:all=1,volume=0.8,apad=whole_dur=$T[fx1];[3:a]aresample=48000,aformat=channel_layouts=stereo,adelay=33600:all=1,volume=0.45,apad=whole_dur=$T[fx2];\
 [4:a]aresample=48000,aformat=channel_layouts=stereo,adelay=28100:all=1,volume=0.10,apad=whole_dur=$T[fx3];\
 [5:a]atrim=0:$T,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume='0.08*min(1,max(0,(t-9.8)/1.0))':eval=frame,afade=t=out:st=39.5:d=1.5[m];[m][k]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[md];\
 [o][md][fx1][fx2][fx3][vz]amix=inputs=6:normalize=0[mix]" -map "[mix]" mix.wav
G=$(ffmpeg -i mix.wav -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print -14-$2}')
ffmpeg -v error -y -i mix.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 mixf.wav
ffmpeg -v error -y -i video.mp4 -i mixf.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t $T -movflags +faststart ../reel-queda-imagina.mp4
rm -f mix.wav mixf.wav video.mp4; echo "ganho $G dB"
