# 미도리 새 머리 10가지(2026-12-18 미도리17, 사용자 "3d모델링으로 10개"): MakeHuman 머리(.mhclo)를 미도리 몸 값으로 맞춰 게임 모델로 만든다
# python3 -I tools/midori_hair10.py <mpfb/data> <기본재료(sys)> <자료실 머리 폴더(번호별)> [이름표…]
#  → chars/midori/midori_h<이름>_game.json + chars/midori/hair_h<이름>.png  (원래 midori_game.json은 건드리지 않음)
#  ① 미도리 체형(tools/midori_fit/midori_targets.json)으로 MakeHuman 기본 몸을 만들고 머리·눈을 mhclo대로 맞춤(케이 몸이 아니라 미도리 몸 값)
#  ② 두 눈 가운데·두 눈 사이 거리로 게임 모델 자리에 옮김(midori_updo.py와 같은 기준)
#  ③ 머리 점이 몸(머리통·얼굴·등) 안으로 들어가면 바깥으로 밀어 냄
#  ④ 뼈 무게는 가까운 몸 점 8개의 무게를 거리로 섞음(팔·손·다리 뼈는 빼고 다시 나눔)
#  ⑤ 그림은 그 머리 그림의 밝기·투명값만 쓰고 미도리 검정 머리 평균색으로 칠함. 몸 그림은 올림머리와 같은 body_up.jpg(두피 칠 고른 것)
import sys,os,json,re,gzip,numpy as np
from PIL import Image
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'));D=R+'/chars/midori/'
MPFB,SYS,LIB=sys.argv[1:4]
HAIRS={'A':'sys:ponytail01','B':'1669','C':'2895','D':'2808','E':'2810','F':'1336','G':'1334','H':'1471','I':'1689','J':'936'}
pick=sys.argv[4:] or list(HAIRS)
def load_obj(p):
  V=[];VT=[];F=[]
  for l in open(p,errors='ignore'):
    if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
    elif l.startswith('f '):F.append([[int(i)-1 if i else -1 for i in (c.split('/')+[''])[:2]] for c in l.split()[1:]])
  return np.array(V),np.array(VT) if VT else np.zeros((1,2)),F
def target(n):
  I=[];X=[]
  for l in gzip.open(os.path.join(MPFB,'targets',n+'.target.gz'),'rt'):
    t=l.split()
    if len(t)==4 and not l.startswith('#'):I.append(int(t[0]));X.append([float(x) for x in t[1:]])
  return np.array(I,int),np.array(X)
base,_,_=load_obj(os.path.join(MPFB,'3dobjs','base.obj'))
for n,w in json.load(open(R+'/tools/midori_fit/midori_targets.json'))['targets'].items():
  try:i,d=target(n)
  except FileNotFoundError:print('없는 target',n);continue
  if len(i):base[i]+=w*d
def mhclo(p):
  head={};refs=[];mode=None
  for l in open(p,errors='ignore'):
    s=l.strip()
    if not s or s.startswith('#'):continue
    t=s.split()
    if t[0]=='verts':mode='v';continue
    if t[0] in('delete_verts','weights'):mode='x';continue
    if mode=='v' and re.match(r'^-?\d',t[0]):
      refs.append(([int(t[0])]*3,[1,0,0],[0,0,0]) if len(t)==1 else ([int(x) for x in t[:3]],[float(x) for x in t[3:6]],[float(x) for x in t[6:9]]));continue
    if mode=='x' and re.match(r'^-?\d',t[0]):continue
    head[t[0]]=t[1:]
  return head,refs
def fit(d):
  f=[x for x in os.listdir(d) if x.endswith('.mhclo')][0];head,refs=mhclo(os.path.join(d,f))
  o=head.get('obj_file',[None])[0];o=o if o and os.path.exists(os.path.join(d,o)) else [x for x in os.listdir(d) if x.endswith('.obj')][0]
  PV,PT,PF=load_obj(os.path.join(d,o));sc=[]
  for ax,k in enumerate(['x_scale','y_scale','z_scale']):
    if k not in head:sc.append(1.0);continue
    a,b,den=head[k];sc.append(abs(base[int(a)][ax]-base[int(b)][ax])/float(den))
  sc=np.array(sc);out=np.array([w[0]*base[r[0]]+w[1]*base[r[1]]+w[2]*base[r[2]]+np.array(o_)*sc for r,w,o_ in refs])
  return out,PT,[f for f in PF if all(c[0]<len(out) for c in f)]
