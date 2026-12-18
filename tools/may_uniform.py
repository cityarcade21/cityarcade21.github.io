# 메이 딜러복 A~D·간호사복 A~D(2026-12-18 메이8): 장교복(officer)·승무원복(kal) 모양의 재킷을 조끼(vest)·소매(sleeve)로 나누고 색칠, 앞 V 파기·어깨 둥글게·간호사 청진기
# python3 tools/may_uniform.py → chars/maypark/outfits/uni_<dA..nD>.json(메시 tex = uni/<그림>) + chars/maypark/uni/(그림·list.json). 시험 출력은 python3 tools/may_uniform.py <폴더/>
# 게임: 댄스 dance/index.html MAYUNI(간호사 기본·머리 무작위), Room1009·카지노는 chars/maypark/uni.js(MayUni.load). 올림머리 바탕 모델은 tools/may_updo.py
import json,sys,copy,numpy as np
from PIL import Image,ImageDraw,ImageFilter
R='/home/user/cityarcade21.github.io/';OUT=sys.argv[1] if len(sys.argv)>1 else R+'chars/maypark/uni/';SHP=R+'chars/maypark/outfits/' if len(sys.argv)<=1 else OUT;import os;os.makedirs(OUT,exist_ok=True)
B=json.load(open(R+'chars/maypark/maybare_game.json'));BN=[b['name'] for b in B['bones']];BD={b['name']:b for b in B['bones']}
body=next(m for m in B['meshes'] if m['name']=='body');BP=np.array(body['pos']);BF=np.array(body['idx']).reshape(-1,3)
ARM={i for i,n in enumerate(BN) if any(n.startswith(k) for k in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb'))}
LOW={i for i,n in enumerate(BN) if any(n.startswith(k) for k in('lowerarm','hand','index','middle','ring','pinky','thumb'))}
def wsum(m,S):
  I=np.array(m['skinIndex']).reshape(-1,4);W=np.array(m['skinWeight']).reshape(-1,4)
  return (W*np.isin(I,list(S))).sum(1)
def tup(P):  # 위팔 뼈를 따라 얼마나 내려갔나(0 어깨 → 1 팔꿈치)
  t=np.zeros(len(P))
  for s,sg in(('l',1),('r',-1)):
    h=np.array(BD['upperarm_'+s]['head']);e=np.array(BD['upperarm_'+s]['tail']);d=e-h
    k=(P[:,0]*sg>0);t[k]=((P[k]-h)@d)/(d@d)
  return t
def sub(m,keep):  # 삼각형 일부만 남긴 메시
  F=np.array(m['idx']).reshape(-1,3)[keep];u=np.unique(F);mp=-np.ones(len(m['pos']),int);mp[u]=np.arange(len(u))
  n=dict(m);n['pos']=[m['pos'][i] for i in u];n['uv']=[m['uv'][i] for i in u]
  n['skinIndex']=sum((m['skinIndex'][4*i:4*i+4] for i in u),[]);n['skinWeight']=sum((m['skinWeight'][4*i:4*i+4] for i in u),[])
  n['idx']=mp[F].ravel().tolist();n.pop('n',None)
  if 'col' in m:n['col']=[m['col'][i] for i in u]
  return n
def hide_set(h):
  s=set()
  for i in range(0,len(h),2):s.update(range(h[i],h[i]+h[i+1]))
  return s
def hide_list(s):
  s=sorted(s);o=[]
  for f in s:
    if o and o[-2]+o[-1]==f:o[-1]+=1
    else:o+=[f,1]
  return o
BA=wsum(body,ARM);BL=wsum(body,LOW);BT=tup(BP)
TS=.12;VY=None;DROPCOL=True
def comps(m):
  P=np.round(np.array(m['pos']),3);_,w=np.unique(P,axis=0,return_inverse=True);w=w.ravel();F=w[np.array(m['idx']).reshape(-1,3)];p=list(range(w.max()+1))
  def f(x):
    while p[x]!=x:p[x]=p[p[x]];x=p[x]
    return x
  for a,b,c in F:
    for u,v in((a,b),(b,c)):
      ru,rv=f(u),f(v)
      if ru!=rv:p[ru]=rv
  return np.array([f(i) for i in F[:,0]])
def split(O,jn,mode,cut=.5):
  """jn 재킷을 몸판(vest)·소매(sleeve)로. mode 'long' 긴소매 / 'short' 짧게 / 'none' 소매 없음"""
  j=next(m for m in O['meshes'] if m['name']==jn);P=np.array(j['pos']);F=np.array(j['idx']).reshape(-1,3)
  C3=P[F].mean(1);L=wsum(j,LOW)[F].max(1);t=tup(P)[F].max(1);tc=tup(C3)
  dd=np.full(len(C3),9.)
  for sd,sg in(('l',1),('r',-1)):
    h=np.array(BD['upperarm_'+sd]['head']);e=np.array(BD['upperarm_'+sd]['tail']);d=e-h;k=C3[:,0]*sg>0
    q=np.clip(((C3[k]-h)@d)/(d@d),0,1);dd[k]=np.linalg.norm(C3[k]-(h+q[:,None]*d),axis=1)
  lab=comps(j);sl=np.zeros(len(F),bool);col=np.zeros(len(F),bool)
  for l in np.unique(lab):
    k=lab==l;c=C3[k].mean(0)
    if abs(c[0])>1.5:sl|=k
    elif c[1]>5.6 and k.sum()<len(F)*.2:col|=k
  print(jn,'조각',[(int((lab==l).sum())) for l in np.unique(lab)])
  if VY is not None:  # 앞 V 파기
    yb,yt,w=VY;cut_v=(C3[:,2]>0)&(C3[:,1]>yb)&(np.abs(C3[:,0])<w*(C3[:,1]-yb)/(yt-yb));keepv=~cut_v
  else:keepv=np.ones(len(F),bool)
  O['meshes'].remove(j);O['meshes'].insert(0,dict(sub(j,~sl&keepv&~(col if DROPCOL else 0)),name='vest'))
  if mode=='long':O['meshes'].insert(1,dict(sub(j,sl),name='sleeve'))
  elif mode=='short':
    k=sl&(L<.3)&(t<cut);sv=dict(sub(j,k),name='sleeve');hem(sv,cut-.04);O['meshes'].insert(1,sv)
  if mode!='long':  # 드러나는 팔 살 다시 보이게
    hs=hide_set(O['hide']);fa=BA[BF].mean(1);ft=BT[BF].min(1);fl=BL[BF].max(1)
    show=(fa>.5)&((ft>(cut-.08) if mode=='short' else ft>-1)|(fl>.3))
    O['hide']=hide_list(hs-set(np.where(show)[0].tolist()))
  return O
def border(m):
  from collections import Counter
  F=np.array(m['idx']).reshape(-1,3);E=Counter(tuple(sorted(e)) for f in F for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])));b=np.zeros(len(m['pos']),bool)
  for e,c in E.items():
    if c==1:b[list(e)]=True
  return b
