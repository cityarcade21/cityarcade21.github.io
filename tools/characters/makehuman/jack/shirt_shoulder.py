# 잭 셔츠(suit) 어깨 이음 고치기(2026-12-15 어려운 일 23, 잭복싱2 요청 "몸과 팔 이음 부분 안어색 수정": 깃·어깨 톱니, 훅 때 어깨 혹)
# 까닭: suit.py 셔츠는 몸판·깃·소매가 따로 겹친 조각이다. 소매 머리가 몸판과 얕은 각도로 겹쳐 기본 자세부터 겹침 선이 계단 모양이었고,
#   조각마다 따르는 뼈가 달라(몸판 쇄골·등뼈, 소매 위팔) 팔을 들면 서로 뚫고 나와 톱니·혹이 됐다. 깃도 밑의 몸판이 솟아 뚫었다
# 고침 ① 소매 세로줄마다 몸판을 뚫고 나오는 자리를 찾아 그 점을 몸판 표면 바로 밑(EPS)에 놓고(법선도 몸판 것), 그 안쪽 소매 면은 없앤다
#      ② 이음 너머 소매 밑에 깔리는 몸판은 한 줄만 남겨 소매 밑(SINK)에 붙이고 나머지 면은 없앤다
#      ③ 무게: 이음 둘레는 몸 피부 무게를 위치로만 받아(SG) 몸판·소매가 같이 움직이게, 겨드랑이 쪽(Y0 아래)은 원래 무게를 두고
#         소매 이음 점은 몸판 무게를 그대로, 다음 NR줄에 걸쳐 팔 무게로 넘긴다(겨드랑이 날개·지느러미 방지). 몸판 묻은 줄은 소매 무게
#      ④ 깃: 깃 밑 몸판은 쇄골·팔 무게를 빼 단단하게, 깃 점은 바로 밑 몸판 표면 무게
# 쓰는 법: suit.py → hide_armpit.py 뒤에 한 번만. python3 tools/characters/makehuman/jack/shirt_shoulder.py [suit.json]  (pip install libigl scipy)
#   이미 돌린 파일에 다시 돌리면 멈춘다(원본은 git a96ad6f의 suit.json). 확인: README "셔츠 어깨 이음"
import json,sys,os,numpy as np,igl
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
E_=lambda k,d:float(os.environ.get(k,d))
R='chars/jack/outfits/';DST=sys.argv[1] if len(sys.argv)>1 else R+'suit.json'
M=json.load(open(R+'base.json'));O=json.load(open(DST));bn=[b['name'] for b in M['bones']];NB=len(bn);ix=bn.index
def parts(m):
  P=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);n=len(P)
  nc,lab=connected_components(coo_matrix((np.ones(len(F)*3),(F.ravel(),np.roll(F,1,1).ravel())),shape=(n,n)),directed=False)
  sz=[(lab==c).sum() for c in range(nc)];t=int(np.argmax(sz));c_=int(np.argmin(sz));sl=[c for c in range(nc) if c not in(t,c_)]
  L=sl[0] if P[lab==sl[0],0].mean()>0 else sl[1];Rr=sl[1] if L==sl[0] else sl[0]
  comp=np.select([lab==t,lab==c_,lab==L,lab==Rr],[0,1,2,3]);return P,F,comp
def sub(P,F,mask):
  idx=np.nonzero(mask)[0];mp=-np.ones(len(P),int);mp[idx]=np.arange(len(idx));f=F[mask[F].all(1)];return P[idx],mp[f],idx
def dense(m):
  P=np.array(m['pos'],float).reshape(-1,3);n=len(P);SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight']).reshape(-1,4);W=np.zeros((n,NB))
  for j in range(4):np.add.at(W,(np.arange(n),SI[:,j]),SW[:,j])
  return P,W/W.sum(1)[:,None]
def vnorm(P,F):
  fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
  for j in range(3):np.add.at(N,F[:,j],fn)
  return N/(np.linalg.norm(N,axis=1)[:,None]+1e-9)
