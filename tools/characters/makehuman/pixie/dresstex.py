# 원피스 텍스처: 바탕색에 꽃잎 결(세로 잎맥)과 위아래 밝기 차이. 사용: python3 -I dresstex.py <결과.jpg> [색 r,g,b] [잎맥 세기 1.0, 0이면 민무늬]
import sys,numpy as np
from PIL import Image
out=sys.argv[1]; c=np.array([int(x) for x in (sys.argv[2] if len(sys.argv)>2 else "245,130,115").split(",")],float)
VK=float(sys.argv[3]) if len(sys.argv)>3 else 1.0; H=W=512; v=np.linspace(0,1,H)[:,None]; u=np.linspace(0,1,W)[None,:]
vein=np.abs(np.cos(u*np.pi*12))**40*0.10+np.abs(np.cos(u*np.pi*24+np.pi/2))**60*0.05
shade=0.88+0.18*v-vein*VK
img=np.clip(c[None,None,:]*shade[...,None]+ (255-c)[None,None,:]*0.25*v[...,None]**3,0,255)
Image.fromarray(img.astype(np.uint8)).save(out,quality=92)
