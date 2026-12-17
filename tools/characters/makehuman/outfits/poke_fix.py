# 살이 옷을 뚫고 나오는 곳 고치기(2026-12-17 K 가슴 F: 비키니 컵 위로 꼭지가 비침).
# 가슴 둘레 몸 점마다 가장 가까운 옷 점을 찾아, 살이 옷보다 앞(옷 법선 쪽)에 있으면 그 옷 점을 CL만큼 바깥으로 밀고, 민 양을 옷 면 위에서 고르게 편다.
# python3 poke_fix.py 몸.json 옷.json 메시[,메시]   (옷.json 제자리)   CL 기본 0.02, R: 옷 점이 이 거리 안일 때만(0.25)
import json,os,sys,numpy as np
from scipy.spatial import cKDTree
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); b=next(m for m in M['meshes'] if m['name']=='body'); P=np.array(b['pos'],float).reshape(-1,3)
names=[x['name'] for x in M['bones']]; bi=[i for i,n in enumerate(names) if n.startswith('breast_')]
SI=np.array(b['skinIndex']).reshape(-1,4); SW=np.array(b['skinWeight'],float).reshape(-1,4)
bw=(SW*np.isin(SI,bi)).sum(1); Pb=P[bw>0.05]
O=json.load(open(sys.argv[2])); CL=E('CL',0.02)
for name in sys.argv[3].split(','):
    m=next(x for x in O['meshes'] if x['name']==name); flat=not isinstance(m['pos'][0],list); G=np.array(m['pos'],float).reshape(-1,3)
    F=np.array(m['idx']).reshape(-1,3); g=np.unique(np.round(G,4),axis=0,return_inverse=True)[1].ravel(); NG=g.max()+1
    e=g[F]; e=np.concatenate([e[:,[0,1]],e[:,[1,2]],e[:,[2,0]]]); e=np.unique(np.sort(e,1),axis=0); e=e[e[:,0]!=e[:,1]]
    tot=0
    # LAP>0: 가슴 앞 옷 점 자리를 먼저 고르게(꼭지를 따라 볼록 솟은 옷을 펴기) — 가장자리 점은 그대로
    if E('LAP',0)>0:
        dd,_=cKDTree(Pb).query(G); sel=np.zeros(NG,bool); sel[g[dd<E('R',0.25)]]=True
        bd=np.zeros(NG,int); np.add.at(bd,e[:,0],1); np.add.at(bd,e[:,1],1)
        X=np.zeros((NG,3)); X[g]=G
        for _ in range(int(E('LAP',0))):
            acc=np.zeros((NG,3)); c=np.zeros(NG); np.add.at(acc,e[:,0],X[e[:,1]]); np.add.at(acc,e[:,1],X[e[:,0]]); np.add.at(c,e[:,0],1); np.add.at(c,e[:,1],1)
            X=np.where(sel[:,None],X+(acc/np.maximum(c,1)[:,None]-X)*0.5,X)
        G=X[g]
    for it in range(4):
        fn=np.cross(G[F[:,1]]-G[F[:,0]],G[F[:,2]]-G[F[:,0]]); N=np.zeros_like(G)
        for i in range(3): np.add.at(N,F[:,i],fn)
        a=np.zeros((NG,3)); np.add.at(a,g,N); N=a[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
        d,j=cKDTree(G).query(Pb); s=((Pb-G[j])*N[j]).sum(1); bad=(d<E('R',0.25))&(s>-CL)
        if not bad.any(): break
        dg=np.zeros((NG,3)); amt=np.zeros(NG)
        for jj,ss in zip(j[bad],s[bad]): amt[g[jj]]=max(amt[g[jj]],ss+CL)
        dg=amt[:,None]*a/ (np.linalg.norm(a,axis=1)[:,None]+1e-12)
        for _ in range(int(E('SM',6))):
            acc=np.zeros((NG,3)); c=np.zeros(NG); np.add.at(acc,e[:,0],dg[e[:,1]]); np.add.at(acc,e[:,1],dg[e[:,0]]); np.add.at(c,e[:,0],1); np.add.at(c,e[:,1],1)
            dg=np.maximum(dg*0, dg) if False else np.where((amt>0)[:,None],np.maximum(dg,0)*0+dg,dg)+((acc/np.maximum(c,1)[:,None]-dg)*0.5)*(amt==0)[:,None]
        G=G+dg[g]; tot+=int(bad.sum())
    m['pos']=np.round(G,5).ravel().tolist() if flat else np.round(G,5).tolist()
    if 'n' in m:
        fn=np.cross(G[F[:,1]]-G[F[:,0]],G[F[:,2]]-G[F[:,0]]); N=np.zeros_like(G)
        for i in range(3): np.add.at(N,F[:,i],fn)
        a=np.zeros((NG,3)); np.add.at(a,g,N); N=a[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
        No=np.array(m['n'],float).reshape(-1,3); sgn=np.sign((No*N).sum(1)); sgn[sgn==0]=1; m['n']=np.round(N*sgn[:,None],3).ravel().tolist()
    print(os.path.basename(sys.argv[2]),name,'poke fixes',tot)
json.dump(O,open(sys.argv[2],'w'),separators=(',',':'))
