# 댄스경연대회 케이 새 옷(2026-12-14 댄스게임2, 사용자 "새로운옷이안나오는데" → 4 전부): 자산3이 Room1009 케이용으로 만든 MakeHuman 옷
# (room1009/outfits/mh/<번호>.json) 중 몸 전체를 덮는 드레스·옷 약 30벌을 댄스 게임 케이(chars/kay/hero_game.json)에 맞춰 chars/kay/outfits/mh<번호>.json으로.
# ① 뼈 번호 바꿈(Room1009에만 있는 팔 비틀림 뼈는 부모로) ② 옷 밑 몸 면 숨김(hide)을 게임 몸 기준으로 새로 계산(옷 점이 몸 면 바로 바깥 D 안에 있으면 숨김)
# ③ 구두는 칵테일 드레스의 구두(heels)를 같이 씀. 목록은 chars/kay/outfits/dance_list.json(댄스만 읽음: 메인 게임·카지노 list.json은 그대로)
# 쓰는 법: 저장소 맨 위에서 python3 tools/dance_mh_fits.py   (scipy 필요)
import json,os,shutil,numpy as np
from scipy.spatial import cKDTree
# 뺀 것(게임 화면에서 깨짐): 12 켈트 드레스·111 여름 드레스(허리 빈틈·천 찢김), 137 단순 가운(살 비침), 3171 기모노(소매가 크게 부풂)
KEEP={2762,1239,3239,23,26,27,132,133,138,140,246,294,295,338,674,3440,3453}   # 2026-12-14 자산5: 사용자가 고른 15벌 더함("15벌 댄스게임에도")
   # 산타 드레스(3606)는 사용자 "산타드레스 전체삭제"(2026-12-14)로 뺌   # 사용자 선택(2026-12-14 "16 19 20 25 4벌만 적용"): 빈티지·산타 드레스·우주선 제복·플러그수트만
FITS=[(141,'MINI DRESS'),(151,'MINI DRESS II'),(179,'MINI DRESS III'),(581,'FLAPPER DRESS'),
 (1157,'PRINCESS GOWN'),(1613,'KEYHOLE DRESS'),(1640,'TIERED DRESS'),(1704,'CUT-OUT DRESS'),(1705,'RUFFLE TOP DRESS'),(1706,'LACE RUFFLE DRESS'),(1724,'SHIFT DRESS'),
 (1730,'CAMISOLE DRESS'),(1853,'HALTER DRESS'),(1854,'MIDI HALTER DRESS'),(1855,'FLUTED HALTER DRESS'),(2762,'VINTAGE DRESS'),(2802,'SEQUIN DRESS'),
 (3438,'RUQUN'),(3606,'SANTA DRESS'),(1239,'STARSHIP UNIFORM'),(2889,'GYM UNIFORM'),(1355,'LEOTARD'),(2708,'SWIMSUIT'),(2701,'HERO SUIT'),(3239,'PLUGSUIT'),
 (23,'UNDERWEAR'),(26,'LEGGINGS'),(27,'LOOSE PANTS'),(132,'PINK PANTY'),(133,'PINK PANTY II'),(138,'STOCKINGS'),(140,'STRING PANTY'),(246,'HERO TEE'),
 (294,'FISHNET STOCKINGS'),(295,'FISHNET STOCKINGS II'),(338,'PANTIES'),(674,'HOODED CARDIGAN'),(3440,'WIND SKIRT'),(3453,'WHITE OUTFIT')]
RAY=float(os.environ.get('RAY',.6))
from PIL import Image
R=json.load(open('room1009/outfits/base.json'))['bones'];G0=json.load(open('chars/kay/hero_game.json'));G=G0['bones']
gi={b['name']:i for i,b in enumerate(G)};rb={b['name']:b for b in R}
def to_game(n):
  while n not in gi:n=rb[n]['parent']
  return gi[n]
