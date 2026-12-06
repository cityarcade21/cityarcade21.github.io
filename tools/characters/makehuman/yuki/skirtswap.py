# 반바지(shorts) 자리에 짧은 회색 미니스커트를 넣는다(64~66차, 2026-12-06 사용자 선택).
# 치마 모양은 yuki/skirt64.json(c421 미니스커트를 몸에 붙이고 엉덩이 아래까지 줄이고 아랫단을 고른 것,
# 만든 도구: skirttight.py, skirthem.py). 게임 코드·textures_game.py가 이름을 쓰므로 이름은 shorts 그대로, 그림만 skirt.jpg.
import json,sys,os
src,dst=sys.argv[1:3]
M=json.load(open(src)); s=json.load(open(os.path.join(os.path.dirname(__file__),'skirt64.json')))
for m in M['meshes']:
  if m['name']=='shorts':
    for k in list(m.keys()):
      if k not in('name','order','alpha'): del m[k]
    m.update(s); m['tex']='skirt.jpg'
json.dump(M,open(dst,'w'),separators=(',',':'))
