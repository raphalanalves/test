# python3 base.py → quadros-base/NNNN.jpg (1080x1260) + pos.js (posição do alvo na tela por quadro)
# Linha do tempo: [ini, fim, modo, ...]  play: src a→b | freeze: src t (+ zoom no alvo) | rev: src a→b
import os, json, math, subprocess, shutil
from PIL import Image
FPS=30
SEG=[(0,6.0,'play',0,6.0),(6.0,7.2,'out',6.0,6.6),(7.2,8.5,'freeze',6.6,None),(8.5,10.2,'inout',6.6,4.2),
 (10.2,17.67,'freeze',4.2,'dono'),(17.67,20.3,'inout',4.2,13.5),(20.3,22.9,'freeze',13.5,'sec'),(22.9,23.4,'inout',13.5,15.0),(23.4,25.7,'freeze',15.0,'time'),(25.7,28.9,'inout',15.0,24.0),(28.9,33.6,'play',24.0,31.05)]
ALVO={'dono':(165,684,70),'sec':(849,606,62),'time':(497,513,110)}
ZMAX={'dono':1.22,'sec':1.30,'time':1.22}
if not os.path.isdir('src'):
    os.makedirs('src'); subprocess.run(['ffmpeg','-v','error','-i','original.mp4','-t','31.5','-vf','fps=30,crop=1080:1260:0:660','-q:v','2','src/%05d.jpg'],check=True)
N=len(os.listdir('src'))
shutil.rmtree('quadros-base',ignore_errors=True); os.makedirs('quadros-base')
def fr(t):
    x=t*FPS; a=int(math.floor(x)); w=x-a
    A=Image.open(f"src/{min(N,max(1,a+1)):05d}.jpg")
    if w<0.05: return A
    B=Image.open(f"src/{min(N,max(1,a+2)):05d}.jpg"); return Image.blend(A,B,w)
ease=lambda x: 0.5-0.5*math.cos(math.pi*min(1,max(0,x)))
pos={}
total=int(round(SEG[-1][1]*FPS))
for i in range(total):
    t=i/FPS; g=next(s for s in SEG if s[0]<=t<s[1]); a,b,m=g[0],g[1],g[2]; k=(t-a)/(b-a)
    if m=='play': im=fr(g[3]+(g[4]-g[3])*k)
    elif m=='out': im=fr(g[3]+(g[4]-g[3])*(1-(1-k)**2))      # desacelera até parar
    elif m=='inout': im=fr(g[3]+(g[4]-g[3])*ease(k))         # sai e chega devagar
    else: im=fr(g[3])
    if m=='freeze' and g[4]:
        tx,ty,r=ALVO[g[4]]; s=1+(ZMAX[g[4]]-1)*ease(min(1,(t-a)/1.6))
        w,h=1080/s,1260/s; x0=min(max(tx-w/2,0),1080-w); y0=min(max(ty-h/2,0),1260-h)
        im=im.crop((int(x0),int(y0),int(x0+w),int(y0+h))).resize((1080,1260),Image.LANCZOS)
        pos[i]=[round((tx-x0)*s),round((ty-y0)*s),round(r*s),g[4]]
    im.save(f'quadros-base/{i:04d}.jpg',quality=92)
open('pos.js','w').write('window.POS='+json.dumps(pos)+';window.DURV='+str(SEG[-1][1])+';')
print('quadros',total)
