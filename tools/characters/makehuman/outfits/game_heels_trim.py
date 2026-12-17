# 게임 옷 하이힐: 발목 위로 올라온 얇은 윗단(Room1009 몸 속에 묻혀 있던 부분)을 잘라 낸다(2026-12-08 K 의상 16).
# 까닭: 게임 몸 발목은 점이 적어 윗단이 살 밖으로 뾰족하게 비어져 나왔다(무게를 바꿔도 그대로).
# python3 game_heels_trim.py chars/kay/hero_game.json 옷.json [발목 관절 위 높이 0.2]
import json, sys, numpy as np
H = json.load(open(sys.argv[1])); p = sys.argv[2]; O = json.load(open(p)); dy = float(sys.argv[3]) if len(sys.argv) > 3 else 0.2
fy = next(b for b in H['bones'] if b['name'] == 'foot_l')['head'][1]
m = next(x for x in O['meshes'] if x['name'] == 'heels'); P = np.array(m['pos'], float).reshape(-1, 3); I = np.array(m['idx']).reshape(-1, 3)
keep = (P[I, 1].max(1) <= fy + dy); m['idx'] = I[keep].ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':')); print('heels 삼각형', len(I), '→', int(keep.sum()))
