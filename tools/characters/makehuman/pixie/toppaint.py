# 몸 그림에 얇은 밀착 톱·반바지를 칠하기(가슴 모양 시안용): python3 -I toppaint.py <모델.json> <피부 그림> <결과 그림> <결과 모델.json> [톱 색 r,g,b]
# 옷 메시를 따로 만들지 않고 몸 그림(텍스처)에 색을 칠한다. 몸에 완전히 붙은 얇은 천처럼 보여 가슴 모양(mound.py 결과)이 그대로 읽힌다.
# MARK=1이면 가슴 꼭대기에 십자 표시.
# 톱: 옛 가슴 끝 높이 기준 아래 TB(0.85)~위 TT(0.85), 팔 제외. 반바지: 가랑이 아래 BB(0.35)~위 BT(1.35).
import sys,json,os,numpy as np
from PIL import Image,ImageFilter
E=lambda k,d: float(os.environ.get(k,d))
src,tin,tout,dst=sys.argv[1:5]; col=np.array([float(v) for v in (sys.argv[5] if len(sys.argv)>5 else '236,238,246').split(',')])
M=json.load(open(src)); bd=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd['pos'],float).reshape(-1,3); UV=np.array(bd['uv'],float).reshape(-1,2); I=np.array(bd['idx']).reshape(-1,3)
names=[b['name'] for b in M['bones']]; arm=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','neck','head')) for n in names])
si=np.array(bd['skinIndex']).reshape(-1,4); sw=np.array(bd['skinWeight'],float).reshape(-1,4); aw=(arm[si]*sw).sum(1)/np.maximum(sw.sum(1),1e-9)
B={b['name']:b['head'] for b in M['bones']}; ya=float(os.environ.get('YA',B['spine_03'][1]+0.97))
c=P[(np.abs(P[:,0])<0.05)&(P[:,1]<1.5)&(P[:,1]>-1)]; yc=c[:,1].min()
y=P[:,1]; near=((y>ya-E('TB',.85)-.5)&(y<ya+E('TT',.85)+.5))|((y>yc-E('BB',.35)-.5)&(y<yc+E('BT',1.35)+.5))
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
mask=(((YM>ya-E('TB',.85))&(YM<ya+E('TT',.85))&(AM<0.35))|((YM>yc-E('BB',.35))&(YM<yc+E('BT',1.35))&(AM<0.5)))*1.0
m=(mask>0.5)[...,None]*1.0
A=A*(1-m)+col*m
if E('MARK',0):   # 가슴 꼭대기(가장 앞으로 나온 점) 자리에 십자 표시. 끝이 어디에 있고 어디를 향하는지 읽기 위한 것
    for s in (1,-1):
        ch=np.nonzero((aw<0.05)&(np.abs(y-ya)<1.0)&(s*P[:,0]>0.2)&(s*P[:,0]<1.3))[0]; ap=P[ch[P[ch,2].argmax()]]
        dx=np.abs(XM-ap[0]); dy=np.abs(YM-ap[1]); L,Wd=E('MARKL',.08),E('MARKW',.012)
        k=(((dx<Wd)&(dy<L))|((dy<Wd)&(dx<L)))&(ZM>ap[2]-0.2); A[k]=(70,70,90)
Image.fromarray(np.clip(A,0,255).astype(np.uint8)).save(tout,quality=93)
bd['tex']=os.path.basename(tout); json.dump(M,open(dst,'w')); print('toppaint pixels',int((mask>0.5).sum()),'ya %.2f yc %.2f'%(ya,yc))
