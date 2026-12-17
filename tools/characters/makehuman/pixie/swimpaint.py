# 몸 그림에 흰 수영복을 칠하기(옷 없애는 마법 뒤에 남는 모습 시안용, 요정10, 2026-12-11): STYLE=<bikini|band|onepiece> python3 -I swimpaint.py <모델.json> <피부 그림> <결과 그림> <결과 모델.json> [색 r,g,b]
# toppaint.py와 같은 방식(옷 메시 없이 몸 그림에 칠함). mannequin → mound 뒤에 쓴다. 가슴 꼭대기는 모델에서 찾는다.
#   bikini: 삼각 컵(가운데 세로 컵 선 포함) + 밑가슴 끈 + 목 끈 + 삼각 팬티 / band: 띠 톱 + 반바지 / onepiece: 원피스 수영복(어깨 끈)
import sys,json,os,numpy as np
from PIL import Image,ImageFilter
E=lambda k,d: float(os.environ.get(k,d))
src,tin,tout,dst=sys.argv[1:5]; col=np.array([float(v) for v in (sys.argv[5] if len(sys.argv)>5 else '244,245,250').split(',')])
M=json.load(open(src)); bd=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd['pos'],float).reshape(-1,3); UV=np.array(bd['uv'],float).reshape(-1,2); I=np.array(bd['idx']).reshape(-1,3)
names=[b['name'] for b in M['bones']]; arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
si=np.array(bd['skinIndex']).reshape(-1,4); sw=np.array(bd['skinWeight'],float).reshape(-1,4); aw=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
B={b['name']:b['head'] for b in M['bones']}; ya=float(os.environ.get('YA',B['spine_03'][1]+0.97))
c=P[(np.abs(P[:,0])<0.05)&(P[:,1]<1.5)&(P[:,1]>-1)]; yc=c[:,1].min()
y=P[:,1]; near=((y>ya-4.6)&(y<ya+2.4))|((y>yc-E('BB',.35)-.5)&(y<yc+E('BT',1.35)+.5))
im=Image.open(tin).convert('RGB'); W,H=im.size; A=np.asarray(im).astype(float); YM=np.full((H,W),1e9); AM=np.ones((H,W)); XM=np.full((H,W),1e9); ZM=np.full((H,W),-1e9); px=np.stack([UV[:,0]*W,(1-UV[:,1])*H],1)
for t in I:      # 그림의 점마다 몸 높이 y와 팔 무게를 채워 넣는다(가장자리가 매끈해짐)
    if not near[t].any(): continue
    q=px[t]; x0,x1=int(np.floor(q[:,0].min())),int(np.ceil(q[:,0].max())); y0,y1=int(np.floor(q[:,1].min())),int(np.ceil(q[:,1].max()))
    d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
    if abs(d)<1e-9 or x1-x0>W/4 or y1-y0>H/4: continue
    gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
    a=((q[1,1]-q[2,1])*(gx-q[2,0])+(q[2,0]-q[1,0])*(gy-q[2,1]))/d; b=((q[2,1]-q[0,1])*(gx-q[2,0])+(q[0,0]-q[2,0])*(gy-q[2,1]))/d; g=1-a-b
    ok=(a>=-0.1)&(b>=-0.1)&(g>=-0.1); iy,ix=np.clip(gy.astype(int),0,H-1)[ok],np.clip(gx.astype(int),0,W-1)[ok]
    YM[iy,ix]=(a*y[t[0]]+b*y[t[1]]+g*y[t[2]])[ok]; AM[iy,ix]=(a*aw[t[0]]+b*aw[t[1]]+g*aw[t[2]])[ok]; XM[iy,ix]=(a*P[t[0],0]+b*P[t[1],0]+g*P[t[2],0])[ok]; ZM[iy,ix]=(a*P[t[0],2]+b*P[t[1],2]+g*P[t[2],2])[ok]
st=os.environ.get('STYLE','bikini'); ax=abs(XM); front=ZM>E('ZF',.35); body=AM<0.35
ch=np.nonzero((aw<0.05)&(np.abs(y-ya)<1.0)&(P[:,0]>0.2)&(P[:,0]<1.3))[0]; ap=P[ch[P[ch,2].argmax()]]; AX,AY=ap[0],ap[1]; ys=B['upperarm_l'][1]
leg=YM>yc-0.12+E('CUT',.85)*np.maximum(ax-0.15,0)      # 다리 파임 선
def seg(x0,y0,x1,y1,w):   # 선분까지 거리 < w
    t=np.clip(((ax-x0)*(x1-x0)+(YM-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); return np.hypot(ax-x0-t*(x1-x0),YM-y0-t*(y1-y0))<w
line=np.zeros_like(YM,bool)
if st=='bikini':
    T,Ii,O=(AX+.04,AY+E('CT',.8)),(.05,AY-E('CB',.62)),(E('CO',1.3),AY-E('CB',.62)+.07)
    sgn=lambda a,b: (ax-b[0])*(a[1]-b[1])-(a[0]-b[0])*(YM-b[1])
    d1,d2,d3=sgn(T,Ii),sgn(Ii,O),sgn(O,T); cup=front&body&~(((d1<0)|(d2<0)|(d3<0))&((d1>0)|(d2>0)|(d3>0)))
    band=body&(np.abs(YM-(AY-E('CB',.62)))<0.05)
    strap=front&(AM<0.6)&seg(T[0],T[1],E('NX',.42),ys+0.75,0.035)
    mask=cup|band|strap|((YM<yc+E('BT',1.0))&leg&(AM<0.5))
    line=cup&(seg(AX,AY,AX,AY-E('CB',.62),0.012)|seg(*T,*Ii,0.02)|seg(*T,*O,0.02))
elif st=='band':
    mask=((YM>AY-E('TB',.7))&(YM<AY+E('TT',.55))&body)|((YM>yc-.35)&(YM<yc+1.35)&(AM<0.5))
else:
    top=np.where(front,AY+E('NT',.7)-0.5*np.clip(1-ax/0.6,0,1)**2,AY+E('NBK',.1))
    mask=(leg&(YM<top)&body)|((YM>=top)&(YM<ys+0.5)&(ax>E('SX',.55))&(ax<E('SX',.55)+.2)&(AM<0.6)&(YM>yc))
m=mask[...,None]*1.0; A=A*(1-m)+col*m; A[line]=col*0.86
Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(tout,quality=93)
bd['tex']=os.path.basename(tout); json.dump(M,open(dst,'w')); print('swimpaint',st,'pixels',int(mask.sum()),'apex %.2f %.2f ys %.2f yc %.2f'%(AX,AY,ys,yc))
