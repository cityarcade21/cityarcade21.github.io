# 몸(body) 가슴 둘레 삼각형만 한 번 잘게 나눈다(변 가운데에 점 추가). 원래 삼각형 번호 f 자리에는 조각 하나를 두고
# 나머지 조각은 맨 뒤에 붙인다 → 옷의 hide(삼각형 번호)는 extra 표로 덧붙이면 된다. 점 번호는 그대로(새 점은 뒤에 추가).
# python3 subdiv.py base.json 출력.json extra.json [자리몸.json]    RSUB: 가슴 밑면 중심에서 이 거리 안
# 자리몸: 나눌 곳은 base.json으로 정하고 점 자리는 이 몸(같은 점 수, 예: kmorph로 가슴 바꾼 몸)에서 가져옴(2026-12-17 K 가슴 F)
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); b=B.mesh; P=B.P; F=B.F.copy()
trunk=~B.isarm&~B.ishead
ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&trunk]; ap=ap[np.argmax(ap[:,2])]
c=np.array([abs(ap[0]),ap[1],ap[2]-0.45]); Q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1)
inr=trunk&(P[:,2]>0.5)&(np.linalg.norm(Q-c,axis=1)<E('RSUB',0.95))
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel()
reg=inr[F].all(1); split=set()
for t in F[reg]:
    for i in range(3): split.add(tuple(sorted((g[t[i]],g[t[(i+1)%3]]))))
pos=[list(p) for p in (b['pos'] if len(sys.argv)<5 else next(m for m in json.load(open(sys.argv[4]))['meshes'] if m['name']=='body')['pos'])]; uv=[list(x) for x in b['uv']]; n=np.array(b['n'],float).reshape(-1,3).tolist()
SI=np.array(b['skinIndex']).reshape(-1,4).tolist(); SW=np.array(b['skinWeight'],float).reshape(-1,4).tolist()
cache={}
def mid(a,bb):
    k=(min(a,bb),max(a,bb))
    if k in cache: return cache[k]
    pos.append([(pos[a][i]+pos[bb][i])/2 for i in range(3)]); uv.append([(uv[a][i]+uv[bb][i])/2 for i in range(2)])
    nn=np.array(n[a])+np.array(n[bb]); nn/=np.linalg.norm(nn)+1e-12; n.append(nn.tolist())
    acc={}
    for v in (a,bb):
        for i_,w_ in zip(SI[v],SW[v]): acc[i_]=acc.get(i_,0)+w_/2
    top=sorted(acc.items(),key=lambda x:-x[1])[:4]; s_=sum(w_ for _,w_ in top) or 1
    top+= [(0,0.0)]*(4-len(top)); SI.append([i_ for i_,_ in top]); SW.append([round(w_/s_,4) for _,w_ in top])
    cache[k]=len(pos)-1; return cache[k]
tris=F.tolist(); extra={}
for f,t in enumerate(F.tolist()):
    sp=[tuple(sorted((g[t[i]],g[t[(i+1)%3]]))) in split for i in range(3)]; ns=sum(sp)
    if ns==0: continue
    if ns==3:
        a,b_,c_=t; ab,bc,ca=mid(a,b_),mid(b_,c_),mid(c_,a); new=[[a,ab,ca],[ab,b_,bc],[ca,bc,c_],[ab,bc,ca]]
    elif ns==1:
        i=sp.index(True); a,b_,c_=t[i],t[(i+1)%3],t[(i+2)%3]; ab=mid(a,b_); new=[[a,ab,c_],[ab,b_,c_]]
    else:
        i=sp.index(False); c_,a,b_=t[i],t[(i+1)%3],t[(i+2)%3]   # 안 나누는 변 c_-a, 나누는 변 a-b_, b_-c_
        ab,bc=mid(a,b_),mid(b_,c_); new=[[ab,b_,bc],[a,ab,bc],[a,bc,c_]]
    tris[f]=new[0]; extra[f]=list(range(len(tris),len(tris)+len(new)-1)); tris+=new[1:]
b['pos']=[[round(x,5) for x in p] for p in pos]; b['uv']=[[round(x,6) for x in q] for q in uv]; b['idx']=[i for t in tris for i in t]
b['n']=[round(x,3) for v in n for x in v]; b['skinIndex']=[i for v in SI for i in v]; b['skinWeight']=[w for v in SW for w in v]
json.dump(M,open(sys.argv[2],'w'),separators=(',',':')); json.dump({str(k):v for k,v in extra.items()},open(sys.argv[3],'w'),separators=(',',':'))
print('verts',len(P),'->',len(pos),'tris',len(F),'->',len(tris),'split tris',len(extra))
