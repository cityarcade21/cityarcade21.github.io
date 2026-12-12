# 케이 옷(Room1009)을 다른 MakeHuman 인물 몸에 옮겨 입히기 (2026-12-12 의상공유1)
# python3 kay_outfit_share.py <인물 모델.json> <옷 id(room1009/outfits/list.json)> <출력.json>
#   HEELS=kal_heels_black.jpg  옷에 구두가 없으면 바니걸 하이힐을 빌려 신김
#   DROP=coat,belt,shoes       인물 모델에서 뺄 조각(원래 옷·신발)
#   BODYTEX=skin_mk.jpg        몸 그림 바꾸기
#   BS=60                      이동량을 케이 몸 면을 따라 고르게 하는 횟수(클수록 옷이 원래 모양을 지키고 몸 굴곡은 밀어내기로만 따라감). 0이면 몸 굴곡을 그대로 따라감
#   SM=40                      이동량을 옷 면을 따라 고르게 하는 횟수(가슴·엉덩이 크기가 케이와 많이 다르면 옷 가장자리가 꺾이므로). 0이면 끔
#   RELAX=0.7 RIT=25           옮긴 뒤 눌려 접힌 곳(이웃 거리가 0.7배 아래) 둘레만 25번 고르게 폄(가슴 사이 브라 접힘). RELAX=0이면 끔
#   ERO=0.2                    가린 몸 가장자리를 2cm 되살림(옷 가장자리 밖으로 몸 구멍이 드러나지 않게). 0이면 끔
#   CAP=0.12                   몸에서 떨어진 거리 지키기: 옮긴 뒤 (케이에서의 거리, CAP) 중 작은 값보다 몸에 가까우면 몸 밖으로 밀어냄
# 인물 몸은 케이 몸과 점 수가 달라도 된다(같은 MakeHuman 피부 UV면 됨): 케이 몸 점마다 UV가 같은 인물 몸 자리를 찾아
# (인물 − 케이) 이동량을 구하고, 옷 점마다 가장 가까운 케이 몸 삼각형 위 자리의 이동량을 더한다(몸에 붙은 점은 몸 법선도 따라 돎). 옷이 가리는 몸 면(hide)·하이힐 발 모양(footMorph)도 UV로 옮긴다.
# 케이에만 있는 뼈(팔뚝 비틀기·가슴)는 인물에 있는 가장 가까운 윗뼈로 바꾼다. 그림은 출력 폴더에 복사한다.
import json,sys,os,shutil,numpy as np
from scipy.spatial import cKDTree
SRC,oid,DST=sys.argv[1:4]
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../room1009/outfits/');OD=os.path.dirname(os.path.abspath(DST))
it=[o for o in json.load(open(R+'list.json')) if o['id']==oid][0];shape=it.get('shape',oid.rsplit('_',1)[0]);TX=it['tex'] if isinstance(it['tex'],dict) else {shape:it['tex']}
K=json.load(open(R+'base.json'));T=json.load(open(SRC));O=json.load(open(R+shape+'.json'))
if os.environ.get('HEELS') and 'heel' not in O:
  B=json.load(open(R+'bunny.json'));hm=[m for m in B['meshes'] if m['name']=='heels'][0]
  O['meshes'].append(hm);O['footMorph']=B['footMorph'];O['heel']=B['heel']
if os.environ.get('HEELS'):TX['heels']=os.environ['HEELS']
A=lambda m,k,n:np.array(m[k],float).reshape(-1,n)
kb=K['meshes'][0];tb=[m for m in T['meshes'] if m['name']=='body'][0]
kp,ku,tp,tu=A(kb,'pos',3),A(kb,'uv',2),A(tb,'pos',3),A(tb,'uv',2)
d,j=cKDTree(tu).query(ku,k=3);w=1/(d+1e-6)**2;w/=w.sum(1,keepdims=True)
disp=(tp[j]*w[...,None]).sum(1)-kp                       # 케이 몸 점 → 인물 몸 자리
tk=cKDTree(kp)
BS=int(os.environ.get('BS','60'))
if BS:                                                    # 이동량을 케이 몸 면을 따라 고르게: 가슴골·몸 굴곡 같은 잔 차이는 옷이 따라가지 않고(천처럼 걸침), 키·둘레 같은 큰 차이만 따라감
  _,bi=np.unique(kp.round(3),axis=0,return_inverse=True);bi=bi.ravel();_t=bi[np.array(kb['idx']).reshape(-1,3)]
  bE=np.unique(np.concatenate([_t[:,[0,1]],_t[:,[1,0]],_t[:,[1,2]],_t[:,[2,1]],_t[:,[0,2]],_t[:,[2,0]]]),axis=0)
  _n=bi.max()+1;_c=np.zeros(_n);np.add.at(_c,bi,1);u=np.zeros((_n,3));np.add.at(u,bi,disp);u/=_c[:,None];_d=np.zeros(_n);np.add.at(_d,bE[:,0],1)
  for _ in range(BS):
    _a=np.zeros_like(u);np.add.at(_a,bE[:,0],u[bE[:,1]]);u=0.5*u+0.5*_a/np.maximum(_d,1)[:,None]
  dispS=u[bi]