def hem(m,c):
  P=np.array(m['pos']);t=tup(P);b=border(m)&(t>c-.12)
  for sd,sg in(('l',1),('r',-1)):
    h=np.array(BD['upperarm_'+sd]['head']);e=np.array(BD['upperarm_'+sd]['tail']);d=e-h;k=b&(P[:,0]*sg>0)
    P[k]+=(c-t[k])[:,None]*d
  m['pos']=P.round(4).tolist()
def vtrim(O,sn):  # 셔츠는 V 안쪽만 남김(겉옷 밑에서 비치지 않게)
  if VY is None:return
  sh=next(m for m in O['meshes'] if m['name']==sn);P=np.array(sh['pos']);F=np.array(sh['idx']).reshape(-1,3);C3=P[F].mean(1);yb,yt,w=VY
  k=(C3[:,2]>0)&(C3[:,1]>yb-.25)&(np.abs(C3[:,0])<w*(C3[:,1]-yb+.25)/(yt-yb)+.18)
  i=O['meshes'].index(sh);O['meshes'][i]=dict(sub(sh,k),name=sn)
from scipy.spatial import cKDTree
def vn(P,F):
  N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
  for k in range(3):np.add.at(N,F[:,k],fn)
  return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-9)
BN_=vn(BP,BF);BT_=cKDTree(BP)
def shoulder(O,names,off=.07,y0=5.3,y1=5.9,offs=None):
  '''어깨 패드 줄이기: 어깨 둘레 천을 살 + off 자리로 당김(바깥으로 떠 있을 때만)'''
  for m in O['meshes']:
    if m['name'] not in names:continue
    o=(offs or {}).get(m['name'],off);P=np.array(m['pos']);d,i=BT_.query(P);T=BP[i]+BN_[i]*o
    w=np.clip((P[:,1]-y0)/(y1-y0),0,1)*(np.abs(P[:,0])>.45)*(np.abs(P[:,0])<2.6)
    out=((P-BP[i])*BN_[i]).sum(1)>o;w=w*out
    m['pos']=(P+(T-P)*w[:,None]).round(4).tolist();m.pop('n',None)
