# 케이 옷(chars/kay/outfits/mh<번호>.json)을 다른 인물(베스·세리나) 게임 몸에 옮겨 입히기 (2026-12-14 댄스게임3, 사용자 "베스 세리나 착용샷도 주세요")
# python3 tools/fit_other.py <bess|ember> 2762 3606 1239 3239   → chars/<인물>/outfits/mh<번호>.json + list.json (착용샷용, 게임 반영은 따로 결정)
# ① 기준 몸: Room1009 케이 맨몸(room1009/outfits/base.json, 몸 전체) → 인물 몸(인물 모델 파일 여러 개의 몸 점을 합침)으로 가는 이동량을 점마다 구함.
#    인물 몸이 비어 있는 곳(옷 밑이라 만들지 않은 몸통)은 둘레 이동량으로 메움. 이동량은 둘레 평균으로 부드럽게
# ② 옷·구두 점을 가까운 기준 몸 점들의 이동량만큼 옮기고, 인물 살을 뚫으면 살 바깥으로 밀어냄. 뼈 무게는 옷 것을 이름으로 옮김(세리나는 가슴 뼈 없음 → spine_03)
# ③ 살(skin): 인물 몸이 비어 있는 곳은 옮긴 케이 맨몸 면으로 메움(인물 body.jpg 그림). 무게는 가까운 인물 몸 점 것
# ④ 숨김(hide): 인물 몸 점에서 바깥으로 쏜 선이 옷에 닿는 면
import json,os,sys,shutil,numpy as np
from scipy.spatial import cKDTree
ch=sys.argv[1];NS=sys.argv[2:]
CFG={'bess':dict(base='longtee_game.json',files=['hero_game.json','longtee_game.json','suit_game.json'],noBase=['longtee','heels','gown','piping','shoes','gown_seat']),
     'ember':dict(base='bikini_game.json',files=['bikini_game.json','officer_game.json','ember_game.json'],noBase=['halter','shoes','heels']),
     # 미도리(2026-12-16 어려운 일 25): 몸 점은 온전한 몸 게임 모델(스크래치, 저장소에 안 넣음)을 FULL 환경값으로. BASE=바탕 파일(처음 mh23을 입힐 때는 온전한 몸)
     'midori':dict(base=os.environ.get('BASE','under_game.json'),files=[os.environ.get('FULL','under_game.json')],noBase=['bktop','mh23','skinb','shoes'])}[ch]
# 옷 이름: 숫자면 mh<번호>, 아니면 케이 옷 모양 이름(turtleneck·cocktail 등, 2026-12-16 미도리에 케이 옷 전체)
NS=[('mh'+n if n.isdigit() else n) for n in NS]
D=f'chars/{ch}/';OUT=D+'outfits/';os.makedirs(OUT,exist_ok=True)
RAY=.6;MIN=float(os.environ.get("MIN",.07))
def vnorm(P,F):
  N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
  for k in range(3):np.add.at(N,F[:,k],fn)
  return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
# 인물 몸(합친 점)
TP=[];TI=[];TW=[]
for f in CFG['files']:
  b=next(m for m in json.load(open(f if os.path.isabs(f) else D+f))['meshes'] if m['name']=='body');TP+=b['pos'];TI+=b['skinIndex'];TW+=b['skinWeight']
