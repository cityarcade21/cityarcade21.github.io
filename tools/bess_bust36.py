# ※ 표준 치수는 tools/body_size.py(2026-12-18 몸표준화). 이 도구가 내는 둘레는 재는 높이·방법이 달라 표준과 다를 수 있음 → 사용자에게 말하는 수치는 body_size.py 값, 표는 docs/body_sizes.md
# 베스 가슴 36.2인치 '모은 물방울'을 게임 모델에 넣기(2026-12-17 사용자 선택, 가슴 스킬 3이 모양을 정하고 어려운 일 32가 반영).
# 한 번 돌려 chars/bess에 반영함 — 다시 돌리지 말 것(파일에 BUST36 표시가 있으면 건너뜀). 인자 없이 돌리면 재기만 함.
# 방법: 가슴 스킬 3의 네 단계(bess_bust_fit TB=36.17 → bess38/upper 1.0 .03 → lift .06 → gather .25)를, 맨몸 skin(outfits/mh138.json)에서
#   꼭지 자리·앞 윤곽을 단계마다 한 번만 재서 고정하고 하나의 변형 W로 묶음 → 게임 모델 3개와 댄스 옷의 몸(body·skin)·뼈에 W를 적용.
#   옷은 Wc(모으기만 다름: 옆으로 끌지 않고 살 앞면 높이가 달라진 만큼 앞으로), 정장은 셔츠가 재킷을 뚫지 않게 layer로 손봄. scipy 필요.
# python3 tools/bess_bust36.py [저장 폴더(예: chars/bess)]
import json,sys,os,io,runpy,contextlib,numpy as np
H=os.path.dirname(os.path.abspath(__file__));OUT=sys.argv[1] if len(sys.argv)>1 else None;sys.argv=sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(H+'/bess_size_fit.py')
R,FILES,meas,make_warp,P0,I0,sm=[g[a] for a in('R','FILES','meas','make_warp','P0','I0','sm')]
TB=36.17;k=dict(hip=1,waist=1,under=1,bustr=1,bs=1.0)
for it in range(8):
  m=meas(make_warp(k)(P0),I0);k['under']*=26*2.54/(m['under']*10);k['bs']*=(TB*2.54/(m['bust']*10))**2
W1=make_warp(k)
SK=[x for x in json.load(open(R+'/outfits/mh138.json'))['meshes'] if x['name']=='skin'][0]
S0=np.array(SK['pos'],float).reshape(-1,3);SI=np.array(SK['idx']).reshape(-1,3)
def tip(P):
  B=P[(P[:,0]>.3)&(P[:,0]<1.8)&(P[:,1]>3.2)&(P[:,1]<5.4)];return B[np.argmax(B[:,2])]
def mk_upper(P,s,fl):
  t=tip(P);C=P[(np.abs(P[:,0]-t[0])<.12)&(P[:,2]>0)];ys=np.arange(3.0,5.8,.05)
  Z=np.array([C[np.abs(C[:,1]-y)<.04][:,2].max() if (np.abs(C[:,1]-y)<.04).any() else np.nan for y in ys]);ok=~np.isnan(Z);Z=np.interp(ys,ys[ok],Z[ok]);zw=np.interp(ys,[ys[0],ys[-1]],[Z[0],Z[-1]])
  on=np.where(Z-zw>.08)[0];top=ys[on.max()];bot=ys[on.min()]
  def f(Q,cloth=False):
    Q=Q.copy();ax=np.abs(Q[:,0]);y=Q[:,1];z=Q[:,2]
    Zc=np.interp(y,ys,Z);Zw=np.interp(y,ys,zw);ex=Zc-Zw
    r=np.clip((z-Zw)/np.maximum(ex,1e-3),0,1.2);lat=np.exp(-((ax-t[0])/.75)**2)*sm((z-Zw)/.15)
    Zs=np.interp(y,[t[1],top],[t[2],np.interp(top,ys,Z)]);up=(y>t[1])&(y<top);gg=sm((y-t[1])/.3)*sm((top-y)/.5)
    rr=(z-Zw)/np.maximum(ex,1e-3);zn=Zw+r*(Zs-Zw)+(np.maximum(rr-1.2,0)*ex if cloth else 0)   # 옷: 살보다 한참 앞(r>1.2)에 있는 겹은 간격을 지킴(원래 식은 한 자리로 눌림)
    z2=np.where(up,z+(zn-z)*s*gg*lat,z)
    lo=(y<t[1])&(y>bot);u=(t[1]-y)/(t[1]-bot);z2=np.where(lo,z2+np.sin(np.pi*np.clip(u,0,1))**1.5*fl*sm(r)*lat,z2)
    Q[:,2]=z2;return Q
  return f
