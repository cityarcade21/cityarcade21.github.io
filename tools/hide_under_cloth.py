# 옷 밑 바탕 몸 면 숨기기(2026-12-15 댄스게임6: 세리나 속옷 mh23을 바탕 몸(bikini_game body)이 뚫고 나와 속옷이 조각나 보임)
# 옷 면 위 촘촘한 점에서 R 안에 있는 바탕 몸 면을 옷 json의 hide([시작,개수] 쌍)에 더함. 옷에 딸린 살 조각(skin)이 대신 보임
# 쓰는 법: python3 tools/hide_under_cloth.py chars/ember/outfits/mh23.json chars/ember/bikini_game.json mh23 [R=.3]
import json,sys,numpy as np
from scipy.spatial import cKDTree
fo,fb,cn=sys.argv[1:4];R=float(sys.argv[4]) if len(sys.argv)>4 else .3
O=json.load(open(fo));B=json.load(open(fb));C=[m for m in O['meshes'] if m['name']==cn][0];body=[m for m in B['meshes'] if m['name']=='body'][0]
P=np.array(C['pos']);T=np.array(C['idx']).reshape(-1,3);g=[(a,b) for a in np.linspace(0,1,6) for b in np.linspace(0,1,6) if a+b<=1]
Q=np.concatenate([P[T[:,0]]*(1-a-b)+P[T[:,1]]*a+P[T[:,2]]*b for a,b in g]+[P])
S=np.array(body['pos']);F=np.array(body['idx']).reshape(-1,3);n=len(F)
hd=np.zeros(n,bool);H=O.get('hide') or []
for i in range(0,len(H),2):hd[H[i]:H[i]+H[i+1]]=True
old=hd.sum();t=cKDTree(Q);d=np.max([t.query(S[F[:,j]])[0] for j in range(3)],0);hd|=d<R
out=[];i=0
while i<n:
  if hd[i]:
    j=i
    while j<n and hd[j]:j+=1
    out+=[i,j-i];i=j
  else:i+=1
O['hide']=out;json.dump(O,open(fo,'w'),separators=(',',':'));print('숨긴 면',old,'→',hd.sum())