def capfill(img,m,col,tc=.16):
  '''소매 맨 위(어깨 끝)를 조끼 색으로: 조끼 진동 둘레 톱니가 안 보이게'''
  P=np.array(m['pos']);F=np.array(m['idx']).reshape(-1,3);t=tup(P);D=ImageDraw.Draw(img);S=img.size[0]
  for f in F[t[F].min(1)<tc]:D.polygon([(m['uv'][i][0]*S,(1-m['uv'][i][1])*S) for i in f],fill=tuple(int(c) for c in col))
BSI=np.array(body['skinIndex']).reshape(-1,4);BSW=np.array(body['skinWeight']).reshape(-1,4)
def tube(path,r,sides=10):
  P=[];F=[]
  for i,p in enumerate(path):
    t=path[min(i+1,len(path)-1)]-path[max(i-1,0)];t/=np.linalg.norm(t)+1e-9
    a=np.cross(t,[0,0,1.]);a=a if np.linalg.norm(a)>.1 else np.cross(t,[1.,0,0]);a/=np.linalg.norm(a);b=np.cross(t,a)
    for k in range(sides):th=2*np.pi*k/sides;P.append(p+r*(np.cos(th)*a+np.sin(th)*b))
  for i in range(len(path)-1):
    for k in range(sides):
      a0=i*sides+k;a1=i*sides+(k+1)%sides;b0=a0+sides;b1=a1+sides;F+=[[a0,b0,a1],[a1,b0,b1]]
  return np.array(P),np.array(F)
def disc(c,n,r,h,sides=16):
  n=n/np.linalg.norm(n);a=np.cross(n,[0,1.,0]);a=a if np.linalg.norm(a)>.1 else np.cross(n,[1.,0,0]);a/=np.linalg.norm(a);b=np.cross(n,a);P=[c+n*h,c];F=[]
  for k in range(sides):th=2*np.pi*k/sides;P+=[c+n*h+r*(np.cos(th)*a+np.sin(th)*b),c+r*(np.cos(th)*a+np.sin(th)*b)]
  for k in range(sides):
    i=2+2*k;j=2+2*((k+1)%sides);F+=[[0,i,j],[i,i+1,j],[j,i+1,j+1],[1,j+1,i+1]]
  return np.array(P),np.array(F)
