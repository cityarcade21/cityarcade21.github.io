# 레이스 그림(K 의상 15 란제리·천사 시안): 투명 png — 바탕 비침(알파 base) + 대각 망 + 꽃 무늬(칸 T px). python3 tex_lace.py 출력.png R,G,B 바탕알파 크기 칸
# python3 tex_lace.py out.png R,G,B base_alpha size tile
import sys, numpy as np
from PIL import Image
out=sys.argv[1]; col=[int(v) for v in sys.argv[2].split(',')]; ba=int(sys.argv[3]); S=int(sys.argv[4]); T=int(sys.argv[5])
yy,xx=np.mgrid[0:S,0:S].astype(float)
u=(xx%T)/T; v=(yy%T)/T
a=np.full((S,S),float(ba))
# 망 (육각 느낌 대각선 2방향 가는 줄)
for k in (1,-1):
    d=np.abs(((xx+k*yy)/ (T/6)) % 1 - 0.5)
    a=np.maximum(a, np.where(d>0.44, 215, 0))
# 꽃: 칸 가운데 꽃잎 6개 + 가운데 동그라미, 반 칸 어긋난 자리 작은 꽃
def flower(cx,cy,r,a):
    du=(u-cx); dv=(v-cy); du=(du+0.5)%1-0.5; dv=(dv+0.5)%1-0.5
    rr=np.hypot(du,dv); th=np.arctan2(dv,du)
    petal=rr < r*(0.55+0.45*np.abs(np.cos(3*th)))
    ring=(np.abs(rr-r*0.98)<0.012)
    core=rr<r*0.22
    hole=(rr>r*0.26)&(rr<r*0.34)
    m=np.where(petal|ring|core,255,a); m=np.where(hole,ba*0.6,m); return m
a=flower(0.5,0.5,0.3,a); a=flower(0.0,0.0,0.17,a)
rgb=np.zeros((S,S,3)); rgb[:]=col
# 꽃잎 결: 살짝 밝은 줄
shade=1+0.25*(a>=255)*(np.sin((xx+yy)*0.9)>0.6)
rgb=np.clip(rgb*shade[...,None],0,255)
Image.fromarray(np.dstack([rgb,a]).astype(np.uint8),'RGBA').save(out)
