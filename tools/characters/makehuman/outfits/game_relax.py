# 게임 모델 옷 조각의 구역 안 점을 이웃 평균 쪽으로 고르게 폄(2026-12-13 세리나 회색 비키니: 목끈·허리 매듭 가장자리 울퉁불퉁, 가랑이 끝 구김)
#  가장자리 점은 가장자리 이웃 둘의 가운데 쪽으로만(끈 폭은 지키고 톱니만 폄), 안쪽 점은 모든 이웃 평균 쪽으로. 구역 가장자리 0.15 안쪽부터 다 적용
# python3 game_relax.py <게임 모델.json> <조각> <구역 'x0,x1,y0,y1,z0,z1;...' x는 |x|> [IT=8] [L=0.5]   단위 0.1m. 뒤에 game_cloth_hug.py(살에 묻힌 곳 밀어 내기)·법선 다시 넣기
import json,sys,numpy as np
a=sys.argv;src,name,boxes=a[1:4];IT=int(a[4]) if len(a)>4 else 8;LM=float(a[5]) if len(a)>5 else .5
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0];P=np.array(m['pos'],float);I=np.array(m['idx']).reshape(-1,3)
_,inv=np.unique(np.round(P*500).astype(int),axis=0,return_inverse=True);inv=inv.ravel();G=inv.max()+1;Q=np.zeros((G,3));Q[inv]=P
E={}
for t in inv[I]:
  for k in range(3):
    if t[k]!=t[(k+1)%3]:e=(min(t[k],t[(k+1)%3]),max(t[k],t[(k+1)%3]));E[e]=E.get(e,0)+1
nb=[set() for _ in range(G)];bn=[set() for _ in range(G)]
for (x,y),c in E.items():
  nb[x].add(y);nb[y].add(x)
  if c==1:bn[x].add(y);bn[y].add(x)
A=np.stack([np.abs(Q[:,0]),Q[:,1],Q[:,2]],1);RG=np.zeros(G)
for bx in boxes.split(';'):
  v=np.array(bx.split(','),float);RG=np.maximum(RG,np.clip(np.minimum(A-v[0::2],v[1::2]-A).min(1)/0.15,0,1))
mv=np.where(RG>0)[0];L=[list(bn[i]) if bn[i] else list(nb[i]) for i in mv];ok=[len(bn[i]) in (0,2) and len(l)>0 for i,l in zip(mv,L)]   # 가장자리가 갈라지는 점은 그대로
for _ in range(IT):
  N=Q.copy()
  for i,l,o in zip(mv,L,ok):
    if o:N[i]=Q[i]+LM*RG[i]*(Q[l].mean(0)-Q[i])
  Q=N
d=np.linalg.norm(Q[inv]-P,axis=1);m['pos']=np.round(Q[inv],4).tolist();m.pop('n',None)
json.dump(M,open(src,'w'),separators=(',',':'));print('편 점',len(mv),'가장 많이(0.1m)',round(float(d.max()),3))
