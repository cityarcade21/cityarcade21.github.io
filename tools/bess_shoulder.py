# 베스 어깨 너비 0.92배(2026-12-18 베스7, 사용자 선택 "92로": 시안 A 지금·B 95%·C 90%·D 85%를 옷 없는 전신으로 본 뒤).
# 팔(upperarm 아래 뼈 전부)을 몸 쪽으로 s만큼 옮기고, 쇄골 무게 점은 0.55배만 따라오게 해 어깨선을 잇는다.
# 점 이동 = s × (팔 뼈 무게 합 + 0.55 × 쇄골 뼈 무게), 뼈는 upperarm·자식 head/tail과 쇄골 tail을 s만큼.
# s = (1-K) × 2.148(맨몸 어깨 높이 반너비). 옷(outfits/*.json)은 뼈가 없어 게임 모델 뼈 순서로 무게를 읽는다.
# python3 tools/bess_shoulder.py [K=.92]   (한 번만 — SHOULDER 표시가 있는 파일은 건너뜀)
import json,glob,sys
K=float(sys.argv[1]) if len(sys.argv)>1 else .92;S=(1-K)*2.148
D='chars/bess/';GAME=[D+f for f in('hero_game.json','longtee_game.json','suit_game.json')]
BN=[b['name'] for b in json.load(open(GAME[0]))['bones']];idx={n:i for i,n in enumerate(BN)}
par={b['name']:b['parent'] for b in json.load(open(GAME[0]))['bones']}
def under(n,root):
  while n:
    if n==root:return True
    n=par[n]
  return False
ARM={sd:{idx[n] for n in BN if under(n,'upperarm_'+sd)} for sd in 'lr'};CL={sd:idx['clavicle_'+sd] for sd in 'lr'}
def mesh(m):
  if 'skinIndex' not in m or not m.get('pos'):return 0
  si,sw=m['skinIndex'],m['skinWeight'];flat=not isinstance(si[0],list);c=0
  for i,p in enumerate(m['pos']):
    I=si[i*4:i*4+4] if flat else si[i];W=sw[i*4:i*4+4] if flat else sw[i];d=0
    for b,w in zip(I,W):
      if not w:continue
      if b in ARM['l']:d-=w*S
      elif b in ARM['r']:d+=w*S
      elif b==CL['l']:d-=.55*w*S
      elif b==CL['r']:d+=.55*w*S
    if d:p[0]=round(p[0]+d,4);c+=1
  return c
for f in GAME+sorted(glob.glob(D+'outfits/mh*.json')):
  M=json.load(open(f))
  if 'SHOULDER' in M:print('건너뜀',f);continue
  for b in M.get('bones',[]):
    for sd,sg in (('l',1),('r',-1)):
      if under(b['name'],'upperarm_'+sd):b['head'][0]=round(b['head'][0]-sg*S,5);b['tail'][0]=round(b['tail'][0]-sg*S,5)
      if b['name']=='clavicle_'+sd:b['tail'][0]=round(b['tail'][0]-sg*S,5)
  n=sum(mesh(m) for m in M['meshes']);M['SHOULDER']=K
  json.dump(M,open(f,'w'),separators=(',',':'));print(f,'움직인 점',n)
