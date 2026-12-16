# 머리카락 좌우 대칭(5:5 가르마, 2026-12-16 존윅풍 새 인물): python3 hair_mirror.py <in king.json> <out> <쪽 +1|-1> [조각 이름=hair]
# SWEEP=k,ytop,ybot,z0 로 앞머리를 양옆으로 넘긴다. CUT=y,z,x 환경 변수로 이마를 덮는 앞머리를 잘라 낼 수 있다. 한쪽 절반(x*쪽 >= 0)의 삼각형만 남기고 거울로 복사해 반대쪽을 만든다. 뼈 무게는 _l/_r을 바꿔 붙인다.
import json, sys
m = json.load(open(sys.argv[1])); sd = float(sys.argv[3]); nm = sys.argv[4] if len(sys.argv) > 4 else 'hair'
B = [b['name'] for b in m['bones']]; ix = {n: i for i, n in enumerate(B)}
sw = lambda n: n[:-2] + ('_r' if n.endswith('_l') else '_l') if n[-2:] in ('_l', '_r') else n
SW = [ix.get(sw(n), i) for i, n in enumerate(B)]
h = [x for x in m['meshes'] if x['name'] == nm][0]
P = h['pos']; flat = not isinstance(P[0], list)
P = [P[i:i + 3] for i in range(0, len(P), 3)] if flat else P
UV = h['uv']; uflat = not isinstance(UV[0], list); UV = [UV[i:i + 2] for i in range(0, len(UV), 2)] if uflat else UV
I = h['idx']; T = [I[i:i + 3] for i in range(0, len(I), 3)]
SI = [h['skinIndex'][i:i + 4] for i in range(0, len(h['skinIndex']), 4)]; SWt = [h['skinWeight'][i:i + 4] for i in range(0, len(h['skinWeight']), 4)]
import os
cut = [float(v) for v in os.environ['CUT'].split(',')] if os.environ.get('CUT') else None   # SWEEP=k,ytop,ybot,z0 로 앞머리를 양옆으로 넘긴다. CUT=y,z,x: 이마 앞 앞머리 자르기(무게중심 y<값, z>값, |x|<값)
cen = lambda t, k: sum(P[v][k] for v in t) / 3
keep = [t for t in T if cen(t, 0) * sd >= 0 and not (cut and cen(t, 1) < cut[0] and cen(t, 2) > cut[1] and abs(cen(t, 0)) < cut[2])]
used = sorted({v for t in keep for v in t}); n = len(used); mp = {v: i for i, v in enumerate(used)}
nP = [P[v] for v in used] + [[-P[v][0], P[v][1], P[v][2]] for v in used]
nUV = [UV[v] for v in used] * 2
nSI = [SI[v] for v in used] + [[SW[b] for b in SI[v]] for v in used]; nSW = [SWt[v] for v in used] * 2
nT = [[mp[a], mp[b], mp[c]] for a, b, c in keep] + [[mp[a] + n, mp[c] + n, mp[b] + n] for a, b, c in keep]
sweep = [float(v) for v in os.environ['SWEEP'].split(',')] if os.environ.get('SWEEP') else None   # SWEEP=k,ytop,ybot,z0: 앞머리를 가르마에서 양옆으로 넘김
if sweep:
    k_, yt_, yb_, z0_ = sweep
    for p in nP:
        a_ = min(max((yt_ - p[1]) / (yt_ - yb_), 0), 1) * min(max((p[2] - z0_) / 0.3, 0), 1) * min(max((0.85 - abs(p[0])) / 0.3, 0), 1)   # 이마 앞 가운데 앞머리만
        if a_ > 0:
            sx = 1 if p[0] >= 0 else -1; dx = k_ * a_ ** 0.7
            p[0] += sx * dx; p[2] -= 0.45 * dx
h['pos'] = [c for p in nP for c in p] if flat else nP
h['uv'] = [c for p in nUV for c in p] if uflat else nUV
h['idx'] = [v for t in nT for v in t]; h['skinIndex'] = [v for s in nSI for v in s]; h['skinWeight'] = [v for s in nSW for v in s]
json.dump(m, open(sys.argv[2], 'w')); print('hair', len(T), '->', len(nT))
