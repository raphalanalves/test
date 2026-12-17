# Quadros do trecho congelado (16,83 s → 32,4 s): zoom lento na direção do bastão que está caindo; em 22,3 s ele
# passa de vermelho para verde (0,6 s), com brilho.
import numpy as np, os
from PIL import Image
T0,T1,TV=16.833,32.4,22.3
R=np.asarray(Image.open('congela-vermelho.png').convert('RGB')).astype(float)
G=np.asarray(Image.open('congela-verde.png').convert('RGB')).astype(float)
H,W=R.shape[:2]
bx,by,bw,bh=map(int,open('bastao.txt').read().split()); cx,cy=bx+bw/2,by+bh/2
os.makedirs('quadros-cong',exist_ok=True)
n=int(round((T1-T0)*30))
for i in range(n):
  t=T0+i/30; k=min(1,max(0,(t-TV)/0.6)); k=k*k*(3-2*k)
  img=R*(1-k)+G*k
  z=1+0.10*(i/n)                                         # zoom lento até 10%, centrado no bastão
  w2,h2=W/z,H/z; x0=min(max(0,cx-w2/2),W-w2); y0=min(max(0,cy-h2/2),H-h2)
  Image.fromarray(img.astype('uint8')).crop((int(x0),int(y0),int(x0+w2),int(y0+h2))).resize((W,H),Image.LANCZOS).save(f'quadros-cong/{i:04d}.jpg',quality=92)
print(n)
