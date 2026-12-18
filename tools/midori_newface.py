# 미도리 얼굴 통째로 바꾸기(2026-12-18 미도리15, 사용자 "도저히 안되겠어서 얼굴변경").
# 볼 꺼짐은 예전 낮은 면 게임 몸 얼굴(손질 여러 번)에서 온 것 → 얼굴을 MakeHuman 원래 촘촘한 얼굴(새 얼굴 조절값)로 새로 만들어 붙임.
# python3 -I tools/midori_newface.py <mpfb/data> <후보 A|B|C|D> <입력 _game.json> <저장 .json>
#   얼굴 점: 게임 몸 점 uv → MakeHuman 점 번호. 기존 몸 얼굴 자리에 맞춰(닮음 변환) 새 얼굴을 놓고 턱 밑~목에서 섞음
#   눈·눈썹·속눈썹·머리카락: 가까운 몸 점의 이동을 거리 무게로 따라감. 몸 법선은 바뀐 점만 다시 계산. 표정 morph(차이값)는 그대로
import sys,os,json,gzip,numpy as np
from scipy.spatial import cKDTree
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
MP,CAND,INP,OUT=sys.argv[1:5]
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
cfg=json.load(open(R+'/tools/midori_fit/midori_targets.json'))['targets']
FACE=('head/','chin/','mouth/','eyes/','nose/','forehead/','eyebrows/','cheek/')
def lr(d):   # 'eyes/eye-scale-incr' → 왼·오른 둘 다
    o={}
    for k,v in d.items():
        a,b=k.split('/')
        if a in('eyes','cheek') and not b.startswith(('l-','r-')):o[a+'/l-'+b]=v;o[a+'/r-'+b]=v
        else:o[k]=v
    return o
KEEP={k:v for k,v in cfg.items() if not k.startswith(FACE)}
NOW={k:v for k,v in cfg.items() if k.startswith(FACE)}
C={
 # A 지금 얼굴 조절값 그대로 + 볼 살 채움(손질로 생긴 꺼짐만 없앰)
 'A':dict({k:(0 if ('height' in k and 'eye' in k) else v*.2 if 'lip-volume' in k else v) for k,v in NOW.items()},**lr({'cheek/cheek-volume-incr':.15})),
 # B 동그란 귀여운 얼굴: 둥근 윤곽, 볼 통통, 큰 눈, 작은 코·입
 'B':lr({'head/head-round':.6,'head/head-oval':.3,'head/head-age-decr':.5,'head/head-scale-horiz-decr':.15,'chin/chin-width-decr':.3,'chin/chin-height-decr':.2,
   'cheek/cheek-volume-incr':.3,'cheek/cheek-inner-incr':.15,'eyes/eye-scale-incr':0.5,'eyes/eye-trans-in':.1,
   'nose/nose-scale-horiz-decr':.3,'nose/nose-scale-vert-decr':.3,'nose/nose-point-up':.3,'nose/nose-volume-decr':.3,
   'mouth/mouth-scale-horiz-decr':.25,'mouth/mouth-upperlip-volume-incr':0.06,'mouth/mouth-lowerlip-volume-incr':0.09,'mouth/mouth-angles-up':.3,
   'forehead/forehead-temple-decr':.5,'eyebrows/eyebrows-angle-down':.1}),
 # C 갸름한 V라인 아이돌: 계란형·뾰족한 턱, 광대 살짝, 올라간 눈꼬리, 좁은 코
 'C':lr({'head/head-oval':1.,'head/head-age-decr':.35,'head/head-scale-horiz-decr':.25,'head/head-fat-decr':.1,'chin/chin-triangle':.6,'chin/chin-width-decr':.6,'chin/chin-prominent-incr':.2,
   'cheek/cheek-volume-incr':.15,'cheek/cheek-bones-incr':.2,'eyes/eye-scale-incr':0.5,'eyes/eye-corner2-up':.7,'eyes/eye-corner1-down':.3,
   'nose/nose-width1-decr':.4,'nose/nose-width2-decr':.5,'nose/nose-volume-decr':.35,'nose/nose-point-up':.2,
   'mouth/mouth-upperlip-volume-incr':0.07,'mouth/mouth-lowerlip-volume-incr':0.11,'mouth/mouth-angles-up':.25,'mouth/mouth-cupidsbow-incr':.4,
   'forehead/forehead-temple-decr':.7,'forehead/forehead-scale-vert-decr':.5}),
 # D 성숙한 미인: 오똑한 코, 높은 광대와 채운 볼, 도톰한 입술, 갸름하되 부드러운 턱
 'D':lr({'head/head-oval':.7,'head/head-scale-horiz-decr':.2,'chin/chin-width-decr':.4,'chin/chin-prominent-incr':.3,'chin/chin-height-incr':.1,
   'cheek/cheek-bones-incr':.45,'cheek/cheek-volume-incr':.2,'cheek/cheek-trans-up':.2,'eyes/eye-scale-incr':0.45,'eyes/eye-corner2-up':.4,
   'nose/nose-scale-depth-incr':.25,'nose/nose-hump-decr':.3,'nose/nose-width2-decr':.4,'nose/nose-point-width-decr':.4,'nose/nose-greek-incr':.2,
   'mouth/mouth-upperlip-volume-incr':0.11,'mouth/mouth-lowerlip-volume-incr':0.14,'mouth/mouth-cupidsbow-incr':.5,'mouth/mouth-angles-up':.15,
   'forehead/forehead-temple-decr':.6}),
}
def load_obj(p):
    V=[];VT=[];F=[];g=None
    for line in open(p,errors="ignore"):
        if line.startswith("v "):V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith("vt "):VT.append([float(x) for x in line.split()[1:3]])
        elif line.startswith("g "):g=line.split()[1] if len(line.split())>1 else None
        elif line.startswith("f ") and g=='body':F.append([[int(i)-1 for i in c.split("/")[:2]] for c in line.split()[1:]])
    return np.array(V),np.array(VT),F