TP=np.array(TP);TI=np.array(TI).reshape(-1,4);TW=np.array(TW).reshape(-1,4);tt=cKDTree(TP)
BM=json.load(open(CFG['base'] if os.path.isabs(CFG['base']) else D+CFG['base']));bones=[b['name'] for b in BM['bones']];bi={n:i for i,n in enumerate(bones)}
body=next(m for m in BM['meshes'] if m['name']=='body');BP=np.array(body['pos']);BF=np.array(body['idx']).reshape(-1,3);BN=vnorm(BP,BF)
BI=np.array(body['skinIndex']).reshape(-1,4);BW=np.array(body['skinWeight']).reshape(-1,4)
# ① 이동량
R=json.load(open('room1009/outfits/base.json'));RB=R['meshes'][0];RP=np.array(RB['pos']);RF=np.array(RB['idx']).reshape(-1,3);RN=vnorm(RP,RF)
d,j=tt.query(RP);ok=d<.35;disp=np.zeros_like(RP);disp[ok]=TP[j[ok]]-RP[ok]
rv=cKDTree(RP[ok]);dd,jj=rv.query(RP[~ok],k=16);w=1/(dd+.05)**2;w/=w.sum(1,keepdims=True);disp[~ok]=(disp[ok][jj]*w[...,None]).sum(1)
rt=cKDTree(RP)
UVM=os.environ.get('UVFULL')   # 미도리: 케이 맨몸과 그림 좌표(UV)가 같은 MakeHuman 몸 → 같은 UV 자리의 몸 점으로 정확히 옮김(가까운 점 방식은 키가 달라 살이 겹쳤음)
if UVM:
  U=next(m for m in json.load(open(UVM))['meshes'] if m['name']=='body');UP=np.array(U['pos']);UU=np.array(U['uv']);UF=np.array(U['idx']).reshape(-1,3)
  ut=cKDTree(UU[UF].mean(1));RU=np.array(RB['uv']);_,cand=ut.query(RU,k=12);hit=np.zeros(len(RP),bool)
  A=UU[UF[:,0]];B=UU[UF[:,1]];C=UU[UF[:,2]]
  for v in range(len(RP)):
    best=None
    for f in cand[v]:
      e0=B[f]-A[f];e1=C[f]-A[f];q=RU[v]-A[f];den=e0[0]*e1[1]-e0[1]*e1[0]
      if abs(den)<1e-14:continue
      b1=(q[0]*e1[1]-q[1]*e1[0])/den;b2=(e0[0]*q[1]-e0[1]*q[0])/den;b0=1-b1-b2;m_=min(b0,b1,b2)
      if best is None or m_>best[0]:best=(m_,f,b0,b1,b2)
    if best and best[0]>-.02:
      _,f,b0,b1,b2=best;disp[v]=b0*UP[UF[f,0]]+b1*UP[UF[f,1]]+b2*UP[UF[f,2]]-RP[v];hit[v]=True
  if (~hit).any():
    rv2=cKDTree(RP[hit]);dd,jj=rv2.query(RP[~hit],k=8);w=1/(dd+.05)**2;w/=w.sum(1,keepdims=True);disp[~hit]=(disp[hit][jj]*w[...,None]).sum(1)
  print('uv map',int(hit.sum()),'/',len(RP))
for _ in range(0 if UVM else 3):
  nb=rt.query_ball_point(RP,.45);disp=np.array([disp[n].mean(0) for n in nb])
def move(X):
  dd,jj=rt.query(X,k=8);w=1/(dd+.05)**2;w/=w.sum(1,keepdims=True);return X+(disp[jj]*w[...,None]).sum(1)
# ③ 살 메움: 인물 바탕 몸이 비어 있는 곳의 옮긴 맨몸 면
RM=move(RP)
# 바탕 몸 표면을 촘촘히 찍은 점(면마다 15점) → 메울 맨몸 면 중 꼭짓점·변 가운데·무게중심 하나라도 표면에서 HOLE 넘게 떨어진 면만
bw=np.array([(a/4,b/4,1-a/4-b/4) for a in range(5) for b in range(5-a)]);bs=cKDTree(np.einsum('kj,fjd->fkd',bw,BP[BF]).reshape(-1,3))
fw=np.array([(1,0,0),(0,1,0),(0,0,1),(.5,.5,0),(0,.5,.5),(.5,0,.5),(1/3,1/3,1/3)]);db,_=bs.query(np.einsum('kj,fjd->fkd',fw,RM[RF]).reshape(-1,3))
FULL=ch=='bess'   # 베스: 바탕 몸이 군데군데 비고 모양이 달라 메운 살과 겹쳐 얼룩 → 머리·손·발만 바탕 몸, 나머지 살은 옮긴 맨몸 통째로(2026-12-15 댄스게임4)
fill_f=RF if FULL else RF[(db.reshape(len(RF),-1)>float(os.environ.get("HOLE",.03))).any(1)]
if UVM:   # 미도리: 바탕 몸 그림 좌표(UV)에 없는 자리(속옷 밑에서 뺀 면)만 메움. 점 거리로 재면 줄인 몸과 어긋나 살이 겹침
  BU=np.array(body['uv']);bt=cKDTree(BU[BF].mean(1));A2=BU[BF[:,0]];B2=BU[BF[:,1]];C2=BU[BF[:,2]]
  def inbase(Q):
    _,cc=bt.query(Q,k=12);out=np.zeros(len(Q),bool)
    for i,q in enumerate(Q):
      e0=B2[cc[i]]-A2[cc[i]];e1=C2[cc[i]]-A2[cc[i]];d_=q-A2[cc[i]];den=e0[:,0]*e1[:,1]-e0[:,1]*e1[:,0];den=np.where(np.abs(den)<1e-14,1e-14,den)
      b1=(d_[:,0]*e1[:,1]-d_[:,1]*e1[:,0])/den;b2=(e0[:,0]*d_[:,1]-e0[:,1]*d_[:,0])/den;out[i]=((b1>=-1e-4)&(b2>=-1e-4)&(b1+b2<=1+1e-4)).any()
    return out
  RUV=np.array(RB['uv']);vin=inbase(RUV);cin=inbase(RUV[RF].mean(1))
  fill_f=RF[~(vin[RF].all(1)&cin)]
