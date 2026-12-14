# 잭 셔츠(suit) 어깨·겨드랑이·깃 무게 고르게(2026-12-15 잭복싱2, 사용자 "몸과 팔 이음 부분 안어색 수정")
# 까닭: suit.py가 만든 셔츠 무게가 어깨에서 2cm 사이에 쇄골→위팔로 확 바뀌고, 겨드랑이에서 몸판(등뼈)과 소매(위팔)가 끊겨 팔을 뻗거나 돌리면 어깨가 각지게 접히고 혹처럼 부풀었다.
# 고침: 어깨 둘레(쇄골·위팔·목 무게가 있는 점, 아래팔 쪽 제외)에서 이웃 점끼리 무게를 IT번 섞는다(같은 자리에 겹친 이음매 점은 한 점으로 묶어 같은 무게). 몸 무게를 옮겨 받는 방법은 몸판 옆이 팔을 따라 튀어나와 버림(시험함)
# 쓰는 법: IT=30 A=.6 python3 tools/characters/makehuman/jack/shirt_weights.py [suit.json]. suit.py로 다시 만들면 hide_armpit.py와 함께 다시 돌린다
import json,sys,os,numpy as np
R='chars/jack/outfits/';DST=sys.argv[1] if len(sys.argv)>1 else R+'suit.json';IT=int(os.environ.get("IT",30));A=float(os.environ.get("A",.6))
M=json.load(open(R+'base.json'));O=json.load(open(DST));bn=[b['name'] for b in M['bones']];NB=len(bn);ix=lambda n:bn.index(n)
for m in O['meshes']:
  if m['name']!='shirt':continue
  P=np.array(m['pos']);n=len(P);SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight']).reshape(-1,4);F=np.array(m['idx']).reshape(-1,3)
  W=np.zeros((n,NB))
  for j in range(4):np.add.at(W,(np.arange(n),SI[:,j]),SW[:,j])
  key={};grp=np.zeros(n,int)   # 같은 자리 점 묶기(1mm)
  for v in range(n):grp[v]=key.setdefault(tuple(np.round(P[v]/.01).astype(int)),len(key))
  G=len(key);GW=np.zeros((G,NB));cnt=np.zeros(G);np.add.at(GW,grp,W);np.add.at(cnt,grp,1);GW/=cnt[:,None]
  nb=[set() for _ in range(G)]
  for a,b,c in grp[F]:
    for x,y in ((a,b),(b,c),(c,a)):
      if x!=y:nb[x].add(y);nb[y].add(x)
  sh=[ix(s) for s in ('clavicle_l','clavicle_r','upperarm_l','upperarm_r','neck_01')];low=[ix(s) for s in ('lowerarm_l','lowerarm_r','hand_l','hand_r')]
  reg=(GW[:,sh].sum(1)>.03)&(GW[:,low].sum(1)<.3)
  for _ in range(IT):
    N=GW.copy()
    for g in np.nonzero(reg)[0]:
      if nb[g]:N[g]=(1-A)*GW[g]+A*GW[list(nb[g])].mean(0)
    GW=N
  W=GW[grp];k=0
  for v in range(n):
    if not reg[grp[v]]:continue
    top=np.argsort(W[v])[::-1][:4];tw=W[v][top];tw=tw/tw.sum();SI[v]=top;SW[v]=np.round(tw,4);k+=1
  m['skinIndex']=SI.flatten().tolist();m['skinWeight']=SW.flatten().tolist();print('smoothed',k,'/',n,'groups',G)
json.dump(O,open(DST,'w'),separators=(',',':'))
