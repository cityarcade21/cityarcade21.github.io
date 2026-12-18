# 미도리 얼굴 손질(2026-12-17 미도리10, 사용자 선택 화장 C·턱 C·귀 C): ① 눌린 귀 되살리기 ② 사각턱 깎기 ③ 옆머리를 귀 뒤로 넘기기
# python3 -I tools/midori_face.py <mpfb/data>   → chars/midori/*_game.json 전부 고침(한 번만 돌릴 것: 다시 돌리면 턱·머리가 또 움직임)
# 화장(body.jpg 얼굴 색 65%)은 tools/midori_face.py makeup 으로 따로(역시 한 번만)
# 귀: 게임 몸 머리(낮은 면 몸에서 옮김)에 귀가 없어 귀 점이 납작하게 눌려 있었음 → MakeHuman 기본 몸 귀 모양을 두 눈 자리 기준으로 옮겨 붙임
#     (머리에 덮이게 바깥으로 50%만 튀어나오게, 게임 머리 옆면 x .52)
import sys,os,json,glob,subprocess,numpy as np
from scipy.spatial import cKDTree
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
if sys.argv[1]=='makeup':
    from PIL import Image
    p=R+'/chars/midori/body.jpg';a=np.asarray(Image.open(p).convert('RGB')).astype(np.float32);H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W]
    s=W/1024;base=np.median(a[int(300*s):int(700*s),int(820*s):int(1000*s)].reshape(-1,3),0)
    m=np.clip((xx-740*s)/(40*s),0,1)*np.clip((yy-220*s)/(40*s),0,1)*np.clip((810*s-yy)/(40*s),0,1)
    o=base+(a-base)*(1-.35*m[...,None]);Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(p,quality=92);sys.exit()
# 기본 몸(MakeHuman)과 낮은 면 게임 몸 이동 D
low='/tmp/_midori_low.json';open(low,'w').write(subprocess.check_output(['git','-C',R,'show','d7d4366:chars/midori/midori_game.json']).decode())
src=open(R+'/tools/characters/makehuman/cloth_lib/mh2outfit.py',encoding='utf8').read()
sys.argv=['x',sys.argv[1],R+'/tools/midori_fit/midori_targets.json',low,'x','x']
exec(src.split("gtree=cKDTree")[0])
bv=np.array(sorted(int(i) for i in bodyv));B=base
def ear(P,U):
    dd,k=cKDTree(muv[bv]).query(U);vi=bv[k];vi[dd>2e-3]=-1;out=P.copy()
    be=np.array([0,7.272,1.083]);ge=np.array([0,6.866,1.145]);sc=1.03;gx=.52;x0=.63;ek=.5
    for sg in (1,-1):
        yz=np.hypot(B[:,1]-7.10,B[:,2]-.44)
        for j in np.where(vi>=0)[0]:
            v=vi[j]
            if B[v,0]*sg<=.5 or yz[v]>=.42 or P[j,0]*sg<.35 or P[j,2]>.95 or not(6.1<P[j,1]<7.2):continue
            t=ge+(B[v]-be)*sc;t[0]=sg*(gx+(abs(B[v,0])-x0)*sc*ek)
            w=sm((abs(B[v,0])-x0)/.06)*sm((.42-yz[v])/.06);out[j]=P[j]*(1-w)+t*w
    return out
def jaw(P,s=.08):
    x,y,z=P[:,0],P[:,1],P[:,2];P=P.copy();P[:,0]-=np.sign(x)*s*sm(1-np.abs(y-6.42)/.3)*sm((np.abs(x)-.28)/.17)*sm((z-.6)/.15);return P
def tuck(P,t=.45):
    x,y,z=P[:,0],P[:,1],P[:,2]
    wy=np.where(y>6.6,sm((7.1-y)/.5),np.where(y<5.4,sm((y-4.6)/.8),1))
    w=wy*sm((z-.35)/.3)*sm((np.abs(x)-.33)/.15);P=P.copy();P[:,2]-=t*w;P[:,0]+=np.sign(x)*.1*t/.45*w;return P
def renorm(m,P,ch):
    if 'n' not in m:return
    I=np.array(m['idx']).reshape(-1,3);N=np.zeros_like(P);fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
    for a in range(3):np.add.at(N,I[:,a],fn)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;n0=np.array(m['n']).reshape(len(P),3);n0[ch]=N[ch];m['n']=np.round(n0,4).ravel().tolist()
for f in sorted(glob.glob(R+'/chars/midori/*_game.json')):
    d=json.load(open(f))
    for m in d['meshes']:
        P0=np.array(m['pos'])
        if m['name']=='body':P=jaw(ear(P0,np.array(m['uv'])));ch=np.abs(P-P0).sum(1)>1e-6;renorm(m,P,ch)
        elif m['name']=='hair':P=tuck(P0)
        else:continue
        m['pos']=np.round(P,5).tolist()
    json.dump(d,open(f,'w'),separators=(',',':'));print(os.path.basename(f))
