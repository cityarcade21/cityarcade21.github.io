# 운전석 치마를 게임 모델에 '<이름>_seat' 조각으로 넣는다(2026-12-11 공주5). 게임(index.html kayInst)은 걷는 베스는 _seat 조각을 빼고, 운전석 베스는 원래 조각 대신 _seat 조각을 그린다
# python3 add_seat_mesh.py <hero_game.json> <seat_skirt.py 출력.json> [조각 이름=gown]
import json,sys
H,S=sys.argv[1],sys.argv[2];nm=sys.argv[3] if len(sys.argv)>3 else 'gown'
M=json.load(open(H));Q=json.load(open(S))
g=dict(next(m for m in Q['meshes'] if m['name']==nm));g['name']=nm+'_seat'
M['meshes']=[m for m in M['meshes'] if m['name']!=g['name']]+[g]
json.dump(M,open(H,'w'),separators=(',',':'));print('added',g['name'],len(g['pos']))