# 머리·손·발 쪽은 메우지 않음(인물 얼굴·손이 있음)
RBN=[b['name'] for b in R['bones']];RI=np.array(RB['skinIndex']).reshape(-1,4);RW=np.array(RB['skinWeight']).reshape(-1,4)
skipn=('head','neck','hand','thumb','index','middle','ring','pinky','foot','ball','eye','jaw','tongue','lid','brow','lip','cheek','ear','nose','teeth')
skf=tuple(x for x in skipn if x!='neck' and not (FULL and x in('foot','ball')))   # 베스는 발까지 메운 살로 이음(발목 경계에 점·틈이 생기던 것)
sk=np.array([sum(w for i,w in zip(RI[v],RW[v]) if RBN[i].startswith(skf)) for v in range(len(RP))])>.3
fill_f=fill_f[~sk[fill_f].any(1)]
used=np.unique(fill_f);rem=-np.ones(len(RP),int);rem[used]=np.arange(len(used))
FP=RM[used];FF=rem[fill_f];FN=vnorm(FP,FF)
_,fj=tt.query(FP);FI=TI[fj];FW=TW[fj]
FUV=np.array(RB['uv'])[used]
if FULL:   # 베스 허리는 바탕 몸이 없어 가까운 몸 점이 팔 → 팔을 따라 찢어짐. 맨몸 자기 무게를 뼈 이름으로 옮겨 씀
  def bmap0(n):
    if n in bi:return bi[n]
    return bi['spine_03'] if n.startswith('breast') else bi[next(x for x in ('spine_03','Root') if x in bi)]
  RMAP=[bmap0(n) for n in RBN];FI=[];FW=[]
  for v in used:
    acc={}
    for i,w in zip(RI[v],RW[v]):
      if w>0:g=RMAP[i];acc[g]=acc.get(g,0)+w
    it=sorted(acc.items(),key=lambda x:-x[1])[:4]+[(0,0)]*4;t=sum(y for _,y in it[:4]) or 1
    FI.append([int(x) for x,_ in it[:4]]);FW.append([y/t for _,y in it[:4]])
  FI=np.array(FI);FW=np.array(FW)
# 살 표면(밀어내기용): 바탕 몸 + 메운 살
SP=np.concatenate([BP,FP]);SN=np.concatenate([BN,FN]);st=cKDTree(SP)
K=json.load(open('chars/kay/hero_game.json'));kb=[b['name'] for b in K['bones']]
def bmap(n):
  if n in bi:return bi[n]
  return bi['spine_03'] if n.startswith('breast') else bi[next(x for x in ('spine_03','Root') if x in bi)]
KM=[bmap(n) for n in kb]
skip={bi[n] for n in bi if n.startswith(tuple(x for x in skipn if not (FULL and x in('foot','ball'))))}
VS=np.array([sum(w for i,w in zip(BI[v],BW[v]) if i in skip)>.5 for v in range(len(BP))])
def covered(V,N,TA,TB,TC,tct,back=.02):
  res=np.zeros(len(V),bool)
  for i,(o,dv) in enumerate(zip(V,N)):
    c=tct.query_ball_point(o+dv*RAY*.5,RAY*.5+.4)
    if not c:continue
    a,b_,cc=TA[c],TB[c],TC[c];e1=b_-a;e2=cc-a;pv=np.cross(dv,e2);det=(e1*pv).sum(1);okk=np.abs(det)>1e-9;inv=np.where(okk,1/np.where(okk,det,1),0)
    tv=o-a;u=(tv*pv).sum(1)*inv;qv=np.cross(tv,e1);v=(qv*dv).sum(1)*inv;t=(qv*e2).sum(1)*inv
    res[i]=np.any(okk&(u>=0)&(v>=0)&(u+v<=1)&(t>-back)&(t<RAY))
  return res