m=[x for x in O['meshes'] if x['name']=='shirt'][0];P,F,comp=parts(m);_,W0=dense(m);n=len(P);N0=np.array(m['n'],float).reshape(-1,3)
if len(np.unique(F))<len(P):sys.exit('이미 돌린 파일입니다(원본 suit.py 결과에만 돌림)')
TV,TF,ti=sub(P,F,comp==0);TN=N0[ti];tfn=np.cross(TV[TF[:,1]]-TV[TF[:,0]],TV[TF[:,2]]-TV[TF[:,0]]);tfn/=np.linalg.norm(tfn,axis=1)[:,None]+1e-9
def tq(Q):   # 몸판까지: 부호 거리(+밖), 가까운 점, 바깥 법선(면), 섞은 꼭짓점 법선
  d,fi,c=igl.point_mesh_squared_distance(Q,TV,TF)[:3];w=igl.fast_winding_number(TV,TF,Q)
  a,b,c_=TV[TF[fi,0]],TV[TF[fi,1]],TV[TF[fi,2]];bc=igl.barycentric_coordinates(np.ascontiguousarray(c),np.ascontiguousarray(a),np.ascontiguousarray(b),np.ascontiguousarray(c_)).reshape(-1,3)
  sn=(TN[TF[fi]]*bc[:,:,None]).sum(1);sn/=np.linalg.norm(sn,axis=1)[:,None]+1e-9
  return np.sqrt(d)*np.where(np.abs(w)>.5,-1,1),c,tfn[fi],sn
EPS,CL,RMAX=E_('EPS',.02),E_('CL',.05),10
drop=np.zeros(len(F),bool);seam=[];seam_idx=[];sunk_idx=[];beyond=np.zeros(n,bool);gall=-np.ones(n);Nn=N0.copy();fcomp=comp[F[:,0]]
for cid in (2,3):
  si=np.nonzero(comp==cid)[0];RS=24;C1=len(si)//RS;X=P[si].reshape(RS,C1,3).copy();assert np.allclose(X[:,0],X[:,-1],atol=1e-3)
  d=tq(X.reshape(-1,3))[0].reshape(RS,C1);rr=np.zeros(C1,int);sm=np.zeros((RS,C1),bool)
  for c in range(C1-1):
    r=0
    for j in range(RMAX,-1,-1):
      if d[j,c]<=0:r=j+1;break
    rr[c]=r;k=max(r-1,0)
    if r>0:s=d[r-1,c]/(d[r-1,c]-d[r,c]);x=X[r-1,c]+s*(X[r,c]-X[r-1,c])
    else:x=X[0,c]
    _,q,fn,sn=tq(x[None]);X[k,c]=q[0]-EPS*fn[0];sm[k,c]=True;Nn[si[k*C1+c]]=sn[0];seam.append(X[k,c].copy());seam_idx.append(int(si[k*C1+c]))
    for j in range(k+1,min(k+3,RS)):   # 이음 바로 다음 고리는 몸판 위로 조금 띄움
      dd,q,fn,_=tq(X[j,c][None]);need=CL*(j-k)
      if dd[0]<need:X[j,c]=q[0]+fn[0]*need if dd[0]>0 else X[j,c]+fn[0]*(need-dd[0])
  seam_idx+=[int(si[max(rr[0]-1,0)*C1+C1-1])];rr[-1]=rr[0];X[:,-1]=X[:,0];sm[:,-1]=sm[:,0];Nn[si.reshape(RS,C1)[:,-1]]=Nn[si.reshape(RS,C1)[:,0]]
  P[si]=X.reshape(-1,3);rowof=np.repeat(np.arange(RS),C1);colof=np.tile(np.arange(C1),RS);loc=-np.ones(n,int);loc[si]=np.arange(len(si))
  kk=np.maximum(rr-1,0)
  for f in np.nonzero(fcomp==cid)[0]:
    l=loc[F[f]];drop[f]=np.all(rowof[l]<=kk[colof[l]])
  # 이음 너머(소매 밑)에 있는 몸판 점은 소매 밑으로 내려 묻는다
  g=np.clip(rowof-kk[colof],0,None).astype(float);gall[si]=rowof-kk[colof];fs=np.nonzero((fcomp==cid)&~drop)[0];SVv=P[si];SFf=loc[F[fs]];Tq=P[ti]
  d2,fi,cp=igl.point_mesh_squared_distance(Tq,SVv,SFf)[:3];bc=igl.barycentric_coordinates(np.ascontiguousarray(cp),SVv[SFf[fi,0]],SVv[SFf[fi,1]],SVv[SFf[fi,2]]).reshape(-1,3)
  gq=(g[SFf[fi]]*bc).sum(1);sfn=np.cross(SVv[SFf[:,1]]-SVv[SFf[:,0]],SVv[SFf[:,2]]-SVv[SFf[:,0]]);sfn/=np.linalg.norm(sfn,axis=1)[:,None]+1e-9
  ctr=SVv.reshape(RS,C1,3)[:,:-1].mean(1);cf=ctr[np.clip(np.round(gq+kk.mean()).astype(int),0,RS-1)]   # 바깥 방향: 소매 축에서 멀어지는 쪽
  nrm=sfn[fi]*np.sign(((cp-cf)*sfn[fi]).sum(1))[:,None];h=((Tq-cp)*nrm).sum(1);SK=E_('SINK',.06)
  by=(gq>E_('G0',.3))&(np.sqrt(d2)<.35);byall=np.zeros(n,bool);byall[ti[by]]=True
  tf=F[fcomp==0];adj=np.zeros(n,bool);mix=tf[byall[tf].any(1)&~byall[tf].all(1)];adj[mix.ravel()]=True;Bm=by&adj[ti]
  # 이음 바로 너머 한 줄(B)만 남겨 소매 밑 이음 가까이에 붙이고, 더 너머는 면을 없앤다
  Xg=P[si].reshape(RS,C1,3);cq=(colof[SFf[fi]]*bc).sum(1);GB=E_('GB',.6);SK=E_('SINK',.05)
  for v in np.nonzero(Bm)[0]:
    c0=min(int(np.floor(cq[v])),C1-2);fc=cq[v]-c0;pts=[]
    for c,wt in ((c0,1-fc),(c0+1,fc)):
      r=kk[c]+min(gq[v],GB);r0=min(int(np.floor(r)),RS-2);fr=r-r0;pts.append(wt*((1-fr)*Xg[r0,c]+fr*Xg[r0+1,c]))
    P[ti[v]]=pts[0]+pts[1]-nrm[v]*SK
  sunk_idx+=ti[Bm].tolist();beyond[ti[by]]=True;print('torso B',int(Bm.sum()),'beyond',int(by.sum()))
  print('side',cid,'seam rows',rr[:-1].tolist())
