# 사각턱만 깎기(2026-12-16 메이파커, 사용자 "기존 얼굴에서 사각턱만 깎은 얼굴로"): JAW=<0~0.5> python3 mayparker/jaw.py <모델.json> <출력.json>
# 머리뼈에 붙은 몸 점 중 입 높이 아래·얼굴 옆(턱 모서리) 둘레만 가운데 쪽으로 당긴다. 눈·코·입·턱끝 가운데는 그대로. 크기 줄이기(scale.py) 뒤 단위(약 10cm)
import json, os, sys, numpy as np
S = float(os.environ.get('JAW', '0.25'))
M = json.load(open(sys.argv[1])); names = [b['name'] for b in M['bones']]; hi = names.index('head')
E = np.array([p for m in M['meshes'] if m['name'] == 'eyes' for p in m['pos']]); ey = E[:, 1].mean(); ez = E[:, 2].mean()
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
for m in M['meshes']:
    if m['name'] not in ('body', 'teeth', 'tongue'): continue
    P = np.array(m['pos'], float); si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight'], float).reshape(-1, 4)
    wh = (sw * (si == hi)).sum(1)
    if m['name'] == 'body':
        k = (wh > .5) & (np.abs(P[:, 0]) < 0.15) & (P[:, 2] > ez - 0.6); chin = P[k, 1].min()
        X0 = 0.22   # 이보다 안쪽(턱끝 가운데)은 그대로
    u = np.abs(P[:, 0]); y = P[:, 1]
    w = sm((ey - 0.45 - y) / 0.45) * sm((y - chin + 0.25) / 0.25) * sm((u - X0) / 0.3) * sm((P[:, 2] - (ez - 1.5)) / 0.4) * np.clip(wh * 1.2, 0, 1)
    P[:, 0] = np.sign(P[:, 0]) * (u - S * w * (u - X0))
    m['pos'] = P.round(5).tolist()
json.dump(M, open(sys.argv[2], 'w')); print('jaw', S, 'eyeY %.2f chin %.2f' % (ey, chin))
