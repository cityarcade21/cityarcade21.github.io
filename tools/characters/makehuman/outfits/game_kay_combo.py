# 케이 옷(chars/kay/outfits/<옷>.json)에 game_relax·game_cloth_hug 같은 게임 모델 도구를 쓰려고, 뼈(hero_game.json)+Room1009 몸(base.json, body)+옷 조각을 한 파일로 묶거나(pack) 되돌려 넣음(unpack)
# python3 game_kay_combo.py pack <옷> <임시.json>  →  도구들(조각 이름 그대로)  →  python3 game_kay_combo.py unpack <옷> <임시.json> <조각,조각>   (2026-12-13 세리나비키니3, 저장소 맨 위에서 실행)
import json,sys
mode,shape,tmp=sys.argv[1:4];op='chars/kay/outfits/%s.json'%shape;O=json.load(open(op))
if mode=='pack':
  H=json.load(open('chars/kay/hero_game.json'));B=json.load(open('room1009/outfits/base.json'));hb=[b['name'] for b in H['bones']]
  re=[hb.index(b['name'].replace('lowertwist1_','lowerarm_').replace('lowertwist2_','lowerarm_').replace('lowertwist3_','lowerarm_')) for b in B['bones']]
  bm=next(m for m in B['meshes'] if m['name']=='body');body={'name':'body','pos':bm['pos'],'idx':bm['idx'],'skinIndex':[re[i] for i in bm['skinIndex']],'skinWeight':bm['skinWeight']}
  json.dump({'bones':H['bones'],'meshes':[body]+[m for m in O['meshes'] if m['name'] not in('skin','heels')]},open(tmp,'w'),separators=(',',':'))
else:
  T=json.load(open(tmp));names=sys.argv[4].split(',')
  for m in O['meshes']:
    if m['name'] in names:
      t=next(x for x in T['meshes'] if x['name']==m['name'])
      for k in('pos','idx','skinIndex','skinWeight','n'):
        if k in t:m[k]=t[k]
        else:m.pop(k,None)
  json.dump(O,open(op,'w'),separators=(',',':'))
print(mode,shape)
