# 옷을 몸에 붙이기(2026-12-18 유진2, 사용자 "가슴 30인치인데 왜 저렇게 크게 나오지" "옷만 입히면 오류")
# python3 -I tight.py <mpfb data> <출력폴더>   (build.py 뒤, rig.py 앞. model.json을 고침. make_eugene.py가 부름, TIGHT=0이면 건너뜀)
# 원인: 자료실 옷(트위드 재킷 c2953 등)은 기본 체형 큰 가슴에 맞춰 만든 옷이라 유진 몸에 입히면 가슴 앞이 2~4cm 떠서(가운데값 2.3cm) 가슴이 커 보였음
# 하는 일: 사타구니 위 옷 점을 촘촘한 몸(base.npy) 표면 바깥 방향(법선)으로 잰 높이 s가 [LO,HI] 안에 들게 법선 방향으로만 옮김
#   (가장 가까운 점 거리로만 당기면 안팎을 몰라 살이 비쳤음). 이동량은 옷 이웃끼리 고르게 펴서 주름이 생기지 않게
import sys,json,numpy as np
from scipy.spatial import cKDTree
M,O=sys.argv[1:3];m=json.load(open(O+'/model.json'));B=np.load(O+'/base.npy')[:13380]
F=[];
for l in open(M+'/3dobjs/base.obj'):
    if l.startswith('f '):
        v=[int(c.split('/')[0])-1 for c in l.split()[1:]]
        if max(v)<13380:F+=[(v[0],v[i],v[i+1]) for i in range(1,len(v)-1)]
F=np.array(F);N=np.zeros_like(B);fn=np.cross(B[F[:,1]]-B[F[:,0]],B[F[:,2]]-B[F[:,0]])
for j in range(3):np.add.at(N,F[:,j],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
t=cKDTree(B);y0=B[:,1].min();h=np.ptp(B[:,1]);crotch=y0+.47*h
GAP={'cloth0':(.03,.05),'cloth1':(.06,.08),'cloth2':(.10,.13)}   # 겹마다 몸에서 뜨는 높이(1 = 10cm)
for x in m:
    if x['name'] not in GAP:continue
    LO,HI=GAP[x['name']]
    P=np.array(x['pos'],float).reshape(-1,3);_,k=t.query(P,k=4);n=N[k].mean(1);n/=np.linalg.norm(n,axis=1,keepdims=True)
    s=((P[:,None,:]-B[k]).mean(1)*n).sum(1)
    w=np.clip((P[:,1]-crotch)/(.06*h),0,1)          # 사타구니 아래(치마 자락)는 그대로
    D=(np.clip(s,LO,HI)-s)[:,None]*n*w[:,None]
    I=np.array(x['idx']).reshape(-1,3);nb=[set() for _ in P]   # 면은 세모
    for a,b,c in I:nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
    nb=[list(q) for q in nb]
    for _ in range(3):D=np.array([.6*D[i]+.4*D[q].mean(0) if q else D[i] for i,q in enumerate(nb)])
    Q=P+D
    s2=(((Q[:,None,:]-B[k]).mean(1))*n).sum(1);lo=(s2<LO*.8)&(w>0)   # 펴다가 살 속으로 든 점은 다시 밖으로
    Q[lo]+=((LO-s2[lo])[:,None]*n[lo])
    nest=isinstance(x['pos'][0],list);x['pos']=[[round(v,5) for v in q] for q in Q.tolist()] if nest else [round(v,5) for v in Q.ravel().tolist()]
    L=np.linalg.norm(Q-P,axis=1);print(x['name'],'옮김 최대 %.1fcm'%(L.max()*10))
json.dump(m,open(O+'/model.json','w'))
