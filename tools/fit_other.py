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
     'midori':dict(base='midori_game.json',files=['midori_game.json'],noBase=[]),
     'maytry':dict(base='maytry_game.json',files=['maytry_game.json'],noBase=[]),
     'mayparker':dict(base='maybare_game.json',files=['maybare_game.json'],noBase=[]),
     'eugene':dict(base='eugene_game.json',files=['eugene_game.json'],noBase=[])}[ch]   # 유진 케이 옷 전체(2026-12-19 유진7 사용자 "케이옷 유진에게 전부입혀보기"): 메이와 같은 방식(뼈 기준 자세 맞춤)   # 메이 댄스 케이 옷(2026-12-17 메이4): 맨몸 바탕 chars/mayparker/maybare_game.json(두피 칠·안경 A·귀걸이), 미도리와 같은 방식   # 메이 옷 맞춰 보기(2026-12-17 메이3, 맨몸 시험 모델 chars/maytry/ — 저장소에 올리지 않음): 미도리와 같은 방식   # 미도리(2026-12-17 사용자 "댄스게임에는 케이 의상 전부"): 맨몸 모델이라 바탕 옷 없음. 인자는 옷 모양 이름(cocktail, mh23 …, tee=케이 기본 티+반바지). 옷 그림은 케이 폴더 것을 씀(복사 안 함)
D=f'chars/{ch}/';OUT=D+'outfits/';os.makedirs(OUT,exist_ok=True)
RAY=.6;MIN=float(os.environ.get("MIN",.07))
def vnorm(P,F):
  N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
  for k in range(3):np.add.at(N,F[:,k],fn)
  return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
# 인물 몸(합친 점)
TP=[];TI=[];TW=[]
for f in CFG['files']:
  b=next(m for m in json.load(open(D+f))['meshes'] if m['name']=='body');TP+=b['pos'];TI+=b['skinIndex'];TW+=b['skinWeight']
TP=np.array(TP);TI=np.array(TI).reshape(-1,4);TW=np.array(TW).reshape(-1,4);tt=cKDTree(TP)
BM=json.load(open(D+CFG['base']));bones=[b['name'] for b in BM['bones']];bi={n:i for i,n in enumerate(bones)}
body=next(m for m in BM['meshes'] if m['name']=='body');BP=np.array(body['pos']);BF=np.array(body['idx']).reshape(-1,3);BN=vnorm(BP,BF)
BI=np.array(body['skinIndex']).reshape(-1,4);BW=np.array(body['skinWeight']).reshape(-1,4)
# ① 이동량
R=json.load(open('room1009/outfits/base.json'));RB=R['meshes'][0];RP=np.array(RB['pos']);RF=np.array(RB['idx']).reshape(-1,3);RN=vnorm(RP,RF)
# 뼈 기준 자세 맞춤(2026-12-17 어려운 일 29, 메이 소매가 팔 옆으로 어긋남): 메이는 어깨 높이·팔 방향이 케이와 달라(손목 자리 0.5 차이) "가장 가까운 몸 점"이 엉뚱한 곳에 붙었음.
#  케이 맨몸을 먼저 인물 뼈 자리로 옮겨(뼈마다 머리 자리 + 방향 돌림 + 길이 배율, 케이 뼈 무게로 섞음) 놓고, 거기서 가까운 몸 점을 찾는다.
def prepose(X):
  rb={b['name']:b for b in R['bones']};tb={b['name']:b for b in BM['bones']};T=[]
  for b in R['bones']:
    n=b['name']
    while n not in tb:n=rb[n]['parent'] or 'Root'
    k=rb[n];t=tb[n];hk=np.array(k['head']);hm=np.array(t['head']);dk=np.array(k['tail'])-hk;dm=np.array(t['tail'])-hm;lk=np.linalg.norm(dk);lm=np.linalg.norm(dm)
    if lk<1e-6 or lm<1e-6:T.append((hk,hm,np.eye(3),np.zeros(3),1.));continue
    u=dk/lk;v=dm/lm;c=np.cross(u,v);sn=np.linalg.norm(c);cs=float(u@v)
    if sn<1e-8:Rm=np.eye(3)
    else:
      ax=c/sn;Kx=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);Rm=np.eye(3)+sn*Kx+(1-cs)*Kx@Kx
    T.append((hk,hm,Rm,u,lm/lk))
  ri=np.array(RB['skinIndex']).reshape(-1,4);rw=np.array(RB['skinWeight']).reshape(-1,4);Y=np.zeros_like(X)
  for c in range(4):
    for bidx in np.unique(ri[:,c]):
      sel=(ri[:,c]==bidx)&(rw[:,c]>0)
      if not sel.any():continue
      hk,hm,Rm,u,sc=T[bidx];q=X[sel]-hk;q=q+np.outer(q@u,u)*(sc-1);Y[sel]+=rw[sel,c][:,None]*(q@Rm.T+hm)
  return Y/rw.sum(1,keepdims=True)
