# 게임 옷 옆트임 꼭대기를 V 모양으로(2026-12-07 롱드레스, 어려운 일 8)
# 까닭: 트임 꼭대기가 "좁은 꼭지(1칸) + 그 아래 갑자기 넓어지는 네모(5칸)"라, 앉으면 옆에서 드러난 다리 살 끝이 계단·뾰족한 이빨처럼 보였다.
# 고침: 네모 윗모서리 두 곳을 삼각형으로 메워 꼭지(맨 윗줄)에서 셋째 줄 아래(넷째 줄)까지 곧게 벌어지는 V로 만든다. 메운 곳은 다리 옆과 붙어 있어 천을 PUSH만큼 바깥(x)으로 민다.
# python3 game_slit_v.py 옷.json 메시이름   (환경 PUSH=0.07 RAD=0.7)
import json, sys, os, numpy as np
from collections import Counter
p, name = sys.argv[1], sys.argv[2]; PUSH = float(os.environ.get('PUSH', 0.07))
O = json.load(open(p)); m = next(x for x in O['meshes'] if x['name'] == name); nested = isinstance(m['pos'][0], list)
P = np.array(m['pos'], float).reshape(-1, 3); F = np.array(m['idx']).reshape(-1, 3).tolist()
E = Counter()
for f in F:
    for a, c in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])): E[(min(a, c), max(a, c))] += 1
bv = np.array(sorted({v for e, c in E.items() if c == 1 for v in e})); hem = P[:, 1].min()
moved = set(); half = set()
for sg in (1, -1):
    s = bv[(P[bv, 0] * sg > 1.0) & (P[bv, 1] < 0) & (P[bv, 1] > hem + 0.2)]
    ys = sorted(set(P[s, 1].round(2)), reverse=True); rows = [sorted(s[abs(P[s, 1] - y) < 0.02], key=lambda v: -P[v, 2]) for y in ys[:5]]
    assert len(rows[0]) >= 2 and len(rows[1]) >= 4 and len(rows[2]) == 2 and len(rows[3]) == 2, [len(r) for r in rows]
    top = rows[0]; r1 = rows[1]; d1, d2 = rows[2]; e1, e2 = rows[3]
    gap = int(np.argmax([P[r1[i], 2] - P[r1[i + 1], 2] for i in range(len(r1) - 1)]))   # 꼭지 밑(가장 넓은 틈) 앞뒤로 나눔
    fr, bk = r1[:gap + 1], r1[gap + 1:]            # 앞쪽: [모서리 … 꼭지 밑], 뒤쪽: [꼭지 밑 … 모서리]
    tris = [(top[i + 1], top[i], fr[-1]) for i in range(len(top) - 2)]   # 꼭지가 2칸이면(오른쪽) 앞 칸을 메워 1칸으로(왼쪽과 같게)
    tris += [(fr[i + 1], fr[i], d1) for i in range(len(fr) - 1)] + [(fr[-1], d1, e1)]
    tris += [(bk[i], bk[i + 1], d2) for i in range(len(bk) - 1)] + [(bk[0], d2, e2)]
    for t in tris:
        n = np.cross(P[t[1]] - P[t[0]], P[t[2]] - P[t[0]]); F.append(list(t) if n[0] * sg > 0 else [t[0], t[2], t[1]])
    moved |= set(r1) | set(top) | {d1, d2, e1, e2}; half |= set(rows[4])
    print('옆', '+x' if sg > 0 else '-x', '메운 삼각형', len(tris))
# 메운 곳 둘레 천(꼭지~다섯째 줄 가장자리 점)은 PUSH만큼, 거기서 RAD 안의 점은 거리에 따라 서서히 바깥(x)으로 민다
P0 = P.copy(); mv = P0[sorted(moved | half)]; RAD = float(os.environ.get('RAD', 0.7))
for v in range(len(P)):
    t = max(0.0, 1 - np.linalg.norm(P0[v] - mv, axis=1).min() / RAD); P[v, 0] += np.sign(P0[v, 0]) * PUSH * t * t * (3 - 2 * t)
m['pos'] = P.round(4).tolist() if nested else P.round(4).ravel().tolist(); m['idx'] = [int(i) for f in F for i in f]
json.dump(O, open(p, 'w'), separators=(',', ':')); print(name, '옆트임 V, 삼각형', len(F))
