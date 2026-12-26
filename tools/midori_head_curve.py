# 미도리 얼굴 옆을 촘촘한 몸의 둥근 면으로(2026-12-17 어려운 일 30, 미도리11이 넘김: 볼 옆·관자놀이·턱선이 판처럼 각짐)
# 원인: hi_body.py(mh2outfit.py)가 촘촘한 몸 점의 자리를 "낮은 면 게임 몸 세모 위의 점"으로 잡음(D=gp-base) → 얼굴(HEADY 위)은 낮은 면 판 모양 그대로.
# 고침: 낮은 면 몸 꼭짓점에서만 이동(게임 꼭짓점 − 그 uv의 촘촘한 몸 자리)을 재고, 세모 안은 그 이동을 섞어 더함 → 꼭짓점 자리는 그대로, 사이는 촘촘한 몸의 둥근 면.
#   앞얼굴(눈·코·입)은 낮은 면도 촘촘해 거의 안 바뀜. 귀는 midori_face.py가 따로 되살렸으므로 뺌(EAR).
# 미도리11의 midori_head_smooth.py(13f1d0c) 옮김은 먼저 빼고 넣음. 기준은 커밋 6a892f6의 몸. 한 번만 돌릴 것(HCURVE 표시가 있으면 멈춤).
# python3 -I tools/midori_head_curve.py <mpfb/data>   환경값 SMC(이동 고르게 3) DRY=1(파일 안 고침, /tmp/_hc.npz에 저장)
import sys,os,json,glob,subprocess,numpy as np
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
MP=sys.argv[1]
low='/tmp/_midori_low.json';open(low,'w').write(subprocess.check_output(['git','-C',R,'show','d7d4366:chars/midori/midori_game.json']).decode())
src=open(R+'/tools/midori_fit/hi_body.py').read().replace('os.path.dirname(os.path.abspath(__file__))',repr(R+'/tools/midori_fit'))
sys.argv=['x',MP,R+'/tools/midori_fit/midori_targets.json',low,'/dev/null']
exec(src.split("pos=np.array(pos);sv=")[0])
sv=np.array(sv);pos=np.array(pos)
ref=[m for m in json.loads(subprocess.check_output(['git','-C',R,'show','6a892f6:chars/midori/midori_game.json']))['meshes'] if m['name']=='body'][0]
C=np.array(ref['pos']).reshape(-1,3);assert len(C)==len(pos)
h=pos[:,1]>6.3;A=np.c_[pos[h],np.ones(h.sum())];L=np.linalg.lstsq(A,C[h],rcond=None)[0][:3]
t=np.clip((gb[:,1]-HEAD)/.5,0,1)[:,None]
x,y=C[:,0],C[:,1]
# ── 미도리11 옮김(13f1d0c, 기본값 SMH 60 XA .30 XB .44 YT 6.72) 다시 계산
Dh=D.copy();hv=bv[gb[bv,1]>HEAD-.6]
for it in range(60):
    D2=Dh.copy()
    for i in hv:D2[i]=.5*Dh[i]+.5*Dh[list(nb[i])].mean(0)
    Dh=D2
w0=sm((np.abs(x)-.30)/.14)*sm((y-5.9)/.3)*sm((6.72+.12-y)/.12);w0*=1-sm((y-6.55)/.1)*sm((.56-np.abs(x))/.08)
dl0=((Dh-D)*t)[sv]@L*w0[:,None]
# ── 새 이동: 낮은 면 꼭짓점의 이동을 세모 안에서 섞음
tris=[];
for f in BF:
    for j in range(1,len(f)-1):tris.append((f[0],f[j],f[j+1]))
TV=np.array([[c[0] for c in q] for q in tris]);TT=np.array([[c[1] for c in q] for q in tris]);VTa=np.array(VT)[:,:2];bc=VTa[TT].mean(1);bt=cKDTree(bc)
EX=float(os.environ.get('EX',.6));gh=np.where(GP[:,1]>HEAD-.8)[0];dg=np.full((len(GP),3),np.nan)
for g in gh:
    _,ks=bt.query(GU[g],12);best=None
    for k in ks:
        l=bary(GU[g],*VTa[TT[k]])
        if l is None:continue
        e=-min(l.min(),0)
        if best is None or e<best[0]:best=(e,k,l)
    e,k,l=best
    if e<.02:
        l=np.clip(l,0,None);l/=l.sum();bp=l@base[TV[k]]
        if abs(bp[0])>EX and np.hypot(bp[1]-7.10,bp[2]-.44)<.46:continue   # 귀(촘촘한 몸에는 있고 낮은 면 몸에는 눌려 있음) 자리는 믿지 않음
        dg[g]=GP[g]-bp
