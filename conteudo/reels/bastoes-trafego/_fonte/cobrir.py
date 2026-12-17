# Cobre os 3 logotipos de terceiros do pilar da máquina, rastreando cada um quadro a quadro (correlação de modelo),
# e gera as imagens do congelamento (vermelho "frio" e verde).
import numpy as np, glob, os, cv2
from PIL import Image, ImageFilter
T=[(910,370,985,560),(900,780,975,970),(890,1160,965,1340)]   # logos no 1º quadro (x0,y0,x1,y1)
fs=sorted(glob.glob('quadros-base/*.jpg'))
ref=cv2.imread(fs[0]); tpls=[ref[y0:y1,x0:x1] for x0,y0,x1,y1 in T]
os.makedirs('quadros-proc',exist_ok=True)
pos=[[(x0,y0) for x0,y0,_,_ in T]]
def acha(img,prev):
  out=[]
  for (tp,(px,py)) in zip(tpls,prev):
    h,w=tp.shape[:2]; X0=max(0,px-90);Y0=max(0,py-70);X1=min(img.shape[1],px+w+90);Y1=min(img.shape[0],py+h+70)
    r=cv2.matchTemplate(img[Y0:Y1,X0:X1],tp,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
    out.append((X0+ml[0],Y0+ml[1]) if mv>0.35 else (px,py))
  return out
def cobre(img,ps):
  for (tp,(x,y)) in zip(tpls,ps):
    h,w=tp.shape[:2]; cv2.rectangle(img,(x-6,y-8),(x+w+6,y+h+8),(20,19,18),-1)
  return img
prev=pos[0]
for f in fs:
  img=cv2.imread(f); prev=acha(img,prev); cv2.imwrite('quadros-proc/'+os.path.basename(f),cobre(img,prev),[cv2.IMWRITE_JPEG_QUALITY,92])
cg=cv2.imread('congela.png'); pc=acha(cg,prev); cg=cobre(cg,pc); cv2.imwrite('congela-coberto.png',cg)
fr=Image.open('congela-coberto.png').convert('RGB'); a=np.asarray(fr).astype(float)/255
g=a.mean(2,keepdims=True); fria=0.45*a+0.55*g; fria[...,2]=np.clip(fria[...,2]*1.06,0,1); fria[...,0]*=0.95
r,gg,b=a[...,0],a[...,1],a[...,2]; mx=a.max(2); mn=a.min(2); s=(mx-mn)/(mx+1e-6)
H,W=r.shape; ys,xs=np.mgrid[0:H,0:W]
m=(r>0.35)&(r>gg*1.6)&(r>b*1.6)&(s>0.45)&(xs>480)&(ys>150)&(ys<660)
mf=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
mm=np.asarray(mf).astype(float)[...,None]/255
lum=(0.6*r+0.3*gg+0.1*b)[...,None]
verde=np.clip(lum*np.array([0.0,0.83,0.67])*1.9+np.array([0,0.05,0.04]),0,1)
Image.fromarray(((fria*(1-mm)+a*mm)*255).astype('uint8')).save('congela-vermelho.png')
Image.fromarray(((fria*(1-mm)+verde*mm)*255).astype('uint8')).save('congela-verde.png')
print('ok',len(fs),pc)