drop|=beyond[F].all(1);F2=F[~drop];seam=np.array(seam);print('dropped faces',int(drop.sum()))
m['pos']=np.round(P,4).tolist();m['idx']=F2.ravel().tolist();m['n']=np.round(Nn,2).ravel().tolist()
SZ={'seam':seam,'seam_idx':np.array(seam_idx),'sunk_idx':np.array(sunk_idx),'g':gall}
# ---- 무게
b=M['meshes'][0];BP=np.array(b['pos']).reshape(-1,3);BF=np.array(b['idx']).reshape(-1,3);BD=dense(b)[1]
P=np.array(m['pos']).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);n=len(P);W0=dense(m)[1]
key={};grp=np.array([key.setdefault(tuple(np.round(p/.01).astype(int)),len(key)) for p in P]);G=len(key)
nc,lab=connected_components(coo_matrix((np.ones(len(F)*3),(F.ravel(),np.roll(F,1,1).ravel())),shape=(n,n)),directed=False)
sizes=[(lab==c).sum() for c in range(nc)];torso=int(np.argmax(sizes));collar=min((c for c in range(nc) if sizes[c]>50),key=lambda c:sizes[c])
tr=cKDTree(BP);SG=E_('SG',.25)
Wb=np.zeros((n,NB))
for v,nbrs in enumerate(tr.query_ball_point(P,3*SG)):
  if not nbrs:nbrs=[tr.query(P[v])[1]]
  nbrs=np.array(nbrs);w=np.exp(-((BP[nbrs]-P[v])**2).sum(1)/(2*SG*SG))+1e-9;Wb[v]=(w[:,None]*BD[nbrs]).sum(0)/w.sum()