else:dispS=disp
NROT=float(os.environ.get('NROT','0'));PIT=int(os.environ.get('PIT','6'));RELAX=float(os.environ.get('RELAX','0.7'));RIT=int(os.environ.get('RIT','25'));PSM=int(os.environ.get('PSM','3'));SM=int(os.environ.get('SM','40'));CAP=float(os.environ.get('CAP','0.12'))
def vnorm(p,idx):                                         # 같은 자리 점을 합친 몸 법선
  _,inv=np.unique(p.round(3),axis=0,return_inverse=True);inv=inv.ravel();t=idx.reshape(-1,3)
  fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);n=np.zeros((inv.max()+1,3))
  for c in range(3):np.add.at(n,inv[t[:,c]],fn)
  n=n[inv];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
kN=vnorm(kp,np.array(kb['idx']));tN=vnorm(tp,np.array(tb['idx']));tt=cKDTree(tp)
def smooth(v,inv,E,it):                                   # 옷 면 이웃끼리 평균(같은 자리 점은 한 점으로)
  n=inv.max()+1;c=np.zeros(n);np.add.at(c,inv,1);u=np.zeros((n,v.shape[1]));np.add.at(u,inv,v);u/=c[:,None]
  deg=np.zeros(n);np.add.at(deg,E[:,0],1)
  for _ in range(it):
    a=np.zeros_like(u);np.add.at(a,E[:,0],u[E[:,1]]);u=0.5*u+0.5*a/np.maximum(deg,1)[:,None]
  return u[inv]
kt=np.array(kb['idx']).reshape(-1,3);_c=np.bincount(kt.ravel(),minlength=len(kp));VT=-np.ones((len(kp),_c.max()),int);_f=np.zeros(len(kp),int)
for _t,_r in enumerate(kt):
  for _v in _r:VT[_v,_f[_v]]=_t;_f[_v]+=1
tNk=tN[j[:,0]]                                            # 케이 몸 점 자리의 인물 몸 법선
def bind(x,i):                                            # 옷 점 → 가장 가까운 케이 몸 삼각형 위 자리(무게 b)와 그 삼각형
  c=VT[i[:,:4]].reshape(len(x),-1);ok=c>=0;tr=kt[np.where(ok,c,0)];a,b_,c_=kp[tr[...,0]],kp[tr[...,1]],kp[tr[...,2]]
  v0,v1,v2=b_-a,c_-a,x[:,None]-a;d00=(v0*v0).sum(-1);d01=(v0*v1).sum(-1);d11=(v1*v1).sum(-1);d20=(v2*v0).sum(-1);d21=(v2*v1).sum(-1);den=d00*d11-d01*d01+1e-12
  v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;B=np.stack([1-v-w,v,w],-1).clip(0);B/=B.sum(-1,keepdims=True)
  P=B[...,0:1]*a+B[...,1:2]*b_+B[...,2:3]*c_;dist=np.where(ok,np.linalg.norm(x[:,None]-P,axis=-1),1e9);m=dist.argmin(1);r=np.arange(len(x))
  return tr[r,m],B[r,m]
