# 두피 칠하기: 머리카락 사이로 피부가 비치지 않게, 머리가 덮는 몸 부분의 피부 텍스처를 머리색으로 칠한다.
# 사용: python3 -I scalp.py <model2.json> <skin.jpg> <hair.png> <결과.jpg>   (SCALPK=머리색 밝기 배율, 기본 0.7. 밝은 머리는 1.1쯤이어야 정수리에 어두운 얼룩이 안 보인다)
import sys,json,os,numpy as np
from PIL import Image,ImageDraw
ms=json.load(open(sys.argv[1])); M={m["name"]:m for m in ms}
B=np.array(M["body"]["pos"]); UV=np.array(M["body"]["uv"]); I=np.array(M["body"]["idx"]).reshape(-1,3)
H=np.array(M["hair"]["pos"]); ey=float(np.array(M["eyes"]["pos"])[:,1].mean())
# 머리카락 아래 0.35 안쪽에 있는 몸 꼭짓점 = 두피 (얼굴 앞쪽은 이마선 위만)
from numpy.linalg import norm
hc=H[::2]; sel=np.zeros(len(B),bool); cand=np.nonzero(B[:,1]>ey-0.8)[0]
for v in cand:
    if norm(hc-B[v],axis=1).min()<0.9: sel[v]=True
zc=np.median(B[cand,2]); sel&=~((B[:,2]>zc-0.1)&(B[:,1]<ey+1.1))  # 얼굴 쪽 절반은 이마 위만
sel&=~((B[:,2]>zc-0.6)&(B[:,1]<ey+0.3))  # 볼·턱 옆은 칠하지 않음(얼굴을 갸름하게 바꾸면 볼에 머리색 얼룩이 생겼음)
if os.environ.get('SCALPSIDE','1')=='0': sel&=~((B[:,2]>zc-1.2)&(B[:,1]<ey+0.1))  # 옆머리를 짧게 둘 때(hairlen FRONT=0) 귀 아래·목 옆에 머리색 얼룩이 드러나지 않게
xm=np.abs(B[cand,0]).max(); sel&=~((np.abs(B[:,0])>0.6*xm)&(B[:,1]<ey+0.8))  # 귀 둘레는 칠하지 않음
h=np.asarray(Image.open(sys.argv[3]).convert('RGBA')).astype(float); col=tuple(int(x) for x in (h[...,:3][h[...,3]>128].mean(0)*float(os.environ.get('SCALPK','0.7'))).clip(0,255))
sk=Image.open(sys.argv[2]).convert('RGB'); W,Hh=sk.size; mk=Image.new('L',(W,Hh),0); d=ImageDraw.Draw(mk)
n=0
for t in I:
    if sel[t].all():
        d.polygon([(UV[k,0]*W,(1-UV[k,1])*Hh) for k in t],fill=255); n+=1
# SCALPTEX(기본 0): 0보다 크면 한 가지 색 대신 가는 결(밝기 얼룩)을 넣어, 머리 틈으로 보이는 두피가 납작한 점처럼 보이지 않게 한다
TX=float(os.environ.get('SCALPTEX','0')); a=np.asarray(sk).astype(float); m=np.asarray(mk)>0
c=np.ones((Hh,W,1))*np.array(col,float)
if TX>0:
    from PIL import ImageFilter
    rs=np.random.RandomState(3); nz=Image.fromarray((rs.rand(Hh,W//6+1)*255).astype(np.uint8)).resize((W,Hh),Image.NEAREST).filter(ImageFilter.GaussianBlur(1.2))
    nz=Image.fromarray(np.asarray(nz)).filter(ImageFilter.BoxBlur(0)); z=np.asarray(nz).astype(float)/255-0.5
    z=np.asarray(Image.fromarray(((z+0.5)*255).astype(np.uint8)).resize((W,Hh//8)).resize((W,Hh),Image.BILINEAR)).astype(float)/255-0.5  # 세로로 길게 늘인 결
    c=c*(1+TX*2*z[...,None])
a[m]=c[m]; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(sys.argv[4],quality=92); print("scalp tris",n,"color",col)