def lift(Q,L=.06):
  Q=Q.copy();ax=np.abs(Q[:,0]);Q[:,1]+=L*np.exp(-((ax-.95)/.7)**2-((Q[:,1]-4.15)/.7)**2)*sm((Q[:,2]-.5)/.6);return Q
def mk_gather(P,D):
  t=tip(P)
  def f(Q):
    Q=Q.copy();ax=np.abs(Q[:,0]);sg=np.where(Q[:,0]>=0,1.,-1.)
    mv=D*sm((t[0]-ax)/t[0])*np.exp(-((Q[:,1]-t[1])/.55)**2)*sm((Q[:,2]-.4)/.5)*sm(ax/.25);Q[:,0]=sg*(ax-mv);return Q
  return f
r4=lambda P:np.round(P,4)   # 가슴 스킬 3은 단계마다 파일로 저장(소수 4자리)한 뒤 쟀음 — 같은 값이 나오게 똑같이 반올림
S1=r4(W1(S0));UP=mk_upper(S1,1.0,.03);S3=r4(lift(r4(UP(S1))));GA=mk_gather(S3,.25)
W=lambda P:GA(lift(UP(W1(np.array(P,float).reshape(-1,3)))))
# 옷은 모으기(gather)를 그대로 넣으면 무늬·깃이 가운데로 쏠림(공주 드레스 흰 앞판, 정장 V 깃) → 옆으로는 옮기지 않고, 살 앞면 높이가 달라진 만큼만 앞으로 밂
def front(P,I):   # 살 앞면 높이판 h[y칸,|x|칸]
  T=P[I];T=T[(np.abs(T[:,:,0]).min(1)<1.7)&(T[:,:,1].max(1)>2.9)&(T[:,:,1].min(1)<5.7)&(T[:,:,2].max(1)>0)];n=8
  bc=np.array([(i/n,j/n,1-i/n-j/n) for i in range(n+1) for j in range(n+1-i)]);q=np.einsum('kc,tcd->tkd',bc,T).reshape(-1,3)
  h=np.full((len(GY),len(GX)),-9.);ix=np.rint(np.abs(q[:,0])/GS).astype(int);iy=np.rint((q[:,1]-GY[0])/GS).astype(int);ok=(ix<len(GX))&(iy>=0)&(iy<len(GY));np.maximum.at(h,(iy[ok],ix[ok]),q[ok,2])
  for r in h:
    m=r>-9;r[~m]=np.interp(GX[~m],GX[m],r[m]) if m.any() else 0
  return h
GS=.02;GX=np.arange(0,1.7,GS);GY=np.arange(3.0,5.6,GS);H3=front(S3,SI);tg=tip(S3)
MV=.25*sm((tg[0]-GX[None,:])/tg[0])*np.exp(-((GY[:,None]-tg[1])/.55)**2)*sm((H3-.4)/.5)*sm(GX[None,:]/.25)
DZ=np.array([np.interp(GX,np.maximum.accumulate(GX-MV[j]),H3[j])-H3[j] for j in range(len(GY))]).clip(0)
from scipy.ndimage import gaussian_filter,maximum_filter,map_coordinates
DZ=gaussian_filter(maximum_filter(DZ,9),6);look=lambda G,Q:map_coordinates(G,[(Q[:,1]-GY[0])/GS,np.abs(Q[:,0])/GS],order=1,mode='nearest')   # 넓혀서 부드럽게(뾰족하면 면이 큰 재킷과 촘촘한 셔츠가 서로 다르게 꺾여 셔츠가 뚫고 나옴)
def GAc(Q):
  Q=Q.copy();Q[:,2]+=look(DZ,Q)*sm((Q[:,2]-look(H3,Q)+.3)/.2);return Q
