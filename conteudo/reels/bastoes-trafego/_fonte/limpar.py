# Apaga os logotipos do pilar (texto branco e vermelho sobre o pilar cinza-escuro) por reconstrução (inpaint),
# sem tarjas. Bordas do pilar medidas nas linhas limpas e estendidas em reta; bastões (vermelho vertical longo) ficam fora.
import numpy as np, cv2, sys, glob, os
ULT=None; FALHAS=0
def bordas(esc,y,X0,X1):
  xs=np.where(esc[y,X0:X1])[0]
  if len(xs)<20: return None
  xs=xs+X0; gaps=np.where(np.diff(xs)>30)[0]
  b=max(np.split(xs,gaps+1),key=lambda q:q[-1]-q[0]); a,z=b[0],b[-1]
  return (a,z) if z-a>=40 else None
def limpa(img):
  H,W=img.shape[:2]; v=img.max(2).astype(int); esc=v<100
  pts=[]
  for y in range(980,1150,6):           # entre o 2º e o 3º logo: pilar limpo
    r=bordas(esc,y,800,W)
    if r: pts.append((y,r[0],r[1]))
  for y in range(620,760,6):            # entre o 1º e o 2º
    r=bordas(esc,y,800,W)
    if r: pts.append((y,r[0],r[1]))
  global ULT, FALHAS
  if pts:
    zs=np.array([p[2] for p in pts]); med=np.median(zs); pts=[p for p in pts if abs(p[2]-med)<25]   # descarta blocos escuros que não são o pilar
  if len(pts)>=6:
    P=np.array(pts,float); kz=np.polyfit(P[:,0],P[:,2],1); ka=kz.copy(); ka[1]-=108; ULT=(ka,kz)   # borda direita é confiável; o pilar tem ~108 px
  elif ULT is not None: ka,kz=ULT; FALHAS+=1          # usa as bordas do quadro anterior
  else: FALHAS+=1; return img
  b,g,r=[img[...,i].astype(int) for i in range(3)]
  verm=(r>120)&(r>g*1.6)&(r>b*1.6)
  run=cv2.morphologyEx(verm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((70,1),np.uint8))
  bastao=cv2.dilate(run,np.ones((11,11),np.uint8),1).astype(bool)
  claro=(v>95)|verm
  yy=np.arange(H)[:,None]; xx=np.arange(W)[None,:]
  dentro=(xx>=np.polyval(ka,yy)+4)&(xx<=np.polyval(kz,yy)-3)&(yy>=320)&(yy<=1440)
  bastao=bastao&(xx<np.polyval(ka,yy)+30)      # bastões só na borda esquerda do pilar; vermelho no meio é do logo
  m=(claro&dentro&(~bastao)).astype(np.uint8)*255
  m=cv2.dilate(m,np.ones((11,11),np.uint8),1)
  return cv2.inpaint(img,m,6,cv2.INPAINT_TELEA)
if __name__=='__main__':
  src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
  for f in sorted(glob.glob(src+'/*.jpg')):
    cv2.imwrite(dst+'/'+os.path.basename(f),limpa(cv2.imread(f)),[cv2.IMWRITE_JPEG_QUALITY,92])
  print('quadros sem borda medida (usaram a anterior):',FALHAS)
  if len(sys.argv)>3: cv2.imwrite(sys.argv[4],limpa(cv2.imread(sys.argv[3])))
