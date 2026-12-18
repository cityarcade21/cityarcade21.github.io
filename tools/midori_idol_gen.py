# 미도리 아이돌 의상 4벌(2026-12-18 미도리14, 사용자 "아이돌의상제작" → 시안 docs/mockups/midori_idol.html A~D "4개다")의 옷 조각을
# MakeHuman 기본 몸(base.obj)에서 새로 뜬다(midori_kbx_shorts.py와 같은 길: 몸 면을 골라 띄운 껍데기 → 자료실 옷 모양 obj·mhclo).
# 치마만 몸 면이 아니라 허리~밑단 원뿔(주름)로 만들고 점마다 가장 가까운 몸 점에 묶는다(무게는 dance.js skirt()가 다시 나눔).
#   python3 -I tools/midori_idol_gen.py <mpfb/data> <cloth 폴더> [이름...]   → <cloth>/<번호>/{<이름>.obj,<이름>.mhclo}
#   그 뒤: cd tools/characters/makehuman/cloth_lib && python3 -I mh2outfit.py <mpfb/data> ../../../midori_fit/midori_targets.json ../../../../chars/midori/midori_game.json <cloth> <fit> <번호…>
#          python3 tools/midori_idol.py <fit>   (그림·옷 파일 chars/midori/outfits/idol_a~d.json)
# uv: 'cyl' = 몸 가운데 축 둘레 각(앞 u .5) × 높이(v0→0, v1→1), 'leg' = 다리마다 제 축 둘레 각 × 높이. 뒤 이음매는 u+1(그림은 wrapU)
import sys,os,json,heapq,numpy as np
from collections import Counter
from scipy.spatial import cKDTree
MP,CL=sys.argv[1:3];ONLY=set(sys.argv[3:])
V=[];F=[];g=None
for l in open(os.path.join(MP,'3dobjs','base.obj')):
  if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
  elif l.startswith('g '):g=l.split()[1] if len(l.split())>1 else None
  elif l.startswith('f ') and g=='body':F.append([int(c.split('/')[0])-1 for c in l.split()[1:]])
V=np.array(V);BV=np.array(sorted({i for f in F for i in f}))
N=np.zeros_like(V)
for f in F:
  for k in range(len(f)):a,b,c=V[f[k-1]],V[f[k]],V[f[(k+1)%len(f)]];N[f[k]]+=np.cross(c-b,a-b)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
_w=json.load(open(os.path.join(MP,'rigs','standard','weights.game_engine.json')))['weights']
def wsum(*ks):
  a=np.zeros(len(V))
  for k in ks:
    for v,x in _w.get(k,[]):a[v]+=x
  return a
HANDS=[k for k in _w if k.startswith(('hand','index','middle','ring','pinky','thumb'))]
ARM=wsum('upperarm_l','upperarm_r','lowerarm_l','lowerarm_r',*HANDS);LOW=wsum('lowerarm_l','lowerarm_r',*HANDS);HAND=wsum(*HANDS)
HEAD=wsum('neck_01','head');LEG=wsum('thigh_l','thigh_r','calf_l','calf_r','foot_l','foot_r','ball_l','ball_r')
SH=np.array([1.53,5.44,.23]);EL=np.array([3.03,3.63,.2])   # 왼 어깨·팔꿈치(재어 둔 값, x 부호로 좌우)
def armt(p):   # 어깨 0 → 팔꿈치 1 (팔 축에 투영)
  s=np.sign(p[0]) or 1;a=SH*[s,1,1];b=EL*[s,1,1];u=b-a;return float((p-a)@u/(u@u))
LEGX=1.0;ZC=0.15

