# 메이 태닝(2026-12-18 메이5, 사용자 선택): 세기 C(.75), 짧은 반팔·반바지 자국(소매 위팔 27%·바지 Y -0.4, 그라데이션), 얼굴은 팔과 같음, 옷 입는 곳은 하얗게(+18% 밝게).
# 2026-12-18 메이10 사용자 B 선택: 흰 부분 덜 하얗게, 더 짧은 반팔·반바지 자국. uni/bodybare_<pony|up1|up2>.jpg는 머리 부분(옛 그림과 다른 곳)만 두고 나머지를 새 몸 그림으로 바꿔 맞춤
# python3 tools/may_tan.py <저장소> <안 씀> <원래 몸 그림> <저장할 그림>  (원래 그림은 태닝 전 것을 써야 함: git show 0.5xx 이전 chars/mayparker/bodybare.jpg)
import json,sys,numpy as np
from PIL import Image,ImageFilter
R,O=sys.argv[1],sys.argv[2]
d=json.load(open(R+'/chars/mayparker/maybare_game.json'));BN={b['name']:b for b in d['bones']};B=[b['name'] for b in d['bones']]
m=[x for x in d['meshes'] if x['name']=='body'][0]
P3=np.array(m['pos']);X,Y,Z=P3.T;SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight']).reshape(-1,4)
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def W(pref):
  ids=[i for i,n in enumerate(B) if n.startswith(pref)];return np.clip(sum(np.where(np.isin(SI[:,j],ids),SW[:,j],0) for j in range(4)),0,1)
armw=W(('upperarm','lowerarm','hand','index','middle','pinky','ring','thumb'));legw=W(('thigh','calf','foot','ball'))
q=np.zeros(len(P3))
for s in 'lr':
  h=np.array(BN['upperarm_'+s]['head']);e=np.array(BN['lowerarm_'+s]['head']);u=e-h;L=np.linalg.norm(u);u/=L
  side=(X>0) if s=='l' else (X<0);q=np.where(side,((P3-h)@u)/L,q)
face=sm((Y-6.2)/0.45)
def mk(sq,ly):
  return lambda: np.maximum.reduce([face,sm((q-sq)/.2)*np.clip(armw*1.5,0,1),sm((ly-Y)/0.35)])
C0=mk(.12,0.4)   # 메이10 B: 더 짧은 반팔(.27→.12)·반바지(Y -0.4→0.4)
FACE=sm((Y-6.25)/0.5)
UV=np.array(m['uv']);I=np.array(m['idx']).reshape(-1,3);N=1024;P=UV*[N,N];P[:,1]=N-P[:,1]
tex=np.array(Image.open(sys.argv[3]).convert('RGB')).astype(float)
WH=.05;Wt=tex+(255-tex)*WH;g=Wt.mean(2,keepdims=True);Wt=Wt*(1-WH*.83)+g*WH*.83   # 메이10 B: 흰 부분 덜 하얗게(.18→.05)
mul=1-(1-np.array([.93,.85,.76]))*.75
def rast(t):
  M=np.zeros((N,N))
  for tri in I:
    p=P[tri];x0,y0=np.floor(p.min(0)).astype(int);x1,y1=np.ceil(p.max(0)).astype(int)
    xs,ys=np.meshgrid(np.arange(max(x0,0),min(x1+1,N)),np.arange(max(y0,0),min(y1+1,N)))
    if xs.size==0:continue
    a,b,c=p;den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
    if abs(den)<1e-9:continue
    l1=((b[1]-c[1])*(xs+.5-c[0])+(c[0]-b[0])*(ys+.5-c[1]))/den;l2=((c[1]-a[1])*(xs+.5-c[0])+(a[0]-c[0])*(ys+.5-c[1]))/den;l3=1-l1-l2
    kk=(l1>=-.03)&(l2>=-.03)&(l3>=-.03);v=l1*t[tri[0]]+l2*t[tri[1]]+l3*t[tri[2]];M[ys[kk],xs[kk]]=v[kk]
  return np.array(Image.fromarray((np.clip(M,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)))/255.
M=rast(np.clip(C0(),0,1));F=rast(FACE)
base=Wt*(1-M[...,None])+tex*mul*M[...,None]
for k,f in [('A',0)]:
  ex=1-(1-np.array([.90,.83,.76]))*f
  out=base*(1-F[...,None]*(1-ex))
  Image.fromarray(np.clip(out,0,255).astype('uint8')).save(sys.argv[4],quality=93);print(k)
