# 케이 옷(Room1009)을 공주 모델에 옮겨 사진용 json 만들기
import json,sys,numpy as np,shutil,os
from scipy.spatial import cKDTree
R='/home/user/cityarcade21.github.io/room1009/outfits/';PW=sys.argv[1];shape=sys.argv[2];tex=sys.argv[3];OUT=sys.argv[4]
K=json.load(open(R+'base.json'));N=json.load(open(PW+'/n/base.json'));P=json.load(open(PW+'/out/princess.json'));O=json.load(open(R+shape+'.json'))
kb=np.array(K['meshes'][0]['pos']);nb=np.array(N['meshes'][0]['pos'])
pbm=P['meshes'][0];pb=np.array(pbm['pos'])
# n -> princess 차이(머리 0.95 등): n 점마다 가장 가까운 공주 점과의 차이
dn,jn=cKDTree(pb).query(nb);np_d=pb[jn]-nb;np_d[dn>0.15]=0
tk=cKDTree(kb)
def move(x):
  d,i=tk.query(x,k=6);w=1/(d+1e-3)**2;w/=w.sum(1,keepdims=True)
  disp=(nb[i]-kb[i]+np_d[i]);return x+(disp*w[...,None]).sum(1)
# 가릴 몸: Kay hide 삼각형
ki=np.array(K['meshes'][0]['idx']).reshape(-1,3);hid=np.zeros(len(ki),bool);h=O.get('hide',[])
for s,c in zip(h[0::2],h[1::2]):hid[s:s+c]=True
vh=np.ones(len(kb),bool);vh[np.unique(ki[~hid])]=False   # 보이는 삼각형에 하나라도 속하면 보임
dp,jp=cKDTree(nb).query(pb);ph=vh[jp]
pi=np.array(pbm['idx']).reshape(-1,3);keep=~ph[pi].all(1)
# 하이힐 발 모양
fm=O.get('footMorph',[])
if fm:
  F=np.array(fm).reshape(-1,7);idx=F[:,0].astype(int);dd=np.zeros_like(nb);dd[idx]=F[:,1:4]
  m=np.isin(jp,idx)&(dp<0.05);pb[m]+=dd[jp[m]];pbm['pos']=pb.round(4).tolist();pbm.pop('n',None)
pbm['idx']=pi[keep].ravel().tolist()
ms=[pbm]+[m for m in P['meshes'][1:] if m['name'] not in('gown','piping','shoes')]
for m in O['meshes']:
  x=move(np.array(m['pos']));m['pos']=x.round(4).tolist();m.pop('n',None)
  if m['name']==shape: m['tex']=tex
  if m.get('double'): m['mat']={'double':True}
  if not os.path.exists(PW+'/out/'+m['tex']): shutil.copy(R+m['tex'],PW+'/out/')
  ms.append(m)
P['meshes']=ms;json.dump(P,open(PW+'/out/'+OUT,'w'))
print(OUT,'hidden tris',(~keep).sum(),'heel',O.get('heel'))