Wc=lambda P:GAc(lift(UP(W1(np.array(P,float).reshape(-1,3)),True)))
print('옷 올림 가장 큰 곳 %.1fcm'%(DZ.max()*10))
inch=lambda P:{a:round(float(v)*10/2.54,1) for a,v in meas(P,SI).items()}
print('맨몸 전',inch(S0));S4=W(S0);print('맨몸 뒤',inch(S4),'꼭지 사이 %.1fcm'%(tip(S4)[0]*20),'가장 크게 옮긴 점 %.1fcm'%(np.abs(S4-S0).max()*10))
def surfz(P,I,q):   # q의 (x,y) 자리에서 메시 앞면 z(덮는 세모가 없으면 nan)
  T=P[I];T=T[T[:,:,2].min(1)>0];a,b,c=T[:,0],T[:,1],T[:,2];out=np.full(len(q),np.nan)
  d=(b[:,1]-c[:,1])*(a[:,0]-c[:,0])+(c[:,0]-b[:,0])*(a[:,1]-c[:,1]);ok=np.abs(d)>1e-9;a,b,c,d=a[ok],b[ok],c[ok],d[ok]
  for i,(x,y) in enumerate(q[:,:2]):
    u=((b[:,1]-c[:,1])*(x-c[:,0])+(c[:,0]-b[:,0])*(y-c[:,1]))/d;v=((c[:,1]-a[:,1])*(x-c[:,0])+(a[:,0]-c[:,0])*(y-c[:,1]))/d;w=1-u-v;m=(u>=0)&(v>=0)&(w>=0)
    if m.any():out[i]=(u[m]*a[m,2]+v[m]*b[m,2]+w[m]*c[m,2]).max()
  return out
def layer(Pin,Iin,Pout,Iout,eps=.03,n=5):   # 겹옷(안: 셔츠, 밖: 재킷) — 가슴 둘레에서 안 옷이 밖 옷보다 eps만큼 뒤에 있게. 꼭짓점만 보면 놓쳐서(면 크기가 달라 면 안쪽에서 뚫음) 안 옷 세모 안쪽 점들까지 봄
  bc=np.array([(i/n,j/n,1-i/n-j/n) for i in range(n+1) for j in range(n+1-i)]);tot=0
  for it in range(6):
    T=Pin[Iin];k=np.where((np.abs(T[:,:,0]).min(1)<1.7)&(T[:,:,1].max(1)>3.2)&(T[:,:,1].min(1)<5.4)&(T[:,:,2].min(1)>.3))[0]
    q=np.einsum('kc,tcd->tkd',bc,T[k]);z=surfz(Pout,Iout,q.reshape(-1,3)).reshape(len(k),-1);over=np.nan_to_num(q[:,:,2]-(z-eps),nan=-1).max(1);m=over>0
    if not m.any():break
    push=np.zeros(len(Pin));np.maximum.at(push,Iin[k[m]].ravel(),np.repeat(over[m],3));Pin[:,2]-=push;tot+=int(m.sum())
  return tot
LAYER={'suit_game.json':('sshirt','jacket')}
if OUT:
  def normals(P,N,W):
    N=np.array(N,float).reshape(-1,3);e=1e-3;J=np.zeros((len(P),3,3))
    for c in range(3):
      d=np.zeros(3);d[c]=e;J[:,:,c]=(W(P+d)-W(P-d))/(2*e)
    M=np.linalg.inv(J).transpose(0,2,1);N2=np.einsum('nij,nj->ni',M,N);return (N2/(np.linalg.norm(N2,axis=1,keepdims=True)+1e-9)).round(3)
  n=0
  for f in FILES:
    M=json.load(open(R+'/'+f))
    if M.get('BUST36'):print('건너뜀',f);continue
    for m in M.get('meshes',[]):
      flat=not isinstance(m['pos'][0],list);P=np.array(m['pos'],float).reshape(-1,3)
      Wm=W if m['name'] in('body','skin') else Wc
      if m.get('n') and len(m['n'])==P.size:m['n']=normals(P,m['n'],Wm).ravel().tolist()
      Q=np.round(Wm(P),4);m['pos']=Q.ravel().tolist() if flat else Q.tolist()
    if f in LAYER:
      i,o=[[m for m in M['meshes'] if m['name']==n][0] for n in LAYER[f]];Pi,Po=[np.array(m['pos'],float).reshape(-1,3) for m in(i,o)]
      print('겹옷 손본 점',layer(Pi,np.array(i['idx']).reshape(-1,3),Po,np.array(o['idx']).reshape(-1,3)));i['pos']=np.round(Pi,4).tolist();o['pos']=np.round(Po,4).tolist()
    for b in M.get('bones',[]):b['head'],b['tail']=[np.round(W([v])[0],5).tolist() for v in (b['head'],b['tail'])]
    M['BUST36']=1;os.makedirs(os.path.dirname(OUT+'/'+f),exist_ok=True);json.dump(M,open(OUT+'/'+f,'w'),separators=(',',':'));n+=1
  print('저장',n)
