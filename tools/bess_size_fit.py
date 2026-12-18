# ※ 표준 치수는 tools/body_size.py(2026-12-18 몸표준화). 이 도구가 내는 둘레는 재는 높이·방법이 달라 표준과 다를 수 있음 → 사용자에게 말하는 수치는 body_size.py 값, 표는 docs/body_sizes.md
# 베스 몸 둘레 맞추기(2026-12-17 사용자 "가슴 36 / 밑가슴 26 / 허리 22 / 엉덩이 34인치, 수정하고 배포").
# 한 번 돌려 chars/bess에 반영함 — 다시 돌리면 한 번 더 바뀌므로 그대로 돌리지 말 것(재는 데만 쓰려면 저장 폴더 인자 없이 실행: 지금 둘레를 출력).
# 방법: 게임 모델 3개+댄스 옷의 body·skin을 합쳐 높이별 단면 둘레(볼록 껍질)를 재고, 엉덩이·허리·밑가슴 높이 단면을 가로로 키우거나 줄이고(팔 빼고), 가슴만 따로 키움(bs). 몸·옷·뼈·법선을 같은 변형으로 옮김.
# python3 tools/bess_size_fit.py [저장 폴더]   (1단위≈10cm)
import json,sys,os,glob,numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','chars','bess')
FILES=['hero_game.json','longtee_game.json','suit_game.json']+['outfits/'+os.path.basename(p) for p in sorted(glob.glob(R+'/outfits/mh*.json'))]
def load_union():
  Ps=[];Is=[];n=0
  for f in FILES:
    for x in json.load(open(R+'/'+f))['meshes']:
      if x['name'] in('body','skin'):
        p=np.array(x['pos'],float).reshape(-1,3);Ps.append(p);Is.append(np.array(x['idx']).reshape(-1,3)+n);n+=len(p)
  return np.vstack(Ps),np.vstack(Is)
def hull(p):
  p=sorted(map(tuple,p));cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);lo=[];up=[]
  for x in p:
    while len(lo)>1 and cr(lo[-2],lo[-1],x)<=0: lo.pop()
    lo.append(x)
  for x in reversed(p):
    while len(up)>1 and cr(up[-2],up[-1],x)<=0: up.pop()
    up.append(x)
  return np.array(lo[:-1]+up[:-1])
def girth(P,I,y,xw=1.6):
  A=P[I];s=A[:,:,1]-y;pts=[]
  for i in range(3):
    j=(i+1)%3;m=s[:,i]*s[:,j]<0;u=(s[m,i]/(s[m,i]-s[m,j]))[:,None];pts.append(A[m,i]+(A[m,j]-A[m,i])*u)
  q=np.vstack(pts);q=q[np.abs(q[:,0])<xw][:,[0,2]]
  if len(q)<3:return 0,0
  v=hull(q);return np.sum(np.linalg.norm(v-np.roll(v,1,0),axis=1)),(q[:,1].min()+q[:,1].max())/2
def meas(P,I):
  g=lambda lo,hi,f:f([girth(P,I,y)[0] for y in np.arange(lo,hi,.05)])
  return dict(bust=g(4.1,4.46,max),under=g(3.55,3.66,np.mean),waist=g(2.6,3.2,min),hip=g(0.2,1.3,max))
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
P0,I0=load_union()
YS=np.arange(-1.5,5.6,.1);ZC=np.array([girth(P0,I0,y)[1] for y in YS])
def make_warp(k):
  KY=[-1.3,0.6,2.9,3.6,4.4,5.3];KV=[1,k['hip'],k['waist'],k['under'],k['bustr'],1]
  def warp(P):
    P=np.array(P,float);x,y,z=P[:,0].copy(),P[:,1].copy(),P[:,2].copy();ax=np.abs(x);sg=np.where(x>=0,1.,-1.)
    s=np.interp(y,KY,KV);msk=sm((2.3-ax)/.5)*sm((y+1.6)/.3);s=1+(s-1)*msk;zc=np.interp(y,YS,ZC)
    ax=ax*s;z=zc+(z-zc)*s
    # 가슴 따로 키우기(가슴 중심 둘레로 키움, 앞쪽 살만)
    w=np.exp(-((ax-.95)/.75)**2-((y-4.25)/.75)**2)*sm((z-.3)/.6);cx,cy,cz=.95,4.25,.8;b=k['bs']
    ax2=ax+(cx+(ax-cx)*b-ax)*w*sm(ax/.35);y2=y+((cy+(y-cy)*b)-y)*w;z2=z+((cz+(z-cz)*b)-z)*w
    return np.stack([sg*ax2,y2,z2],1)
  return warp
T=dict(bust=91.44,under=66.04,waist=55.88,hip=86.36)
print('지금',{a:round(v*10,1) for a,v in meas(P0,I0).items()})
k=dict(hip=.942,waist=1.028,under=1.016,bustr=1.02,bs=1.08)
for it in range(8):
  m=meas(make_warp(k)(P0),I0);print(it,{a:round(v*10,1) for a,v in m.items()},{a:round(v,3) for a,v in k.items()})
  k['hip']*=T['hip']/(m['hip']*10);k['waist']*=T['waist']/(m['waist']*10);k['under']*=T['under']/(m['under']*10);k['bustr']*=T['bust']/(m['bust']*10)
  pass
json.dump(k,open('/dev/null','w'))
if len(sys.argv)>1:
  W=make_warp(k);OUT=sys.argv[1]
  def normals(P,N):
    N=np.array(N,float).reshape(-1,3);e=1e-3;J=np.zeros((len(P),3,3))
    for c in range(3):
      d=np.zeros(3);d[c]=e;J[:,:,c]=(W(P+d)-W(P-d))/(2*e)
    M=np.linalg.inv(J).transpose(0,2,1);N2=np.einsum('nij,nj->ni',M,N);return (N2/(np.linalg.norm(N2,axis=1,keepdims=True)+1e-9)).round(3)
  for f in FILES:
    M=json.load(open(R+'/'+f))
    for m in M.get('meshes',[]):
      flat=not isinstance(m['pos'][0],list);P=np.array(m['pos'],float).reshape(-1,3)
      if m.get('n') and len(m['n'])==P.size:m['n']=normals(P,m['n']).ravel().tolist()
      Q=np.round(W(P),4);m['pos']=Q.ravel().tolist() if flat else Q.tolist()
    for b in M.get('bones',[]):b['head'],b['tail']=[np.round(W([v])[0],5).tolist() for v in (b['head'],b['tail'])]
    os.makedirs(os.path.dirname(OUT+'/'+f),exist_ok=True);json.dump(M,open(OUT+'/'+f,'w'),separators=(',',':'))
  print('저장',len(FILES))
