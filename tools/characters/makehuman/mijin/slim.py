# 미진 체형을 게임 모델에서 바로 바꾸기(2026-12-27 미진6, 사용자 "날씬한체형으로 변경 키 172 슬랜더")
# MPFB_DATA=<mpfb/data> python3 slim.py <입력 몸.json> <저장.json> '<값 json>'
#  값: {"macro":.5(온몸 마른 정도 0~1), "goal":[가슴,밑가슴,허리,엉덩이 인치], "leg":1.08(다리 배수), "head":.95(머리 크기 배수), "cm":172, "t":{"arms/…":.5 그 밖의 조절값}}
#  goal은 재는 도구(body_size)로 잰 값이 목표에 오도록 조절값 4개(BR·밑가슴·허리·엉덩이)를 거꾸로 찾는다(허벅지는 엉덩이 값의 절반)
#  bust_dense.py로 가슴 면을 나눈 몸도 받는다(새 점은 양 끝 점의 이동량 평균). 얼굴은 그대로 두고 목 위는 한 덩어리로 옮긴다. 뼈는 MakeHuman 관절 상자가 움직인 만큼 옮긴다
import json,sys,os,gzip,re,tempfile,numpy as np
from scipy.spatial import cKDTree
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(H,'../../..'));import body_size as B
MP=os.environ['MPFB_DATA'];f,o,q=sys.argv[1],sys.argv[2],json.loads(sys.argv[3]);d=json.load(open(f));N0=14517
V=[];G={};key={};SRC=[];g=None
for l in open(MP+'/3dobjs/base.obj'):
    t=l.split()
    if not t:continue
    if t[0]=='v':V.append([float(x) for x in t[1:4]])
    elif t[0]=='g':g=t[1]
    elif t[0]=='f':
        c=[tuple(x.split('/')[:2]) for x in t[1:]];G.setdefault(g,set()).update(int(x[0])-1 for x in c)
        if g=='body':
            for x in c:
                if x not in key:key[x]=len(SRC);SRC.append(int(x[0])-1)
V=np.array(V);SRC=np.array(SRC);assert len(SRC)==N0
b=next(m for m in d['meshes'] if m['name']=='body');P=np.array(b['pos'],float).reshape(-1,3);UV=np.array(b['uv'],float).reshape(-1,2)
s=(P[:N0,1].max()-P[:N0,1].min())/(V[SRC][:,1].max()-V[SRC][:,1].min())
if len(P)>N0:   # 나눈 점의 양 끝 점 찾기(살 그림 자리의 가운데)
    _,k=cKDTree(UV[:N0]).query(UV[N0:],k=16);i,j=np.triu_indices(16,1);e=np.linalg.norm((UV[k[:,i]]+UV[k[:,j]])/2-UV[N0:,None],axis=-1)+.01*np.linalg.norm(P[k[:,i]]-P[k[:,j]],axis=-1)*0
    c=e.argmin(1);r=np.arange(len(k));PA,PB=k[r,i[c]],k[r,j[c]];print('나눈 점',len(k),'그림 자리 어긋남 최대 %.5f'%e.min(1).max())
C={}
def T(n):
    if n not in C:
        D=np.zeros_like(V)
        for l in gzip.open(MP+'/targets/'+n+'.target.gz','rt'):
            t=l.split()
            if len(t)==4 and t[0][0]!='#':D[int(t[0])]=[float(x) for x in t[1:]]
        C[n]=D
    return C[n]
U='macrodetails/universal-female-young-averagemuscle-'
BR='breast/female-young-averagemuscle-averageweight-maxcup-maxfirmness'
BRLOW=float(q.get('brlow',-.3))   # 가슴 조절값은 여기까지만 빼고(더 빼면 가슴이 꺼짐) 나머지는 가슴둘레 조절값으로 줄임
def pm(n,v):return (T(n+('-incr' if v>0 else '-decr'))*abs(v))
R=json.load(open(MP+'/rigs/standard/rig.game_engine.json'));R=R.get('bones',R)
bn={x['name']:x for x in d['bones']};ny=np.array(bn['head']['head'])[1];nb=np.array(bn['neck_01']['head'])[1]
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
hipy=np.array(bn['thigh_l']['head'])[1]
_,INV=np.unique(P[:N0].round(4),axis=0,return_inverse=True);INV=INV.ravel();NU=INV.max()+1;CN=np.bincount(INV,minlength=NU).astype(float)
ED=set();g=None   # 원래 네모 면의 모서리
for l in open(MP+'/3dobjs/base.obj'):
    if l[:2]=='g ':g=l.split()[1]
    elif l[:2]=='f ' and g=='body':
        c=[INV[key[tuple(x.split('/')[:2])]] for x in l.split()[1:]]
        for i in range(len(c)):ED|={(c[i],c[i-1]),(c[i-1],c[i])}
