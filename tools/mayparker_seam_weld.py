# 메이 옷(chars/mayparker/outfits/uni_*.json) 이음매 틈 없애기(2026-12-21 룸1009호18, 사용자 "메이 바지 앞 세로 틈 고치기")
# 같은 자리에 겹친 점(그림 자리 uv만 다른 이음매 점)이 뼈 무게가 서로 달라, 다리를 움직이면 이음매가 벌어져 뒤가 보였다(바지 앞 허벅지 세로 틈).
# 같은 자리 점들의 뼈 무게를 합쳐 평균 낸 뒤 큰 4개로 다시 나눠 똑같이 맞춘다. 자리·uv·면은 그대로. 다시 돌려도 결과 같음.
#   python3 tools/mayparker_seam_weld.py [파일…]   (없으면 uni_*.json 전부)
import json, sys, glob
import numpy as np
fs = sys.argv[1:] or sorted(glob.glob('chars/mayparker/outfits/uni_*.json'))
for fn in fs:
    O = json.load(open(fn)); tot = 0
    for m in O['meshes']:
        if 'skinWeight' not in m: continue
        P = np.round(np.array(m['pos'], float).reshape(-1, 3), 4); I = np.array(m['skinIndex']).reshape(-1, 4); W = np.array(m['skinWeight'], float).reshape(-1, 4)
        _, inv, cnt = np.unique(P, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel()
        for g in np.where(cnt > 1)[0]:
            vs = np.where(inv == g)[0]; acc = {}
            for v in vs:
                for k in range(4): acc[int(I[v, k])] = acc.get(int(I[v, k]), 0) + W[v, k]
            top = sorted(acc.items(), key=lambda x: -x[1])[:4]
            while len(top) < 4: top.append((0, 0.0))
            s = sum(w for _, w in top) or 1
            ni = [b for b, _ in top]; nw = [round(w / s, 4) for _, w in top]
            for v in vs:
                if list(I[v]) != ni or np.abs(W[v] - nw).max() > 1e-4: tot += 1
                I[v] = ni; W[v] = nw
        m['skinIndex'] = I.ravel().tolist(); m['skinWeight'] = [float(x) for x in W.ravel()]
    json.dump(O, open(fn, 'w'), separators=(',', ':'))
    print(fn, '맞춘 점', tot)
