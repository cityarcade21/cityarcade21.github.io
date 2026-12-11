# 눈썹을 얇게: 눈썹 그림의 세로 줄마다 가운데(불투명도 무게중심)를 기준으로 두께를 k배로 줄인다.
# 사용: python3 -I browthin.py <brow.png> <결과.png> [두께 배율 0.3] [불투명도 배율 1.0]
import sys,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(float); k=float(sys.argv[3]) if len(sys.argv)>3 else 0.3; ao=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
H,W,_=a.shape; out=np.zeros_like(a); out[...,:3]=a[...,:3]; y=np.arange(H)
al=a[...,3]; rs=al.sum(1); nz=np.nonzero(rs>0)[0]; mid=(nz[0]+nz[-1])//2
lo,hi=mid-(nz[-1]-nz[0])//4,mid+(nz[-1]-nz[0])//4; sp=lo+int(np.argmin(rs[lo:hi]))   # 그림에 눈썹이 위아래 두 줄이라 가장 빈 줄에서 나눠 따로 줄인다
for y0,y1 in ((0,sp),(sp,H)):
    yy=np.arange(y0,y1); A=al[y0:y1]; cs=[]
    for x in range(W):
        s=A[:,x].sum(); cs.append((A[:,x]*yy).sum()/s if s>50 else np.nan)
    cs=np.array(cs); ok=~np.isnan(cs)
    if not ok.any(): continue
    cs=np.interp(np.arange(W),np.nonzero(ok)[0],cs[ok]); cs=np.convolve(np.pad(cs,8,mode='edge'),np.ones(17)/17,'valid')
    for x in range(W):
        sy=cs[x]+(yy-cs[x])/k; inb=(sy>=y0)&(sy<=y1-1)
        for c in range(4): out[y0:y1,x,c]=np.interp(sy,yy,a[y0:y1,x,c])
        out[y0:y1,x,3]*=inb
out[...,3]=np.clip(out[...,3]*ao,0,255)
Image.fromarray(out.astype(np.uint8)).save(sys.argv[2])