dj=cKDTree(seam).query(P)[0]
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
R0,R1=E_('R0',.45),E_('R1',1.3);mr=ss((R1-dj)/(R1-R0))
Jy=M['bones'][ix('upperarm_l')]['head'][1];mr=mr*ss((P[:,1]-(Jy-E_('Y0',.75)))/E_('YW',.5))
W=W0*(1-mr[:,None])+Wb*mr[:,None]
# 깃: 가장 가까운 몸판 점의 무게
ti=np.nonzero(lab==torso)[0];ci=np.nonzero(lab==collar)[0]
tmap=-np.ones(n,int);tmap[ti]=np.arange(len(ti));TFc=tmap[F[(lab[F]==torso).all(1)]]
arm=[ix(k) for k in bn if k.startswith(('clavicle','upperarm'))]
def collar_fix():
  dc=cKDTree(P[ci]).query(P[ti])[0];mc=ss((E_('C1',.55)-dc)/(E_('C1',.55)-E_('C0',.2)))
  Wt=W[ti].copy();Wt[:,arm]*=(1-mc)[:,None];W[ti]=Wt/Wt.sum(1)[:,None]
  _,fi,cp=igl.point_mesh_squared_distance(P[ci],P[ti],TFc)[:3];f=TFc[fi];bc=igl.barycentric_coordinates(np.ascontiguousarray(cp),P[ti][f[:,0]],P[ti][f[:,1]],P[ti][f[:,2]]).reshape(-1,3)
  W[ci]=(W[ti][f]*bc[:,:,None]).sum(1)
collar_fix()
# 가볍게 섞기(겹친 점 묶음)
GW=np.zeros((G,NB));cnt=np.zeros(G);np.add.at(GW,grp,W);np.add.at(cnt,grp,1);GW/=cnt[:,None];gm=np.zeros(G);np.maximum.at(gm,grp,mr)
gc=np.zeros(G,bool);gc[grp[ci]]=True;gt=np.zeros(G,bool);gt[grp[ti]]=True
nb=[set() for _ in range(G)]
for a,b_,c in grp[F]:
  for x,y in ((a,b_),(b_,c),(c,a)):
    if x!=y:nb[x].add(y);nb[y].add(x)
reg=np.nonzero((gm>0)&(gm<.999)&~(gc&~gt))[0];A=E_('A',.5)
for _ in range(int(E_('IT',4))):
  Nw=GW.copy()
  for g in reg:
    if nb[g]:Nw[g]=(1-A*min(1,gm[g]*3))*GW[g]+A*min(1,gm[g]*3)*GW[list(nb[g])].mean(0)
  GW=Nw
W=GW[grp];collar_fix()
def bary_w(q,src):   # q 점들이 src 조각 표면에서 가장 가까운 점의 무게
  mp=-np.ones(n,int);mp[src]=np.arange(len(src));inS=np.zeros(n,bool);inS[src]=True;Fs=mp[F[inS[F].all(1)]];V=P[src]
  _,fi,cp=igl.point_mesh_squared_distance(P[q],V,Fs)[:3];f=Fs[fi];bc=igl.barycentric_coordinates(np.ascontiguousarray(cp),V[f[:,0]],V[f[:,1]],V[f[:,2]]).reshape(-1,3)
  return (W[src][f]*bc[:,:,None]).sum(1)
si_=SZ['seam_idx'];su=SZ['sunk_idx'];sleeves=np.nonzero((lab!=torso)&(lab!=collar)&(np.array(sizes)[lab]>50))[0]
g=SZ['g'];NR=E_('NR',3)
for k in range(int(NR)):
  q=np.nonzero((g==k)&(lab!=torso))[0];a_=1-k/NR;W[q]=a_*bary_w(q,ti)+(1-a_)*W[q]
for sd in (1,-1):
  q=su[P[su,0]*sd>0];W[q]=bary_w(q,sleeves[P[sleeves,0]*sd>0])
print('weld',len(si_),len(su))
SI=np.zeros((n,4),int);SW=np.zeros((n,4))
for v in range(n):
  top=np.argsort(W[v])[::-1][:4];tw=W[v][top];SI[v]=top;SW[v]=np.round(tw/tw.sum(),4)
m['skinIndex']=SI.flatten().tolist();m['skinWeight']=SW.flatten().tolist()
json.dump(O,open(DST,'w'),separators=(',',':'));print('changed',int((mr>0).sum()),'/',n,'collar',len(ci))
