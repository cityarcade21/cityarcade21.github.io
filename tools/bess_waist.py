# 베스 허리 0.94배(2026-12-18 베스7, 사용자 선택 C "94%로 적용": 시안 A 지금·B 97%·C 94%·D 91%를 옷 없는 전신으로 본 뒤).
# 가장 잘록한 높이 y 2.85를 가운데로 위아래 가우스(폭 .7)로 줄임: x는 0 기준, z는 몸 앞뒤 가운데 zc(y) 기준. 팔 뼈 무게가 있는 점은 덜(1-1.5×팔 무게).
# 몸·옷·머리 모든 메시와 뼈(팔 제외)를 같은 변형으로. 옷(outfits/*.json)은 게임 모델 뼈 순서로 무게를 읽는다.
# python3 tools/bess_waist.py [K=.94]   (한 번만 — WAIST 표시가 있는 파일은 건너뜀)
import json,glob,sys,math
K=float(sys.argv[1]) if len(sys.argv)>1 else .94
D='chars/bess/';GAME=[D+f for f in('hero_game.json','longtee_game.json','suit_game.json')]
BS=json.load(open(GAME[0]))['bones'];BN=[b['name'] for b in BS];par={b['name']:b['parent'] for b in BS}
def under(n,root):
  while n:
    if n==root:return True
    n=par[n]
  return False
ARM={i for i,n in enumerate(BN) if under(n,'upperarm_l') or under(n,'upperarm_r')}
def warp(p,aw):
  y=p[1];wy=math.exp(-((y-2.85)/.7)**2)*max(0,1-aw*1.5)
  if wy<1e-3:return False
  f=1-(1-K)*wy;zc=.1 if y<1.75 else min(.47,.16+(y-1.75)*.25)
  p[0]=round(p[0]*f,4);p[2]=round(zc+(p[2]-zc)*f,4);return True
for fn in GAME+sorted(glob.glob(D+'outfits/mh*.json')):
  M=json.load(open(fn))
  if 'WAIST' in M:print('건너뜀',fn);continue
  for b in M.get('bones',[]):
    if not(under(b['name'],'upperarm_l') or under(b['name'],'upperarm_r')):
      for k in('head','tail'):
        q=list(b[k]);warp(q,0);b[k]=[round(v,5) for v in q]
  c=0
  for m in M['meshes']:
    if 'skinIndex' not in m or not m.get('pos'):continue
    si,sw=m['skinIndex'],m['skinWeight'];flat=not isinstance(si[0],list)
    for i,p in enumerate(m['pos']):
      I=si[i*4:i*4+4] if flat else si[i];W=sw[i*4:i*4+4] if flat else sw[i]
      if warp(p,sum(w for b,w in zip(I,W) if b in ARM)):c+=1
  M['WAIST']=K;json.dump(M,open(fn,'w'),separators=(',',':'));print(fn,'움직인 점',c)
