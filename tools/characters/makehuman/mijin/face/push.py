import sys,json,numpy as np;from scipy.spatial import cKDTree
f,g=sys.argv[1],float(sys.argv[2]);d=json.load(open(f));M={m['name']:m for m in d['meshes']}
B=np.array(M['body']['pos'],float).reshape(-1,3);I=np.array(M['body']['idx']).reshape(-1,3);N=np.zeros_like(B);fn=np.cross(B[I[:,1]]-B[I[:,0]],B[I[:,2]]-B[I[:,0]])
for j in range(3):np.add.at(N,I[:,j],fn)
ok=np.where((np.linalg.norm(N,axis=1)>0)&(B[:,1]>4.6))[0];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
t=cKDTree(B[ok]);P=np.array(M['hair']['pos'],float).reshape(-1,3);c=0
for _ in range(4):
    D,i=t.query(P);q=B[ok[i]];n=N[ok[i]];s=((P-q)*n).sum(1);m=(s<g)&(D<.5);P[m]+=n[m]*(g-s[m])[:,None];c=max(c,m.sum())
M['hair']['pos']=np.round(P,5).tolist();d.pop('FACEBAKE',None);json.dump(d,open(f,'w'));print(f,c,len(P))