def steth(O,key):
  '''청진기: 목 뒤로 걸쳐 가슴 앞으로 늘어뜨림(겉옷 위 .05)'''
  S=[(m,np.array(m['pos'])) for m in O['meshes'] if m['name'] in('vest',)]
  SP=np.vstack([p for _,p in S]+[BP]);SN=np.vstack([vn(p,np.array(m['idx']).reshape(-1,3)) for m,p in S]+[BN_])
  SI=np.vstack([np.array(m['skinIndex']).reshape(-1,4) for m,_ in S]+[BSI]);SW=np.vstack([np.array(m['skinWeight']).reshape(-1,4) for m,_ in S]+[BSW])
  kt=cKDTree(SP)
  ctrl=np.array([[.50,4.55,1.2],[.55,5.2,1.25],[.6,5.85,.95],[.55,6.3,.35],[.3,6.5,-.15],[0,6.55,-.3],[-.3,6.5,-.15],[-.55,6.3,.35],[-.6,5.85,.95],[-.55,5.2,1.25],[-.45,4.7,1.25]])
  # 부드럽게 잇기
  pts=[]
  for i in range(len(ctrl)-1):
    p0,p1,p2,p3=ctrl[max(i-1,0)],ctrl[i],ctrl[i+1],ctrl[min(i+2,len(ctrl)-1)]
    for t in np.linspace(0,1,7)[:-1]:pts.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
  pts.append(ctrl[-1]);pts=np.array(pts)
  def push(p):  # 살·옷 위 .06 밖으로만 밀기(가까운 점 6개 평균 면)
    d,i=kt.query(p,k=8);c=SP[i].mean(1);n=SN[i].mean(1);n/=np.linalg.norm(n,axis=1,keepdims=True)
    h=((p-c)*n).sum(1);return p+n*np.maximum(.065-h,0)[:,None]
  for it in range(30):
    pts=push(pts);q=pts.copy();q[1:-1]=(pts[:-2]+pts[1:-1]*2+pts[2:])/4;pts=q
  pts=push(pts);d,i=kt.query(pts)
  keep=np.r_[True,np.linalg.norm(np.diff(pts,axis=0),axis=1)>1e-3];pts=pts[keep];TP,TF=tube(pts,.028)
  dP,dF=disc(pts[-1]+SN[i[-1]]*.02,SN[i[-1]],.16,.05)
  eP,eF=disc(pts[0]+SN[i[0]]*.01,SN[i[0]],.06,.04)
  out=[]
  for nm,P_,F_,uvv in(('steth',TP,TF,(.25,.5)),('stethd',np.vstack([dP,eP]),np.vstack([dF,eF+len(dP)]),(.75,.5))):
    d,j=kt.query(P_);out.append({'name':nm,'pos':P_.round(4).tolist(),'uv':[list(uvv)]*len(P_),'idx':F_.ravel().tolist(),'skinIndex':SI[j].ravel().tolist(),'skinWeight':SW[j].ravel().round(4).tolist(),'double':True,'order':1})
  O['meshes']+=out
  im=Image.new('RGB',(64,64),(40,40,44));ImageDraw.Draw(im).rectangle([32,0,64,64],fill=(196,200,206));im.save(OUT+'steth.png')
  return {'steth':'steth.png','stethd':'steth.png'}
def hull_up(x,z):
  o=np.argsort(x);x=x[o];z=z[o];H=[]
  for p in zip(x,z):
    while len(H)>=2 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0:H.pop()
    H.append(p)
  H=np.array(H);return H[:,0],H[:,1]
def bridge(O,names,y0=3.7,y1=5.45,ed=.25,bx=.05):
  """가슴 두 덩이를 한 덩어리로(2026-12-18 사용자): 높이마다 겉 껍질(x칸마다 가장 앞 z)과 볼록 껍질의 차이만큼 모든 겹을 함께 앞으로(겹 사이 간격 유지 → 앞자락 두 겹이 겹쳐 깜빡이지 않음)"""
  Ms=[m for n in names for m in O['meshes'] if m['name']==n];Ps=[np.array(m['pos']) for m in Ms]
  K=[(P[:,2]>.2)&(np.abs(P[:,0])<1.3)&(P[:,1]>y0)&(P[:,1]<y1) for P in Ps]
  W=[np.clip(np.minimum(P[:,1]-y0,y1-P[:,1])/ed,0,1) for P in Ps];W=[w*w*(3-2*w) for w in W]
  D=[np.zeros(len(P)) for P in Ps]
  for yb in np.arange(y0,y1,.04):
    S=[k&(P[:,1]>=yb-.02)&(P[:,1]<yb+.06) for k,P in zip(K,Ps)]
    X=np.concatenate([P[s,0] for s,P in zip(S,Ps)]);Z=np.concatenate([P[s,2] for s,P in zip(S,Ps)])
    if len(X)<4:continue
    bins=np.floor(X/bx).astype(int);ex=[];ez=[]
    for q in np.unique(bins):ex.append((q+.5)*bx);ez.append(Z[bins==q].max())
    ex=np.array(ex);ez=np.array(ez)
    if len(ex)<2:continue
    hx,hz=hull_up(ex,ez);dz=np.maximum(np.interp(ex,hx,hz)-ez,0)
    for s,P,d in zip(S,Ps,D):
      c=s&(P[:,1]>=yb)&(P[:,1]<yb+.04);d[c]=np.interp(P[c,0],ex,dz)
  for m,P,d,w in zip(Ms,Ps,D,W):
    F=np.array(m['idx']).reshape(-1,3);_,inv=np.unique(np.round(P,3),axis=0,return_inverse=True);inv=inv.ravel();n=inv.max()+1
    E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E=inv[E];dd=d*w
    for it in range(12):   # 미는 양 고르게(접힘 방지)
      g=np.zeros(n);np.maximum.at(g,inv,dd);acc=np.zeros(n);cnt=np.zeros(n)
      np.add.at(acc,E[:,0],g[E[:,1]]);np.add.at(acc,E[:,1],g[E[:,0]]);np.add.at(cnt,E[:,0],1);np.add.at(cnt,E[:,1],1)
      g=np.maximum(g,0)*.5+.5*acc/np.maximum(cnt,1);dd=g[inv]
    P[:,2]+=dd;m['pos']=P.round(4).tolist();m.pop('n',None)
