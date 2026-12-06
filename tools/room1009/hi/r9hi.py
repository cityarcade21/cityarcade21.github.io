# Room1009 고해상도 몸으로 옷 옮기기(어려운 일 4, 2026-12-06)
# python3 r9hi.py <지금 outfits 폴더> <새 base.json> <출력 폴더> [GLUTE=뒤로 cm] [WIDE=한쪽 옆 cm]
# 1) 새 몸에 (선택) 엉덩이·골반 변형  2) 옷마다: 몸 차이(지금 몸→새 몸)를 옷 점에 옮기고, hide(몸 면 번호)·morph(몸 점 번호)를 새 몸 번호로 바꾼다
import json,sys,os,glob,shutil,numpy as np
from scipy.spatial import cKDTree
OLD,NEWB,OUT=sys.argv[1:4];GL=float(os.environ.get('GLUTE',0))/10;WD=float(os.environ.get('WIDE',0))/10;PEAK=json.loads(os.environ.get('PEAK','[0.93,0.62,-0.95]'))
os.makedirs(OUT,exist_ok=True)
B0=json.load(open(OLD+'/base.json'));B1=json.load(open(NEWB))
names=[b['name'] for b in B1['bones']];ARM=('upperarm','lowerarm','hand','index','middle','pinky','ring','thumb','lowertwist','clavicle')
body=lambda M:next(m for m in M['meshes'] if m['name']=='body')
def armw(m):
    si=np.array(m['skinIndex']).reshape(-1,4);sw=np.array(m['skinWeight']).reshape(-1,4);isarm=np.array([n.startswith(ARM) for n in names])
    return (sw*isarm[np.clip(si,0,len(names)-1)]).sum(1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def field(P,aw):   # 엉덩이 뒤로(glute.py와 같은 식) + 골반 옆 폭
    D=np.zeros_like(P)
    if GL:
        for sx in (1,-1):
            p=np.array([PEAK[0]*sx,PEAK[1],PEAK[2]]);cin=p+np.array([0,0,1.2]);d=P-cin;r=np.linalg.norm(d,axis=1,keepdims=True);u=d/np.maximum(r,1e-6)
            w=np.exp(-np.sum((P-p)**2,1)/2);w*=np.where(P[:,1]<p[1],np.exp(-((p[1]-P[:,1]))**2*1.2),1);w*=(P[:,2]<p[2]+1.08)
            D+=u*(GL*w)[:,None]
    if WD:
        y=P[:,1];w=np.exp(-((y-0.75)/1.15)**2)*ss(0.55,1.35,np.abs(P[:,0]))
        D[:,0]+=np.sign(P[:,0])*WD*w
    return D*(1-np.clip(aw,0,1))[:,None]
nb=body(B1);P1=np.array(nb['pos'],float)
if GL or WD:
    P1=P1+field(P1,armw(nb));nb['pos']=np.round(P1,5).tolist()
    # 법선 다시(같은 자리 점은 합쳐서)
    I=np.array(nb['idx']).reshape(-1,3);key=np.round(P1,4);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel()
    fn=np.cross(P1[I[:,1]]-P1[I[:,0]],P1[I[:,2]]-P1[I[:,0]]);acc=np.zeros((inv.max()+1,3))
    for k in range(3):np.add.at(acc,inv[I[:,k]],fn)
    n=acc[inv];n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);nb['n']=np.round(n.ravel(),2).tolist()
if os.environ.get('NOMORPH'):
    for m in B1['meshes']:m.pop('morph',None)
