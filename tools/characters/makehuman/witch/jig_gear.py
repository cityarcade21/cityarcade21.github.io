# 출렁임 뼈(breast_l·r)를 옷에도 나눠 주기(2026-12-11 마녀7): python3 jig_gear.py <모델.json>
# 몸에 bust_jiggle_rig.py를 돌린 뒤 부른다. 코트 점마다 가까운 몸 점의 가슴 뼈 가중치를 그대로 옮겨, 출렁일 때 살이 코트를 뚫지 않게 한다.
import sys,json,numpy as np
from scipy.spatial import cKDTree
M=json.load(open(sys.argv[1])); names=[b['name'] for b in M['bones']]; BL=[names.index('breast_l'),names.index('breast_r')]
bd=[m for m in M['meshes'] if m['name']=='body'][0]; P=np.array(bd['pos'],float).reshape(-1,3)
SI=np.array(bd['skinIndex']).reshape(-1,4); SW=np.array(bd['skinWeight'],float).reshape(-1,4)
W=np.stack([(SW*(SI==k)).sum(1) for k in BL],1); T=cKDTree(P)
for m in M['meshes']:
    if m['name'] in ('body','hair','eyes','brows','lashes','teeth','tongue','cat','moon','book'): continue
    Q=np.array(m['pos'],float).reshape(-1,3); d,j=T.query(Q); si=np.array(m['skinIndex']).reshape(-1,4); sw=np.array(m['skinWeight'],float).reshape(-1,4); n=0
    for i in np.nonzero((W[j].max(1)>0.01)&(d<0.35))[0]:
        k=int(W[j[i]].argmax()); w=W[j[i],k]*np.clip(1-d[i]/0.35,0,1)**0.5
        if w<0.01: continue
        ws=sw[i]*(1-w); a=int(np.argmin(ws)); ws[a]=w; si[i,a]=BL[k]; sw[i]=ws/ws.sum(); n+=1
    m['skinIndex']=si.ravel().tolist(); m['skinWeight']=np.round(sw,4).ravel().tolist(); print(m['name'],'jig verts',n)
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
