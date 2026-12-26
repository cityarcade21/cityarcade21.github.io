# 잭 셔츠(suit) 겨드랑이 구멍 메우기(2026-12-15 잭복싱2, 사용자 "셔츠구멍메꾸고"): 팔을 앞으로 뻗으면 겨드랑이 몸 피부가 셔츠 밖으로 비쳤다.
# suit.py의 pit 범위에 꼭짓점 하나가 걸려 빠진 겨드랑이 몸 면(가운데 |x| 0.9~2.6, y 4.5~7.6, 셔츠에서 0.2 안)을 hide에 더한다. suit.py로 옷을 다시 만들면 이 스크립트를 다시 돌린다
# 쓰는 법: python3 tools/characters/makehuman/jack/hide_armpit.py [chars/jack/outfits/suit.json]
import json,sys,numpy as np
R='chars/jack/outfits/';DST=sys.argv[1] if len(sys.argv)>1 else R+'suit.json'
M=json.load(open(R+'base.json'));O=json.load(open(DST))
b=[m for m in M['meshes'] if m['name']=='body'][0];P=np.array(b['pos']);F=np.array(b['idx']).reshape(-1,3);S=np.array([m for m in O['meshes'] if m['name']=='shirt'][0]['pos'])
hid=set();H=O['hide']
for i in range(0,len(H),2):hid.update(range(H[i],H[i]+H[i+1]))
C=P[F].mean(1);d=np.array([np.min(np.linalg.norm(S-p,axis=1)) for p in P])
add=[f for f in range(len(F)) if f not in hid and .9<abs(C[f,0])<2.6 and 4.5<C[f,1]<7.6 and d[F[f]].max()<.2]
hid|=set(add);s=sorted(hid);runs=[]
for f in s:
  if runs and runs[-2]+runs[-1]==f:runs[-1]+=1
  else:runs+=[f,1]
O['hide']=runs;json.dump(O,open(DST,'w'),separators=(',',':'));print('added',len(add))
