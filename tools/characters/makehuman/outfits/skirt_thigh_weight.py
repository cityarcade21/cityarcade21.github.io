# 치마 아래쪽을 허벅지 뼈에 붙이기(2026-12-08 K 의상 15 타이트 승무원 치마: 무릎 굽힌 자세에서 밑단이 골반 뼈에 남아 허벅지가 뚫고 나옴).
# python3 skirt_thigh_weight.py base.json 옷.json 출력.json 조각이름 [Y0 위끝 0.3] [L 내려가며 섞이는 길이 2.2]
# 원래 무게와 (좌우 허벅지 + 골반) 무게를 높이에 따라 부드럽게 섞는다(경계에서 갑자기 바꾸면 Room1009 자세에서 옆이 꺾임)
import json, sys, numpy as np
base, inp, out, mn = sys.argv[1:5]; Y0 = float(sys.argv[5]) if len(sys.argv) > 5 else 0.3; L = float(sys.argv[6]) if len(sys.argv) > 6 else 2.2
nm = [b['name'] for b in json.load(open(base))['bones']]; bi = {n: i for i, n in enumerate(nm)}; NB = len(nm)
O = json.load(open(inp)); m = [m for m in O['meshes'] if m['name'] == mn][0]
P = np.array(m['pos']).reshape(-1, 3); n = len(P)
si = np.array(m['skinIndex']).reshape(n, -1); sw = np.array(m['skinWeight']).reshape(n, -1)
W = np.zeros((n, NB)); np.add.at(W, (np.repeat(np.arange(n), si.shape[1]), si.ravel()), sw.ravel())
t = np.clip((Y0 - P[:, 1]) / L, 0, 1); t = 0.92 * t * t * (3 - 2 * t)   # smoothstep
sl = 1 / (1 + np.exp(-P[:, 0] / 0.25))
Wn = np.zeros_like(W); Wn[:, bi['thigh_l']] = sl; Wn[:, bi['thigh_r']] = 1 - sl
W = (1 - t)[:, None] * W + t[:, None] * Wn
idx = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, idx, 1); w /= w.sum(1, keepdims=True)
m['skinIndex'] = idx.ravel().tolist(); m['skinWeight'] = np.round(w, 4).ravel().tolist()
json.dump(O, open(out, 'w'), separators=(',', ':')); print('reweighted', (t > 0).sum(), 'of', n)
