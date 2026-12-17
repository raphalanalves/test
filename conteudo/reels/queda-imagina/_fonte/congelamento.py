# Trecho congelado (9,30 s → 33,95 s): quadro da queda, "frio" (sem cor) e com zoom lento; volta a cor em 27,0 s
# ("fica tranquilo").
import numpy as np, os
from PIL import Image
T0,T1,TC=9.30,33.95,27.0
a=np.asarray(Image.open('congela.png').convert('RGB')).astype(float)/255
g=a.mean(2,keepdims=True); fria=0.4*a+0.6*g; fria[...,2]=np.clip(fria[...,2]*1.07,0,1); fria[...,0]*=0.94
H,W=a.shape[:2]; cx,cy=527,640
os.makedirs('quadros-cong',exist_ok=True)
n=int(round((T1-T0)*30))
for i in range(n):
  t=T0+i/30; k=min(1,max(0,(t-TC)/1.0)); k=k*k*(3-2*k)
  img=(fria*(1-k)+a*k)*255
  z=1+0.08*(i/n); w2,h2=W/z,H/z; x0=min(max(0,cx-w2/2),W-w2); y0=min(max(0,cy-h2/2),H-h2)
  Image.fromarray(img.astype('uint8')).crop((int(x0),int(y0),int(x0+w2),int(y0+h2))).resize((W,H),Image.LANCZOS).save(f'quadros-cong/{i:04d}.jpg',quality=92)
print(n)
