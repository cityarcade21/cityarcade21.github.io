# 미도리 얼굴 통째로 바꾸기(2026-12-18 미도리15, 사용자 "도저히 안되겠어서 얼굴변경").
# 볼 꺼짐은 예전 낮은 면 게임 몸 얼굴(손질 여러 번)에서 온 것 → 얼굴을 MakeHuman 원래 촘촘한 얼굴(새 얼굴 조절값)로 새로 만들어 붙임.
# 2026-12-18 사용자 D 확정 → chars/midori/의 _game.json 9개(midori·brasuit·kal·kbx·officer·suit·turtleneck·midori_up1·up2)에 한 번씩 적용함. 다시 돌리지 말 것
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
C={   # 2차(사용자 "완전히 다른 얼굴로, 아이라인 시커멓게 칠한 것만 가져오지 말고"): 생김새를 크게 다르게 + 얼굴 그림·속눈썹·눈썹·눈동자는 midori_newface_tex.py
 # A 청순 내추럴(동양): 부드러운 계란형, 순한 눈, 작은 코·입
 'A':lr({'head/head-oval':.6,'head/head-age-decr':.4,'chin/chin-width-decr':.3,'chin/chin-height-decr':.1,'cheek/cheek-volume-incr':.2,
   'eyes/eye-scale-incr':.3,'eyes/eye-epicanthus-in':.3,'eyes/eye-corner1-down':.2,'nose/nose-scale-horiz-decr':.2,'nose/nose-point-up':.1,'nose/nose-volume-decr':.2,
   'mouth/mouth-scale-horiz-decr':.15,'mouth/mouth-upperlip-volume-incr':.15,'mouth/mouth-lowerlip-volume-incr':.25,'mouth/mouth-angles-up':.2,'eyebrows/eyebrows-angle-down':.2}),
 # B 동안 귀요미: 둥근 얼굴, 큰 눈, 짧은 코끝 들린 코, 작은 입
 'B':lr({'head/head-round':.7,'head/head-age-decr':.8,'chin/chin-height-decr':.3,'chin/chin-width-decr':.2,'cheek/cheek-volume-incr':.35,
   'eyes/eye-scale-incr':.7,'eyes/eye-trans-in':.1,'nose/nose-scale-vert-decr':.4,'nose/nose-scale-horiz-decr':.3,'nose/nose-point-up':.4,
   'mouth/mouth-scale-horiz-decr':.3,'mouth/mouth-lowerlip-volume-incr':.3,'mouth/mouth-angles-up':.35}),
 # C 시크 고양이상: 역삼각 V라인, 올라간 눈꼬리, 높은 광대, 오똑한 코
 'C':lr({'head/head-invertedtriangular':.5,'head/head-oval':.5,'chin/chin-triangle':.6,'chin/chin-prominent-incr':.3,'cheek/cheek-bones-incr':.35,'cheek/cheek-volume-incr':.1,
   'eyes/eye-corner2-up':.9,'eyes/eye-corner1-down':.3,'eyes/eye-scale-incr':.35,'eyebrows/eyebrows-angle-up':.3,
   'nose/nose-width2-decr':.5,'nose/nose-scale-depth-incr':.2,'nose/nose-hump-decr':.2,'mouth/mouth-cupidsbow-incr':.5,'mouth/mouth-upperlip-volume-incr':.2,'mouth/mouth-lowerlip-volume-incr':.3}),
 # D 이국적 혼혈 미인: 다이아몬드형, 높은 광대, 도톰한 입술, 반듯한 코
 'D':lr({'head/head-oval':.5,'head/head-diamond':.3,'cheek/cheek-bones-incr':.5,'cheek/cheek-volume-incr':.2,'chin/chin-prominent-incr':.2,
   'eyes/eye-scale-incr':.4,'eyes/eye-corner2-up':.3,'nose/nose-greek-incr':.2,'nose/nose-point-width-decr':.3,
   'mouth/mouth-lowerlip-volume-decr':.2,'mouth/mouth-cupidsbow-incr':.3,'mouth/mouth-scale-horiz-incr':.05}),
 # 유진2(2026-12-18 사용자 "완전히 다른 얼굴"): A~D는 값이 작아 비슷해 보였음 → 값을 크게(0.6~1.0) 준 E~H
 # E 시원한 서구 미인: 각진 턱선, 큰 입·도톰한 입술, 긴 코, 올라간 눈썹
 'E':lr({'head/head-square':.8,'chin/chin-width-incr':.6,'chin/chin-prominent-incr':.5,'cheek/cheek-bones-incr':.6,'cheek/cheek-volume-decr':.4,
   'eyes/eye-scale-incr':.2,'eyes/eye-epicanthus-out':.6,'eyes/eye-eyefold-up':.5,'eyebrows/eyebrows-angle-up':.6,
   'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.5,'nose/nose-hump-incr':.3,'mouth/mouth-scale-horiz-incr':.5,'mouth/mouth-upperlip-volume-incr':.7,'mouth/mouth-lowerlip-volume-incr':.8}),
 # F 아기 얼굴: 아주 둥근 얼굴, 아주 큰 눈, 짧은 코, 짧은 턱, 통통한 볼
 'F':lr({'head/head-round':1.,'head/head-age-decr':1.,'head/head-fat-incr':.4,'chin/chin-height-decr':.7,'chin/chin-width-decr':.4,'cheek/cheek-volume-incr':.8,
   'eyes/eye-scale-incr':1.,'eyes/eye-trans-down':.3,'eyes/eye-height2-incr':.6,'nose/nose-scale-vert-decr':.8,'nose/nose-scale-horiz-decr':.5,'nose/nose-point-up':.7,
   'mouth/mouth-scale-horiz-decr':.5,'mouth/mouth-lowerlip-volume-incr':.5,'mouth/mouth-angles-up':.4}),
 # G 길고 갸름한 성숙 우아상: 긴 얼굴, 긴 턱, 홀쭉한 볼·높은 광대, 가는 눈, 긴 매부리코
 'G':lr({'head/head-oval':1.,'head/head-rectangular':.4,'head/head-scale-horiz-decr':.4,'head/head-age-incr':.3,'chin/chin-height-incr':.7,'chin/chin-triangle':.5,
   'cheek/cheek-bones-incr':.9,'cheek/cheek-volume-decr':.7,'eyes/eye-scale-decr':.3,'eyes/eye-height2-decr':.5,'eyes/eye-corner2-up':.6,'eyes/eye-epicanthus-in':.6,
   'nose/nose-scale-vert-incr':.7,'nose/nose-hump-incr':.5,'nose/nose-width2-decr':.6,'mouth/mouth-scale-horiz-decr':.2,'mouth/mouth-upperlip-volume-decr':.3}),
 # H 순한 강아지상: 처진 눈꼬리·처진 눈썹, 넓은 코끝, 아주 도톰한 입술, 둥근 턱
 'H':lr({'head/head-round':.5,'head/head-oval':.3,'chin/chin-height-decr':.3,'chin/chin-prominent-decr':.4,'cheek/cheek-volume-incr':.5,'cheek/cheek-bones-decr':.4,
   'eyes/eye-corner2-down':1.,'eyes/eye-corner1-up':.3,'eyes/eye-scale-incr':.6,'eyes/eye-trans-out':.3,'eyebrows/eyebrows-angle-down':.9,
   'nose/nose-point-width-incr':.6,'nose/nose-flaring-incr':.4,'nose/nose-scale-vert-decr':.3,'mouth/mouth-upperlip-volume-incr':.9,'mouth/mouth-lowerlip-volume-incr':1.,'mouth/mouth-scale-vert-incr':.4}),
 # 유진2 4차(사용자 "얼굴도 다르게 10개 더"): I~R
 # I 여우상: 역삼각 얼굴, 아주 올라간 눈꼬리, 작은 코, 뾰족한 턱
 'I':lr({'head/head-invertedtriangular':.9,'chin/chin-triangle':.8,'chin/chin-width-decr':.5,'eyes/eye-corner2-up':1.,'eyes/eye-corner1-down':.5,'eyes/eye-height2-decr':.3,
   'eyebrows/eyebrows-angle-up':.7,'nose/nose-scale-horiz-decr':.5,'nose/nose-point-up':.3,'mouth/mouth-scale-horiz-decr':.3,'mouth/mouth-cupidsbow-incr':.6}),
 # J 무쌍 동양 미인: 넓은 얼굴, 홑꺼풀 가는 눈, 높은 광대, 납작한 코
 'J':lr({'head/head-square':.4,'head/head-scale-horiz-incr':.3,'cheek/cheek-bones-incr':.8,'eyes/eye-height2-decr':.7,'eyes/eye-epicanthus-in':1.,'eyes/eye-eyefold-down':.9,
   'eyes/eye-scale-decr':.2,'nose/nose-scale-depth-decr':.6,'nose/nose-flaring-incr':.3,'nose/nose-hump-decr':.5,'mouth/mouth-lowerlip-volume-incr':.4}),
 # K 날카로운 모델상: 긴 각진 얼굴, 아주 높은 광대·홀쭉한 볼, 큰 턱, 긴 코, 얇은 입술
 'K':lr({'head/head-rectangular':.7,'chin/chin-prominent-incr':.8,'chin/chin-height-incr':.4,'cheek/cheek-volume-decr':1.,'cheek/cheek-bones-incr':1.,
   'nose/nose-hump-incr':.5,'nose/nose-scale-vert-incr':.6,'eyes/eye-trans-in':.3,'eyes/eye-height2-decr':.3,'mouth/mouth-scale-horiz-incr':.3,'mouth/mouth-upperlip-volume-decr':.5,'mouth/mouth-lowerlip-volume-decr':.3}),
 # L 사과볼 상큼상: 동글한 얼굴, 아주 통통한 볼, 보조개, 올라간 입꼬리, 둥근 코끝
 'L':lr({'head/head-round':.6,'cheek/cheek-volume-incr':1.,'cheek/cheek-trans-up':.6,'eyes/eye-scale-decr':.2,'eyes/eye-height2-decr':.2,'mouth/mouth-dimples-in':1.,
   'mouth/mouth-angles-up':.9,'mouth/mouth-laugh-lines-in':.5,'nose/nose-point-width-incr':.6,'nose/nose-scale-vert-decr':.3}),
 # M 지중해 미인: 계란형, 그리스 코, 큰 눈, 도톰한 입술, 짙은 눈썹
 'M':lr({'head/head-oval':.8,'nose/nose-greek-incr':.8,'nose/nose-scale-vert-incr':.4,'nose/nose-scale-depth-incr':.4,'eyes/eye-scale-incr':.5,'eyes/eye-epicanthus-out':.6,
   'eyebrows/eyebrows-trans-down':.4,'mouth/mouth-upperlip-volume-incr':.6,'mouth/mouth-lowerlip-volume-incr':.8,'chin/chin-cleft-incr':.3}),
 # N 아프리카계 미인: 넓은 코끝, 아주 도톰한 입술, 높은 광대
 'N':lr({'head/head-oval':.5,'nose/nose-flaring-incr':.7,'nose/nose-point-width-incr':.6,'nose/nose-scale-depth-decr':.3,'mouth/mouth-upperlip-volume-incr':1.,'mouth/mouth-lowerlip-volume-incr':1.,
   'mouth/mouth-scale-horiz-incr':.3,'cheek/cheek-bones-incr':.6,'eyes/eye-scale-incr':.4,'chin/chin-prominent-incr':.3}),
 # O 북유럽형: 긴 얼굴, 높고 곧은 코, 깊은 눈, 얇은 입술, 단단한 턱
 'O':lr({'head/head-rectangular':.5,'head/head-oval':.3,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.6,'nose/nose-point-up':.3,'eyes/eye-push1-in':.6,'eyes/eye-trans-in':.2,
   'eyebrows/eyebrows-trans-forward':.6,'mouth/mouth-upperlip-volume-decr':.5,'mouth/mouth-lowerlip-volume-decr':.3,'chin/chin-prominent-incr':.5}),
 # P 고양이 아이돌상: 아주 작은 V라인, 큰 눈에 올라간 눈꼬리, 작은 코·입, 또렷한 입술산
 'P':lr({'head/head-invertedtriangular':1.,'chin/chin-triangle':1.,'chin/chin-height-decr':.3,'head/head-age-decr':.5,'eyes/eye-scale-incr':.8,'eyes/eye-corner2-up':.6,
   'nose/nose-scale-horiz-decr':.6,'nose/nose-scale-vert-decr':.3,'mouth/mouth-scale-horiz-decr':.4,'mouth/mouth-cupidsbow-incr':.8}),
 # Q 보이시 중성상: 각진 얼굴, 낮고 곧은 눈썹, 작은 눈, 넓은 턱, 얇은 입술
 'Q':lr({'head/head-square':.7,'chin/chin-width-incr':.7,'eyebrows/eyebrows-trans-down':.6,'eyebrows/eyebrows-angle-down':.3,'eyes/eye-scale-decr':.3,'eyes/eye-height2-decr':.3,
   'nose/nose-scale-depth-incr':.4,'nose/nose-width1-incr':.3,'mouth/mouth-upperlip-volume-decr':.5,'mouth/mouth-lowerlip-volume-decr':.4,'cheek/cheek-volume-decr':.4}),
 # R 나른한 눈매: 긴 계란형, 처진 눈꼬리·내려온 쌍꺼풀, 아주 도톰한 입술, 처진 코끝
 'R':lr({'head/head-oval':.8,'chin/chin-height-incr':.4,'eyes/eye-corner2-down':.6,'eyes/eye-eyefold-down':.6,'eyes/eye-height2-decr':.3,'eyes/eye-scale-incr':.3,
   'mouth/mouth-upperlip-volume-incr':.8,'mouth/mouth-lowerlip-volume-incr':1.,'nose/nose-point-down':.4,'cheek/cheek-bones-incr':.6,'cheek/cheek-volume-decr':.3}),
}# 2026-12-20 스킬 face-new: FACE18=1 이면 후보 = tools/characters/makehuman/face18.json 번호(1~18, 완전히 다른 얼굴 18가지). 인종은 RACE='{"caucasian":1}'(기본 백인, asian·african 섞기 가능)
if os.environ.get('FACE18'):
    _F=json.load(open(R+'/tools/characters/makehuman/face18.json'))['list'][int(CAND)-1]
    C[CAND]=lr(_F['t'])

RACE={'A':{'asian':.9,'caucasian':.1},'B':{'asian':.6,'caucasian':.4},'C':{'asian':.5,'caucasian':.5},'D':{'african':.12,'caucasian':.5,'asian':.38},
 'E':{'caucasian':.9,'asian':.1},'F':{'asian':1.},'G':{'asian':.7,'caucasian':.3},'H':{'asian':.8,'african':.2},
 'I':{'asian':.8,'caucasian':.2},'J':{'asian':1.},'K':{'asian':.5,'caucasian':.5},'L':{'asian':.9,'caucasian':.1},'M':{'caucasian':.85,'african':.15},
 'N':{'african':.9,'caucasian':.1},'O':{'caucasian':1.},'P':{'asian':.9,'caucasian':.1},'Q':{'asian':.7,'caucasian':.3},'R':{'asian':.4,'caucasian':.6}}
for r in('asian','caucasian','african'):KEEP.pop('macrodetails/%s-female-young'%r,None)
for r,v in (RACE[CAND] if CAND in RACE else (os.environ.get('FACE18') and _F.get('race')) or json.loads(os.environ.get('RACE','{"caucasian":1}'))).items():   # face18.json 번호에 race가 있으면 그 값(31~42 미도리 방식)   # FACE18: 인종은 env RACE(인물 설정)
 KEEP['macrodetails/%s-female-young'%r]=v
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
hm=GP[:,1]>6.3
def fit(B):   # 축마다 따로(게임 머리는 옆으로 좁힘). 인종 값을 바꾸면 머리 크기·높이가 달라지므로 새 얼굴도 따로 맞춤
    a=B[vi[hm]];b=GP[hm];ma,mb=a.mean(0),b.mean(0);s=np.sqrt(((b-mb)**2).sum(0)/((a-ma)**2).sum(0))
    return lambda x:(x-ma)*s+mb,s
T,s=fit(B0);T1,_=fit(B1)
NEW=T1(B1[vi]);O=T(B0[vi])
# 높이별 옆 폭 비율(게임 몸 ÷ 옛 MakeHuman 얼굴) → 새 얼굴에도 같은 비율(게임 얼굴의 갸름한 윤곽을 살림)
yb=np.arange(5.6,7.8,.05);rx=np.ones(len(yb))
for i,yy in enumerate(yb):
    m=(np.abs(GP[:,1]-yy)<.06)&(np.abs(O[:,0])>.15)&(GP[:,2]>-.2)
    if m.sum()>8:rx[i]=np.clip(np.median(np.abs(GP[m,0])/np.abs(O[m,0])),.8,1.1)
for _ in range(3):rx[1:-1]=(rx[:-2]+rx[1:-1]+rx[2:])/3
if not os.environ.get('FACE18') or _F.get('rx'):NEW[:,0]*=np.interp(NEW[:,1],yb,rx);print('폭 비율',np.round(rx[::4],3))   # FACE18(새 인물 후보)에는 안 씌움: 미도리 윤곽이 남아 '미도리 얼굴'로 보임(2026-12-20 페이블36)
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
    if nm=='brows' and os.environ.get('FACE18') and _F.get('look',{}).get('geo'):   # 눈썹 모양(굵기 배수, 바깥 기울기, 올림, 길이 배수): 18명마다 다르게
        gt,gs,gl,gn=_F['look']['geo']
        for sg in(1,-1):
            o=Q[:,0]*sg>0;c=Q2[o].mean(0);dx=(Q2[o,0]-c[0])*sg
            Q2[o,1]=c[1]+(Q2[o,1]-c[1])*gt+gs*dx+gl;Q2[o,0]=c[0]+dx*gn*sg
    M[nm]['pos']=np.round(Q2,5).tolist() if isinstance(M[nm]['pos'][0],list) else np.round(Q2,5).ravel().tolist()
d['newface']=CAND
for m in d['meshes']:
    if m['name'] in('body','eyes','brows','lashes') and os.environ.get('TEX'):m['tex']=m['tex'].replace('.','_nf'+CAND+'.')   # TEX=1: 후보 그림 파일(시안용)
json.dump(d,open(OUT,'w'),separators=(',',':'));print('저장',OUT)