def eyes(P):return P.mean(0),np.linalg.norm(P[P[:,0]>0].mean(0)-P[P[:,0]<0].mean(0))
eb,es=eyes(fit(os.path.join(SYS,'eyes/high-poly'))[0])
M0=json.load(open(D+'midori_game.json'));BN=[b['name'] for b in M0['bones']]
em,ems=eyes(np.array(next(m for m in M0['meshes'] if m['name']=='eyes')['pos'],float).reshape(-1,3));k=ems/es
b=next(m for m in M0['meshes'] if m['name']=='body');BP=np.array(b['pos'],float).reshape(-1,3);BF=np.array(b['idx']).reshape(-1,3)
SI=np.array(b['skinIndex']).reshape(len(BP),-1);SW=np.array(b['skinWeight']).reshape(len(BP),-1)
fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);BN_=np.zeros_like(BP)
for j in range(3):np.add.at(BN_,BF[:,j],fn)
BN_/=np.linalg.norm(BN_,axis=1,keepdims=True)+1e-9
bad=[i for i,n in enumerate(BN) if re.match(r'(upperarm|lowerarm|hand|thigh|calf|foot|ball|thumb|index|middle|ring|pinky)',n)]
Wb=np.zeros((len(BP),len(BN)));np.add.at(Wb,(np.repeat(np.arange(len(BP)),SI.shape[1]),SI.ravel()),SW.ravel());Wb[:,bad]=0
ok=Wb.sum(1)>.5;Wb[ok]/=Wb[ok].sum(1,keepdims=True);idxok=np.where(ok)[0];tree=cKDTree(BP[idxok])
old=np.asarray(Image.open(D+'hair.png').convert('RGBA')).astype(float);oc=old[old[...,3]>128][:,:3].mean(0)
H0=next(m for m in M0['meshes'] if m['name']=='hair');GAP=0.012*ems/0.5
for lab in pick:
  src=HAIRS[lab];d=os.path.join(SYS,'hair',src[4:]) if src.startswith('sys:') else os.path.join(LIB,src)
  P,T,F=fit(d);P=(P-eb)*k+em
  for it in range(3):   # ③ 몸 안으로 들어간 점 밀어 내기
    dd,ii=tree.query(P);q=BP[idxok[ii]];n=BN_[idxok[ii]];s=((P-q)*n).sum(1);m=s<GAP;P[m]+=n[m]*(GAP-s[m])[:,None]
  key={};pos=[];uv=[];idx=[]
  for f in F:
    ids=[]
    for vi,ti in f:
      kk=(vi,ti)
      if kk not in key:key[kk]=len(pos);pos.append(P[vi]);uv.append(T[ti] if 0<=ti<len(T) else [0,0])
      ids.append(key[kk])
    for j in range(1,len(ids)-1):idx+=[ids[0],ids[j],ids[j+1]]
  pos=np.array(pos);dd,ii=tree.query(pos,8);w=1/(dd+1e-3);w/=w.sum(1,keepdims=True)
  W=(Wb[idxok[ii]]*w[...,None]).sum(1);top=np.argsort(-W,1)[:,:4];tw=np.take_along_axis(W,top,1);tw/=tw.sum(1,keepdims=True)
  imgs=[x for x in os.listdir(d) if re.search(r'\.(png|jpg)$',x,re.I)]
  tx=[x for x in imgs if re.search('diff',x,re.I)] or [x for x in imgs if not re.search(r'thumb|PIC|demo|norm|NORMAL|spec|opill|test',x,re.I)]
  a=Image.open(os.path.join(d,tx[0])).convert('RGBA')
  if max(a.size)>1024:a=a.resize((1024,1024),Image.LANCZOS)
  a=np.asarray(a).astype(float);L=a[...,:3].mean(2,keepdims=True);Lm=L[a[...,3]>128].mean()
  a[...,:3]=np.clip(np.minimum(L/Lm,1.4)*oc,0,255);Image.fromarray(a.astype("uint8")).save(D+f"hair_h{lab}.png")   # 밝기 상한 1.4: 반짝이 흰 점 막음
  M=json.load(open(D+'midori_game.json'))
  i=next(j for j,m in enumerate(M['meshes']) if m['name']=='hair')
  nm={'name':'hair','tex':f'hair_h{lab}.png','pos':np.round(pos,4).tolist(),'uv':np.round(np.array(uv,float),4).ravel().tolist(),'idx':idx,
      'skinIndex':top.ravel().tolist(),'skinWeight':np.round(tw,4).ravel().tolist()}
  for kk in ('alpha','order','double'):
    if kk in H0:nm[kk]=H0[kk]
  if isinstance(H0['uv'][0],list):nm['uv']=np.round(np.array(uv,float),4).tolist()
  M['meshes'][i]=nm;M.pop('hairLen',None);next(m for m in M['meshes'] if m['name']=='body')['tex']='body_up.jpg';M['hairStyle']=lab
  json.dump(M,open(D+f'midori_h{lab}_game.json','w'),separators=(',',':'));print(lab,src,'점',len(pos),'면',len(idx)//3,'그림',tx[0])