RQ=prepose(RP) if ch in('mayparker','maytry','eugene') or os.environ.get('PREPOSE')=='1' else RP
d,j=tt.query(RQ);ok=d<.35;res=np.zeros_like(RP);res[ok]=TP[j[ok]]-RQ[ok]
rv=cKDTree(RP[ok]);dd,jj=rv.query(RP[~ok],k=16);w=1/(dd+.05)**2;w/=w.sum(1,keepdims=True);res[~ok]=(res[ok][jj]*w[...,None]).sum(1)
disp=RQ-RP+res;print('prepose ok',round(float(ok.mean()),3))
rt=cKDTree(RP)
for _ in range(3):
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
# 머리·손·발 쪽은 메우지 않음(인물 얼굴·손이 있음)
RBN=[b['name'] for b in R['bones']];RI=np.array(RB['skinIndex']).reshape(-1,4);RW=np.array(RB['skinWeight']).reshape(-1,4)
skipn=('head','neck','hand','thumb','index','middle','ring','pinky','foot','ball','eye','jaw','tongue','lid','brow','lip','cheek','ear','nose','teeth')
skf=tuple(x for x in skipn if x!='neck' and not (FULL and x in('foot','ball')))   # 베스는 발까지 메운 살로 이음(발목 경계에 점·틈이 생기던 것)
sk=np.array([sum(w for i,w in zip(RI[v],RW[v]) if RBN[i].startswith(skf)) for v in range(len(RP))])>.3
fill_f=fill_f[~sk[fill_f].any(1)]
if ch in('midori','maytry','mayparker','eugene'):fill_f=fill_f[:0]   # 미도리는 맨몸 전체가 있어 메울 살 없음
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
ROOMSRC=os.environ.get('ROOM')=='1'   # ROOM=1: Room1009 케이 옷(room1009/outfits/<모양>.json, 뼈는 room 맨몸 순서) → chars/<인물>/outfits/r_<모양>.json
K=R if ROOMSRC else json.load(open('chars/kay/hero_game.json'));kb=[b['name'] for b in K['bones']]
def bmap(n):
  if n in bi:return bi[n]
  if n.startswith('lowertwist') and 'lowerarm'+n[-2:] in bi:return bi['lowerarm'+n[-2:]]   # Room1009 아래팔 비틀림 뼈 → 아래팔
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
  sh=n if not n.isdigit() else f'mh{n}'
  if sh=='tee':   # 케이 기본 옷(티+반바지)은 hero_game.json 안에 있음 → 옷 파일처럼 꺼냄
    HG=json.load(open('chars/kay/hero_game.json'));O={'meshes':[dict(m) for m in HG['meshes'] if m['name'] in('tee','shorts','shoes')],'heel':None};sh='teeset'
  elif ROOMSRC:O=json.load(open(f'room1009/outfits/{sh}.json'));O.setdefault('heel',None)
  else:O=json.load(open(f'chars/kay/outfits/{sh}.json'))
  ms=[]
  for m in O['meshes']:
    if m['name']=='skin':continue
    P=move(np.array(m['pos'],float).reshape(-1,3))
    if m['name']!='heels' and ch not in('midori','maytry','mayparker','eugene'):   # 살을 뚫는 옷 점은 살 바깥 MIN으로
      dd,jj=st.query(P);s=SP[jj];nn=SN[jj];h=((P-s)*nn).sum(1);bad=(h<MIN)&(dd<.6);P[bad]+=(MIN-h[bad])[:,None]*nn[bad]
    m=dict(m);m['pos']=P.round(4).tolist()
    SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight']).reshape(-1,4);NI=[];NW=[]
    for a,b_ in zip(SI,SW):
      acc={}
      for i,w in zip(a,b_):
        if w>0:g=KM[i];acc[g]=acc.get(g,0)+w
      it=sorted(acc.items(),key=lambda x:-x[1])[:4]+[(0,0)]*4;NI+=[int(x) for x,_ in it[:4]];NW+=[round(float(y),4) for _,y in it[:4]]
    m['skinIndex']=NI;m['skinWeight']=NW;m.pop('n',None);m.pop('footN',None);ms.append(m)
    if m.get('tex') and ch not in('midori','maytry','mayparker','eugene'):shutil.copy('chars/kay/outfits/'+m['tex'],OUT+m['tex'])
  if ch in('midori','maytry','mayparker','eugene'):
    idx=[k for k,m in enumerate(ms) if m['name']!='heels']
    if idx:
      AP=np.concatenate([np.array(ms[k]['pos'],float).reshape(-1,3) for k in idx]);dd,jj=st.query(AP);nn=SN[jj];h=((AP-SP[jj])*nn).sum(1);need=np.where(dd<.6,np.clip(MIN-h,0,None),0)
      at=cKDTree(AP);nb=at.query_ball_point(AP,float(os.environ.get('LAYR',.14)));need=np.array([need[q].max() for q in nb]);AP=AP+need[:,None]*nn;o=0
      for k in idx:n_=len(ms[k]['pos']);ms[k]['pos']=AP[o:o+n_].round(4).tolist();o+=n_
    if ch=='mayparker':   # 셔츠가 재킷을 뚫는 흰 점(2026-12-17 어려운 일 30, tools/layer_under.py)
      sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from layer_under import under;under(ms);under(ms,'offsh','offjk',top=.6)
      from under_hair import tuck,hair;tuck(ms,hair(D+CFG['base']))   # 후드 모자가 긴 뒷머리를 뚫음(tools/under_hair.py)
      if sh=='mh338':from snug import snug;snug(ms,BP,BF,'mh338')   # 골반 옆 끈이 살에서 뜸(tools/snug.py)
  # 숨김
  TA=[];TB=[];TC=[]
  for m in ms:
    P=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);TA.append(P[F[:,0]]);TB.append(P[F[:,1]]);TC.append(P[F[:,2]])
  TA=np.concatenate(TA);TB=np.concatenate(TB);TC=np.concatenate(TC);tct=cKDTree((TA+TB+TC)/3)
  cov=covered(BP,BN,TA,TB,TC,tct,back=.3)&~VS
  if ch in('midori','maytry','mayparker','eugene'):   # 옷 밑단·허리 둘레(옷 열린 가장자리) 가까운 살은 남김: 숨기면 춤출 때 옷 사이 틈으로 뒤가 비침. 엉덩이 골 같은 옷 한가운데는 그대로 숨김
    HM=[]
    for m in ms:
      if m['name']=='heels':continue
      F_=np.array(m['idx']).reshape(-1,3);P_=np.array(m['pos']);E_=np.sort(np.concatenate([F_[:,[0,1]],F_[:,[1,2]],F_[:,[2,0]]]),1);u_,c_=np.unique(E_,axis=0,return_counts=True)
      if (c_==1).any():HM.append(P_[np.unique(u_[c_==1])])
    if HM:
      dh,_=cKDTree(np.concatenate(HM)).query(BP);cov=cov&~(dh<float(os.environ.get('HEMR',0)))
  hid=cov[BF].all(1)
  if FULL:hid=~VS[BF].any(1)   # 옷보다 살짝 바깥에 있는 살(뚫고 나온 가슴 등)도 숨김
  fc=covered(FP,FN,TA,TB,TC,tct,back=.02 if FULL else .3)
  for _ in range(1):   # 덮인 곳을 두 겹 줄임(밑단·목둘레 바로 옆 살이 빠져 틈이 보이지 않게)
    un=np.zeros(len(FP),bool);np.logical_or.at(un,FF.ravel(),np.repeat(~fc[FF].all(1),3));fc=fc&~un
  ff=FF[~fc[FF].all(1)]
  if len(ff):ms.append({'name':'skin','pos':FP.round(4).tolist(),'uv':FUV.tolist(),'idx':ff.ravel().tolist(),'skinIndex':FI.ravel().tolist(),'skinWeight':FW.round(4).ravel().tolist(),'order':0})
  H=[];t=0
  while t<len(hid):
    if hid[t]:
      s=t
      while t<len(hid) and hid[t]:t+=1
      H+=[int(s),int(t-s)]
    else:t+=1
  J={'shape':sh,'meshes':ms,'hide':H,'noBase':CFG['noBase']+(['tiara'] if ch=='bess' and n=='674' else []),   # 베스 후드 카디건만 티아라 벗김(2026-12-15 사용자 요청)
       'heel':O.get('heel'),'base':CFG['base']}
  json.dump(J,open(f'{OUT}{"r_" if ROOMSRC else ""}{sh}.json','w'),separators=(',',':'))
  if ch in('midori','maytry','mayparker','eugene'):print(ch,sh,'hide',int(hid.sum()),'/',len(hid),'fill tris',len(ff));continue
  it=dict(KL[f'mh{n}']);lst.append(it)
  for h in it.get('heels',[]):shutil.copy('chars/kay/outfits/'+h,OUT+h)
  print(ch,n,'hide',int(hid.sum()),'/',len(hid),'fill tris',len(ff))
if ch not in('midori','maytry','mayparker','eugene'):json.dump(lst,open(OUT+os.environ.get('LIST','list.json'),'w'),ensure_ascii=False,indent=1)
