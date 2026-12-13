# 게임 모델 옷 조각의 한 구역 뼈 무게를 옷 면을 따라 고르게 폄(구역 밖 점은 그대로, 2026-12-13 세리나 회색 비키니 엉덩이 가운데 골)
# python3 game_weight_smooth.py <게임 모델.json> <조각> <x0,x1,y0,y1,z0,z1> [IT=30]
import json,sys,numpy as np
src,name,box=sys.argv[1:4];IT=int(sys.argv[4]) if len(sys.argv)>4 else 30;x0,x1,y0,y1,z0,z1=map(float,box.split(','))
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0];NB=len(M['bones'])
P=np.array(m['pos'],float);I=np.array(m['idx']).reshape(-1,3);SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight'],float).reshape(-1,4)
_,inv=np.unique(np.round(P*500).astype(int),axis=0,return_inverse=True);inv=inv.ravel();G=inv.max()+1
D=np.zeros((G,NB));C=np.zeros(G);Q=np.zeros((G,3));Q[inv]=P
for i in range(len(P)):
  for k in range(4):D[inv[i],SI[i,k]]+=SW[i,k]
  C[inv[i]]+=1
D/=C[:,None]
nb=[set() for _ in range(G)]
for t in I:
  for k in range(3):
    x,y=inv[t[k]],inv[t[(k+1)%3]]
    if x!=y:nb[x].add(y);nb[y].add(x)
mv=np.where((Q[:,0]>x0)&(Q[:,0]<x1)&(Q[:,1]>y0)&(Q[:,1]<y1)&(Q[:,2]>z0)&(Q[:,2]<z1))[0];print('고르게 하는 점',len(mv))
L=[list(nb[i]) for i in mv]
for _ in range(IT):
  N=D.copy()
  for i,l in zip(mv,L):
    if l:N[i]=0.5*D[i]+0.5*D[l].mean(0)
  D=N
for i in range(len(P)):
  if not((Q[inv[i],0]>x0)&(Q[inv[i],0]<x1)&(Q[inv[i],1]>y0)&(Q[inv[i],1]<y1)&(Q[inv[i],2]>z0)&(Q[inv[i],2]<z1)):continue
  d=D[inv[i]];o=np.argsort(-d)[:4];w=d[o];w=w/w.sum();SI[i]=o;SW[i]=w
m['skinIndex']=SI.ravel().tolist();m['skinWeight']=np.round(SW,4).ravel().tolist()
json.dump(M,open(src,'w'),separators=(',',':'))