ED=np.array([e for e in ED if e[0]!=e[1]]);DG=np.maximum(np.bincount(ED[:,0],minlength=NU),1).astype(float)
_u,_inv=np.unique(np.round(P,4),axis=0,return_inverse=True);_inv=_inv.ravel();_I=_inv[np.array(b['idx']).reshape(-1,3)]
_E=np.unique(np.concatenate([_I[:,[i,j]] for i in range(3) for j in range(3) if i!=j]),axis=0);_E=_E[_E[:,0]!=_E[:,1]];_dg=np.maximum(np.bincount(_E[:,0],minlength=len(_u)),1)[:,None];_cn=np.bincount(_inv,minlength=len(_u))[:,None]
def lap(A,n,w=.5):   # 그림 이음매로 갈라진 점은 하나로 보고 이웃 평균 쪽으로 n번
    U=np.zeros((len(_u),3));np.add.at(U,_inv,A);U/=_cn
    for _ in range(n):
        a=np.zeros_like(U);np.add.at(a,_E[:,0],U[_E[:,1]]);U=(1-w)*U+w*a/_dg
    return U[_inv]
_bi={z['name']:i for i,z in enumerate(d['bones'])};_si=np.array(b['skinIndex']).reshape(len(P),-1);_sw=np.array(b['skinWeight'],float).reshape(len(P),-1);TW=np.zeros(len(P))
for n,w in(('pelvis',1),('spine_01',1),('spine_02',1),('spine_03',1),('thigh_l',.6),('thigh_r',.6)):TW+=w*(_sw*(_si==_bi[n])).sum(1)
TW=np.clip(lap(np.repeat(TW[:,None],3,1),3)[:,0],0,1)
def build(x):
    D=q.get('macro',0)*(T(U+'minweight')-T(U+'averageweight'))+max(x[0],BRLOW)*T(BR)-min(x[0]-BRLOW,0)*T('torso/measure-bust-circ-decr')+pm('torso/measure-underbust-circ',x[1])+pm('torso/measure-waist-circ',x[2])+pm('torso/measure-hips-circ',x[3])+pm('legs/measure-thigh-circ',x[3]*.5)
    for n,w in q.get('t',{}).items():D=D+w*T(n)
    D=D*s;DB=D[SRC];p0=P[:N0]
    ring=(abs(p0[:,1]-(nb+ny)/2)<.25)&(abs(p0[:,0])<.8);Dn=DB[ring].mean(0);Dn[0]=0
    m=sm((p0[:,1]-nb)/(ny-nb))*(abs(p0[:,0])<1.3);DB=DB*(1-m[:,None])+Dn*m[:,None]
    if q.get('soft'):   # 이동량을 허리~엉덩이에서 이웃과 고르게(골반 옆이 각지지 않게), soft = 횟수
        w=(sm((p0[:,1]-hipy+.6)/.8)*sm((hipy+3.4-p0[:,1])/.8)*(abs(p0[:,0])<2.2))[:,None];u=np.zeros((NU,3));np.add.at(u,INV,DB);u/=CN[:,None];wu=np.zeros((NU,1));wu[INV]=w
        for _ in range(q['soft']):
            a=np.zeros_like(u);np.add.at(a,ED[:,0],u[ED[:,1]]);u=u+wu*.6*(a/DG[:,None]-u)
        DB=u[INV]
    if len(P)>N0:DB=np.vstack([DB,(DB[PA]+DB[PB])/2])
    if q.get('sm'):   # 조절값이 옮긴 양을 온몸에서 이웃끼리 고르게(센 조절값이 만드는 꺼진 자국·각 없애기, 원래 몸 굴곡은 그대로). 목 위는 다시 한 덩어리로
        DB=lap(DB,int(q['sm']));m=sm((P[:,1]-nb)/(ny-nb))*(abs(P[:,0])<1.3);DB=DB*(1-m[:,None])+Dn*m[:,None]
    if q.get('shkeep'):   # 어깨 관절 둘레는 조절값을 덜 먹임(어깨·위팔 윗부분 살이 얇아져 팔을 들면 어깨가 가늘게 조여 보이는 것 막기). shkeep = [반경, 세기 0~1]
        r=np.min([np.linalg.norm(P-np.array(bn[n]['head']),axis=1) for n in('upperarm_l','upperarm_r')],axis=0);DB=DB*(1-q['shkeep'][1]*sm(1.25*(1-r/q['shkeep'][0])))[:,None]
    N=json.loads(json.dumps(d)) if x is None else {**d,'meshes':[dict(z) for z in d['meshes']],'bones':[dict(z) for z in d['bones']]}
    J={};SK=(lambda h:1-q['shkeep'][1]*float(sm(1.25*(1-min(np.linalg.norm(h-np.array(bn[n]['head'])) for n in('upperarm_l','upperarm_r'))/q['shkeep'][0])))) if q.get('shkeep') else (lambda h:1)   # 뼈도 살과 같은 만큼만 옮김
    for z in N['bones']:
        for t in('head','tail'):
            c=R[z['name']][t];h=np.array(z[t],float);up=z['name']=='head' or (z['name']=='neck_01' and t=='tail')
            J[z['name'],t]=h+SK(h)*(Dn if up else D[sorted(G[c['cube_name']])].mean(0) if c.get('strategy')=='CUBE' else D[c['vertex_index']] if c.get('strategy')=='VERTEX' else D[c['vertex_indices']].mean(0) if 'vertex_indices' in c else 1/0) if z['name']!='Root' else h
    X={z['name']:np.array(z['pos'],float).reshape(-1,3)+(DB if z['name']=='body' else Dn) for z in N['meshes']}
    for _ in range(int(q.get('psm',0))):   # 몸통(골반·허리·가슴 뼈에 붙은 살)만 모양 자체를 고르게: 줄였다 늘렸다를 번갈아 부피는 지킴
        for lam in(.5,-.53):X['body']=X['body']+lam*TW[:,None]*(lap(X['body'],1,1)-X['body'])
    # 다리 배수(골반 관절 아래~발목만 세로로) → 머리 크기 → 키
    k=q.get('leg',1);hy=J['thigh_l','head'][1];ay=J['foot_l','head'][1];g=np.arange(-10,10,.01);r=1+(k-1)*sm((hy+.1-g)/1.)*sm((g-ay)/.5);Y=np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2*.01)]);Y+=5-np.interp(5,g,Y)
    def leg(a):a=np.array(a,float).reshape(-1,3).copy();a[:,1]=np.interp(a[:,1],g,Y);return a
    X={n:leg(a) for n,a in X.items()};J={n:leg(a)[0] for n,a in J.items()}
    hk=q.get('head',1);pv=J['head','head'].copy();n0=J['neck_01','head'][1]
    def hd(a,full):w=np.ones(len(a)) if full else sm((a[:,1]-n0)/(pv[1]+.35-n0))*(abs(a[:,0])<1.4);return pv+(a-pv)*(1+(hk-1)*w)[:,None]
    X={n:hd(a,n!='body') for n,a in X.items()}
    for n in J:
        if n[0]=='head':J[n]=hd(J[n][None],True)[0]
    y=X['body'][:,1];S=q.get('cm',172)/10/(y.max()-y.min())
    FY=np.array([0,q['foot']-y.min()*S,0]) if 'foot' in q else np.zeros(3)   # foot = 발바닥 높이(게임들이 바닥을 이 높이에 맞춰 둠. 미진 -7.8379)
    for z in N['meshes']:
        z['pos']=np.round(X[z['name']]*S+FY,4).tolist();z.pop('nrm',None);z.pop('n',None)
        if z.get('morph'):z['morph']={n:{**v,'d':np.round(np.array(v['d'],float)*S*hk,5).tolist()} for n,v in z['morph'].items()}
    for z in N['bones']:
        for t in('head','tail'):z[t]=np.round(J[z['name'],t]*S+FY,5).tolist()
    return N
