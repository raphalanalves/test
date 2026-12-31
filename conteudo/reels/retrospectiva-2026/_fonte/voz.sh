#!/bin/bash
# Coloca as frases da Carla (take escolhido) nos tempos do roteiro, numa faixa de 60 s.
# Uso: ./voz.sh carla-take1.mp3 voz-60s.wav
set -e
IN=$1; OUT=$2
# frase: inicio_no_take fim_no_take posicao_no_video
F=( "0.00 2.85 0.4" "2.98 10.45 3.6" "10.60 13.55 14.2" "13.72 25.15 18.8" "25.18 29.22 46.0" "29.26 35.15 49.4" "35.22 38.10 55.6" )
args=(); filt=""; i=0
for f in "${F[@]}"; do set -- $f; args+=(-ss $1 -to $2 -i $IN); ms=$(python3 -c "print(int($3*1000))"); filt+="[$i:a]afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($2-$1-0.06,2))"):d=0.06,adelay=${ms}|${ms}[a$i];"; i=$((i+1)); done
mix=""; for j in $(seq 0 $((i-1))); do mix+="[a$j]"; done
ffmpeg -v error -y "${args[@]}" -filter_complex "${filt}${mix}amix=inputs=$i:normalize=0,apad,atrim=0:60,aformat=sample_rates=48000:channel_layouts=stereo[o]" -map "[o]" $OUT
