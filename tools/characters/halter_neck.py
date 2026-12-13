# 홀터 목끈 잇기(2026-12-14 비키니 안어색개선). 홀터 비키니(room1009/outfits/halter.json)의 목끈은 몸 면을 앞에서 본 모양으로 오려 만든 것이라
# 앞 끈은 목 옆에서 끝나고 목 뒤에는 따로 떨어진 짧은 조각만 있었다(목 옆을 도는 부분이 없음) → 앞 끈 끝에서 목 옆을 돌아 목 뒤 조각까지 띠를 만들어 잇는다.
# 길은 몸 면 위에서 가장 짧은 길(팽팽한 끈): 점을 이웃 평균으로 당기고 몸 면에 다시 붙이기를 되풀이.
# python3 -I tools/characters/halter_neck.py <천 json> <몸 json(room1009/outfits/base.json)> <저장 json>   (다시 돌려도 됨: 전에 만든 띠는 지우고 새로 만듦)
import sys,json,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from surf import Surf,taut,strip,wsmooth
A=lambda v,c:np.array(v,float).reshape(-1,c)
E=lambda k,d:float(os.environ.get(k,d))
C=json.load(open(sys.argv[1]));c=C['meshes'][0];B=[m for m in json.load(open(sys.argv[2]))['meshes'] if m['name']=='body'][0]
n0=c.get('neck0');   # 전에 만든 띠의 시작 점 번호
P=A(c['pos'],3);U=A(c['uv'],2);I=np.array(c['idx'],int).reshape(-1,3);N=A(c['n'],3);SI=np.array(c['skinIndex'],int).reshape(-1,4);SW=A(c['skinWeight'],4);COL=np.array(c['col'],float) if 'col' in c else None
if COL is not None:COL=COL.reshape(len(P),-1)
if n0 is not None:
    P,U,N,SI,SW=P[:n0],U[:n0],N[:n0],SI[:n0],SW[:n0];I=I[(I<n0).all(1)]
    if COL is not None:COL=COL[:n0]
BP,BI=A(B['pos'],3),np.array(B['idx'],int).reshape(-1,3);BSI=np.array(B['skinIndex'],int).reshape(-1,4);BSW=A(B['skinWeight'],4);S=Surf(BP,BI)
HW,OFF,NS=E('HW',0.045),E('OFF',0.03),int(E('NS',60))   # 띠 반폭(원래 끈 폭과 같게), 몸에서 띄움, 길 점 수
YCUT=E('YCUT',5.0)   # 앞 끈은 컵 꼭대기 바로 위인 이 높이까지만 남기고 그 위는 새 띠로 바꿈(원래 끈은 목 앞쪽을 향해 가다 끝나서, 중간에 이어 붙이면 꺾이고 폭이 달라 턱이 짐)
if n0 is None:   # 처음: 목 뒤 조각과 앞 끈 윗부분을 지움
    kill=((P[:,1]>5.9)&(P[:,2]<-0.25))|((P[:,1]>YCUT+0.03)&(P[:,2]>0.2));keep=~kill;I=I[keep[I].all(1)];re=np.cumsum(keep)-1;I=re[I]
    P,U,N,SI,SW=P[keep],U[keep],N[keep],SI[keep],SW[keep]
    if COL is not None:COL=COL[keep]
front=(P[:,1]>YCUT-0.2)&(P[:,2]>0.2)&(np.arange(len(P))<(n0 if n0 is not None else len(P)))
cen=lambda q,lo,hi:q[(q[:,1]>=lo)&(q[:,1]<hi)].mean(0)
F={s:cen(P[front&(P[:,0]*s>0)],YCUT-0.03,YCUT+0.05) for s in (-1,1)}   # 남긴 컵 꼭대기 끝의 가운데(끈이 시작하는 자리)
a,e=F[-1],F[1]
via=np.array([a,[-E('CRX',0.52),E('CRY',6.3),0.0],[0,E('BKY',6.15),-0.27],[E('CRX',0.52),E('CRY',6.3),0.0],e])   # 처음 길: 목 옆 어깨 고랑 → 목 뒤 가운데 → 반대쪽
dv=np.r_[0,np.cumsum(np.linalg.norm(np.diff(via,axis=0),axis=1))];t=np.linspace(0,dv[-1],NS+2)[1:-1]
mid=np.stack([np.interp(t,dv,via[:,k]) for k in range(3)],1)
path=np.vstack([a,mid,e]);fix=np.zeros(len(path),bool);fix[0]=fix[-1]=True
path=taut(S,path,fix,OFF,int(E('IT',3000)))
u=lambda v:v/np.linalg.norm(v);IN=E('IN',0.14)   # 두 끝은 끈 방향 그대로 컵 속으로 IN만큼 더 들어가 겹침(이음 자리에 턱이 지지 않게)
path=np.vstack([path[0]-u(path[3]-path[0])*IN,path,path[-1]-u(path[-4]-path[-1])*IN])
V,VN,T,bf,bb,L=strip(S,path,HW,OFF,taper=0);m=len(V)//2;base=len(P);new=[];tris=(T+base).tolist()
W=np.zeros((m,int(BSI.max())+1))
for i in range(m):
    for k in range(3):
        v=BI[bf[i],k];np.add.at(W[i],BSI[v],BSW[v]*bb[i,k])
W=wsmooth(W)
for i in range(m):
    top=np.argsort(-W[i])[:4];ww=W[i][top]/W[i][top].sum()
    for j in (0,1):new.append((V[2*i+j],VN[2*i+j],top,ww))
cl=.5*(V[0::2]+V[1::2]);print('목끈 길이 %.2f 점 %d 가장 바깥 |x| %.2f 가장 높은 y %.2f 목 뒤 가운데 y %.2f'%(L,m,np.abs(cl[:,0]).max(),cl[:,1].max(),cl[m//2,1]))
k0=len(P);uv0=U[np.argmax(front)];NP=np.array([x[0] for x in new])
c['pos']=np.vstack([P,NP]).round(4).tolist();c['uv']=np.vstack([U,np.tile(uv0,(len(new),1))]).round(4).tolist()
c['n']=np.vstack([N,np.array([x[1] for x in new])]).round(3).ravel().tolist();c['idx']=np.vstack([I,np.array(tris,int)]).ravel().tolist()
c['skinIndex']=np.vstack([SI,np.array([x[2] for x in new])]).ravel().tolist();c['skinWeight']=np.vstack([SW,np.array([x[3] for x in new])]).round(3).ravel().tolist()
if COL is not None:c['col']=np.vstack([COL,np.tile(np.median(COL,0),(len(new),1))]).round(3).ravel().tolist()
c['neck0']=k0;json.dump(C,open(sys.argv[3],'w'),separators=(',',':'));print('ok 새 점',len(new),'삼각형',len(tris))
