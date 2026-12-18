import numpy as np,sys
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]
a=np.asarray(Image.open(src).convert('RGB')).astype(float);H,W,_=a.shape
mx=a.max(2);m=np.zeros((H,W),bool)
x1=int(W*3/5)
m=(a[...,0]>150)&(a[...,1]<110)&(a[...,2]>150)&(a[...,2]-a[...,1]>80)
bgd=np.abs(a-np.array([48,48,52])).sum(2)<20
for _ in range(2):
  m=m|np.roll(m,1,0)|np.roll(m,-1,0)|np.roll(m,1,1)|np.roll(m,-1,1);m&=~bgd
print('pixels',m.sum())
T=80
for ty in range(0,H,T):
 for tx in range(0,W,T):
  if not m[ty:ty+T,tx:tx+T].any():continue
  y0,y1,x0,x2=max(ty-8,0),min(ty+T+8,H),max(tx-8,0),min(tx+T+8,W)
  mm=m[y0:y1,x0:x2];vv=a[y0:y1,x0:x2].copy();bb=bgd[y0:y1,x0:x2];kk=(~mm&~bb).astype(float);vv[mm]=0
  for _ in range(200):
    if (kk[mm]==0).sum()==0:break
    s_=sum(np.roll(vv*kk[...,None],d,ax) for d in(1,-1) for ax in(0,1));c=sum(np.roll(kk,d,ax) for d in(1,-1) for ax in(0,1));ok=mm&(kk==0)&(c>0)
    if not ok.any():break
    vv[ok]=s_[ok]/c[ok][:,None];kk[ok]=1
  for _ in range(40):
    w_=(~bb).astype(float);s_=sum(np.roll(vv*w_[...,None],d,ax) for d in(1,-1) for ax in(0,1));c_=sum(np.roll(w_,d,ax) for d in(1,-1) for ax in(0,1));q=mm&(c_>0);vv[q]=s_[q]/c_[q][:,None]
  a[y0:y1,x0:x2]=vv
Image.fromarray(a.clip(0,255).astype('uint8')).save(dst)
