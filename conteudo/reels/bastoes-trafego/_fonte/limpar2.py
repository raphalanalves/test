# Apaga os logotipos do pilar: pixel claro/vermelho cercado pelo cinza-escuro do pilar (densidade de escuro alta na
# vizinhança), fora dos bastões (vermelho vertical comprido). Reconstrução por inpaint.
import numpy as np, cv2, sys, glob, os
def limpa(img):
  H,W=img.shape[:2]; v=img.max(2).astype(int); esc=(v<100).astype(np.float32)
  dens=cv2.blur(esc,(41,41))
  b,g,r=[img[...,i].astype(int) for i in range(3)]
  verm=(r>120)&(r>g*1.6)&(r>b*1.6)
  run=cv2.morphologyEx(verm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((70,1),np.uint8))
  bastao=cv2.dilate(run,np.ones((11,11),np.uint8),1).astype(bool)
  m=((v>95)|verm)&(dens>0.30)&(~bastao)
  m[:320]=0; m[1450:]=0; m[:,:880]=0
  m=cv2.dilate(m.astype(np.uint8)*255,np.ones((9,9),np.uint8),1)
  return cv2.inpaint(img,m,6,cv2.INPAINT_TELEA)
if __name__=='__main__':
  if sys.argv[1]=='--um': cv2.imwrite(sys.argv[3],limpa(cv2.imread(sys.argv[2]))); sys.exit()
  src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
  for f in sorted(glob.glob(src+'/*.jpg')):
    cv2.imwrite(dst+'/'+os.path.basename(f),limpa(cv2.imread(f)),[cv2.IMWRITE_JPEG_QUALITY,92])
