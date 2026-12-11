# 눈동자 색 바꾸기: python3 -I eyecolor.py <eye.png 원본(파랑)> <결과.png> <색상(도)> [채도 배율] [밝기 배율]
# 파란 홍채만 골라 색상을 바꾼다. 150 에메랄드, 275 보라, 38 호박색
import sys,numpy as np
from PIL import Image
src,dst,H=sys.argv[1],sys.argv[2],float(sys.argv[3]); SA=float(sys.argv[4]) if len(sys.argv)>4 else 1.15; VA=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
im=Image.open(src).convert('RGBA'); a=im.split()[3]
hsv=np.array(im.convert('RGB').convert('HSV')).astype(float)
h,s=hsv[...,0]*360/255,hsv[...,1]/255
w=((h>170)&(h<260)&(s>0.18)).astype(float)
hsv[...,0]=np.where(w>0,H*255/360,hsv[...,0]); hsv[...,1]=np.clip(hsv[...,1]*(1+(SA-1)*w),0,255); hsv[...,2]=np.clip(hsv[...,2]*(1+(VA-1)*w),0,255)
o=Image.fromarray(hsv.astype(np.uint8),'HSV').convert('RGB'); o.putalpha(a); o.save(dst); print('eye hue',H,'px',int(w.sum()))
