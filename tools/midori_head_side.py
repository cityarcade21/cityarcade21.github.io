# 미도리 얼굴 옆(볼 옆·귀 앞·관자놀이·턱선)을 매끈하게 다시 놓기 (2026-12-17 어려운 일 31, 미도리11이 넘김)
# 원인: 촘촘한 몸(hi_body.py)의 얼굴은 "낮은 면 게임 몸(d7d4366) 세모 위의 점"이라 옆얼굴이 큰 판 몇 장이고, 낮은 면 몸에는 귀가 눌려 없어 귀 자리가 통째로 판.
# 고침: 이동 D(게임 몸 − MakeHuman 몸)를 옆얼굴에서만 크게 고르게 한 값(귀 자리는 믿지 않고 둘레에서 메움)으로 바꿈
#       → 큰 모양(머리 너비·턱)은 그대로, 잔 모양은 MakeHuman 몸의 둥근 면. 귀는 MakeHuman 귀가 그대로 살아나고 바깥으로 EK(.5)만큼만 튀어나오게 줄임.
#       midori_face.py의 귀 붙이기(ear)와 midori_head_smooth.py 옮김은 이것으로 갈음(얼굴 손질 전 몸 6a892f6^ 에서 다시 계산), 턱 깎기(jaw)는 그대로 다시 함.
# python3 -I tools/midori_head_side.py <mpfb/data>      → chars/midori/*_game.json 몸 전부(HSIDE 표시가 있으면 건너뜀)
#   환경값 LAM(고르게 세기 150) EK(귀 튀어나옴 .5) OUT=<파일>(midori_game.json만 고쳐 그 파일로 저장, 시험용)
import sys,os,json,glob,subprocess,numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
MP=sys.argv[1];ev=lambda k,d:float(os.environ.get(k,d))
low='/tmp/_midori_low.json';open(low,'w').write(subprocess.check_output(['git','-C',R,'show','d7d4366:chars/midori/midori_game.json']).decode())
src=open(R+'/tools/midori_fit/hi_body.py').read().replace('os.path.dirname(os.path.abspath(__file__))',repr(R+'/tools/midori_fit'))
sys.argv=['x',MP,R+'/tools/midori_fit/midori_targets.json',low,'/dev/null']
exec(src.split("pos=np.array(pos);sv=")[0])
sv=np.array(sv);pos=np.array(pos)
def gbody(rev,k='pos'):return np.array([m for m in json.loads(subprocess.check_output(['git','-C',R,'show',rev+':chars/midori/midori_game.json']))['meshes'] if m['name']=='body'][0][k]).reshape(len(pos),-1)
C0=gbody('6a892f6^');C1=gbody('6a892f6');CUR=gbody('c958985');CUV=gbody('c958985','uv');assert len(C0)==len(pos)==len(CUR)
h=pos[:,1]>6.3;A=np.c_[pos[h],np.ones(h.sum())];L=np.linalg.lstsq(A,C0[h],rcond=None)[0][:3]   # 머리 크기 손질(약 1.08배)
# ── 머리 점(MakeHuman 점 번호)에서 이동을 고르게: (W + LAM·라플라스) Dn = W·D
nv=len(base);hv=bv[gb[bv,1]>HEAD-.6];inh=np.zeros(nv,bool);inh[hv]=True
ed=np.array(sorted({(min(i,j),max(i,j)) for i in hv for j in nb[i]}))
EARZ=(np.abs(base[:,0])>.5)&(np.hypot(base[:,1]-7.10,base[:,2]-.44)<.5)&inh
A1=np.c_[pos[h],np.ones(h.sum())];L4=np.linalg.lstsq(A1,C0[h],rcond=None)[0];gc=np.c_[gb,np.ones(nv)]@L4;gx,gy,gz=gc[:,0],gc[:,1],gc[:,2]   # 게임 자리(지금 크기)
eye=1-sm((np.sqrt((np.abs(gx)-.33)**2+(gy-6.87)**2+(gz-ev('EZ',1.2))**2)-ev('ER',.16))/.08)      # 눈 둘레(속눈썹·눈꺼풀)
mid=1-sm((np.abs(gx)-ev('XM',.16))/.14)                                      # 코·입·턱 가운데
keep=np.maximum(eye,mid*(gz>.3));keep[~inh]=1
val=np.ones(nv,bool)                                                         # 낮은 면 몸에 면이 없는 자리(머리카락 밑이라 지운 두피)의 이동은 믿지 않음
for vi in hv:
    _,ks=tr.query(muv[vi],8);e=min([-min(l.min(),0) for l in (bary(muv[vi],*GU[GI[k]]) for k in ks) if l is not None]+[9]);val[vi]=e<.02
