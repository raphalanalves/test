# python3 montar.py anuncio|reel  → ../case-villa-<v>.mp4
# Fonte: vídeo original da cliente (fora do git, caminho em ORIG) + voz-limpa.wav (DeepFilterNet3, sem a música e com menos eco).
import subprocess,sys
ORIG="/root/.claude/uploads/83659f5d-752c-53ab-985c-20c71f1c8e89/fafc60b1-WhatsApp_Video_2026-12-10_at_17.11.27.mp4"
M="/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3"
CORTES={
 'anuncio':[(0.0,8.72),(13.1,19.55),(26.2,29.05),(32.7,41.38),(93.38,98.8)],
 'reel':[(0.0,10.45),(13.1,21.95),(22.25,25.95),(26.2,29.05),(32.7,41.38),(43.9,52.75),(74.25,84.15),(93.38,98.8),(103.35,108.4)],
}
v=sys.argv[1]; C=CORTES[v]; FIM='fim-ad' if v=='anuncio' else 'fim-feed'; DF=6.0 if v=='anuncio' else 5.5
f=[];n=len(C)
for i,(a,b) in enumerate(C):
  d=b-a
  f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[v{i}]")
  f.append(f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]")
tot=sum(b-a for a,b in C)
f.append(''.join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[vc][vo]")
f.append(f"[2:v]fps=30,setsar=1[vf]")
f.append(f"[vc][3:v]overlay=0:0:eof_action=pass:format=auto,fade=t=out:st={tot-0.25:.3f}:d=0.25[vc2]")
f.append(f"[vf]fade=t=in:d=0.3[vf2];[vc2][vf2]concat=n=2:v=1:a=0[vout]")
f.append(f"[vo]apad=pad_dur={DF},atrim=0:{tot+DF:.3f},highpass=f=80,acompressor=threshold=0.1:ratio=3:attack=10:release=200,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,asplit=3[vo1][vo2][vo3]")
f.append(f"[4:a]atrim=0:{tot+DF:.3f},afade=t=in:d=0.5,afade=t=out:st={tot+DF-1.5:.3f}:d=1.5,volume=0.10[mu]")
f.append(f"[mu][vo1]sidechaincompress=threshold=0.03:ratio=6:attack=50:release=400[md]")
f.append(f"[md][vo2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
cmd=["ffmpeg","-v","error","-y","-i",ORIG,"-i","voz-limpa.wav","-framerate","30","-i",f"{FIM}/%04d.jpg","-loop","1","-t","3.6","-i","lab.png","-i",M,
 "-filter_complex",";".join(f),"-map","[vout]","-map","[aout]","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","medium",
 "-c:a","aac","-b:a","192k","-t",f"{tot+DF:.3f}","-movflags","+faststart",f"../case-villa-{v}.mp4"]
f.append('[vo3]anullsink');cmd[cmd.index('-filter_complex')+1]=';'.join(f)
subprocess.run(cmd,check=True); print(v,round(tot,2),'+',DF)
