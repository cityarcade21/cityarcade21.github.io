import json,numpy as np,sys
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
W='/tmp/claude-0/s/271736950917/scratchpad/ow2'
d=json.load(open(W+'/lt.json'));m=d['meshes'][0]
P=np.array(m['pos']).reshape(-1,3);I=np.array(m['idx']).reshape(-1,3);n=len(P)
r=np.r_[I[:,0],I[:,1],I[:,2]];c=np.r_[I[:,1],I[:,2],I[:,0]]
k,lab=connected_components(coo_matrix((np.ones(len(r)),(r,c)),shape=(n,n)),directed=False)
keep=[i for i in range(k) if P[lab==i][:,1].min()>1.5]
keepv=np.isin(lab,keep);I2=I[keepv[I].all(1)]
used=np.unique(I2);mp=-np.ones(n,int);mp[used]=np.arange(len(used))
sub=lambda a,w:np.array(a).reshape(n,w)[used].ravel().tolist()
m2=dict(m);m2['pos']=sub(m['pos'],3);m2['uv']=sub(m['uv'],2)
for key in ['skinIndex','skinWeight']:m2[key]=sub(m[key],4)
for key in ['n','col']:
  if key in m: m2[key]=sub(m[key],len(m[key])//n)
m2['idx']=mp[I2].ravel().tolist();m2['tex']='ltop_01.jpg'
B=json.load(open(W+'/base.json'));body=[x for x in B['meshes'] if x['name']=='body'][0]
BP=np.array(body['pos']).reshape(-1,3);BI=np.array(body['idx']).reshape(-1,3);cy=BP[BI].mean(1)[:,1]
h=d['hide'];hid=[f for s,cn in zip(h[0::2],h[1::2]) for f in range(s,s+cn) if cy[f]>=2.1]
rl=[]
for f in sorted(hid):
  if rl and rl[-2]+rl[-1]==f: rl[-1]+=1
  else: rl+=[f,1]
json.dump({'shape':'longtee','meshes':[m2],'hide':rl},open(W+'/lt2.json','w'));print('keep',keep)
