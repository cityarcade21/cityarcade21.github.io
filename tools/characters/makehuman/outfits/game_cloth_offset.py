# 게임 모델 옷 조각을 법선(n) 방향으로 OFF(0.1m 단위)만큼 띄움(얇은 끈·가장자리로 살이 비집고 나오지 않게, 2026-12-13 세리나 회색 비키니)
# python3 game_cloth_offset.py <게임 모델.json> <조각> [OFF=0.03]   먼저 game_weld_normals.py로 n을 넣어 둘 것
import json,sys,numpy as np
src,name=sys.argv[1:3];OFF=float(sys.argv[3]) if len(sys.argv)>3 else 0.03
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0]
P=np.array(m['pos'],float);N=np.array(m['n'],float).reshape(-1,3)
m['pos']=np.round(P+N*OFF,4).tolist();json.dump(M,open(src,'w'),separators=(',',':'));print('띄움',OFF)
