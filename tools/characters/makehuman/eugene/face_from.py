# 시안 A 얼굴(미도리15 시안, 미도리 게임 몸 + midori_newface.py A)을 유진 몸에 그대로 옮기기(2026-12-18 사용자 "1")
# python3 -I face_from.py <시안 A 모델.json> <유진.json> <저장.json>
#   몸 uv(둘 다 MakeHuman uv)로 점을 짝짓고, 머리 점끼리 축마다 크기·자리를 맞춘 뒤 시안 얼굴 모양을 놓음(목에서 섞음)
#   눈·눈썹·속눈썹·머리카락은 가까운 몸 점의 이동을 거리 무게로 따라감
import sys,json,numpy as np
from scipy.spatial import cKDTree
SRC,INP,OUT=sys.argv[1:4]
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
S=json.load(open(SRC));SB=[m for m in S['meshes'] if m['name']=='body'][0]
SP=np.array(SB['pos']).reshape(-1,3);SU=np.array(SB['uv']).reshape(-1,2)
d=json.load(open(INP));M={m['name']:m for m in d['meshes']};G=M['body']
GP=np.array(G['pos']).reshape(-1,3);GU=np.array(G['uv']).reshape(-1,2)
dist,k=cKDTree(SU).query(GU);Q=SP[k];ok=dist<2e-3
def rel(P):h=P[:,1].max()-P[:,1].min();return (P[:,1]-P[:,1].min())/h
hs,hg=rel(SP)[k],rel(GP)
head=ok&(hs>.88)   # 머리 판정은 시안 몸(온몸이 있음) 높이로. 유진 몸은 옷 밑 살이 지워져 키를 잴 수 없음
a,b=Q[head],GP[head];ma,mb=a.mean(0),b.mean(0);s=np.sqrt(((b-mb)**2).sum(0)/((a-ma)**2).sum(0))
s=np.full(3,s[1])   # 크기는 머리 높이 비율 하나로(축마다 맞추면 유진 머리통 폭을 따라 얼굴이 넓어짐)
NEW=(Q-ma)*s+mb
w=(sm((hs-.82)/.025)*ok)[:,None]
P=GP*(1-w)+NEW*w;Dl=P-GP
print('짝 맞춘 점',ok.sum(),'/',len(GP),'크기',np.round(s,3),'최대 이동',round(np.abs(Dl).max(),3))
G['pos']=np.round(P,5).tolist()
hv=np.where(ok&(hs>.8))[0];ht=cKDTree(GP[hv])
for nm in('eyes','brows','lashes','hair'):
    if nm not in M:continue
    X=np.array(M[nm]['pos']).reshape(-1,3);dd,kk=ht.query(X,8);ww=1/(dd+.02)**2;ww/=ww.sum(1,keepdims=True)
    X2=X+(ww[...,None]*Dl[hv[kk]]).sum(1)
    if nm=='eyes':
        for sg in(1,-1):
            o=X[:,0]*sg>0;X2[o]=X[o]+(X2[o]-X[o]).mean(0)
    M[nm]['pos']=np.round(X2,5).tolist()
d['face']='nfA'
json.dump(d,open(OUT,'w'),separators=(',',':'));print('저장',OUT)
