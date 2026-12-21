# 귓불 자리 재기(2026-12-16 메이파커): python3 mayparker/lobe.py <king.json> → "[x, y, z]" (earrings.py HOOP_LOBE에 넣음)
# 눈과 입 사이 아래쪽 높이에서 머리 옆면 가장 바깥 점을 귓불로 본다
import json, sys, numpy as np
M = json.load(open(sys.argv[1])); m = [x for x in M['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); E = np.array([p for x in M['meshes'] if x['name'] == 'eyes' for p in x['pos']])
ey = E[:, 1].mean(); B = {b['name']: np.array(b['head']) for b in M['bones']}
chin = ey - 1.05 * (ey - B['neck_01'][1]) * 0.55
ly = ey - 0.42 * (ey - chin)
k = (np.abs(P[:, 1] - ly) < 0.04) & (P[:, 0] > 0) & (np.abs(P[:, 2] - E[:, 2].mean()) < 1.3)
q = P[k]; q = q[q[:, 0] > np.percentile(q[:, 0], 97)]
print(json.dumps([round(float(q[:, 0].mean()), 3), round(float(ly), 3), round(float(q[:, 2].mean()), 3)]))
