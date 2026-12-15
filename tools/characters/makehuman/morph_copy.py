# 표정 morph 옮기기(2026-12-15 댄스게임8): 같은 인물의 다른 게임 모델(줄인 방식이 달라 눈꺼풀 점이 빠진 몸)에
# 표정 unit 값을 잘 된 모델 몸에서 가장 가까운 점 값으로 옮긴다. 얼굴(머리) 점만, 거리 TOL 안.
# python3 -I morph_copy.py <받을.json> <줄.json> [TOL=0.03] [YMIN=6.8]
import json,sys
import numpy as np
dst,src=sys.argv[1],sys.argv[2];TOL=float(sys.argv[3]) if len(sys.argv)>3 else .03;YMIN=float(sys.argv[4]) if len(sys.argv)>4 else 6.8
D=json.load(open(dst));S=json.load(open(src))
db=[m for m in D['meshes'] if m['name']=='body'][0];sb=[m for m in S['meshes'] if m['name']=='body'][0]
P=np.array(db['pos']);Q=np.array(sb['pos'])
head=np.where(P[:,1]>YMIN)[0];qh=np.where(Q[:,1]>YMIN-.2)[0]
Dm=np.sqrt(((P[head][:,None,:]-Q[qh][None])**2).sum(-1));nn=qh[Dm.argmin(1)];nd=Dm.min(1)
ok={int(j):int(k) for j,k,d in zip(head,nn,nd) if d<TOL}
ch=0
for k,u in sb['morph'].items():
  sd={i:u['d'][3*n:3*n+3] for n,i in enumerate(u['i'])}
  old=db['morph'].get(k,{'i':[],'d':[]});od={i:old['d'][3*n:3*n+3] for n,i in enumerate(old['i'])}
  new={i:v for i,v in od.items() if i not in ok}   # 얼굴 밖(또는 짝 없는) 점은 그대로
  for j,q in ok.items():
    if q in sd:new[j]=sd[q]
  ii=sorted(new);db['morph'][k]={'i':ii,'d':[x for i in ii for x in new[i]]}
  ch+=abs(len(ii)-len(old['i']))
json.dump(D,open(dst,'w'),separators=(',',':'))
print('짝 점',len(ok),'/ 머리 점',len(head),'unit 점 수 변화',ch)
