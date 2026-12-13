import sys,numpy as np
from PIL import Image
src,dst,mode=sys.argv[1],sys.argv[2],sys.argv[3]
im=np.asarray(Image.open(src).convert('RGB')).astype(float);H=im.shape[0]
def row(v):return (1-v)*H
y=np.arange(H)+0.5
v=1-y/H
base=im[min(int(row(0.98)),H-1)].mean(0)
P={'shade':(0.86,1.2,0.6),'strong':(0.78,1.3,0.5),'light':(0.92,1.15,0.6)}[mode]
for i in range(H):
    vv=v[i]
    if vv<0.9862 or vv>0.9985:continue
    t=(vv-0.988)/(0.995-0.988)   # 0 접힌 앞선, 1 바깥 끝선
    k=P[0]
    if t<0.12:k=P[1]            # 접힌 앞선 밝게
    if t>0.82:k=P[2]            # 바깥 끝선 어둡게(박음선 그림자)
    im[i]=np.clip(base*k,0,255)
Image.fromarray(im.astype(np.uint8)).save(dst,quality=92)