print('두피(면 없음) 점',int((~val).sum()))
# 면이 있어도 눌려 붙은 점(지운 자리 가장자리: 이웃 사이가 MakeHuman 몸의 절반도 안 되거나 2배 넘게 벌어짐)도 믿지 않음
el=lambda Q,i:np.linalg.norm(Q[list(nb[i])]-Q[i],axis=1).mean()
for vi in hv:
    r=el(gb,vi)/el(base,vi)
    if r<ev('RLO',.5) or r>ev('RHI',2):val[vi]=False
for it in range(int(ev('GROW',1))):val[[i for i in hv if not val[list(nb[i])].all()]]=False
print('눌린 점까지',int((~val).sum()))
keep[~val&inh]=0
W=np.where(EARZ|~val,0,1+1e5*keep**2);W[~inh]=1e6
Lp=sp.coo_matrix((np.ones(len(ed)),(ed[:,0],ed[:,1])),shape=(nv,nv));Lp=Lp+Lp.T;Lp=sp.diags(np.asarray(Lp.sum(1)).ravel())-Lp
LAM=ev('LAM',150);Dt=D.copy();Dt[EARZ|~val]=0
Dn=np.column_stack([splu((sp.diags(W)+LAM*Lp).tocsc()).solve(W*Dt[:,k]) for k in range(3)])
# ── 귀: 귀 없는 옆면(자리 메움)을 기준으로 바깥(x)으로 EK만큼만
Pf=base+Dn;fix=np.where(~EARZ,1e6,0.);S=np.column_stack([splu((sp.diags(fix)+Lp+1e-9*sp.eye(nv)).tocsc()).solve(fix*Pf[:,k]) for k in range(3)])
EK=ev('EK',.5);Pe=Pf.copy();Pe[EARZ,0]=S[EARZ,0]+(Pf[EARZ,0]-S[EARZ,0])*EK
dB=(Pe-(base+D))                                                             # MakeHuman 점마다 새 자리 − 옛 자리
t=np.clip((gb[:,1]-HEAD)/.5,0,1)[:,None]
x,y,z=C0[:,0],C0[:,1],C0[:,2]
s=sm((y-ev('Y0',5.95))/.3)*(1-keep[sv])
N0=C0+((dB*t)[sv]@L)*s[:,None]
def jaw(P,s=.08):
    x,y,z=P[:,0],P[:,1],P[:,2];P=P.copy();P[:,0]-=np.sign(x)*s*sm(1-np.abs(y-6.42)/.3)*sm((np.abs(x)-.28)/.17)*sm((z-.6)/.15);return P
