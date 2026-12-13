# 케이 흰 비키니(2026-12-13 비키니2): 비키니 조각 법선을 같은 자리끼리 모아 면에서 다시 계산하고 N번 고르게(컵 옆 각진 얼룩 없앰). python3 bikini_renorm.py <입력.json> <저장.json> [N=2]
import json,sys,numpy as np
T=json.load(open(sys.argv[1]));m=[x for x in T['meshes'] if x['name']=='bikini'][0]
p=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3)
g=np.unique(p.round(3),axis=0,return_inverse=True)[1].ravel();n=g.max()+1
q=np.zeros((n,3));c=np.zeros(n);np.add.at(q,g,p);np.add.at(c,g,1);q/=c[:,None];G=g[F]
fn=np.cross(q[G[:,1]]-q[G[:,0]],q[G[:,2]]-q[G[:,0]]);vn=np.zeros((n,3))
for k in range(3):np.add.at(vn,G[:,k],fn)
n0=np.array(m['n'],float).reshape(-1,3)
# keep orientation of old normals
vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;vv=vn[g];sg=np.sign((vv*n0).sum(1));sg[sg==0]=1;vv*=sg[:,None]
# smooth a few times over edges
E=np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]]]);E=np.concatenate([E,E[:,::-1]])
a=vn*1
for _ in range(int(sys.argv[3]) if len(sys.argv)>3 else 2):
  b=np.zeros_like(a);np.add.at(b,E[:,0],a[E[:,1]]);a=a+b;a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9
vv=a[g]*sg[:,None];m['n']=vv.round(4).ravel().tolist();json.dump(T,open(sys.argv[2],'w'),separators=(',',':'))