MAP=[to_game(b['name']) for b in R]
body=next(m for m in G0['meshes'] if m['name']=='body');BP=np.array(body['pos']);BF=np.array(body['idx']).reshape(-1,3)
BI=np.array(body['skinIndex']).reshape(-1,4);BW=np.array(body['skinWeight']).reshape(-1,4)
skip={gi[n] for n in gi if n.startswith(('head','neck','hand','thumb','index','middle','ring','pinky','foot','ball','eye','jaw','tongue','lid','brow','lip','cheek','ear','nose','teeth'))}
def vskip(v):return sum(w for i,w in zip(BI[v],BW[v]) if i in skip)>.5
VS=np.array([vskip(v) for v in range(len(BP))])
# 몸 면 법선(바깥)
VN=np.zeros_like(BP)
fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-9;fc=BP[BF].mean(1)
for k in range(3):np.add.at(VN,BF[:,k],fn)
VN/=np.linalg.norm(VN,axis=1,keepdims=True)+1e-9
SK0=next(m for m in json.load(open('chars/kay/outfits/bikiniwide.json'))['meshes'] if m['name']=='skin')   # 몸통 살: 게임 몸은 티셔츠 밑 몸통이 비어 있어 옷마다 살 조각(skin)을 붙임. 가장 넓은 비키니 살을 쓰고 옷에 덮인 면은 뺌
U0=json.load(open('chars/kay/outfits/bikiniwide_under.json'))['meshes'][0]   # 비키니 속 살(가슴·골반)도 이어 붙임
o=len(SK0['pos']);SK0={**SK0,'pos':SK0['pos']+U0['pos'],'uv':SK0['uv']+U0['uv'],'skinIndex':SK0['skinIndex']+U0['skinIndex'],'skinWeight':SK0['skinWeight']+U0['skinWeight'],'idx':SK0['idx']+[i+o for i in U0['idx']]};SK0.pop('footN',None)
CK=next(m for m in json.load(open('chars/kay/outfits/cocktail.json'))['meshes'] if m['name']=='skin')   # 허벅지 맨 위 살(기본 반바지 자리): 칵테일 드레스 살 조각에서 y<0.3 면만
o=len(SK0['pos']);cf=[CK['idx'][i:i+3] for i in range(0,len(CK['idx']),3) if all(CK['pos'][v][1]<.3 for v in CK['idx'][i:i+3])]
SK0={**SK0,'pos':SK0['pos']+CK['pos'],'uv':SK0['uv']+CK['uv'],'skinIndex':SK0['skinIndex']+CK['skinIndex'],'skinWeight':SK0['skinWeight']+CK['skinWeight'],'idx':SK0['idx']+[v+o for f in cf for v in f]}
EXTRA=tuple((x,99) for x in os.environ.get('EXTRA','').split(',') if x)   # 2026-12-14 자산5: 속옷만 입는 옷은 엉덩이·허리 살이 비어 보여 다른 옷의 살 조각도 더함(EXTRA=kal,brasuit,...)
for src,ylim in (('bunny',1.2),)+EXTRA:   # 골반 옆·엉덩이 아래 살(하이컷 수영복·레오타드): 바니 살 조각에서 y<1.2 면만
  CK=next(m for m in json.load(open(f'chars/kay/outfits/{src}.json'))['meshes'] if m['name']=='skin');CK={k:CK[k] for k in ('pos','uv','skinIndex','skinWeight','idx')}
  o=len(SK0['pos']);cf=[CK['idx'][i:i+3] for i in range(0,len(CK['idx']),3) if all(CK['pos'][v][1]<ylim for v in CK['idx'][i:i+3])]
  SK0={**SK0,'pos':SK0['pos']+CK['pos'],'uv':SK0['uv']+CK['uv'],'skinIndex':SK0['skinIndex']+CK['skinIndex'],'skinWeight':SK0['skinWeight']+CK['skinWeight'],'idx':SK0['idx']+[v+o for f in cf for v in f]}