def covered(O,outer='vest',inner='sshirt',r=.06):
  '''겉옷에 앞이 가려진 안 셔츠 면은 지움(겉옷 사이로 비치지 않게)'''
  v=next(m for m in O['meshes'] if m['name']==outer);sh=next(m for m in O['meshes'] if m['name']==inner)
  VP=np.array(v['pos']);SP=np.array(sh['pos']);t=cKDTree(VP[:,:2]);F=np.array(sh['idx']).reshape(-1,3)
  cov=np.zeros(len(SP),bool)
  for i,nb in enumerate(t.query_ball_point(SP[:,:2],r)):
    if nb and SP[i,2]>0 and VP[nb,2].max()>SP[i,2]:cov[i]=True
  k=~cov[F].all(1);i=O['meshes'].index(sh);O['meshes'][i]=dict(sub(sh,k),name=inner)
def smoothn(O,skip=('steth','stethd')):
  """솔기(그림판 이음매) 양쪽 점의 빛 방향을 같게: 같은 자리 점끼리 법선 평균 → n"""
  for m in O['meshes']:
    if m['name'] in skip:continue
    P=np.array(m['pos']);F=np.array(m['idx']).reshape(-1,3);N=vn(P,F)
    _,inv=np.unique(np.round(P,3),axis=0,return_inverse=True);inv=inv.ravel();A=np.zeros((inv.max()+1,3));np.add.at(A,inv,N)
    A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-9;m['n']=A[inv].round(4).ravel().tolist()
def skirtconvex(O,name='skirt',ytop=2.3):
  '''치마 단면을 볼록하게(다리 사이로 파고든 천을 펴서 쪼그릴 때 바지처럼 갈라지지 않게)'''
  m=next((x for x in O['meshes'] if x['name']==name),None)
  if not m:return
  P=np.array(m['pos']);lo=P[:,1].min()
  for yb in np.arange(lo-.01,ytop,.05):
    s=np.where((P[:,1]>=yb)&(P[:,1]<yb+.05))[0]
    if len(s)<6:continue
    Q=P[s][:,[0,2]];c=Q.mean(0);o=np.argsort(Q[:,0]);
    # 볼록 껍질(위·아래 두 줄)
    def half(pts):
      H=[]
      for p in pts:
        while len(H)>=2 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0:H.pop()
        H.append(tuple(p))
      return H
    pts=Q[o];up=half(pts);dn=half(pts[::-1]);hull=np.array(up[:-1]+dn[:-1])
    if len(hull)<3:continue
    for j in s:
      v=P[j][[0,2]]-c;r=np.linalg.norm(v)
      if r<1e-6:continue
      u=v/r;best=None
      for a in range(len(hull)):
        p1=hull[a]-c;p2=hull[(a+1)%len(hull)]-c;e=p2-p1;den=u[0]*e[1]-u[1]*e[0]
        if abs(den)<1e-9:continue
        t=(p1[0]*e[1]-p1[1]*e[0])/den;k=(p1[0]*u[1]-p1[1]*u[0])/den
        if t>0 and -1e-6<=k<=1+1e-6:best=t if best is None else max(best,t)
      if best and best>r:
        w=np.clip((ytop-P[j,1])/.3,0,1);nv=c+u*(r+(best-r)*w);P[j,0]=nv[0];P[j,2]=nv[1]
  m['pos']=P.round(4).tolist();m.pop('n',None)