json.dump(B1,open(OUT+'/base.json','w'),separators=(',',':'))
ob=body(B0);P0=np.array(ob['pos'],float);N0=np.array(ob['n'],float).reshape(-1,3);I0=np.array(ob['idx']).reshape(-1,3);I1=np.array(nb['idx']).reshape(-1,3)
t0=cKDTree(P0);t1=cKDTree(P1);N1=np.array(nb['n'],float).reshape(-1,3);aw1=armw(nb);CLR=float(os.environ.get('CLR',0.05))
# 지금 몸 점마다 새 몸까지 법선 방향 거리
_,j=t1.query(P0);dn=((P1[j]-P0)*N0).sum(1)
_,nn=t0.query(P0,k=8);dn=(dn[nn].mean(1)+dn)/2;aw0=armw(ob);dn*=(aw0<.5)
C0=P0[I0].mean(1);tc=cKDTree(C0)
for f in sorted(glob.glob(OLD+'/*.json')):
    nm=os.path.basename(f)
    if nm in('base.json','list.json'):continue
    O=json.load(open(f))
    Q0,Q1,tq0,tq1=P0,P1,t0,t1   # 옷이 몸을 줄이는 morph를 가지면(통 넓은 바지 등) 줄인 몸을 기준으로 파묻힘을 잰다
    if O.get('morph'):
        mo=np.array(O['morph']).reshape(-1,7);dl=np.zeros((len(P0),3));dl[mo[:,0].astype(int)]=mo[:,1:4]
        d,k=t0.query(P1,k=4);w=1/(d+1e-3);nd=(dl[k]*w[:,:,None]).sum(1)/w.sum(1)[:,None];mv=np.where(np.linalg.norm(nd,axis=1)>1e-3)[0]
        Pm=P1+nd;Q0=P0+dl;Q1=Pm;tq0=cKDTree(Q0);tq1=cKDTree(Q1);key=np.round(P1,4);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();fn=np.cross(Pm[I1[:,1]]-Pm[I1[:,0]],Pm[I1[:,2]]-Pm[I1[:,0]]);acc=np.zeros((inv.max()+1,3))
        for c in range(3):np.add.at(acc,inv[I1[:,c]],fn)
        nrm=acc[inv];nrm/=np.maximum(np.linalg.norm(nrm,axis=1,keepdims=True),1e-9)
        O['morph']=np.round(np.concatenate([mv[:,None],nd[mv],nrm[mv]],1),4).ravel().tolist();O['morph']=[int(v) if i%7==0 else v for i,v in enumerate(O['morph'])]
    for m in O['meshes']:
        G=np.array(m['pos'],float);d,k=t0.query(G,k=8);w=np.exp(-(d/0.3)**2)+1e-9
        disp=((dn[k][:,:,None]*N0[k])*w[:,:,None]).sum(1)/w.sum(1)[:,None];disp*=(1-ss(0.5,1.2,d[:,0]))[:,None]
        G2=G+disp
        # 옮긴 뒤에도 새 몸에 파묻힌 옷 점은 밖으로 민다(엉덩이를 키우면 붙는 바지가 뚫림, 2026-12-06 어려운 일 5): 옛 몸에서 떠 있던 만큼(최대 CLR)은 새 몸에서도 뜨게
        _,j0=tq0.query(G);sd0=((G-Q0[j0])*N0[j0]).sum(1);d1,j1=tq1.query(G2);sd1=((G2-Q1[j1])*N1[j1]).sum(1)
        need=np.clip(np.minimum(sd0,CLR)-sd1,0,None)*(d1<0.4)*(sd0>0)*(aw1[j1]<.5);G2=G2+N1[j1]*need[:,None];m['_push']=int((need>1e-4).sum())
        m['pos']=np.round(G2,5).tolist();m['_mx']=float(np.linalg.norm(disp,axis=1).max())
    # hide: 새 몸 점마다 가장 가까운 옛 면이 숨김이면 숨김 점, 세 점 모두 숨김인 면만 숨김
    hd=np.zeros(len(I0),bool);h=O.get('hide',[])
    for i in range(0,len(h),2):hd[h[i]:h[i]+h[i+1]]=True
    _,kf=tc.query(P1);vh=hd[kf];fh=vh[I1].all(1);runs=[];i=0;n=len(fh)
    while i<n:
        if fh[i]:
            s=i
            while i<n and fh[i]:i+=1
            runs+= [s,i-s]
        else:i+=1
    O['hide']=runs
    print(nm,'옷 최대 이동',round(max(m.pop('_mx') for m in O['meshes']),3),'밀어낸 점',sum(m.pop('_push') for m in O['meshes']),'숨김 면',int(fh.sum()),'/',len(fh),'(옛',int(hd.sum()),'/',len(hd),')','morph',len(O.get('morph',[]))//7)
    json.dump(O,open(OUT+'/'+nm,'w'),separators=(',',':'))
for f in glob.glob(OLD+'/*'):
    if not f.endswith('.json') or f.endswith('list.json'):
        if not os.path.exists(OUT+'/'+os.path.basename(f)):shutil.copy(f,OUT)
for f in glob.glob(os.path.dirname(NEWB)+'/*.jpg')+glob.glob(os.path.dirname(NEWB)+'/*.png'):shutil.copy(f,OUT)
