# 케이 옷 입힌 모델(극장판): nude.json 몸에서 tee.json hide [시작 삼각형, 개수] 삼각형을 빼고 tee·shorts 메시를 붙인다
# python3 kei_tee.py <S>/m/kei/nude.json <저장소>/room1009/outfits/tee.json <S>/m/kei/dressed.json
import json,sys
d=json.load(open(sys.argv[1])); t=json.load(open(sys.argv[2]))
b=[m for m in d['meshes'] if m['name']=='body'][0]; h=t['hide']; drop=set()
for s,c in zip(h[0::2],h[1::2]): drop.update(range(s,s+c))
idx=b['idx']; b['idx']=[v for k in range(len(idx)//3) if k not in drop for v in idx[3*k:3*k+3]]
d['meshes']+=t['meshes']; json.dump(d,open(sys.argv[3],'w'),separators=(',',':'))
print('tris',len(idx)//3,'->',len(b['idx'])//3,'meshes',[m['name'] for m in d['meshes']])