# 2026-12-14 어려운 일 23: 위처럼 여러 옷의 살 조각을 모으면 속옷만 입는 옷에서 허리띠 높이·엉덩이 아래에 빈 곳이 남음(조각마다 그 옷에 덮인 자리가 이미 잘려 있어서).
#  → 고해상도 케이 몸(room1009/outfits/base.json body, 게임 몸과 모양·UV 같음)에서 게임 몸에 없는 자리(티셔츠·반바지 밑: 게임 몸 면에서 0.05 넘게 떨어진 점이 낀 면에서 두 겹 더 넓혀 게임 몸과 겹치게, 발 빼고)를 통째로 떠서 살 조각으로 씀. OLD_SKIN=1이면 예전 방식
if os.environ.get('OLD_SKIN')!='1':
  RB=next(m for m in json.load(open('room1009/outfits/base.json'))['meshes'] if m['name']=='body');QP=np.array(RB['pos']);QF=np.array(RB['idx']).reshape(-1,3)
  smp=np.concatenate([BP[BF].mean(1),BP,(BP[BF[:,0]]+BP[BF[:,1]])/2,(BP[BF[:,1]]+BP[BF[:,2]])/2,(BP[BF[:,0]]+BP[BF[:,2]])/2])
  far=(cKDTree(smp).query(QP)[0]>.05)&(QP[:,1]>-6);far[np.unique(QF[far[QF].any(1)])]=True;QF=QF[far[QF].any(1)];used=np.unique(QF);re=-np.ones(len(QP),int);re[used]=np.arange(len(used))
  QI=np.array(RB['skinIndex']).reshape(-1,4);QW=np.array(RB['skinWeight']).reshape(-1,4);NI=[];NW=[]
  for v in used:
    acc={}
    for i,w in zip(QI[v],QW[v]):
      if w>0:g=MAP[i];acc[g]=acc.get(g,0)+float(w)
    it=sorted(acc.items(),key=lambda x:-x[1])[:4]+[(0,0)]*4;NI+=[a for a,_ in it[:4]];NW+=[round(b,4) for _,b in it[:4]]
  SK0={'name':'skin','tex':SK0['tex'],'alpha':SK0.get('alpha',False),'order':SK0.get('order',0),'pos':QP[used].round(4).tolist(),'uv':[RB['uv'][v] for v in used],'skinIndex':NI,'skinWeight':NW,'idx':re[QF].ravel().tolist()}
  print('살 조각(고해상도 몸에서):',len(used),'점',len(QF),'면')