def save(nm,num,P,faces,off,uvf,dele,binds=None):
  vs=sorted({i for f in faces for i in f});vm={i:k for k,i in enumerate(vs)};Q={i:P[i]+off[i] for i in vs}
  U={i:uvf(i,Q[i]) for i in vs};vt=[];vtk={};fl=[]
  for f in faces:
    us=[U[i][0] for i in f];wrap=max(us)-min(us)>.5;cs=[]
    for i in f:
      w_=wrap and U[i][0]<.5;kk=(i,w_)
      if kk not in vtk:vtk[kk]=len(vt);vt.append((U[i][0]+w_,U[i][1]))
      cs.append(f'{vm[i]+1}/{vtk[kk]+1}')
    fl.append('f '+' '.join(cs))
  d=os.path.join(CL,str(num));os.makedirs(d,exist_ok=True)
  for x in os.listdir(d):os.remove(os.path.join(d,x))
  with open(os.path.join(d,nm+'.obj'),'w') as o:
    o.write(f'# {nm}\n'+''.join(f'v {Q[i][0]:.5f} {Q[i][1]:.5f} {Q[i][2]:.5f}\n' for i in vs)+''.join(f'vt {a:.5f} {b:.5f}\n' for a,b in vt)+f'g {nm}\n'+'\n'.join(fl)+'\n')
  with open(os.path.join(d,nm+'.mhclo'),'w') as o:
    o.write(f'name {nm}\nobj_file {nm}.obj\nverts 0\n')
    for i in vs:
      j=binds[i] if binds else i;q=Q[i]-V[j];o.write(f'{j} {j} {j} 1 0 0 {q[0]:.5f} {q[1]:.5f} {q[2]:.5f}\n')
    o.write('delete_verts\n'+' '.join(str(i) for i in sorted(dele))+'\n')
  print(num,nm,len(vs),'verts',len(faces),'faces','del',len(dele),flush=True)

def cyl(v0,v1,cx=0.,cz=ZC):
  return lambda i,q:(np.arctan2(q[0]-cx,q[2]-cz)/(2*np.pi)+.5,(q[1]-v0)/(v1-v0))
def legu(v0,v1):
  return lambda i,q:(np.arctan2(q[0]-np.sign(q[0])*LEGX,q[2]-ZC)/(2*np.pi)+.5,(q[1]-v0)/(v1-v0))

def edges(faces):
  E=Counter()
  for f in faces:
    for k in range(len(f)):E[tuple(sorted((f[k-1],f[k])))]+=1
  return E

def shell(nm,num,pred,OFF,uvf,cut=None,smooth=8,delin=.12,push=None,keep=None):
  """pred(c,f) → 면 고르기, cut(i,p) → 가장자리 점 자리 맞춤(곧은 선), push(i,p) → 법선 말고 더 띄울 벡터"""
  sel=[f for f in F if pred(V[f].mean(0),f)]
  if keep:sel=keep(sel)
  E=edges(sel);bd={i for e,c in E.items() if c==1 for i in e};vs=sorted({i for f in sel for i in f})
  P=V.copy()
  if cut:
    for i in bd:P[i]=cut(i,P[i])
  off=np.zeros_like(V)
  for i in vs:off[i]=N[i]*OFF+(push(i,P[i]) if push else 0)+(P[i]-V[i])
  Q=P+off;nb={i:set() for i in vs};bn={i:set() for i in bd}
  for f in sel:
    for k in range(len(f)):nb[f[k]].update((f[k-1],f[(k+1)%len(f)]))
  for e,c in E.items():
    if c==1:bn[e[0]].add(e[1]);bn[e[1]].add(e[0])
  for it in range(smooth):
    for lam in (.5,-.53):
      Q2=Q.copy()
      for i in vs:
        n_=bn[i] if i in bn else nb[i]
        if n_:Q2[i]=Q[i]+lam*(np.mean([Q[j] for j in n_],0)-Q[i])
      Q=Q2
  # 매끈하게 한 뒤에도 살 밖 OFF*.7 이상(가까운 몸 점 법선 쪽)
  T=cKDTree(V[BV])
  for _ in range(3):
    dd,kk=T.query(Q[vs],6)
    for a,i in enumerate(vs):
      need=0;nn=np.zeros(3)
      for k,dk in zip(kk[a],dd[a]):
        j=BV[k]
        if dk>.5:continue
        sd=(Q[i]-V[j])@N[j];need=max(need,OFF*.7-sd);nn+=N[j]
      if need>0:Q[i]=Q[i]+nn/(np.linalg.norm(nn)+1e-9)*need
  off=Q-V
  # 숨김: 가장자리에서 delin 넘게 안쪽인 점
  dist=geo(sel,bd);dele=[i for i in vs if dist.get(i,9)>delin]
  save(nm,num,V,sel,off,uvf,dele)
  return sel,bd,off

