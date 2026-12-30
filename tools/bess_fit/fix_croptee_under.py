#!/usr/bin/env python3
"""베스 크롭티 밑몸(chars/bess/croptee_under.json)의 src(몸 점 번호)를 새 몸에 맞춘다(2026-12-30 배포세션2). hi_body.py로 몸을 바꾼 뒤 한 번 돌린다.
src는 Room1009 가슴 모션 때 뼈 무게를 몸에서 그대로 가져오는 번호라, 몸 점 번호가 바뀌면 크롭티가 사방으로 튄다.
새 몸에는 옷에 가린 점이 없으므로, 밑몸이 쓰는 옛 몸 점을 새 몸 끝에 덧붙이고(그리는 면 idx는 그대로) src를 그 번호로 바꾼다.
  git show 7fb7315:chars/bess/croptee_game.json > <old.json> ; python3 tools/bess_fit/fix_croptee_under.py <old.json>"""
import json,sys
R=lambda f:json.load(open(f));D='chars/bess/';body=lambda M:next(m for m in M['meshes'] if m['name']=='body')
O=body(R(sys.argv[1]));M=R(D+'croptee_game.json');b=body(M);U=R(D+'croptee_under.json');u=U['meshes'][0];s=u['src'];n=len(b['pos'])
assert max(abs(x-y) for i,v in enumerate(s) for x,y in zip(u['pos'][i],O['pos'][v]))<.01,'src가 옛 몸 번호가 아님(이미 고침?)'
assert all(isinstance(v,(dict,list)) for v in b['morph'].values())
for k in('pos','uv'):b[k]+=[O[k][v] for v in s]
for k,c in(('n',3),('skinIndex',4),('skinWeight',4)):b[k]+=[x for v in s for x in O[k][c*v:c*v+c]]
u['src']=list(range(n,n+len(s)));json.dump(M,open(D+'croptee_game.json','w'),separators=(',',':'));json.dump(U,open(D+'croptee_under.json','w'),separators=(',',':'));print('덧붙인 점',len(s),'몸 점',n,'→',len(b['pos']))
