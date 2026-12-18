# 미도리 얼굴 옆 매끈하게(2026-12-17 미도리11, 사용자 선택 1): 촘촘한 몸(hi_body.py)도 얼굴(HEADY 위)은 낮은 면 게임 몸 자리를 그대로 따라가
# 볼 옆·귀 둘레가 큰 판 몇 장처럼 각져 있었음(옆머리를 귀 뒤로 넘기며 드러남) → 그 자리 이동(D)을 이웃끼리 여러 번 고르게 한 값으로 바꿈.
# 앞얼굴(눈·코·입)은 그대로, |x|가 XA~XB에서 섞음. 머리는 그 뒤 기울이기·크기 손질이 있어 그 선형 부분(머리 점끼리 맞춘 3×3)으로 옮겨 더함.
# python3 -I tools/midori_head_smooth.py <mpfb/data> [반복 SMH=60]   → chars/midori/*_game.json 몸 전부(한 번만: 기준은 커밋 6a892f6의 몸)
import sys,os,json,glob,subprocess,numpy as np
from scipy.spatial import cKDTree
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
MP=sys.argv[1];IT=int(os.environ.get('SMH',60));XA=float(os.environ.get('XA',.30));XB=float(os.environ.get('XB',.44))
low='/tmp/_midori_low.json';open(low,'w').write(subprocess.check_output(['git','-C',R,'show','d7d4366:chars/midori/midori_game.json']).decode())
src=open(R+'/tools/midori_fit/hi_body.py').read().replace('os.path.dirname(os.path.abspath(__file__))',repr(R+'/tools/midori_fit'))
sys.argv=['x',MP,R+'/tools/midori_fit/midori_targets.json',low,'/dev/null']
exec(src.split("pos=np.array(pos);sv=")[0])
sv=np.array(sv);pos=np.array(pos)
ref=[m for m in json.loads(subprocess.check_output(['git','-C',R,'show','6a892f6:chars/midori/midori_game.json']))['meshes'] if m['name']=='body'][0]
C=np.array(ref['pos']).reshape(-1,3);assert len(C)==len(pos)
h=pos[:,1]>6.3;A=np.c_[pos[h],np.ones(h.sum())];L=np.linalg.lstsq(A,C[h],rcond=None)[0][:3]
Dh=D.copy();hv=bv[gb[bv,1]>HEAD-.6]
for it in range(IT):
    D2=Dh.copy()
    for i in hv:D2[i]=.5*Dh[i]+.5*Dh[list(nb[i])].mean(0)
    Dh=D2
t=np.clip((gb[:,1]-HEAD)/.5,0,1)[:,None]   # hi_body가 D를 쓴 정도
dl=((Dh-D)*t)[sv]@L
x,y=C[:,0],C[:,1];YT=float(os.environ.get('YT',6.72));w=sm((np.abs(x)-XA)/(XB-XA))*sm((y-5.9)/.3)*sm((YT+.12-y)/.12)
w*=1-sm((y-6.55)/.1)*sm((.56-np.abs(x))/.08)   # 눈꼬리 둘레는 그대로(움직이면 속눈썹이 살 밖으로 나와 검은 세모)  # 눈 높이(6.87) 위 관자놀이는 머리가 덮고, 넣으면 눈꼬리가 깨짐
dl*=w[:,None];print('옮김 평균',np.linalg.norm(dl,axis=1)[w>.5].mean().round(4),'최대',np.linalg.norm(dl,axis=1).max().round(4))
tree=cKDTree(C)
for f in sorted(glob.glob(R+'/chars/midori/*_game.json')):
    d=json.load(open(f));ch=0
    for m in d['meshes']:
        if m['name']!='body':continue
        P=np.array(m['pos']).reshape(-1,3);dd,k=tree.query(P);ok=dd<1e-3;P[ok]+=dl[k[ok]];ch=int((np.abs(dl[k[ok]]).sum(1)>0).sum())
        I=np.array(m['idx']).reshape(-1,3);key=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel();G=np.zeros((key.max()+1,3))
        fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
        for a in range(3):np.add.at(G,key[I[:,a]],fn)
        N=G[key];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        if 'n' in m:
            n0=np.array(m['n']).reshape(-1,3);u=(ok&(w[k]>0))[:,None]*np.ones(3,bool);n0=np.where(u,N,n0);m['n']=np.round(n0,4).ravel().tolist()
        m['pos']=np.round(P,5).tolist() if isinstance(m['pos'][0],list) else np.round(P,5).ravel().tolist()
    json.dump(d,open(f,'w'),separators=(',',':'));print(os.path.basename(f),ch)
