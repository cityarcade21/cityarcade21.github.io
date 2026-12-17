# 입 안쪽 입술 면(그림 아래 빨간 덩어리)을 어두운 입속 색으로: python3 innerdark.py in.jpg out.jpg R G B feather
import sys,numpy as np
from PIL import Image,ImageFilter
src,out=sys.argv[1],sys.argv[2];col=np.array([float(v) for v in sys.argv[3:6]]);fe=float(sys.argv[6])
im=Image.open(src).convert('RGB');W,H=im.size;A=np.asarray(im).astype(float)
yy,xx=np.mgrid[0:H,0:W];box=(xx>.72*W)&(xx<.97*W)&(yy>.8*H)
red=box&(A[...,0]>150)&(A[...,0]-A[...,1]>70)
M=Image.fromarray((red*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(fe))
m=np.asarray(M).astype(float)[...,None]/255
# 덩어리 무늬는 살짝 남김(밝기 비율)
if not red.any(): im.save(out,quality=92); print('red px 0'); sys.exit()
lum=A.mean(2,keepdims=True)/max(1,np.median(A[red].mean(1)));tgt=col*np.clip(lum,.8,1.2)
Image.fromarray((A*(1-m)+tgt*m).clip(0,255).astype('uint8')).save(out,quality=92);print('red px',red.sum())
