# 머리 섞기: python3 hairmix.py <모델.json>  (rig·scale 뒤, gear 앞에서 실행. 그 자리에서 고침)
# 설정의 둘째 머리 부품(name 'hair2')에서 앞머리(MIX=bangs)나 얼굴 옆 가닥(MIX=sides)만 남긴다. TAIL=1.6이면 포니테일 꼬리를 1.6배 길게.
import sys, json, os, numpy as np
d = json.load(open(sys.argv[1])); MIX = os.environ.get('MIX', ''); TAIL = float(os.environ.get('TAIL', 1))
out = []
for m in d['meshes']:
    if m['name'] == 'hair2':
        P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3); x, y, z = P.T
        keep = np.zeros(len(P), bool)
        if 'bangs' in MIX: keep |= (z > 0.62) & (y > 8.5)
        if 'sides' in MIX: keep |= (z > 0.25) & (np.abs(x) > 0.5) & (y > 6.3)
        t = I[keep[I].all(1)]
        if not len(t): continue
        m['idx'] = t.ravel().tolist()
    if m['name'] == 'hair' and TAIL != 1:
        P = np.array(m['pos']); k = (P[:, 2] < -0.35) & (P[:, 1] < 8.6)      # 묶은 곳 아래 꼬리만
        s = np.clip((8.6 - P[:, 1]) / 0.5, 0, 1) * k
        P[:, 1] = 8.6 + (P[:, 1] - 8.6) * (1 + (TAIL - 1) * s); m['pos'] = P.round(4).tolist()
    out.append(m)
d['meshes'] = out; json.dump(d, open(sys.argv[1], 'w')); print('hairmix', MIX, TAIL)
