# python3 montar.py v1|v3 → ../anuncio-v2-<v>.mp4
# v1 = gancho "Dona de clínica"; v3 = gancho "ninguém te conta". Corpo, pontes da Carla, Villa, chamada e preço iguais.
# Entrada e saída do depoimento com fusão (vídeo e áudio), para não haver corte seco.
import subprocess,sys
ORIG="/root/.claude/uploads/83659f5d-752c-53ab-985c-20c71f1c8e89/fafc60b1-WhatsApp_Video_2026-12-10_at_17.11.27.mp4"
LAB="/home/user/test/conteudo/anuncios/clinicas-ia-whatsapp/case-villa/_fonte/lab.png"
M="/home/user/test/conteudo/visao-2027/reel-duvida-1/_fonte/trilha.mp3"
DUR={'h1':5.6,'h3':7.4,'corpo':4.7,'ponte1':3.6,'ponte2':6.6,'cta2':3.3,'fecho':5.0}
# (arquivo, início, fim, atraso da fala em s)
VOZ={'h1':(5,0.0,5.40,0),'h3':(1,4.10,11.30,0),'corpo':(1,11.30,15.62,0),'ponte1':(4,0.0,3.35,0),
     'ponte2':(5,5.45,10.88,0.8),'cta2':(1,25.45,28.45,0),'fecho':(1,28.45,31.71,0)}
VILLA=[(32.5,39.05)]  # só "Até ganhou nome, é a Carol… passa informações" (frase "engessada" saiu, aprovado 14/12)
XIN,XOUT=0.3,0.5                  # fusões na entrada e na saída do depoimento
v=sys.argv[1]; G='h1' if v=='v1' else 'h3'
ordem=['intro',G,'corpo','ponte1','villa','ponte2','cta2','fecho']
import os
INTRO='../intro-conversa-dona.mp4' if os.environ.get('DONA') else '../intro-conversa.mp4'; I0=0.17; XI=0.25   # abertura sem narração, começando no "digitando"
ins=["-i",ORIG,"-i","carla.mp3","-loop","1","-t","3.0","-i",LAB,"-stream_loop","-1","-i",M,"-i","carla-ponte.mp3","-i","carla-beleza.mp3"]
F=[];k=6;segs=[]
VF="fps=30,format=yuv420p,setsar=1,settb=AVTB"
AF="aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
for s in ordem:
  if s=='intro':
    ins+=["-i",INTRO]; d=round(11.8-I0,3)
    F.append(f"[{k}:v]trim={I0},setpts=PTS-STARTPTS,{VF}[v_intro]")
    F.append(f"[{k}:a]atrim={I0},asetpts=PTS-STARTPTS,{AF},apad=pad_dur={d},atrim=0:{d}[a_intro]")
    segs.append(('intro',d));k+=1
  elif s=='villa':
    dv=0;nv=len(VILLA)
    for j,(a,b) in enumerate(VILLA):
      d=b-a;dv+=d
      F.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,{VF}[vv{j}]")
      F.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{AF},afade=t=in:d={0.3 if j==0 else 0.08},afade=t=out:st={d-(0.2 if j==nv-1 else 0.08):.3f}:d={0.2 if j==nv-1 else 0.08}[va{j}]")
    F.append("".join(f"[vv{j}]" for j in range(nv))+f"concat=n={nv}:v=1:a=0[vvc];[vvc][2:v]overlay=0:0:eof_action=pass:format=auto,{VF}[v_villa]")
    F.append("".join(f"[va{j}]" for j in range(nv))+f"concat=n={nv}:v=0:a=1,volume=8.4dB,alimiter=limit=0.89,{AF}[a_villa]")
    segs.append(('villa',dv))
  else:
    ins+=["-framerate","30","-i",f"quadros-{s}/%04d.jpg"]
    fo,a,b,dl=VOZ[s];d=DUR[s]
    F.append(f"[{k}:v]{VF}[v_{s}]")
    F.append(f"[{fo}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=out:st={b-a-0.06:.3f}:d=0.06,{AF},adelay={int(dl*1000)}:all=1,apad=pad_dur={d},atrim=0:{d}[a_{s}]")
    segs.append((s,d));k+=1
# junta em ordem: fusão em ponte1→villa e villa→ponte2; concat no resto
cv,ca,T=f"[v_{segs[0][0]}]",f"[a_{segs[0][0]}]",segs[0][1];vilA=vilB=0
for i,(s,d) in enumerate(segs[1:],1):
  prev=segs[i-1][0]; x=XIN if s=='villa' else (XOUT if prev=='villa' else (XI if prev=='intro' else 0))
  if prev=='intro': iEnd=T
  if s=='villa': vilA=T-x
  if x:
    F.append(f"{cv}[v_{s}]xfade=transition=fade:duration={x}:offset={T-x:.3f}[cv{i}]")
    F.append(f"{ca}[a_{s}]acrossfade=d={x}:c1=tri:c2=tri[ca{i}]"); T=T+d-x
  else:
    F.append(f"{cv}{ca}[v_{s}][a_{s}]concat=n=2:v=1:a=1[cv{i}][ca{i}]"); T=T+d
  if s=='villa': vilB=T
  cv,ca=f"[cv{i}]",f"[ca{i}]"
F.append(f"{ca}asplit=2[vz1][vz2]")
duck=f"min(1,max(0,(t-{vilA-0.2:.2f})/0.6))*min(1,max(0,({vilB+0.2:.2f}-t)/0.6))"
F.append(f"[3:a]atrim=0:{T:.3f},asetpts=PTS-STARTPTS,{AF},volume='(0.13-0.115*{duck})*min(1,max(0,(t-{iEnd-0.25:.2f})/0.5))':eval=frame,afade=t=out:st={T-1.5:.3f}:d=1.5[mu]")
F.append("[mu][vz1]sidechaincompress=threshold=0.03:ratio=6:attack=50:release=400[md]")
F.append("[md][vz2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aout]")
subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",";".join(F),"-map",cv,"-map","[aout]",
 "-c:v","libx264","-pix_fmt","yuv420p","-crf","20","-preset","medium","-c:a","aac","-b:a","192k","-t",f"{T:.3f}",
 "-movflags","+faststart",(f"../anuncio-v3-{v}.mp4" if os.environ.get("DONA") else f"../anuncio-v2-{v}.mp4")],check=True)
print(v,round(T,2),'abertura até',round(iEnd,2),'villa',round(vilA,2),round(vilB,2))
