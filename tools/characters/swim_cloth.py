# 비키니 천 옮겨 입히기(2026-12-13 비키니6, 사용자 "비키니패치" = 비키니2의 진짜 천 홀터 비키니를 릴스 인물에게).
# 케이 몸(room1009/outfits/base.json)에 맞춘 천(room1009/outfits/halter.json)을 그림 좌표(UV)로 다른 몸에 옮긴다.
# MakeHuman 몸은 모두 같은 그림 좌표를 쓰므로, 천의 점마다 '케이 몸 위 가장 가까운 자리의 UV + 몸에서 떨어진 거리'를 재고
# 대상 몸(swim_build.py가 만든 _swim/<id>/m.json의 body, NOPAINT=1로 칠하지 않은 몸)에서 같은 UV 자리를 찾아 그 위에 같은 거리로 띄운다.
# 뼈 무게는 대상 몸의 그 자리 무게를 섞어 쓴다(몸과 똑같이 움직임).
# python3 -I tools/characters/swim_cloth.py <대상 m.json> <색 r,g,b> [천 json=room1009/outfits/halter.json] [기준 몸=room1009/outfits/base.json]
import sys,json,os,numpy as np
from PIL import Image
from scipy.spatial import cKDTree
R=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(R,'../..'))
TGT,COLS=sys.argv[1],sys.argv[2];CL=sys.argv[3] if len(sys.argv)>3 else os.path.join(ROOT,'room1009/outfits/halter.json');SRC=sys.argv[4] if len(sys.argv)>4 else os.path.join(ROOT,'room1009/outfits/base.json')
OFF=float(os.environ.get('OFF','0'))   # 더 띄울 거리(몸이 천을 뚫고 나오면 조금 올림)
A=lambda v,c:np.array(v,float).reshape(-1,c)
def body(M):return [m for m in M['meshes'] if m['name']=='body'][0]
S=body(json.load(open(SRC)));SP,SU,SI=A(S['pos'],3),A(S['uv'],2),np.array(S['idx'],int).reshape(-1,3)
C=json.load(open(CL));c=C['meshes'][0];CP=A(c['pos'],3)
T=json.load(open(TGT));tb=body(T);TP,TU,TI=A(tb['pos'],3),A(tb['uv'],2),np.array(tb['idx'],int).reshape(-1,3)
TSI,TSW=np.array(tb['skinIndex'],int).reshape(-1,4),np.array(tb['skinWeight'],float).reshape(-1,4)
def vnorm(P,I):
    n=np.zeros_like(P);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);[np.add.at(n,I[:,k],f) for k in range(3)];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
SN=vnorm(SP,SI);TN=vnorm(TP,TI)
def closest_on_tri(p,a,b,c):   # 점-삼각형 가장 가까운 점의 무게중심 좌표(여러 개 한꺼번에)
    ab,ac,ap=b-a,c-a,p-a;d00=(ab*ab).sum(1);d01=(ab*ac).sum(1);d11=(ac*ac).sum(1);d20=(ap*ab).sum(1);d21=(ap*ac).sum(1);den=d00*d11-d01*d01+1e-12
    v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;v=np.clip(v,0,1);w=np.clip(w,0,1);s=v+w;k=s>1;v[k]/=s[k];w[k]/=s[k];return np.stack([1-v-w,v,w],1)
# 1) 천의 점 → 케이 몸 위 가장 가까운 자리(후보: 가까운 몸 점 8개에 붙은 삼각형)
vt=[[] for _ in range(len(SP))]
for f,(i,j,k) in enumerate(SI):vt[i].append(f);vt[j].append(f);vt[k].append(f)
_,nn=cKDTree(SP).query(CP,8);bestF=np.zeros(len(CP),int);bestB=np.zeros((len(CP),3));bestD=np.full(len(CP),np.inf)
cand=[sorted({f for v in row for f in vt[v]}) for row in nn];L=max(len(x) for x in cand);CF=np.array([x+[x[-1]]*(L-len(x)) for x in cand])
for j in range(L):
    F=CF[:,j];a,b,cc=SP[SI[F,0]],SP[SI[F,1]],SP[SI[F,2]];bc=closest_on_tri(CP,a,b,cc);q=bc[:,:1]*a+bc[:,1:2]*b+bc[:,2:]*cc;d=np.linalg.norm(CP-q,axis=1);k=d<bestD
    bestD[k],bestF[k],bestB[k]=d[k],F[k],bc[k]
F=bestF;q=(bestB[:,:,None]*SP[SI[F]]).sum(1);nq=(bestB[:,:,None]*SN[SI[F]]).sum(1);nq/=np.linalg.norm(nq,axis=1,keepdims=True)
dist=((CP-q)*nq).sum(1);uv=(bestB[:,:,None]*SU[SI[F]]).sum(1)
# 2) UV → 대상 몸 삼각형(UV 평면에서 그 점을 품는 삼각형, 없으면 가장 가까운 것)
tc=TU[TI].mean(1);kd=cKDTree(tc);_,cn=kd.query(uv,24);G=np.zeros(len(uv),int);GB=np.zeros((len(uv),3));gd=np.full(len(uv),np.inf)
for j in range(cn.shape[1]):
    f=cn[:,j];a,b,cc=TU[TI[f,0]],TU[TI[f,1]],TU[TI[f,2]];v0,v1,v2=b-a,cc-a,uv-a;d00=(v0*v0).sum(1);d01=(v0*v1).sum(1);d11=(v1*v1).sum(1);d20=(v2*v0).sum(1);d21=(v2*v1).sum(1);den=d00*d11-d01*d01+1e-14
    v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;u=1-v-w;out=np.maximum(0,-np.minimum(np.minimum(u,v),w));k=out<gd
    gd[k],G[k],GB[k]=out[k],f[k],np.stack([u,v,w],1)[k]