KL={o['id']:o for o in json.load(open('chars/kay/outfits/list.json'))+json.load(open('chars/kay/outfits/dance_list.json'))}
lst=[]
for n in NS:
  O=json.load(open(f'chars/kay/outfits/{n}.json'));ms=[]
  for m in O['meshes']:
    if m['name']=='skin':continue
    P=move(np.array(m['pos']))
    if m['name']!='heels':   # 살을 뚫는 옷 점은 살 바깥 MIN으로
      dd,jj=st.query(P);s=SP[jj];nn=SN[jj];h=((P-s)*nn).sum(1);bad=(h<MIN)&(dd<.6);P[bad]+=(MIN-h[bad])[:,None]*nn[bad]
    m=dict(m);m['pos']=P.round(4).tolist()
    SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight']).reshape(-1,4);NI=[];NW=[]
    for a,b_ in zip(SI,SW):
      acc={}
      for i,w in zip(a,b_):
        if w>0:g=KM[i];acc[g]=acc.get(g,0)+w
      it=sorted(acc.items(),key=lambda x:-x[1])[:4]+[(0,0)]*4;NI+=[int(x) for x,_ in it[:4]];NW+=[round(float(y),4) for _,y in it[:4]]
    m['skinIndex']=NI;m['skinWeight']=NW;m.pop('n',None);m.pop('footN',None);ms.append(m)
    if m.get('tex'):
      if m['tex'].startswith('../'):m['tex']=None
      elif os.path.exists('chars/kay/outfits/'+m['tex']):os.makedirs(os.path.dirname(OUT+m['tex']) or '.',exist_ok=True);shutil.copy('chars/kay/outfits/'+m['tex'],OUT+m['tex'])   # 케이 옷 모양(turtleneck 등)은 목록의 그림 한 장(색마다)을 모든 조각에 씀 → 조각 그림이 없어도 됨
  # 숨김
  TA=[];TB=[];TC=[]
  for m in ms:
    P=np.array(m['pos']);F=np.array(m['idx']).reshape(-1,3);TA.append(P[F[:,0]]);TB.append(P[F[:,1]]);TC.append(P[F[:,2]])
  TA=np.concatenate(TA);TB=np.concatenate(TB);TC=np.concatenate(TC);tct=cKDTree((TA+TB+TC)/3)
  cov=covered(BP,BN,TA,TB,TC,tct,back=.3)&~VS;hid=cov[BF].all(1)
  if FULL:hid=~VS[BF].any(1)   # 옷보다 살짝 바깥에 있는 살(뚫고 나온 가슴 등)도 숨김
  fc=covered(FP,FN,TA,TB,TC,tct,back=.02 if FULL else .3)
  for _ in range(1):   # 덮인 곳을 두 겹 줄임(밑단·목둘레 바로 옆 살이 빠져 틈이 보이지 않게)
    un=np.zeros(len(FP),bool);np.logical_or.at(un,FF.ravel(),np.repeat(~fc[FF].all(1),3));fc=fc&~un
  ff=FF[~fc[FF].all(1)]
  ms.append({'name':'skin','pos':FP.round(4).tolist(),'uv':FUV.tolist(),'idx':ff.ravel().tolist(),'skinIndex':FI.ravel().tolist(),'skinWeight':FW.round(4).ravel().tolist(),'order':0})
  H=[];t=0
  while t<len(hid):
    if hid[t]:
      s=t
      while t<len(hid) and hid[t]:t+=1
      H+=[int(s),int(t-s)]
    else:t+=1
  J={'shape':n,'meshes':ms,'hide':H,'noBase':CFG['noBase']+(['tiara'] if ch=='bess' and n=='674' else []),   # 베스 후드 카디건만 티아라 벗김(2026-12-15 사용자 요청)
       'heel':O.get('heel'),'base':os.path.basename(CFG['base'])}
  json.dump(J,open(f'{OUT}{n}.json','w'),separators=(',',':'))
  its=[dict(KL[n])] if n in KL and KL[n].get('shape')==n else [dict(o) for o in KL.values() if o.get('shape')==n]
  for it in its:
    lst.append(it)
    tx=it.get('tex');tx=list(tx.values()) if isinstance(tx,dict) else [tx] if tx else []
    for h in it.get('heels',[])+tx:os.makedirs(os.path.dirname(OUT+h) or '.',exist_ok=True);shutil.copy('chars/kay/outfits/'+h,OUT+h)
  print(ch,n,'hide',int(hid.sum()),'/',len(hid),'fill tris',len(ff))
json.dump(lst,open(OUT+os.environ.get('LIST','list.json'),'w'),ensure_ascii=False,indent=1)