print('낮은 면 머리 꼭짓점',len(gh),'자리 찾음',int((~np.isnan(dg[gh,0])).sum()))
Dn=D.copy();n=0;bad=[];earb=[];EARZ=(np.abs(base[:,0])>.5)&(np.hypot(base[:,1]-7.10,base[:,2]-.44)<.5);CL=float(os.environ.get('CL',.15))
for vi in hv:
    _,ks=tr.query(muv[vi],8);best=None
    for k in ks:
        l=bary(muv[vi],*GU[GI[k]])
        if l is None:continue
        e=-min(l.min(),0)
        if best is None or e<best[0]:best=(e,k,l)
    e,k,l=best;l=np.clip(l,0,None);l/=l.sum();d3=dg[GI[k]]
    if np.isnan(d3).any():earb.append(vi);continue   # 귀 둘레: 둘레의 이동으로 메움(촘촘한 몸 모양이 살아남)
    if np.linalg.norm(l@d3-D[vi])>CL and not EARZ[vi]:bad.append(vi);continue   # 튄 점(입 안·눈 속): 옛 자리 그대로
    Dn[vi]=l@d3;n+=1
print('촘촘한 머리 점',len(hv),'새 이동',n)
# 못 믿는 점(귀 둘레·튄 점)은 둘레의 (새 이동 − 옛 이동)을 퍼뜨려 메움
earb=np.array(earb,int);Dn[earb]=Dn[hv].mean(0)
for it in range(400):
    Dn[earb]=np.array([Dn[list(nb[i])].mean(0) for i in earb])
E=Dn-D;E[np.array(bad,int)]=0;print('귀 둘레 메운 점',len(earb),'튄 점',len(bad))
for it in range(int(os.environ.get('SMC',3))):   # (새 − 옛) 차이만 고르게(옛 이동 자체를 고르게 하면 속눈썹·입 안이 움직임)
    E2=E.copy()
    for i in hv:E2[i]=.5*E[i]+.5*E[list(nb[i])].mean(0)
    E=E2
big=(np.linalg.norm(E,axis=1)>CL)&~EARZ;E[big]=0;print('고른 뒤 튄 점',int(big[hv].sum()));Dn=D+E
dl1=((Dn-D)*t)[sv]@L
XE=float(os.environ.get('XE',.62))
w1=sm((y-float(os.environ.get('Y0',5.9)))/.3)*(1-sm((np.abs(x)-XE)/.06)*sm((y-6.45)/.1)*sm((7.25-y)/.1)*sm((.55-C[:,2])/.2))   # 귀 둘레(옆 x>XE, 높이 6.45~7.25, 뒤쪽)는 그대로
Bs=base[sv];we=sm((np.abs(Bs[:,0])-.63)/.06)*sm((.42-np.hypot(Bs[:,1]-7.10,Bs[:,2]-.44))/.06);w1=sm((y-float(os.environ.get('Y0',5.9)))/.3)*(1-we)
ER=float(os.environ.get('ER',.2));w1*=sm((np.hypot(np.abs(x)-.33,y-6.87)-ER)/.1)**(C[:,2]>.6)   # 눈 둘레(앞쪽)는 그대로: 속눈썹·눈꺼풀
dl1*=w1[:,None];mv=np.linalg.norm(dl1,axis=1);print('옮김 평균',mv[mv>1e-4].mean().round(4),'최대',mv.max().round(4),'앞얼굴(|x|<.3) 최대',mv[(np.abs(x)<.3)&(C[:,2]>.9)].max().round(4))
if os.environ.get('DRY')=='1':np.savez('/tmp/_hc.npz',C=C,dl0=dl0,dl1=dl1)
cur=C+dl0;tree=cKDTree(cur);dl=dl1-dl0
for f in sorted(glob.glob(R+'/chars/midori/*_game.json')):
    d=json.load(open(f));ch=0
    if d.get('HCURVE'):print(os.path.basename(f),'이미 함');continue
    for m in d['meshes']:
        if m['name']!='body':continue
        P=np.array(m['pos']).reshape(-1,3);dd,k=tree.query(P);ok=dd<1e-3;hd=P[:,1]>6.0;print(os.path.basename(f),'머리 점',int(hd.sum()),'못 맞춘 점',int((hd&~ok).sum()),end=' ')
        P[ok]+=dl[k[ok]];ch=int((np.abs(dl[k[ok]]).sum(1)>1e-6).sum())
        I=np.array(m['idx']).reshape(-1,3);key=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel();G=np.zeros((key.max()+1,3))
        fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
        for a in range(3):np.add.at(G,key[I[:,a]],fn)
        N=G[key];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        if 'n' in m:
            n0=np.array(m['n']).reshape(-1,3);u=(ok&(P[:,1]>5.9))[:,None]*np.ones(3,bool);n0=np.where(u,N,n0);m['n']=np.round(n0,4).ravel().tolist()
        m['pos']=np.round(P,5).tolist() if isinstance(m['pos'][0],list) else np.round(P,5).ravel().tolist()
    print('옮긴 점',ch)
    if os.environ.get('DRY')!='1':d['HCURVE']=1;json.dump(d,open(f,'w'),separators=(',',':'))