GB=np.clip(GB,0,None);GB/=GB.sum(1,keepdims=True);print('UV 밖 점',int((gd>1e-3).sum()),'/',len(uv))
tq=(GB[:,:,None]*TP[TI[G]]).sum(1);tn=(GB[:,:,None]*TN[TI[G]]).sum(1);tn/=np.linalg.norm(tn,axis=1,keepdims=True)
MIND=float(os.environ.get('MIND','0.035'))   # 몸에 너무 붙은 천은 이만큼은 띄움(살이 점처럼 비치는 것 막기)
NP=tq+tn*(np.maximum(dist,MIND)+OFF)[:,None]
# 2-1) 물결 펴기: 가슴 모양이 케이와 다른 몸에서 컵 테두리가 물결치는 것을 막음
CI0=np.array(c['idx'],int).reshape(-1,3);ed=np.concatenate([CI0[:,[0,1]],CI0[:,[1,2]],CI0[:,[2,0]]]);ed=np.unique(np.sort(ed,1),axis=0)
deg=np.bincount(ed.ravel(),minlength=len(NP)).astype(float)[:,None]+1e-9
hh=np.maximum(dist,MIND)+OFF   # 몸 위 자리(tq)는 그대로 두고 몸에서 떨어진 높이만 이웃 평균으로 고르게(테두리가 주름지지 않게)
for _ in range(int(os.environ.get('SMOOTH','80'))):
    a=np.zeros(len(hh));np.add.at(a,ed[:,0],hh[ed[:,1]]);np.add.at(a,ed[:,1],hh[ed[:,0]]);hh=np.maximum(.5*hh+.5*a/deg[:,0],MIND)
NP=tq+tn*hh[:,None]
# 2-2) 끈 반듯하게(2026-12-13 사용자 "끈도 반듯하게"): 케이 천 모양(CP, 끈이 반듯함)은 그대로 두고 '옮긴 차이'(NP-CP)만 크게 고르게 펴서 더함.
#   차이는 몸 모양 차이라 천천히 변하는 값이고, 자잘한 꺾임(UV 옮김에서 생긴 들쭉날쭉)은 펴서 사라진다. 같은 자리의 겹친 점은 함께 움직임.
DS=int(os.environ.get('DSMOOTH','2000'))
if DS:
    gi=np.unique(CP.round(4),axis=0,return_inverse=True)[1].ravel();gn=np.bincount(gi).astype(float)[:,None]
    D=NP-CP
    for _ in range(DS):
        a=np.zeros_like(D);np.add.at(a,ed[:,0],D[ed[:,1]]);np.add.at(a,ed[:,1],D[ed[:,0]]);D=.5*D+.5*a/deg
        s=np.zeros((gn.shape[0],3));np.add.at(s,gi,D);D=(s/gn)[gi]
    NP=CP+D;h=((NP-tq)*tn).sum(1);NP=NP+tn*np.maximum(0,MIND-h)[:,None]   # 펴다가 몸 속으로 들어간 점은 다시 띄움
# 3) 뼈 무게: 대상 몸 세 점의 무게를 섞고 큰 4개
SI4=np.zeros((len(NP),4),int);SW4=np.zeros((len(NP),4))
for n in range(len(NP)):
    w={}
    for k in range(3):
        vi=TI[G[n],k]
        for b,ww in zip(TSI[vi],TSW[vi]):w[b]=w.get(b,0)+ww*GB[n,k]
    top=sorted(w.items(),key=lambda x:-x[1])[:4];s=sum(x[1] for x in top) or 1
    for k,(b,ww) in enumerate(top):SI4[n,k]=b;SW4[n,k]=ww/s
CI=np.array(c['idx'],int).reshape(-1,3);NN=vnorm(NP,CI);NN=np.where(((NN*tn).sum(1)<0)[:,None],-tn,tn)   # 몸의 매끈한 법선을 씀(각져 보이지 않게)
# 4) 색: 흰 천 그림을 그 색으로(밝기 비율 유지)
col=np.array([int(v) for v in COLS.split(',')],float);od=os.path.dirname(os.path.abspath(TGT));pre=T['meshes'][0]['tex'].rsplit('/',1)[0]+'/' if '/' in T['meshes'][0]['tex'] else ''
im=np.asarray(Image.open(os.path.join(ROOT,'room1009/outfits',c['tex'])).convert('RGB')).astype(float);im=im/np.median(im.reshape(-1,3).mean(1))
Image.fromarray(np.clip(im*col,0,255).astype(np.uint8)).save(os.path.join(od,'cloth.jpg'),quality=92)
m={'name':'bikini','pos':NP.round(4).tolist(),'uv':c['uv'],'idx':c['idx'],'tex':pre+'cloth.jpg','order':0,'skinIndex':SI4.ravel().tolist(),'skinWeight':SW4.round(4).ravel().tolist(),
   'n':NN.round(4).ravel().tolist(),'double':True,'rough':c.get('rough',.55)}
if 'col' in c:m['col']=c['col']
T['meshes']=[x for x in T['meshes'] if x['name']!='bikini']+[m];json.dump(T,open(TGT,'w'))
print('ok',TGT,len(NP),'점, 거리',dist.min().round(3),'~',dist.max().round(3))
