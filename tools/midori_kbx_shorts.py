# 미도리 킥복싱 의상 D의 무에타이 반바지를 MakeHuman 기본 몸에서 새로 만든다(2026-12-17 미도리10, 흠 ③ 핫팬츠 모양 고침).
# 자료실 청바지 반바지(2800)는 허벅지 위까지 오는 핫팬츠라, 기본 몸(base.obj)의 허리~허벅지 중간 면을 잘라 바깥으로 띄우고
# 다리 쪽은 밑단으로 갈수록 넓게 퍼지게(무에타이 반바지 통) 만든 뒤 자료실 옷 모양(obj·mhclo)으로 저장 → mh2outfit.py로 미도리에 맞춘다.
# python3 -I tools/midori_kbx_shorts.py <mpfb/data> <cloth 폴더>   → <cloth>/9001/{kbx_shorts.obj,kbx_shorts.mhclo}
# MODE=bra: 흰 스포츠 브라(밑가슴 띠~겨드랑이, 앞 목선은 U자로 파고 어깨끈 둘) → NM 9003(무게용 9004). 자료실 3006 브라는 면이 찢어져 살이 비쳐서 새로 만듦
#  환경값 TOP(허리 높이, 기본 1.95) BOT(밑단 높이, 기본 -1.75) OFF(살에서 띄움 .06) FL(밑단 퍼짐 .42)
#  uv: 앞(z+)이 가운데(u .5)인 원통 펼침, v = 높이(밑단 0 → 허리 1). 뒤 이음매는 u+1(그림은 wrapU)
import sys,os,json,numpy as np
MP,CL=sys.argv[1:3];MODE=os.environ.get('MODE','shorts');BRA=MODE=='bra'
if BRA:os.environ.setdefault('TOP','4.6');os.environ.setdefault('BOT','2.95');os.environ.setdefault('OFF','.035');os.environ.setdefault('FL','0')
TOP=float(os.environ.get('TOP',1.95));BOT=float(os.environ.get('BOT',-1.75));OFF=float(os.environ.get('OFF',.06));FL=float(os.environ.get('FL',.42));NM=os.environ.get('NM','9001')   # NM=9002 OFF=0 FL=0 → 같은 모양의 살 위 자리(무게 고르기용)
V=[];F=[];g=None
for l in open(os.path.join(MP,'3dobjs','base.obj')):
  if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
  elif l.startswith('g '):g=l.split()[1] if len(l.split())>1 else None
  elif l.startswith('f ') and g=='body':F.append([int(c.split('/')[0])-1 for c in l.split()[1:]])
V=np.array(V)
# 기본 몸 법선
N=np.zeros_like(V)
for f in F:
  for k in range(len(f)):a,b,c=V[f[k-1]],V[f[k]],V[f[(k+1)%len(f)]];N[f[k]]+=np.cross(c-b,a-b)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
# 고르기: 면 가운데 높이가 BOT~TOP, 팔·손은 빼기(|x|<2.4)
import json as _j
_w=_j.load(open(os.path.join(MP,'rigs','standard','weights.game_engine.json')))['weights'];ARM=np.zeros(len(V))
for _k in ('upperarm_l','upperarm_r'):
  for _v,_x in _w[_k]:ARM[_v]+=_x
def topf(x,z):return 4.35   # 곧은 윗선(U자 목선은 가운데 턱이 져 보여 뺌)
S0,S1=.66,1.22   # 어깨끈 |x| 범위
def okb(f):   # 브라 자리: 밑가슴 띠(BOT)~겨드랑이, 앞은 U자 목선(topf), 어깨끈은 |x| S0~S1에서 어깨 위까지
  c=V[f].mean(0);ax=abs(c[0])
  strap=S0<ax<S1 and c[1]>4.2
  if ARM[f].max()>(.6 if strap else .25) or ax>2.2:return False
  if c[1]<BOT:return False
  if min(V[i,1]-topf(V[i,0],V[i,2]) for i in f)<=0:return True   # 한 점이라도 목선 아래면 넣고, 위 점은 아래에서 목선에 맞춤
  return os.environ.get('STRAP')=='1' and strap and c[1]<6.2   # 어깨끈은 사용자 선택으로 뺌(2026-12-17 끈 없는 스포츠 브라), STRAP=1이면 넣음
sel=[f for f in F if (okb(f) if BRA else BOT<=V[f].mean(0)[1]<=TOP and np.abs(V[f][:,0]).max()<2.4)]
vs=sorted({i for f in sel for i in f});P=V.copy()
# 가장자리 점을 TOP·BOT 높이로 맞춰 밑단·허리선을 곧게
from collections import Counter
E=Counter()
for f in sel:
  for k in range(len(f)):E[tuple(sorted((f[k-1],f[k])))]+=1