SP=np.array(SK0['pos']);SF=np.array(SK0['idx']).reshape(-1,3);SN=np.zeros_like(SP);sfn=np.cross(SP[SF[:,1]]-SP[SF[:,0]],SP[SF[:,2]]-SP[SF[:,0]])
for k in range(3):np.add.at(SN,SF[:,k],sfn)
SN/=np.linalg.norm(SN,axis=1,keepdims=True)+1e-9
C=json.load(open('chars/kay/outfits/cocktail.json'));HEEL=next(m for m in C['meshes'] if m['name']=='heels')
L=json.load(open('room1009/outfits/mh/list.json'));LT={o['id']:o for o in L}
out='chars/kay/outfits';lst=[]
FITS=[x for x in FITS if x[0] in KEEP]
for n,en in FITS:
  d=json.load(open(f'room1009/outfits/mh/{n}.json'));tex=LT[f'mh{n}']['tex'];T={}
  for m in d['meshes']:
    SI=m['skinIndex'];SW=m['skinWeight'];NI=[];NW=[]
    for v in range(0,len(SI),4):
      acc={}
      for j in range(4):
        if SW[v+j]>0:g=MAP[SI[v+j]];acc[g]=acc.get(g,0)+SW[v+j]
      it=sorted(acc.items(),key=lambda x:-x[1])[:4]+[(0,0)]*4
      NI+=[a for a,_ in it[:4]];NW+=[round(b,4) for _,b in it[:4]]
    m['skinIndex']=NI;m['skinWeight']=NW;m.pop('alpha',None) if False else None
    t=tex.get(m['name']) if isinstance(tex,dict) else tex
    dst=f'mh{n}'+os.path.splitext(t)[1];shutil.copy('room1009/outfits/'+t,os.path.join(out,dst));T[m['name']]=dst;m['tex']=dst
  # 덮인 몸 점: 점에서 바깥(법선)으로 쏜 선이 RAY 안에서 옷 면(투명 그림 자리 빼고)에 닿으면. 세 점 모두 덮인 면만 숨김(밑단 아래 살은 선이 옷에 안 닿아 남음)
  TA=[];TB=[];TC=[]
  for m in d['meshes']:
    P=np.array(m['pos']);F=np.array(m['idx']).reshape(-1,3);ok=np.ones(len(P),bool)
    if m.get('alpha'):
      im=Image.open(os.path.join(out,m['tex'])).convert('RGBA');w,h=im.size;A=np.array(im)[:,:,3];U=np.array(m['uv'])
      ok=A[np.clip(((1-U[:,1])*h).astype(int),0,h-1),np.clip((U[:,0]*w).astype(int),0,w-1)]>128
    F=F[ok[F].all(1)];TA.append(P[F[:,0]]);TB.append(P[F[:,1]]);TC.append(P[F[:,2]])
  TA=np.concatenate(TA);TB=np.concatenate(TB);TC=np.concatenate(TC);tct=cKDTree((TA+TB+TC)/3)
  def covered(V,N):
    res=np.zeros(len(V),bool)
    for i,(o,dv) in enumerate(zip(V,N)):
      c=tct.query_ball_point(o+dv*RAY*.5,RAY*.5+.4)
      if not c:continue
      a,b_,cc=TA[c],TB[c],TC[c];e1=b_-a;e2=cc-a;pv=np.cross(dv,e2);det=(e1*pv).sum(1);ok=np.abs(det)>1e-9;inv=np.where(ok,1/np.where(ok,det,1),0)
      tv=o-a;u=(tv*pv).sum(1)*inv;qv=np.cross(tv,e1);v=(qv*dv).sum(1)*inv;t=(qv*e2).sum(1)*inv
      res[i]=np.any(ok&(u>=0)&(v>=0)&(u+v<=1)&(t>-.02)&(t<RAY))
    return res
  cov=covered(BP,VN)&~VS
  hid=cov[BF].all(1)
  sc=covered(SP,SN);SK=dict(SK0);SK['idx']=SF[~sc[SF].all(1)].ravel().tolist();SK.pop('n',None)
  H=[];t=0
  while t<len(hid):
    if hid[t]:
      s=t
      while t<len(hid) and hid[t]:t+=1
      H+=[int(s),int(t-s)]
    else:t+=1
  BOOT=str(n) in ('2762',)   # 빈티지 드레스는 부츠가 옷에 붙어 있어 하이힐을 신기지 않고 발도 평평하게(2026-12-15 사용자 요청: 부츠·하이힐 겹침)
  J={'shape':f'mh{n}','meshes':d['meshes']+([SK] if BOOT else [HEEL,SK]),'hide':H,'noBase':['shoes'],'heel':None if BOOT else C.get('heel')}
  json.dump(J,open(f'{out}/mh{n}.json','w'),separators=(',',':'))
  lst.append({'id':f'mh{n}','shape':f'mh{n}','name':LT[f'mh{n}']['name'],'en':en,'tex':T,'heels':['kal_heels.jpg','kal_heels_black.jpg','kal_heels_red.jpg','kal_heels_nude.jpg']})
  print(n,en,'hide',int(hid.sum()),'/',len(hid))
json.dump(lst,open(f'{out}/dance_list.json','w'),ensure_ascii=False,indent=0)