def skirtw(O,name='skirt'):
  '''치마 무게: 허리 → 밑단으로 골반에서 두 허벅지 평균으로, 가운데는 좌우 반반(쪼그릴 때 바지처럼 갈라지지 않게)'''
  m=next((x for x in O['meshes'] if x['name']==name),None)
  if not m:return
  P=np.array(m['pos']);pv,tl,tr=BN.index('pelvis'),BN.index('thigh_l'),BN.index('thigh_r')
  top=P[:,1].max();bot=P[:,1].min();h=np.clip((top-P[:,1])/(top-bot),0,1);s=np.clip((P[:,0]+.7)/1.4,0,1);s=s*s*(3-2*s)
  lw=.75*h;SI=[];SW=[]
  for i in range(len(P)):SI+= [pv,tl,tr,0];SW+=[round(1-lw[i],4),round(lw[i]*s[i],4),round(lw[i]*(1-s[i]),4),0]
  m['skinIndex']=SI;m['skinWeight']=SW
def capin(O,tc=.36,off=.035):
  '''딜러: 소매 윗부분을 조끼 밑으로(팔 들 때 흰 셔츠 조각이 조끼 밖으로 나오지 않게)'''
  m=next((x for x in O['meshes'] if x['name']=='sleeve'),None)
  if not m:return
  P=np.array(m['pos']);t=tup(P);d,i=BT_.query(P);T=BP[i]+BN_[i]*off;w=np.clip((tc-t)/.1,0,1)*(((P-BP[i])*BN_[i]).sum(1)>off)
  m['pos']=(P+(T-P)*w[:,None]).round(4).tolist();m.pop('n',None)
def drop(O,names):O['meshes']=[m for m in O['meshes'] if m['name'] not in names];return O
# ── 그림
rng=np.random.default_rng(3)
def cloth(size,col,noise=2.5):
  a=np.ones((size,size,3))*np.array(col,float);a+=rng.normal(0,noise,(size,size,1));return a
def toimg(a):return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def uvpx(uv,S=1024):return (uv[0]*S,(1-uv[1])*S)
def dots(img,m,mask,col,r):
  d=ImageDraw.Draw(img)
  for i in np.where(mask)[0]:
    x,y=uvpx(m['uv'][i],img.size[0]);d.ellipse([x-r,y-r,x+r,y+r],fill=col)
def front(m,y0,y1,xw=.12):
  P=np.array(m['pos']);return (np.abs(P[:,0])<xw)&(P[:,1]>y0)&(P[:,1]<y1)&(P[:,2]>.3)
