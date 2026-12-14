# python3 montar.py v1|v3 → ../anuncio-v2-<v>.mp4
# v1 = gancho "Dona de clínica"; v3 = gancho "ninguém te conta". Corpo, Villa, chamada e preço iguais.
import subprocess,sys
ORIG="/root/.claude/uploads/83659f5d-752c-53ab-985c-20c71f1c8e89/fafc60b1-WhatsApp_Video_2026-12-10_at_17.11.27.mp4"
LAB="/home/user/test/conteudo/anuncios/clinicas-ia-whatsapp/case-villa/_fonte/lab.png"
M="/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3"
DUR={'h1':4.3,'h3':7.4,'corpo':10.6,'ponte1':3.6,'ponte2':6.0,'cta2':3.3,'fecho':6.0}
VOZ={'ponte1':('p',0.0,3.35),'ponte2':('p',3.48,9.2),'cta2':('c',25.45,28.45),'h1':(0.0,4.05),'h3':(4.10,11.30),'corpo':(11.30,21.78),'cta':(21.78,28.45),'fecho':(28.45,31.71)}
VILLA=[(32.6,39.12),(78.3,84.12)]
v=sys.argv[1]; G='h1' if v=='v1' else 'h3'
ordem=[G,'corpo','ponte1','villa','ponte2','cta2','fecho']
ins=["-i",ORIG,"-i","carla.mp3","-loop","1","-t","3.0","-i",LAB,"-stream_loop","-1","-i",M,"-i","carla-ponte.mp3"]
f=[];vs=[];as_=[];k=5;t=0;vilA=vilB=0
for s in ordem:
  if s=='villa':
    vilA=t
    for j,(a,b) in enumerate(VILLA):
      d=b-a
      f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[vv{j}]")
      f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={d-0.06:.3f}:d=0.06[va{j}]")
      t+=d
    f.append("[vv0][vv1]concat=n=2:v=1:a=0[vvc];[vvc][2:v]overlay=0:0:eof_action=pass:format=auto[vvil]")
    f.append("[va0][va1]concat=n=2:v=0:a=1,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[avil]")
    vs.append('[vvil]');as_.append('[avil]');vilB=t
  else:
    ins+=["-framerate","30","-i",f"quadros-{s}/%04d.jpg"]
    x=VOZ[s]; fonte,a,b=(4,x[1],x[2]) if x[0]=='p' else ((1,x[1],x[2]) if x[0]=='c' else (1,x[0],x[1])); d=DUR[s]
    f.append(f"[{k}:v]fps=30,setsar=1[v{s}]")
    f.append(f"[{fonte}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={b-a-0.06:.3f}:d=0.06,aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur={d},atrim=0:{d}[a{s}]")
    vs.append(f'[v{s}]');as_.append(f'[a{s}]');k+=1;t+=d
n=len(ordem)
f.append(''.join(x+y for x,y in zip(vs,as_))+f"concat=n={n}:v=1:a=1[vout][voz]")
f.append(f"[voz]asplit=2[vz1][vz2]")
f.append(f"[3:a]atrim=0:{t:.3f},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume='if(between(t,{vilA-0.2:.2f},{vilB+0.2:.2f}),0.015,0.13)':eval=frame,afade=t=out:st={t-1.5:.3f}:d=1.5[mu]")
f.append("[mu][vz1]sidechaincompress=threshold=0.03:ratio=6:attack=50:release=400[md]")
f.append("[md][vz2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(f),"-map","[vout]","-map","[aout]",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","medium","-c:a","aac","-b:a","192k","-t",f"{t:.3f}",
 "-movflags","+faststart",f"../anuncio-v2-{v}.mp4"],check=True)
print(v,round(t,2),'villa',round(vilA,2),round(vilB,2))