V,VT,BF=load_obj(os.path.join(MP,'3dobjs','base.obj'))
def make(t):
    b=V.copy()
    for n,w in t.items():
        p=os.path.join(MP,'targets',n+'.target.gz')
        if not os.path.exists(p):print('없음',n);continue
        idx=[];d=[]
        for line in gzip.open(p,'rt'):
            s=line.split()
            if len(s)==4 and not line.startswith('#'):idx.append(int(s[0]));d.append([float(x) for x in s[1:]])
        if idx:b[np.array(idx)]+=w*np.array(d)
    return b*.913
B0=make(cfg);B1=make(dict(KEEP,**C[CAND]))
t2v={}
for f in BF:
    for vi,ti in f:t2v[ti]=vi
tis=np.array(sorted(t2v));vt=cKDTree(VT[tis])
d=json.load(open(INP));M={m['name']:m for m in d['meshes']};G=M['body']
GP=np.array(G['pos']).reshape(-1,3);GU=np.array(G['uv']).reshape(-1,2)
dd,k=vt.query(GU);vi=np.array([t2v[t] for t in tis[k]]);print('uv 맞춤 최대 차',dd.max())
# 얼굴 자리 맞추기: 기존 몸 머리(y>6.3)와 B0의 같은 점으로 닮음 변환(크기·이동, 회전 없음)
hm=GP[:,1]>6.3;a=B0[vi[hm]];b=GP[hm]
ma,mb=a.mean(0),b.mean(0);s=np.sqrt(((b-mb)**2).sum(0)/((a-ma)**2).sum(0))   # 축마다 따로(게임 머리는 옆으로 좁힘)
def T(x):return (x-ma)*s+mb
NEW=T(B1[vi]);O=T(B0[vi])
# 높이별 옆 폭 비율(게임 몸 ÷ 옛 MakeHuman 얼굴) → 새 얼굴에도 같은 비율(게임 얼굴의 갸름한 윤곽을 살림)
yb=np.arange(5.6,7.8,.05);rx=np.ones(len(yb))
for i,yy in enumerate(yb):
    m=(np.abs(GP[:,1]-yy)<.06)&(np.abs(O[:,0])>.15)&(GP[:,2]>-.2)
    if m.sum()>8:rx[i]=np.clip(np.median(np.abs(GP[m,0])/np.abs(O[m,0])),.8,1.1)
for _ in range(3):rx[1:-1]=(rx[:-2]+rx[1:-1]+rx[2:])/3
NEW[:,0]*=np.interp(NEW[:,1],yb,rx);print('폭 비율',np.round(rx[::4],3))
y=GP[:,1];w=(sm((y-5.8)/.4)*sm((GP[:,2]-.15)/.35))[:,None]   # 얼굴 앞쪽만(옆머리·귀·뒷머리 자리는 그대로 → 머리카락이 그대로 맞음)
P=GP*(1-w)+NEW*w;Dl=P-GP;ch=np.abs(Dl).sum(1)>1e-6
print('크기',np.round(s,4),'바뀐 점',ch.sum(),'최대 이동',round(np.abs(Dl).max(),3))
I=np.array(G['idx']).reshape(-1,3);N=np.zeros_like(P);fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
for j in range(3):np.add.at(N,I[:,j],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
if 'n' in G:n0=np.array(G['n']).reshape(-1,3);n0[ch]=N[ch];G['n']=np.round(n0,4).ravel().tolist()
G['pos']=np.round(P,5).tolist()
hv=np.where(y>5.6)[0];ht=cKDTree(GP[hv])
for nm in('eyes','brows','lashes','hair'):
    if nm not in M:continue
    Q=np.array(M[nm]['pos']).reshape(-1,3);dist,kk=ht.query(Q,8);ww=1/(dist+.02)**2;ww/=ww.sum(1,keepdims=True)
    Q2=Q+(ww[...,None]*Dl[hv[kk]]).sum(1)
    if nm=='eyes':   # 눈알은 모양이 찌그러지지 않게 한쪽씩 통째로 옮김(이동 평균)
        for sg in(1,-1):
            o=Q[:,0]*sg>0;c0=Q[o].mean(0);c1=c0+(Q2[o]-Q[o]).mean(0)
            r=np.where((np.linalg.norm(GP-c0,axis=1)<.28)&(GP[:,2]>c0[2]-.05))[0]   # 눈 둘레 살 점: 눈 구멍 크기 비율만큼 눈알 크기도
            k_=np.linalg.norm(P[r]-c1,axis=1).mean()/np.linalg.norm(GP[r]-c0,axis=1).mean()
            Q2[o]=c1+(Q[o]-c0)*k_;print('눈 크기',sg,round(k_,3))
    M[nm]['pos']=np.round(Q2,5).tolist() if isinstance(M[nm]['pos'][0],list) else np.round(Q2,5).ravel().tolist()
d['newface']=CAND
json.dump(d,open(OUT,'w'),separators=(',',':'));print('저장',OUT)
