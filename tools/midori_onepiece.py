# 미도리 한 벌 모델 만들기(Room1009·카지노가 베스·세리나처럼 한 파일로 불러 씀, 2026-12-17 미도리4)
# python3 tools/midori_onepiece.py   → chars/midori/<옷>_game.json (맨몸 midori_game.json + outfits/r_<모양>.json 옷, 가려진 몸 면은 뺌)
# 옷 그림은 Room1009 케이 옷 그림(room1009/outfits/)을 상대 경로로 가리킴(복사 안 함)
import json
D='chars/midori/';FITS={'turtleneck':('turtleneck',{'turtleneck':'turtleneck_01.jpg','necklace':'necklace.jpg'}),
 'suit':('suit',{'jacket':'jacket_01.jpg','sshirt':'sshirt_01.jpg','skirt':'skirt_01.jpg'}),
 'officer':('officer',{'offjk':'offjk_02.jpg','offsh':'offsh_02.jpg','offpt':'offpt_02.jpg'}),
 'kbx':('kbx',{}),   # 킥복싱 의상 D(2026-12-17 미도리10 사용자 "킥복싱의상을 기본의상으로 댄스게임포함"): 댄스 옷 outfits/kbx.json을 그대로 씀(같은 몸), 그림은 chars/kay/outfits/kbx_*
 'kal':('kal',{}),   # 승무원 유니폼(2026-12-17 미도리8 사용자 "스튜어디스 복을 기본으로"): 그림은 kal_01 바탕, 색 3가지는 Room1009·카지노가 불러올 때 무작위로 바꿈(MDRKAL)
 'brasuit':('brasuit',{'bsbra':'brasuit_bra_02.jpg','bspants':'brasuit_pants.jpg','heels':'kal_heels_black.jpg'})}   # 2026-12-20 캐미솔+슬림 정장 바지(케이와 같음). 이 스크립트로 다시 만들면 brasuit에만 넣은 손질(face0 등)이 빠지니 옷 조각만 바꿀 것   # brasuit_02(더스티 로즈 브라): 2026-12-17 사용자 "기본옷 이걸로"(사진)
import sys
ONLY=sys.argv[1:]   # 인자로 옷 이름을 주면 그것만 만듦(예: kal)
for name,(sh,tex) in FITS.items():
  if ONLY and name not in ONLY:continue
  M=json.load(open(D+'midori_game.json'));O=json.load(open(D+(f'outfits/{sh}.json' if sh=='kbx' else f'outfits/r_{sh}.json')))
  body=next(m for m in M['meshes'] if m['name']=='body');F=body['idx'];hid=set()
  H=O['hide']
  for s,n in zip(H[0::2],H[1::2]):hid.update(range(s,s+n))
  body['idx']=[v for f in range(len(F)//3) if f not in hid for v in F[3*f:3*f+3]]
  if 'n' in body:pass
  for m in O['meshes']:
    m=dict(m);m['tex']=('../kay/outfits/'+m['tex']) if sh=='kbx' else '../../room1009/outfits/'+tex.get(m['name'],m.get('tex'));M['meshes'].append(m)
  json.dump(M,open(D+f'{name}_game.json','w'),separators=(',',':'));print(name,len(body['idx'])//3,'body tris')