def atlas(quads,S=1024):
  a=np.zeros((S,S,3))
  for (x,y),col in quads.items():a[y*S//2:(y+1)*S//2,x*S//2:(x+1)*S//2]=cloth(S//2,col)
  return a
def save(img,name):img.convert('RGB').filter(ImageFilter.GaussianBlur(.6)).save(OUT+name,quality=80);return name
OFF=json.load(open(R+'chars/maypark/outfits/officer.json'));KAL=json.load(open(R+'chars/maypark/outfits/kal.json'))
def heel(col,name):toimg(np.ones((16,16,3))*np.array(col)).save(OUT+name);return name
heel((20,20,22),'h_black.jpg');heel((242,242,240),'h_white.jpg')
def solid(col,name,extra=None,m=None):
  im=toimg(cloth(256,col,5))
  if extra:extra(im)
  return save(im,name)
C={}
def officer_set(key,mode,vest,shirt,pants,neck,sleevecol=None,garter=None,shoe='h_black.jpg',vbtn=(201,162,74),trim=None,cut=.5):
  global VY;VY=(4.5,6.4,.85) if key[0]=='d' else (4.95,6.4,.6)
  O=split(copy.deepcopy(OFF),'offjk',mode,cut);vtrim(O,'offsh');shoulder(O,('vest','sleeve','offsh'),offs={'vest':.075,'sleeve':.075 if mode=='short' else .045,'offsh':.03});bridge(O,('vest','offsh'))
  if mode=='long':capin(O)
  BC=BP[BF].mean(1);bk=(BC[:,2]<0.05)&(BC[:,1]>2.6)&(BC[:,1]<6.0)&(np.abs(BC[:,0])<1.1)&(BA[BF].mean(1)<.3)   # 등 살이 조끼를 뚫고 비침(올림머리로 드러남)
  O['hide']=hide_list(hide_set(O['hide'])|set(np.where(bk)[0].tolist()))
  v=next(m for m in O['meshes'] if m['name']=='vest');sh=next(m for m in O['meshes'] if m['name']=='offsh')
  im=toimg(atlas({(0,0):vest,(1,0):shirt,(0,1):pants,(1,1):pants}))
  if vbtn:dots(im,v,front(v,2.4,4.6,.035),vbtn,4)
  if trim:  # 조끼 V 테두리: 몸판 앞 가장자리 점
    P=np.array(v['pos']);F=np.array(v['idx']).reshape(-1,3);from collections import Counter
    E=Counter(tuple(sorted(e)) for f in F for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])));bd=np.zeros(len(P),bool)
    for e,c in E.items():
      if c==1:bd[list(e)]=True
    yb,yt,w=VY;dots(im,v,bd&(P[:,2]>.6)&(P[:,1]>yb-.1)&(P[:,1]<5.85)&(np.abs(P[:,0])<w*(P[:,1]-yb)/(yt-yb)+.12),trim,5)
  if neck=='bow':
    P=np.array(sh['pos']);top=P[:,1].max();k=front(sh,top-.45,top+1,.34);dots(im,sh,k,(20,20,22),9)
  elif neck=='redbow':
    P=np.array(sh['pos']);top=P[:,1].max();k=front(sh,top-.45,top+1,.34);dots(im,sh,k,(190,22,38),9)
  elif neck=='tie':
    P=np.array(sh['pos']);top=P[:,1].max();k=front(sh,0,top+1,.09);dots(im,sh,k,(20,20,22),8)
  tx={'vest':save(im,key+'.jpg'),'offsh':key+'.jpg','offpt':key+'.jpg','heels':shoe}
  if mode!='none':
    s=next(m for m in O['meshes'] if m['name']=='sleeve')
    def g(img):
      if garter:t=tup(np.array(s['pos']));dots(img,s,(t>.5)&(t<.62),garter,4)
    S=toimg(cloth(512,sleevecol or shirt,2.5))
    if garter:g(S)
    if mode=='long':capfill(S,s,vest,.3)
    tx['sleeve']=save(S,key+'_sl.jpg')
  if key=='nB':
    L=split(copy.deepcopy(OFF),'offjk','long');ls=next(m for m in L['meshes'] if m['name']=='sleeve');ls=dict(ls,name='inner')
    P=np.array(ls['pos']);t=tup(P);k=t<.55
    for sd,sg in(('l',1),('r',-1)):
      h=np.array(BD['upperarm_'+sd]['head']);e=np.array(BD['upperarm_'+sd]['tail']);d=e-h;kk=k&(P[:,0]*sg>0);q=np.clip(((P[kk]-h)@d)/(d@d),0,1)[:,None];ax=h+q*d
      P[kk]=ax+(P[kk]-ax)*.93   # 겉소매 안쪽으로 조금 줄임
    ls['pos']=P.round(4).tolist();T0={'meshes':[ls]};shoulder(T0,('inner',),off=.04);ls=T0['meshes'][0];O['meshes'].insert(2,ls);O['hide']=OFF['hide'];tx['inner']=save(toimg(cloth(256,W,4)),key+'_in.jpg')
  if key[0]=='n':tx.update(steth(O,key))
  smoothn(O);json.dump(O,open(OUT+key+'.json','w'));C[key]=tx
