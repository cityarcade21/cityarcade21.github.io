# 미도리 뼈를 미도리 몸에 맞추기(2026-12-17 미도리7, 사용자 "왜 미도리만 팔이 저러냐": 두 팔 위로 등에서 팔이 깨짐)
# 원인: MakeHuman 만들기(princess/make_base_p.sh)가 케이 뼈 자리를 그대로 붙여, 미도리 어깨·팔꿈치·손목·무릎·발목 관절이 살과 0.2~0.35(2~4cm) 어긋남.
# 방법: 몸 살의 무게로 관절 자리를 잼(부모·자식 뼈 무게가 겹치는 점들의 가운데). 같은 방법으로 케이를 잰 값과의 차이만큼 케이 뼈를 옮김(재는 방법의 치우침이 지워짐).
# python3 tools/midori_bones.py <미도리 바탕(뼈 고칠 기준 몸, chars/midori/midori_game.json)> 파일.json …  (파일의 bones를 그 자리에서 고침. 목 +0.3은 midori_neck.py처럼 머리 뼈에 다시 더함)
import json,sys,numpy as np
def est(M):
  B=M['bones'];nm=[b['name'] for b in B];m=next(x for x in M['meshes'] if x['name']=='body');P=np.array(m['pos']);n=len(P)
  SI=np.array(m['skinIndex']).reshape(n,-1);SW=np.array(m['skinWeight']).reshape(n,-1);W=np.zeros((n,len(B)))
  for k in range(SI.shape[1]):np.add.at(W,(np.arange(n),SI[:,k]),SW[:,k])
  E={}
  for i,b in enumerate(B):
    j=b['parent'];j=nm.index(j) if isinstance(j,str) and j in nm else j
    if j is None or not isinstance(j,int) or j<0:continue
    w=W[:,i]*W[:,j]
    if w.sum()>0.5:E[b['name']]=(P*w[:,None]).sum(0)/w.sum()
  return E
K=json.load(open('chars/kay/hero_game.json'));KB={b['name']:b for b in K['bones']}
Ek=est(K);Em=est(json.load(open(sys.argv[1])))
D={n:Em[n]-Ek[n] for n in Em if n in Ek}
HEAD_UP=0.3   # 목 +0.3(midori_neck.py): y1(6.55)-0.3 위 머리 뼈
for f in sys.argv[2:]:
  M=json.load(open(f));B=M['bones'];nm=[b['name'] for b in B]
  PI=lambda i:(nm.index(B[i]['parent']) if isinstance(B[i]['parent'],str) and B[i]['parent'] in nm else (B[i]['parent'] if isinstance(B[i]['parent'],int) else -1))
  def dl(i):
    while i is not None and i>=0:
      if nm[i] in D:return D[nm[i]]
      i=PI(i)
    return np.zeros(3)
  for i,b in enumerate(B):
    k=KB.get(b['name'])
    if k is None:continue
    d=dl(i);ch=[c for c in range(len(B)) if PI(c)==i];dt=dl(ch[0]) if ch else d
    h=np.array(k['head'])+d;t=np.array(k['tail'])+dt
    if k['head'][1]>=6.25:h[1]+=HEAD_UP;t[1]+=HEAD_UP
    elif b['name']=='neck_01':t[1]+=HEAD_UP
    b['head']=np.round(h,5).tolist();b['tail']=np.round(t,5).tolist()
  json.dump(M,open(f,'w'),separators=(',',':'));print(f,'뼈 고침')
for n in ['upperarm_l','lowerarm_l','hand_l','calf_l','foot_l']:print(n,np.round(D.get(n,[0,0,0]),3))