def geo(sel,src):   # 면 그래프 위 거리(가장자리에서)
  nb={}
  for f in sel:
    for k in range(len(f)):
      a,b=f[k-1],f[k];d=float(np.linalg.norm(V[a]-V[b]));nb.setdefault(a,[]).append((b,d));nb.setdefault(b,[]).append((a,d))
  D={i:0. for i in src};h=[(0.,i) for i in src]
  while h:
    d,i=heapq.heappop(h)
    if d>D.get(i,9e9):continue
    for j,w in nb.get(i,()):
      if d+w<D.get(j,9e9):D[j]=d+w;heapq.heappush(h,(d+w,j))
  return D

def trim(nm,num,base,width,extra,uvf,which=lambda p:True):
  """테두리 띠: base 껍데기 면 중 가장자리(which로 고른 가장자리 점)에서 width 안 면을 extra 더 띄움"""
  sel,bd,off=base;src=[i for i in bd if which(V[i]+off[i])];D=geo(sel,src)
  ts=[f for f in sel if max(D.get(i,9) for i in f)<=width]
  o2=off.copy()
  for f in ts:
    for i in f:o2[i]=off[i]+N[i]*extra
  save(nm,num,V,ts,o2,uvf,[])

def patch(nm,num,base,center,rad,extra,uvf):
  sel,bd,off=base;c=np.array(center)
  ts=[f for f in sel if min(np.linalg.norm((V[f]+off[f]).mean(0)-c*[s,1,1]) for s in (1,-1))<rad]
  o2=off.copy()
  for f in ts:
    for i in f:
      s=np.sign(V[i,0]) or 1;t=1-np.linalg.norm(V[i]+off[i]-c*[s,1,1])/rad;o2[i]=off[i]+N[i]*extra*max(.25,min(1,t*2))
  save(nm,num,V,ts,o2,uvf,[])

# ── 치마: 허리 YT ~ 밑단 YB 원뿔. 높이마다 몸(팔 뺌) 둘레 반지름 최댓값 + 띄움 + 퍼짐 + 주름
NONARM=BV[(ARM[BV]<.05)&(HEAD[BV]<.5)]
def skirt(nm,num,YT,YB,OFF=.07,FLR=.55,NP=0,AMP=0.,NR=22,NS=96):
  P=V[NONARM];th=np.linspace(-np.pi,np.pi,NS+1)
  def rad(y):   # 그 높이 몸 둘레(가장 바깥) 반지름, 각도 칸 48
    m=np.abs(P[:,1]-y)<.22;q=P[m];a=np.arctan2(q[:,0],q[:,2]-ZC);r=np.hypot(q[:,0],q[:,2]-ZC);out=np.zeros(48)
    b=((a+np.pi)/(2*np.pi)*48).astype(int)%48
    for k in range(48):
      rr=r[b==k];out[k]=rr.max() if len(rr) else 0
    for _ in range(3):out=np.maximum(out,.5*(np.roll(out,1)+np.roll(out,-1)))
    return out
  ys=np.linspace(YT,YB,NR+1);R=np.zeros((NR+1,48));run=np.zeros(48)
  for j,y in enumerate(ys):
    run=np.maximum(run,rad(y));R[j]=run
  pos=[];uv=[]
  for j,y in enumerate(ys):
    s=j/NR
    for t in th:
      k=(t+np.pi)/(2*np.pi)*48;k0=int(k)%48;k1=(k0+1)%48;fr=k-int(k);r=R[j,k0]*(1-fr)+R[j,k1]*fr
      r=r+OFF+FLR*s**1.15
      if NP:r+=AMP*(.25+.75*s)*(abs(((t/(2*np.pi)*NP)%1)-.5)*4-1)
      pos.append([r*np.sin(t),y,ZC+r*np.cos(t)]);uv.append((t/(2*np.pi)+.5,1-s))
  pos=np.array(pos);faces=[]
  for j in range(NR):
    for i in range(NS):
      a=j*(NS+1)+i;b=a+1;c=a+NS+1;d=c+1;faces.append([a,c,d,b])
  _,kk=cKDTree(V[NONARM]).query(pos);binds={i:int(NONARM[k]) for i,k in enumerate(kk)}
  d=os.path.join(CL,str(num));os.makedirs(d,exist_ok=True)
  for x in os.listdir(d):os.remove(os.path.join(d,x))
  with open(os.path.join(d,nm+'.obj'),'w') as o:
    o.write(f'# {nm}\n'+''.join(f'v {p[0]:.5f} {p[1]:.5f} {p[2]:.5f}\n' for p in pos)+''.join(f'vt {a:.5f} {b:.5f}\n' for a,b in uv)+f'g {nm}\n'+''.join('f '+' '.join(f'{x+1}/{x+1}' for x in f)+'\n' for f in faces))
  with open(os.path.join(d,nm+'.mhclo'),'w') as o:
    o.write(f'name {nm}\nobj_file {nm}.obj\nverts 0\n')
    for i,p in enumerate(pos):
      j=binds[i];q=p-V[j];o.write(f'{j} {j} {j} 1 0 0 {q[0]:.5f} {q[1]:.5f} {q[2]:.5f}\n')
    o.write('delete_verts\n\n')
  print(num,nm,len(pos),'verts',len(faces),'faces (skirt)',flush=True)