W=(246,246,242)
officer_set('dA','long',(26,26,30),W,(24,24,28),'bow')
officer_set('dC','long',(18,18,20),(36,36,40),(20,20,24),'redbow',trim=(212,175,55))
officer_set('dD','long',(58,60,66),W,(28,29,33),'tie',garter=(201,162,74))
officer_set('nA','short',(36,54,94),(36,54,94),(36,54,94),None,shoe='h_white.jpg',vbtn=None)
officer_set('nB','short',(140,195,232),W,(140,195,232),None,sleevecol=(140,195,232),shoe='h_white.jpg',vbtn=None)
officer_set('nD','short',(107,31,53),(107,31,53),(107,31,53),None,shoe='h_black.jpg',vbtn=None)
# 승무원복 바탕: 딜러 B(버건디 조끼+검정 치마), 간호사 C(흰 원피스)
def kal_set(key,mode,jk,shirt,skirt,neck,shoe,sleevecol=None,keep=(),cut=.5,vbtn=(201,162,74)):
  global VY;VY=None
  O=drop(split(copy.deepcopy(KAL),'jacket',mode,cut),[n for n in('scarf','pin','badge') if n not in keep]);shoulder(O,('vest','sleeve','sshirt'),offs={'vest':.075,'sleeve':.075 if mode=='short' else .045,'sshirt':.03});bridge(O,('vest','sshirt'));covered(O);skirtconvex(O);skirtw(O)
  for m in O['meshes']:
    if m['name']=='skirt':m['tube']=[.5,.3]   # 댄스 통치마(dance/dance.js tubeSkirt, 2026-12-18 어려운 일 32): 허벅지 몫 좌우 반반 + 앞 아래는 골반 몫을 허벅지로. 원래 승무원복 kal.json skirt에는 [.5,.3,.27]을 직접 적어 둠
  if mode=='long':capin(O)
  v=next(m for m in O['meshes'] if m['name']=='vest');sh=next(m for m in O['meshes'] if m['name']=='sshirt')
  im=toimg(atlas({(0,0):jk,(1,0):shirt,(0,1):skirt,(1,1):(212,180,90)}))
  ImageDraw.Draw(im).rectangle([500,0,513,515],fill=tuple(int(c) for c in jk))   # 조끼 그림 가장자리 번짐(흰 셔츠 칸이 조끼에 점으로 묻어남) 막기
  if vbtn:dots(im,v,front(v,2.4,4.6,.035),vbtn,4)
  if neck=='bow':
    P=np.array(sh['pos']);top=P[:,1].max();dots(im,sh,front(sh,top-.45,top+1,.34),(20,20,22),9)
  tx={'vest':save(im,key+'.jpg'),'sshirt':key+'.jpg','skirt':key+'.jpg','heels':shoe}
  for n in keep:tx[n]=key+'.jpg'
  if key[0]=='n':tx.update(steth(O,key))
  if mode!='none':
    S=toimg(cloth(512,sleevecol or shirt,2.5));sv=next(m for m in O['meshes'] if m['name']=='sleeve')
    if mode=='long':capfill(S,sv,jk,.3)
    tx['sleeve']=save(S,key+'_sl.jpg')
  smoothn(O);json.dump(O,open(OUT+key+'.json','w'));C[key]=tx
kal_set('dB','long',(110,28,42),W,(24,24,28),'bow','h_black.jpg',keep=('badge',))
kal_set('nC','short',W,W,W,None,'h_white.jpg',vbtn=(200,200,200))
NAME={'dA':('딜러(클래식 블랙)','DEALER'),'dB':('딜러(버건디 스커트)','DEALER'),'dC':('딜러(올블랙 금장식)','DEALER'),'dD':('딜러(넥타이·팔 밴드)','DEALER'),
 'nA':('간호사(네이비 스크럽)','NURSE'),'nB':('간호사(하늘색 스크럽)','NURSE'),'nC':('간호사(흰 원피스)','NURSE'),'nD':('간호사(와인 스크럽)','NURSE')}
L=[]
for k in sorted(C):
  O=json.load(open(OUT+k+'.json'));os.remove(OUT+k+'.json')
  for m in O['meshes']:m['tex']='uni/'+C[k][m['name']]
  json.dump(O,open(SHP+'uni_'+k+'.json','w'),separators=(',',':'))
  L.append({'id':'uni_'+k,'shape':'uni_'+k,'name':NAME[k][0],'en':NAME[k][1],'kind':'dealer' if k[0]=='d' else 'nurse','tex':{n:'../../maypark/uni/'+f for n,f in C[k].items()}})
json.dump(L,open(OUT+'list.json','w'),ensure_ascii=False,indent=0)
print('ok',list(C))