NEW=jaw(N0);mv=np.linalg.norm(NEW-CUR,axis=1);print('머리 점',int(inh.sum()),'귀 자리',int(EARZ.sum()),'옮김 평균',mv[mv>1e-4].mean().round(4),'최대',mv.max().round(4),'눈·가운데(그대로) 최대',mv[keep[sv]>.99].max().round(5))
tree=cKDTree(np.c_[CUR,CUV*4]);   # 한 점에 겹친 점(지운 두피)이 있어 자리+uv로 맞춤
dl=NEW-CUR;OUT=os.environ.get('OUT')
if OUT:np.savez('/tmp/_hs.npz',C0=C0,CUR=CUR,NEW=NEW,sv=sv,keep=keep,val=val,EARZ=EARZ,D=D,Dn=Dn,base=base,gc=gc,s=s,inh=inh,F=np.array(idx).reshape(-1,3),W=W)
for f in sorted(glob.glob(R+'/chars/midori/*_game.json')):
    if OUT and os.path.basename(f)!='midori_game.json':continue
    if os.path.basename(f).startswith('_') or os.path.basename(f)=='under_game.json':continue   # under_game.json은 다른(낮은 면) 몸
    d=json.load(open(f))
    if d.get('HSIDE'):print(os.path.basename(f),'이미 함');continue
    for m in d['meshes']:
        if m['name']!='body':continue
        P=np.array(m['pos']).reshape(-1,3);dd,k=tree.query(np.c_[P,np.array(m['uv']).reshape(-1,2)*4]);ok=dd<1e-3;hd=P[:,1]>6.0;print(os.path.basename(f),'머리 점',int(hd.sum()),'못 맞춘 점',int((hd&~ok).sum()),end=' ')
        P[ok]+=dl[k[ok]];I=np.array(m['idx']).reshape(-1,3);key=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel();G_=np.zeros((key.max()+1,3))
        fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
        for a in range(3):np.add.at(G_,key[I[:,a]],fn)
        N=G_[key];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        if 'n' in m:
            n0=np.array(m['n']).reshape(-1,3);u=(ok&(P[:,1]>5.9))[:,None]*np.ones(3,bool);n0=np.where(u,N,n0);m['n']=np.round(n0,4).ravel().tolist()
        m['pos']=np.round(P,5).tolist() if isinstance(m['pos'][0],list) else np.round(P,5).ravel().tolist()
        print('옮긴 점',int((np.abs(dl[k[ok]]).sum(1)>1e-6).sum()))
    if not OUT:d['HSIDE']=1
    json.dump(d,open(OUT or f,'w'),separators=(',',':'))
# ── 그림(body.jpg): 드러난 옆얼굴·관자놀이의 두피 칠(주황 점·검은 얼룩)과 눈꼬리 뒤로 번진 눈화장을 살색으로, 머리카락 바로 밑 두피는 머리색으로
#    (머리 옆이 제 모양이 되면서 머리카락 가닥 사이로 두피가 보이는 자리는 살색 대신 머리색이 보이게). 원본은 커밋 c958985의 body.jpg라 다시 돌려도 같음
import io
from PIL import Image
from scipy.ndimage import gaussian_filter
d=json.load(open(OUT or R+'/chars/midori/midori_game.json'));bm=[m for m in d['meshes'] if m['name']=='body'][0];hm=[m for m in d['meshes'] if m['name']=='hair'][0]
P=np.array(bm['pos']).reshape(-1,3);U=np.array(bm['uv']).reshape(-1,2);I=np.array(bm['idx']).reshape(-1,3);HP=np.array(hm['pos']).reshape(-1,3);HI=np.array(hm['idx']).reshape(-1,3)
rng=np.random.default_rng(1);hs=[HP[HI].mean(1)]
for _ in range(12):
    b=rng.dirichlet([1,1,1],len(HI));hs.append((HP[HI]*b[:,:,None]).sum(1))