# ── 고르기 도우미
def torso(c,f,y0,y1,armcut=None,neck=.3):
  if HEAD[f].max()>neck:return False
  if LEG[f].max()>.5 and c[1]<.6:return False
  if armcut is None:
    if ARM[f].max()>.25 or abs(c[0])>2.2:return False
    return y0<=c[1]<=y1
  if HAND[f].max()>.05:return False
  if ARM[f].max()>.25:return armt(c)<=armcut and c[1]>2.5
  return y0<=c[1]<=y1 and abs(c[0])<2.4
def ycut(y0,y1,gap=.15):
  def f(i,p):
    q=p.copy()
    if abs(p[1]-y0)<gap+.2 and abs(p[0])<2.4 and ARM[i]<.25:q[1]=y0
    elif abs(p[1]-y1)<gap+.2 and ARM[i]<.25 and abs(p[0])<2.4:q[1]=y1
    return q
  return f
def legsel(y0,y1,foot=True):
  def f(c,ff):
    if ARM[ff].max()>.05 or LEG[ff].min()<.5:return False
    if not foot and c[1]<-7.0:return False
    return c[1]<=y1 and (c[1]>=y0)
  return f
def legcut(y0,y1):
  def f(i,p):
    q=p.copy()
    if abs(p[1]-y1)<.35:q[1]=y1
    if y0>-7.5 and abs(p[1]-y0)<.35:q[1]=y0
    return q
  return f
def front_open(gap,zmin=.3):   # 재킷 앞 트임: 앞(z>zmin) 가운데 |x|<gap 빼기
  return lambda c:not(c[2]>zmin and abs(c[0])<gap)

PARTS={}
def part(num):
  def d(fn):PARTS[num]=fn;return fn
  return d
def jacket(nm,num,y0,arm,OFF,gap,y1=6.3):
  def cut(i,p):
    q=p.copy()
    if abs(p[1]-y0)<.3 and ARM[i]<.25:q[1]=y0
    if gap>0 and p[2]>.3 and abs(p[0])<gap+.25 and p[1]<5.2:q[0]=np.sign(p[0])*gap   # 앞 트임 가장자리 곧게
    return q
  return shell(nm,num,lambda c,f:torso(c,f,y0,y1,armcut=arm) and (gap<=0 or front_open(gap)(c)),OFF,cyl(y0,y1),cut=cut,smooth=10)

