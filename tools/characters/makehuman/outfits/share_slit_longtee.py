# 2026-12-12 의상공유1: 베스 게임 롱드레스(chars/bess/longtee_game.json)에 씀. 케이 게임 롱드레스(chars/kay/outfits/longtee.json)는 Room1009 롱드레스와 점 순서·UV가 같아 면 목록(옆트임+V 메움)만 가져온다
# 베스 롱드레스(공유 도구 출력)에 케이 게임 롱드레스의 옆트임 면 목록을 입히고, HY 아래 몸 면을 되살림
# python3 slit_bess.py <공유 출력.json> <옷 입기 전 몸.json> <케이 게임 longtee.json> <출력.json> [HY=-1.2]
import json,sys,numpy as np
S,B,KG,O=sys.argv[1:5];HY=float(sys.argv[5]) if len(sys.argv)>5 else -1.2
L=json.load(open(S));P=json.load(open(B));K=json.load(open(KG));g=lambda d,n:next(m for m in d['meshes'] if m['name']==n)
ll,kl=g(L,'longtee'),g(K,'longtee');assert np.allclose(np.array(ll['uv'],float).reshape(-1,2),np.array(kl['uv'],float).reshape(-1,2))
ll['idx']=list(np.array(kl['idx']).ravel().tolist())
lb,pb=g(L,'body'),g(P,'body');bp=np.array(lb['pos'],float).reshape(-1,3)
have=set(map(tuple,np.array(lb['idx']).reshape(-1,3).tolist()));add=[]
for t in np.array(pb['idx']).reshape(-1,3).tolist():
  if tuple(t) not in have and bp[t,1].mean()<HY:add+=t
lb['idx']=list(np.array(lb['idx']).ravel().tolist())+add;print('살 되살림',len(add)//3,'longtee 면',len(ll['idx'])//3)
json.dump(L,open(O,'w'),separators=(',',':'))
