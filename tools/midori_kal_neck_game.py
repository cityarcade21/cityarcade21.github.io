#!/usr/bin/env python3
"""Room1009 미도리 승무원 모델(chars/midori/kal_game.json)에 tools/midori_kal_neck.py와 같은 목 손질(2026-12-19 사용자 1번).
깃·재킷은 목 밑(Y0) 위를 K배로 누르고, 스카프는 모양 그대로 SD만큼 내림, 몸을 뚫으면 밖으로 밀어냄.
몸 면은 옷 밑 면이 지워진 채 구워져 있어, 새 깃 위로 드러나는 목 면을 midori_game.json 몸에서 되살림. 머리핀(pin)은 그대로.
python3 tools/midori_kal_neck_game.py [원본 json]   (원본 기본값 = 지금 파일, 두 번 돌리지 말 것 → git의 손질 전 파일을 주기)"""
import json,sys,numpy as np
from scipy.spatial import cKDTree
R='chars/midori/';SRC=sys.argv[1] if len(sys.argv)>1 else R+'kal_game.json'
Y0,K,SD,GAP=6.05,.45,.4,.035
g=json.load(open(SRC));base=json.load(open(R+'midori_game.json'))
bo=next(m for m in base['meshes'] if m['name']=='body');BP=np.array(bo['pos']);BF=np.array(bo['idx']).reshape(-1,3)
N=np.zeros_like(BP);fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]])
for k in range(3):np.add.at(N,BF[:,k],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;T=cKDTree(BP);top=0
for m in g['meshes']:
  if m['name'] not in('sshirt','scarf','jacket'):continue
  P=np.array(m['pos'])
  if m['name']=='scarf':P[:,1]-=SD;s=P[:,1]>Y0
  else:s=P[:,1]>Y0;P[s,1]=Y0+(P[s,1]-Y0)*K
  d,i=T.query(P[s]);q=BP[i];n=N[i];h=((P[s]-q)*n).sum(1);bad=h<GAP;Q=P[s];Q[bad]+=n[bad]*(GAP-h[bad])[:,None];P[s]=Q
  m['pos']=P.round(5).tolist();m.pop('n',None)
  if m['name']!='scarf':top=max(top,P[:,1].max())
gb=next(m for m in g['meshes'] if m['name']=='body');have={tuple(sorted(f)) for f in np.array(gb['idx']).reshape(-1,3).tolist()}
cy=BP[BF].mean(1)[:,1];add=[f for f,y in zip(BF.tolist(),cy) if y>top-.05 and tuple(sorted(f)) not in have]
gb['idx']=gb['idx']+[v for f in add for v in f]
json.dump(g,open(R+'kal_game.json','w'),separators=(',',':'))
print('깃 맨 위',round(top,2),'되살린 목 면',len(add))
