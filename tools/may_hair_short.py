# 메이 뒷머리 짧게(2026-12-17 메이6, 사용자 선택 B: 허리 끝 → 허리 위 한 뼘)
# 귀 아래(y<P)의 머리카락을 끝이 END에 오도록 위로 줄임. 한 번만 돌릴 것(이미 짧으면 건너뜀).
# python3 tools/may_hair_short.py   → chars/mayparker/may_game.json, maybare_game.json
# 그 뒤 옷을 다시 맞춤: python3 tools/fit_other.py mayparker <옷들>(후드 등 뒷머리 안쪽 넣기를 새 머리로 다시)
import json
P,Y0,END=6.3,2.0454,2.9
s=(P-END)/(P-Y0)
for f in ['chars/mayparker/may_game.json','chars/mayparker/maybare_game.json']:
  d=json.load(open(f));m=next(m for m in d['meshes'] if m['name']=='hair')
  if min(p[1] for p in m['pos'])>Y0+.1:print(f,'이미 짧음');continue
  m['pos']=[[x,round(P-(P-y)*s,4) if y<P else y,z] for x,y,z in m['pos']]
  json.dump(d,open(f,'w'),separators=(',',':'));print(f,'끝',round(min(p[1] for p in m['pos']),3))
