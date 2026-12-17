# Quadros do trecho congelado (9,73 s → 26,8 s): zoom lento; bastões passam de vermelho para verde em 16,4 s,
# de cima para baixo, com brilho.
import numpy as np, os
from PIL import Image
T0,T1,TV=9.733,26.8,16.4
R=np.asarray(Image.open('congela-vermelho.png').convert('RGB')).astype(float)
G=np.asarray(Image.open('congela-verde.png').convert('RGB')).astype(float)
H,W=R.shape[:2]; ys=np.arange(H)[:,None,None]
os.makedirs('quadros-cong',exist_ok=True)
n=int(round((T1-T0)*30))
for i in range(n):
  t=T0+i/30
  k=min(1,max(0,(t-TV)/1.0))                       # 0 → 1 em 1 s
  frente=k*(H*0.45)                                  # a "onda" verde desce até ~45% da tela (onde estão os bastões)
  mix=np.clip((frente-ys+60)/60,0,1) if k<1 else np.ones((H,1,1))
  img=R*(1-mix)+G*mix
  z=1+0.07*(i/n)                                     # zoom lento até 7%
  im=Image.fromarray(img.astype('uint8'))
  w2,h2=int(W/z),int(H/z); x0=(W-w2)//2; y0=int((H-h2)*0.35)
  im.crop((x0,y0,x0+w2,y0+h2)).resize((W,H),Image.LANCZOS).save(f'quadros-cong/{i:04d}.jpg',quality=92)
print(n)