# A 걸그룹 무대 반짝이
@part(9101)
def _():shell('idolA_top',9101,lambda c,f:torso(c,f,2.9,4.35),.035,cyl(2.9,4.35),cut=ycut(2.9,4.35),smooth=25)
@part(9102)
def _():jacket('idolA_jacket',9102,3.2,.55,.11,.62)
@part(9103)
def _():skirt('idolA_skirt',9103,1.95,-1.15,OFF=.06,FLR=.32,NP=28,AMP=.05)
@part(9104)
def _():shell('idolA_boots',9104,legsel(-8.5,-3.2),.05,legu(-8.2,-3.2),cut=legcut(-8.5,-3.2),smooth=14,delin=.1)
# B 스팽글 원피스
@part(9201)
def _():
  strap=lambda p:.50<abs(p[0])<.72 and p[1]>4.2
  def cut(i,p):
    q=p.copy()
    if abs(p[1]-1.6)<.35:q[1]=1.6
    elif p[1]>4.1 and not .4<abs(p[0])<.85:q[1]=4.35
    elif p[1]>4.4:q[0]=np.sign(p[0])*(.50 if abs(p[0])<.61 else .72)
    return q
  shell('idolB_bodice',9201,lambda c,f:torso(c,f,1.6,4.35) or (strap(c) and c[1]<6.0 and HEAD[f].max()<.3 and c[2]>-1.6),.04,cyl(1.6,6.1),
        cut=cut,smooth=25)
@part(9202)
def _():skirt('idolB_skirt',9202,1.95,-1.35,OFF=.08,FLR=.5,NP=0)
@part(9203)
def _():shell('idolB_socks',9203,legsel(-6.3,-3.0),.025,legu(-8.2,-3.0),cut=legcut(-6.3,-3.0),smooth=5,delin=.1)
@part(9204)
def _():shell('idolB_boots',9204,legsel(-8.5,-5.9),.09,legu(-8.2,-5.9),cut=legcut(-8.5,-5.9),smooth=14,delin=.1)
# C 걸크러시 블랙
@part(9301)
def _():shell('idolC_corset',9301,lambda c,f:torso(c,f,1.85,4.35),.04,cyl(1.85,4.35),cut=ycut(1.85,4.35),smooth=12)
@part(9302)
def _():jacket('idolC_jacket',9302,3.6,1.05,.11,.7)
@part(9303)
def _():
  import subprocess
  subprocess.run([sys.executable,'-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'midori_kbx_shorts.py'),MP,CL],env={**os.environ,'NM':'9303','TOP':'1.95','BOT':'-1.1','OFF':'.06','FL':'.12'},check=True)
@part(9304)
def _():shell('idolC_net',9304,legsel(-8.5,-0.3),.018,legu(-8.2,-0.3),cut=legcut(-8.5,-0.3),smooth=3,delin=99)
@part(9305)
def _():shell('idolC_boots',9305,legsel(-8.5,-3.0),.055,legu(-8.2,-3.0),cut=legcut(-8.5,-3.0),smooth=14,delin=.1)
# D 화이트 골드 퀸
@part(9401)
def _():shell('idolD_inner',9401,lambda c,f:torso(c,f,2.6,4.35),.035,cyl(2.6,4.35),cut=ycut(2.6,4.35),smooth=12)
@part(9402)
def _():
  b=jacket('idolD_jacket',9402,2.55,1.9,.11,0)
  trim('idolD_trim',9405,b,.2,.02,cyl(2.55,6.3))
  patch('idolD_epaulet',9406,b,[1.75,5.55,.2],.55,.12,cyl(2.55,6.3))
@part(9403)
def _():
  import subprocess
  subprocess.run([sys.executable,'-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'midori_kbx_shorts.py'),MP,CL],env={**os.environ,'NM':'9403','TOP':'2.6','BOT':'-1.25','OFF':'.07','FL':'.2'},check=True)
@part(9404)
def _():shell('idolD_boots',9404,legsel(-8.5,-3.0),.05,legu(-8.2,-3.0),cut=legcut(-8.5,-3.0),smooth=14,delin=.1)

for k in sorted(PARTS):
  if ONLY and str(k) not in ONLY:continue
  PARTS[k]()