dh=cKDTree(np.concatenate(hs)).query(P)[0]                                   # 머리카락까지 거리
assert len(P)==len(sv);b0=base[sv];earp=sm((np.abs(b0[:,0])-.60)/.05)*sm((.44-np.hypot(b0[:,1]-7.10,b0[:,2]-.44))/.06)   # 귀(귀 그림은 그대로)
x,y,z=np.abs(P[:,0]),P[:,1],P[:,2]
ep=sm((np.sqrt((x-.33)**2+(y-6.87)**2+(z-1.2)**2)-ev('TE',.14))/.05)         # 눈에서 떨어진 정도
kS=np.maximum(sm((y-6.70)/.08)*sm((1.3-z)/.1)*sm((x-.42)/.06),sm((.85-z)/.12))*sm((y-6.0)/.2)*ep*(1-earp)
hb=ev('HF',-.05)+(ev('HB',.25)-ev('HF',-.05))*sm((.85-z)/.3)                    # 머리카락이 바로 위에 있는 두피
side=sm((y-(ev('SY',6.55)+1.4*(z-.35)))/.1)*sm((x-.3)/.1)                     # 옆머리(귀 뒤로 넘긴 머리카락 밑): 이마 끝~귀 위를 잇는 선 뒤
kB=np.maximum.reduce([sm((hb-dh)/.05)*np.maximum(sm((y-7.0)/.15),sm((.35-z)/.2)),side,sm((.2-z)/.15)])*sm((y-6.3)/.2)*(1-earp)
src=Image.open(io.BytesIO(subprocess.check_output(['git','-C',R,'show','c958985:chars/midori/body.jpg']))).convert('RGB');a=np.asarray(src).astype(np.float32);Hh,Ww=a.shape[:2]
MS=np.zeros((Hh,Ww),np.float32);MB=np.zeros((Hh,Ww),np.float32);CV=np.zeros((Hh,Ww),bool)
for tri in I[(P[I][:,:,1]>5.9).all(1)]:
    q=U[tri]*[Ww,Hh];q[:,1]=Hh-q[:,1];x0,y0=np.floor(q.min(0)).astype(int)-1;x1,y1=np.ceil(q.max(0)).astype(int)+2
    if x1-x0>200 or y1-y0>200:continue
    gx_,gy_=np.meshgrid(np.arange(max(x0,0),min(x1,Ww))+.5,np.arange(max(y0,0),min(y1,Hh))+.5);v0,v1=q[1]-q[0],q[2]-q[0];den=v0[0]*v1[1]-v0[1]*v1[0]
    if abs(den)<1e-9:continue
    px,py=gx_-q[0,0],gy_-q[0,1];l1=(px*v1[1]-py*v1[0])/den;l2=(py*v0[0]-px*v0[1])/den;l0=1-l1-l2;ins=(l0>=-.6/abs(den)**.5)&(l1>=-.6/abs(den)**.5)&(l2>=-.6/abs(den)**.5)
    if not ins.any():continue
    yy=gy_[ins].astype(int);xx=gx_[ins].astype(int);l=np.clip(np.stack([l0[ins],l1[ins],l2[ins]],1),0,1);l/=l.sum(1,keepdims=True)
    MS[yy,xx]=l@kS[tri];MB[yy,xx]=l@kB[tri];CV[yy,xx]=True
lum=a.mean(2);skin=CV&(MS<.02)&(MB<.02);med=np.median(a[skin],0);good=skin&(np.abs(a-med).max(2)<ev('TOL',28))
sg=ev('SG',22);wgt=gaussian_filter(good.astype(np.float32),sg)+1e-4;fill=np.stack([gaussian_filter(a[...,c]*good,sg)/wgt for c in range(3)],2);fill=np.where((wgt>.02)[...,None],fill,med)
fill+=(a-gaussian_filter(a,[3,3,0]))*np.clip(1-np.abs(a-med).max(2,keepdims=True)/40,0,1)*.6     # 살결 잔무늬는 조금 남김
MS=np.clip(gaussian_filter(np.where(CV,MS,gaussian_filter(MS,3)),1.5),0,1)[...,None];MB=np.clip(gaussian_filter(np.where(CV,MB,gaussian_filter(MB,3)),2),0,1)[...,None]
o=a*(1-MS)+fill*MS;hc=np.array([float(v) for v in os.environ.get('HC','24,21,24').split(',')]);o=o*(1-MB)+hc*MB
tp=R+'/chars/midori/'+('_t_body.jpg' if OUT else 'body.jpg');Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(tp,quality=92);print('그림',os.path.basename(tp),'살색 칸',int((MS>.5).sum()),'머리색 칸',int((MB>.5).sum()))
if OUT:bm['tex']='_t_body.jpg';json.dump(d,open(OUT,'w'),separators=(',',':'))