def meas(x):
    N=build(x);h=tempfile.mktemp('.json');json.dump({'bones':N['bones'],'meshes':[z for z in N['meshes'] if z['name']=='body']},open(h,'w'));r=B.measure(h,None,1.0);os.remove(h);return np.array([r[k] for k in('bust_in','underbust_in','waist_in','hip_in')])
x=np.array(q.get('x',[0,0,0,0]),float)
if q.get('goal'):
    go=np.array(q['goal'],float);Jm=None;best=(9,x)
    for it in range(int(q.get("it",5))):
        r=meas(x);e=go-r;print(it,np.round(x,3),np.round(r,1),flush=True)
        if abs(e).max()<best[0]:best=(abs(e).max(),x)
        if best[0]<.12:break
        if Jm is None:Jm=np.array([(meas(x+.15*np.eye(4)[i])-r)/.15 for i in range(4)]).T
        x=np.clip(x+np.clip(np.linalg.lstsq(Jm,e,rcond=.05)[0],-.8,.8),[-2,-.5,-2,-3.2],[1.6,.5,1.6,1.6])   # 밑가슴은 재는 높이가 튀어 값이 달아나므로 ±.5까지만
    x=best[1]
json.dump(build(x),open(o,'w'),separators=(',',':'));print(o,'조절값',np.round(x,3).tolist())
