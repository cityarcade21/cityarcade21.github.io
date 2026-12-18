#!/usr/bin/env python3
"""미도리 승무원복(chars/midori/outfits/kal.json) 목 손질(2026-12-19 댄스게임작업2, 사용자 "미도리 목부분 개선", 1번 선택).
미도리 목이 길어진 뒤(몸표준화 midori_tall.py) 블라우스 깃·스카프가 턱 밑까지 올라가 목이 안 보였음.
① 목 밑(Y0)보다 위의 깃(sshirt)·스카프(scarf)·재킷 점을 아래로 눌러(K배) 케이 비율에 가깝게 ② 몸을 뚫으면 몸 밖으로 밀어냄
③ 드러난 목 면은 숨김(hide)에서 뺌 ④ 머리핀(pin)은 그대로 둠(2026-12-19 사용자 "막대기 다시 넣기"). 스카프는 env SD(내림)·SK(누름 배율).
다시 돌리면 같은 결과(원본은 git의 손질 전 kal.json): python3 tools/midori_kal_neck.py [원본 json]
"""
import json,sys,numpy as np
from scipy.spatial import cKDTree
R='chars/midori/';SRC=sys.argv[1] if len(sys.argv)>1 else R+'outfits/kal.json'
Y0,K,GAP=6.05,.45,.035
o=json.load(open(SRC));b=json.load(open(R+'midori_game.json'))
bo=next(m for m in b['meshes'] if m['name']=='body');BP=np.array(bo['pos']);BF=np.array(bo['idx']).reshape(-1,3)
N=np.zeros_like(BP);fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]])
for k in range(3):np.add.at(N,BF[:,k],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;T=cKDTree(BP)
import os
SM=os.environ.get('SCARF','squash');SK=float(os.environ.get('SK',1));SD=float(os.environ.get('SD',.4))   # 스카프: squash=K배로 누름, keep=모양 그대로 SD만큼 내림 뒤 SK배
top=0
for m in o['meshes']:
  if m['name'] not in('sshirt','scarf','jacket'):continue
  P=np.array(m['pos'])
  if m['name']=='scarf':P[:,1]-=SD;s=P[:,1]>Y0;P[s,1]=Y0+(P[s,1]-Y0)*SK
  else:s=P[:,1]>Y0;P[s,1]=Y0+(P[s,1]-Y0)*K
  d,i=T.query(P[s]);q=BP[i];n=N[i];h=((P[s]-q)*n).sum(1);bad=h<GAP;Q=P[s];Q[bad]+=n[bad]*(GAP-h[bad])[:,None];P[s]=Q
  m['pos']=P.round(5).tolist();m.pop('n',None);top=max(top,P[:,1].max())
# 숨김에서 목 면 빼기: 새 깃 맨 위보다 위에 있는 숨긴 면
hd=np.zeros(len(BF),bool);H=o['hide']
for a,c in zip(H[::2],H[1::2]):hd[a:a+c]=True
cy=BP[BF].mean(1)[:,1];hd[cy>top-.05]=False
hide=[];t=0
while t<len(hd):
  if hd[t]:
    s=t
    while t<len(hd) and hd[t]:t+=1
    hide+=[s,t-s]
  else:t+=1
o['hide']=hide;json.dump(o,open(R+'outfits/kal.json','w'),separators=(',',':'))
OUT=os.environ.get('OUT');OUT and json.dump(o,open(OUT,'w'),separators=(',',':'))
print('깃 맨 위',round(top,2),'숨김 면',int(hd.sum()))