bd={i for e,c in E.items() if c==1 for i in e}
if BRA:   # 목선 위로 나간 점은 목선 높이로, 끈 점은 끈 폭 안으로(톱니 없는 곧은 선)
  for i in vs:
    t=topf(P[i,0],P[i,2]);ax=abs(P[i,0])
    if P[i,1]>t:
      if not(S0-.05<ax<S1+.05 and P[i,1]>4.2):P[i,1]=t
if BRA:   # 윗선·끈 가장자리 톱니 펴기: 가장자리 점을 가장자리 이웃 평균 쪽으로(높이만, 밑 띠는 그대로)
  nbr={i:set() for i in bd}
  for e,c in E.items():
    if c==1:nbr[e[0]].add(e[1]);nbr[e[1]].add(e[0])
  for _ in range(6):
    Y={i:np.mean([P[j,1] for j in nbr[i]]) for i in bd if P[i,1]>BOT+.2}
    for i,y in Y.items():P[i,1]=.4*P[i,1]+.6*y
for i in bd:
  if BRA:
    if P[i,1]<BOT+.15:P[i,1]=BOT
  else:P[i,1]=TOP if P[i,1]>(TOP+BOT)/2 else BOT
# 띄우기: 법선 OFF + 다리(가랑이 아래)는 넓적다리 축에서 바깥으로 퍼짐(안쪽은 40%만)
CR=0.0;off=np.zeros_like(V)
for i in vs:
  p=P[i];d=N[i]*OFF;t=np.clip((CR-p[1])/(CR-BOT),0,1)
  if t>0:
    sx=1 if p[0]>=0 else -1;ax=np.array([sx*1.05,p[1],0.25])          # 넓적다리 축(대충, 높이마다)
    r=p-ax;r[1]=0;r/=np.linalg.norm(r)+1e-9;inner=max(0,-sx*r[0])
    d=d+r*FL*t**1.3*(1-.6*inner)
  # 엉덩이·배 앞 조금 넉넉하게
  if not BRA:d=d+N[i]*.03*(OFF>0)*np.clip((TOP-p[1])/1.0,0,1)
  off[i]=d+(P[i]-V[i])   # 가장자리 높이 맞춤도 이동에 넣음
if BRA:   # 매끈하게: 띄운 자리(Q)를 이웃 평균으로 여러 번(가장자리는 가장자리 이웃끼리) — 꼭지 자국·끈 톱니 없앰
  Q=P+off;nb={i:set() for i in vs}
  for f in sel:
    for k in range(len(f)):nb[f[k]].update((f[k-1],f[(k+1)%len(f)]))
  bn={i:set() for i in bd}
  for e,c in E.items():
    if c==1:bn[e[0]].add(e[1]);bn[e[1]].add(e[0])
  for it in range(int(os.environ.get('SMOOTH',12))):
    for lam in (.5,-.53):
      Q2=Q.copy()
      for i in vs:
        n_=bn[i] if i in bn else nb[i]
        if i in bn and P[i,1]<BOT+.05:continue
        Q2[i]=Q[i]+lam*(np.mean([Q[j] for j in n_],0)-Q[i])
      Q=Q2
  off=Q-V
# uv
zc=float(P[vs][:,2].mean())
U={i:np.arctan2(P[i,0],P[i,2]-zc)/(2*np.pi)+.5 for i in vs};Vv={i:np.clip((P[i,1]-BOT)/(TOP-BOT),0,1.6) for i in vs}
os.makedirs(os.path.join(CL,NM),exist_ok=True)
vt=[];vtk={};fl=[];vmap={i:k for k,i in enumerate(vs)}
for f in sel:
  us=[U[i] for i in f];wrap=max(us)-min(us)>.5;cs=[]
  for i in f:
    w_=wrap and U[i]<.5;kk=(i,w_)
    if kk not in vtk:vtk[kk]=len(vt);vt.append((U[i]+w_,Vv[i]))
    cs.append(f'{vmap[i]+1}/{vtk[kk]+1}')
  fl.append('f '+' '.join(cs))
with open(os.path.join(CL,NM,'kbx_shorts.obj'),'w') as o:
  o.write('# kbx shorts\n'+''.join(f'v {P[i,0]+off[i,0]:.5f} {P[i,1]+off[i,1]:.5f} {P[i,2]+off[i,2]:.5f}\n' for i in vs)+''.join(f'vt {a:.5f} {b:.5f}\n' for a,b in vt)+'g shorts\n'+'\n'.join(fl)+'\n')
with open(os.path.join(CL,NM,'kbx_shorts.mhclo'),'w') as o:
  o.write('name kbx_shorts\nobj_file kbx_shorts.obj\nverts 0\n'+''.join(f'{i} {i} {i} 1 0 0 {off[i,0]:.5f} {off[i,1]:.5f} {off[i,2]:.5f}\n' for i in vs)+'delete_verts\n'+' '.join(str(i) for i in vs if ((BOT+.12<V[i,1]<4.0) if BRA else (BOT+.25<V[i,1]<TOP-.15)))+'\n')
print('shorts',len(vs),'verts',len(sel),'faces')