def move(x,idx):
  d,i=tk.query(x,k=6);tr,B=bind(x,i);mix=lambda a:(a[tr]*B[...,None]).sum(1);un=lambda a:a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-9)
  Pk=mix(kp);off=x-Pk;Nk=un(mix(kN));Nt=un(mix(tNk));sd=(off*Nk).sum(1);far=np.linalg.norm(off,axis=1)
  wn=(1-(far-0.1)/0.3).clip(0,1)                          # 몸에 붙은 점은 몸 법선을 따라 돌고(붙은 거리 유지), 멀리 뜬 점은 평행 이동만
  D=mix(dispS)+(wn*sd)[:,None]*(Nt-Nk)*NROT
  _,inv=np.unique(x.round(3),axis=0,return_inverse=True);inv=inv.ravel();t=inv[idx.reshape(-1,3)]
  E=np.unique(np.concatenate([t[:,[0,1]],t[:,[1,0]],t[:,[1,2]],t[:,[2,1]],t[:,[0,2]],t[:,[2,0]]]),axis=0)
  if SM:                                                  # 몸에서 뜬 점일수록 이동량을 이웃과 고르게(붙은 점은 거의 그대로)
    lw=((far-0.04)/0.2).clip(float(os.environ.get('LWMIN','0.6')),1)[:,None]
    for _ in range(SM):D=D+lw*(smooth(D,inv,E,1)-D)
  y=x+D
  if RELAX:                                               # 옮긴 뒤 눌려 접힌 곳(이웃 거리가 RELAX배 아래로 줄어든 점 둘레)만 자리를 고르게 편다
    n=inv.max()+1;c=np.zeros(n);np.add.at(c,inv,1);ux=np.zeros((n,3));np.add.at(ux,inv,x);ux/=c[:,None];uy=np.zeros((n,3));np.add.at(uy,inv,y);uy/=c[:,None]
    deg=np.zeros(n);np.add.at(deg,E[:,0],1);deg=np.maximum(deg,1)
    l0=np.zeros(n);np.add.at(l0,E[:,0],np.linalg.norm(ux[E[:,0]]-ux[E[:,1]],axis=1));l1=np.zeros(n);np.add.at(l1,E[:,0],np.linalg.norm(uy[E[:,0]]-uy[E[:,1]],axis=1))
    mk=(l1<RELAX*l0).astype(float)
    for _ in range(3):
      a=np.zeros(n);np.add.at(a,E[:,0],mk[E[:,1]]);mk=np.maximum(mk,(a>0).astype(float))
    for _ in range(4):                                    # 가장자리를 부드럽게 섞기
      a=np.zeros(n);np.add.at(a,E[:,0],mk[E[:,1]]);mk=0.5*mk+0.5*a/deg
    for _ in range(RIT):
      a=np.zeros((n,3));np.add.at(a,E[:,0],uy[E[:,1]]);uy=uy+0.5*mk[:,None]*(a/deg[:,None]-uy)
    y=np.where((mk[inv]>0.01)[:,None],uy[inv],y)
  if CAP>0:
    s0=((x-kp[i[:,0]])*kN[i[:,0]]).sum(1);near=d[:,0]<0.6
    sg=np.sign((vnorm(x,idx)*(x-kp[i[:,0]])).sum(1))[:,None];sg[sg==0]=1   # 옷 면 법선이 몸 바깥을 보게
    for _ in range(PIT):
      dq,q=tt.query(y);s1=((y-tp[q])*tN[q]).sum(1);need=np.where(near&(s0>0)&(dq<0.6),np.minimum(s0,CAP)-s1,0).clip(0)
      g=vnorm(y,idx)*sg;c=(g*tN[q]).sum(1)                 # 몸 법선이 아니라 옷 면 법선 쪽으로 민다(가슴 사이에서 몸 법선은 옆을 봐서 브라가 접힘)
      dirn=g/np.maximum(c,0.5)[:,None]
      y=y+smooth((need[:,None]*dirn),inv,E,PSM)
  return y
du,jk=cKDTree(ku).query(tu)                               # 인물 몸 점 → 케이 몸 점
ki=np.array(kb['idx']).reshape(-1,3);hid=np.zeros(len(ki),bool);h=O.get('hide',[])
for s,c in zip(h[0::2],h[1::2]):hid[s:s+c]=True
vh=np.ones(len(kp),bool);vh[np.unique(ki[~hid])]=False
th=vh[jk];ERO=float(os.environ.get('ERO','0.2'))
if ERO>0 and (~th).any():                                 # 가린 몸의 가장자리를 ERO만큼 되살림(옷 가장자리가 케이와 다른 자리에 놓여 몸 구멍이 드러나지 않게)
  dv,_=cKDTree(tp[~th]).query(tp);th&=dv>ERO
ti=np.array(tb['idx']).reshape(-1,3);keep=~th[ti].all(1)
fm=O.get('footMorph',[])
if fm:
  F=np.array(fm).reshape(-1,7);ix=F[:,0].astype(int);dd=np.zeros_like(kp);dd[ix]=F[:,1:4]
  m=np.isin(jk,ix)&(du<0.01);tp[m]+=dd[jk[m]];tb['pos']=tp.round(4).tolist();tb.pop('n',None)
tb['idx']=ti[keep].ravel().tolist()
if os.environ.get('BODYTEX'):tb['tex']=os.environ['BODYTEX']
kn=[b['name'] for b in K['bones']];tn=[b['name'] for b in T['bones']]
def up(i):                                                # 인물에 없는 뼈 → 있는 윗뼈
  while kn[i] not in tn:i=kn.index(K['bones'][i]['parent'])
  return tn.index(kn[i])
bmap=np.array([up(i) for i in range(len(kn))])
drop=set(filter(None,os.environ.get('DROP','').split(',')))
if 'heel' in O:drop.add('shoes')
ms=[m for m in T['meshes'] if m['name'] not in drop]
for m in O['meshes']:
  m['pos']=move(A(m,'pos',3),np.array(m['idx'])).round(4).tolist();m.pop('n',None)
  m['skinIndex']=bmap[np.array(m['skinIndex']).reshape(-1)].tolist()
  m['skinWeight']=np.array(m['skinWeight'],float).reshape(-1).round(4).tolist()
  if m['name'] in TX:m['tex']=TX[m['name']]
  if m.get('double'):m['mat']={'double':True}
  if not os.path.exists(os.path.join(OD,m['tex'])):shutil.copy(R+m['tex'],OD)
  ms.append(m)
T['meshes']=ms
if 'heel' in O:T['heel']=O['heel']
json.dump(T,open(DST,'w'),separators=(',',':'))
print(os.path.basename(DST),'가린 몸 면',int((~keep).sum()),'뺀 조각',sorted(drop),'heel',O.get('heel'),'uv 어긋남 최대',round(float(d[:,0].max()),4))
