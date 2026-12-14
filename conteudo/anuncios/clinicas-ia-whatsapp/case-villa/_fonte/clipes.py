# python3 clipes.py → ../clipe-*.mp4: trechos CONTÍNUOS do vídeo original da Villa, com o áudio original (sem filtro),
# selo nos 3 primeiros segundos e tela final orgânica (sem oferta e sem preço).
import subprocess,os
ORIG="/root/.claude/uploads/83659f5d-752c-53ab-985c-20c71f1c8e89/fafc60b1-WhatsApp_Video_2026-12-10_at_17.11.27.mp4"
DF=4.0; d="fim-org"  # quadros gerados por: node render-fim.js
CLIPES={'1-o-presente':(0.0,12.88),'2-a-carol':(22.25,43.6),'3-mais-tempo':(43.9,52.75),'4-do-nosso-jeito':(74.25,93.05)}
for nome,(a,z) in CLIPES.items():
  L=z-a
  f=(f"[0:v]trim={a}:{z},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[v0];"
     f"[v0][2:v]overlay=0:0:eof_action=pass:format=auto,fade=t=out:st={L-0.25:.3f}:d=0.25[vc];"
     f"[1:v]fps=30,setsar=1,fade=t=in:d=0.3[vf];[vc][vf]concat=n=2:v=1:a=0[vout];"
     f"[0:a]atrim={a}:{z},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={L-0.4:.3f}:d=0.4,apad=pad_dur={DF},atrim=0:{L+DF:.3f},"
     f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
  subprocess.run(["ffmpeg","-v","error","-y","-i",ORIG,"-framerate","30","-i",f"{d}/%04d.jpg","-loop","1","-t","3.6","-i","lab.png",
   "-filter_complex",f,"-map","[vout]","-map","[aout]","-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","medium",
   "-c:a","aac","-b:a","192k","-t",f"{L+DF:.3f}","-movflags","+faststart",f"../clipe-{nome}.mp4"],check=True)
  print(nome,round(L+DF,1))
