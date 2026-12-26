# 겹친 옷 안팎 순서 지키기(2026-12-17 K 가슴 F): 옮긴 뒤 안쪽 옷(셔츠)이 겉옷(재킷)을 뚫고 나오면, 옛 옷에서의 안팎 거리만큼 안쪽 옷을 겉옷 안으로 넣는다.
# python3 layer_keep.py 옛옷.json 새옷.json 겉메시:안메시[,겉:안...]   (새옷.json 제자리에 씀)  GAP: 최소 틈(기본 0.012)
import json,os,sys,numpy as np
from scipy.spatial import cKDTree
GAP=float(os.environ.get('GAP',0.012))
Oo=json.load(open(sys.argv[1])); On=json.load(open(sys.argv[2]))
def get(O,n):
    m=next(x for x in O['meshes'] if x['name']==n); return m,np.array(m['pos'],float).reshape(-1,3)
def vn(m,P):
    F=np.array(m['idx']).reshape(-1,3); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); N=np.zeros_like(P)
    for i in range(3): np.add.at(N,F[:,i],fn)
    g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N); N=a[g]
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
for pr in sys.argv[3].split(','):
    on,inn=pr.split(':')
    _,Oo_=get(Oo,on); _,Io=get(Oo,inn); mo,On_=get(On,on); mi,In=get(On,inn)
    No=vn(mo,Oo_); Nn=vn(mo,On_)
    d0,j0=cKDTree(Oo_).query(Io); s0=((Io-Oo_[j0])*No[j0]).sum(1)     # 옛 안팎(음수 = 겉옷 안)
    d1,j1=cKDTree(On_).query(In); s1=((In-On_[j1])*Nn[j1]).sum(1)
    want=np.minimum(s0,-GAP); near=(d0<0.2)&(s0<0)      # 원래 겉옷 안에 있던 점만
    bad=near&(s1>want)
    In[bad]-=((s1-want)[bad])[:,None]*Nn[j1][bad]
    flat=not isinstance(mi['pos'][0],list); mi['pos']=np.round(In,5).ravel().tolist() if flat else np.round(In,5).tolist()
    print(os.path.basename(sys.argv[2]),pr,'fixed',int(bad.sum()),'/',len(In))
json.dump(On,open(sys.argv[2],'w'),separators=(',',':'))
