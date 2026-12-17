# 미도리 옷 울퉁불퉁 고치기(2026-12-17 어려운 일 25, 사용자 "전반적으로 너무 깨짐"):
# 케이 옷을 미도리 몸에 옮길 때(tools/fit_other.py) 점마다 따로 옮겨져 옷에 잔물결이 생김 → 춤추면 커져 깨져 보임.
# 방법: 옷 조각마다 (미도리 옷 점 - 케이 옷 점) = 옮긴 양을 옷 표면 이웃끼리 고르게 펴고(같은 자리 점은 한 점으로), 케이 옷에 다시 더함.
#   큰 모양(키·가슴·목 늘림 등 이미 들어간 것)은 그대로 남고 잔물결만 없어짐. 그 뒤 살을 뚫는 곳만 살 바깥 MIN으로(밀어낸 양도 고름).
# python3 tools/midori_cloth_smooth.py <바탕 모델(살)> <미도리 옷.json> …   (그 자리에서 고침, 케이 옷 chars/kay/outfits/<모양>.json과 점 순서가 같아야 함)
#   다시 돌려도 됨(케이 옷에서 새로 계산하지 않고 지금 옷의 옮긴 양을 다시 고르므로 조금 더 매끈해질 뿐). 환경값 IT(고르기 횟수 60) MIN(.05)
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
IT=int(os.environ.get('IT',60));MIN=float(os.environ.get('MIN',.05))
B=json.load(open(sys.argv[1]));body=next(m for m in B['meshes'] if m['name']=='body')
def vn(P,F):
  N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
  for k in range(3):np.add.at(N,F[:,k],fn)
  return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
for f in sys.argv[2:]:
  O=json.load(open(f));shape=O.get('shape')
  # 케이 원본 조각 찾기: 조각 이름·점 수가 같은 것(댄스 옷 chars/kay/outfits, Room1009 옷 room1009/outfits, 티·반바지는 hero_game.json)
  import glob
  src=[f'chars/kay/outfits/{shape}.json',f'room1009/outfits/{shape}.json','chars/kay/hero_game.json']+sorted(glob.glob('chars/kay/outfits/*.json'))
  KO={}
  for c in src:
    if not os.path.exists(c) or c.endswith('list.json'):continue
    try:ms=json.load(open(c)).get('meshes',[])
    except Exception:continue
    for km in ms:
      for m in O['meshes']:
        if m['name']==km['name'] and len(m['pos'])==len(km['pos']) and m['name'] not in KO:KO[m['name']]=km
  SP=[np.array(body['pos'])];SF=[np.array(body['idx']).reshape(-1,3)]
  sk=next((m for m in O['meshes'] if m['name']=='skin'),None)
  if sk and sk['idx']:SP.append(np.array(sk['pos']));SF.append(np.array(sk['idx']).reshape(-1,3))
  SN=np.concatenate([vn(p,q) for p,q in zip(SP,SF)]);SPc=np.concatenate(SP);st=cKDTree(SPc)
  for m in O['meshes']:
    if m['name'] in('skin','heels') or m['name'] not in KO:continue
    K=np.array(KO[m['name']]['pos']);P=np.array(m['pos']);F=np.array(m['idx']).reshape(-1,3)
    if K.shape!=P.shape:print(f,m['name'],'점 수 다름, 건너뜀');continue
    _,g=np.unique(np.round(K,4),axis=0,return_inverse=True);g=g.ravel();ng=g.max()+1   # 같은 자리 점 묶기(그림 이음매)
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E=np.unique(np.sort(g[E],1),axis=0);E=E[E[:,0]!=E[:,1]]
    deg=np.bincount(E.ravel(),minlength=ng).astype(float)
    cnt=np.bincount(g,minlength=ng).astype(float);D=np.zeros((ng,3));np.add.at(D,g,P-K);D/=cnt[:,None]
    ec={};
    for a,b in E:ec[(a,b)]=ec.get((a,b),0)+1
    edge=np.zeros(ng,bool)   # 열린 가장자리(소매 끝·밑단·목)는 덜 움직이지 않게 같이 고르되, 이웃이 없는 점은 그대로
    for _ in range(IT):
      S=np.zeros_like(D);np.add.at(S,E[:,0],D[E[:,1]]);np.add.at(S,E[:,1],D[E[:,0]])
      D=np.where(deg[:,None]>0,0.5*D+0.5*S/np.maximum(deg,1)[:,None],D)
    Q=K+D[g]
    # 살 뚫는 곳 밀어내기(밀어낸 양도 고름)
    d,j=st.query(Q);h=((Q-SPc[j])*SN[j]).sum(1);push=np.where((h<MIN)&(d<.6),MIN-h,0.)
    pg=np.zeros(ng);np.maximum.at(pg,g,push)
    for _ in range(8):
      S=np.zeros(ng);np.add.at(S,E[:,0],pg[E[:,1]]);np.add.at(S,E[:,1],pg[E[:,0]]);pg=np.maximum(pg,0.5*pg+0.5*S/np.maximum(deg,1))
    Ng=np.zeros((ng,3));np.add.at(Ng,g,SN[j]);Ng/=np.linalg.norm(Ng,axis=1,keepdims=True)+1e-9
    Q=Q+(pg[:,None]*Ng)[g]
    print(f,m['name'],'옮긴 양 고름: 잔물결 %.3f → 0, 밀어냄 %d점'%(np.linalg.norm(P-Q,axis=1).mean(),(pg>0).sum()))
    m['pos']=Q.round(4).tolist()
  json.dump(O,open(f,'w'),separators=(',',':'))
# 겹친 옷 순서 지키기(2026-12-17): 조각마다 따로 고르면 안쪽 옷(셔츠·브라·치마·바지 윗단)이 바깥 옷(재킷)을 뚫고 나와 얼룩처럼 보임
#  → 안쪽 옷 점이 바깥 옷 표면보다 GAP 안쪽에 있도록 바깥 옷 법선 반대로 밀어 넣음(바깥 옷이 덮는 곳만)
GAP=float(os.environ.get('GAP',.03));OUTER=('jacket','offjk','bsjacket','hoodie','mh674');INNER=('sshirt','offsh','bsbra','skirt','offpt','bspants','tee','shorts','cocktail','turtleneck')
for f in sys.argv[2:]:
  O=json.load(open(f));ms={m['name']:m for m in O['meshes']};ch=0
  for on in OUTER:
    if on not in ms:continue
    om=ms[on];OP=np.array(om['pos']);OF=np.array(om['idx']).reshape(-1,3);ON=vn(OP,OF);ot=cKDTree(OP)
    for inn in INNER:
      if inn not in ms:continue
      IP=np.array(ms[inn]['pos']);d,j=ot.query(IP);h=((IP-OP[j])*ON[j]).sum(1)
      bad=(d<.35)&(h>-GAP);IP[bad]-=(h[bad]+GAP)[:,None]*ON[j[bad]];ch+=int(bad.sum())
      ms[inn]['pos']=IP.round(4).tolist()
  if ch:json.dump(O,open(f,'w'),separators=(',',':'));print(f,'안쪽 옷 넣음',ch)
