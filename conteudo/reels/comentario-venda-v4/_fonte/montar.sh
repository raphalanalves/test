#!/bin/bash
# ./montar.sh → ../reel-comentario-venda-v4.mp4 (16,6 s, SEM áudio: o áudio oficial entra no app) e uma prévia com o áudio de referência
# (só para conferir a sincronia; NÃO postar a prévia). Grade de cortes medida no Reel de referência do áudio escolhido.
set -e; cd "$(dirname "$0")"
node render.js
ffmpeg -v error -y -framerate 30 -i quadros/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 19 -preset medium -t 16.6 -an -movflags +faststart ../reel-comentario-venda-v4.mp4
ffmpeg -v error -y -i ../reel-comentario-venda-v4.mp4 -i referencia.mp4 -map 0:v -map 1:a -c:v copy -af apad -c:a aac -b:a 160k -shortest ../previa-com-audio-de-referencia.mp4
ls -la ../*.mp4
