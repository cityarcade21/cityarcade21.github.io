# 정수리 머리를 둥글게 살리기 (2026-12-04 사용자 요청. 예전 모자에 눌려 위가 평평했다: 머리카락이 살 위로 0.1~0.15밖에 안 떴다)
# python3 crown.py 입력.json 출력.json   (환경 변수 CROWN)
# 머리 가운데(c)에서 머리카락 점 쪽 방향으로 밀어 올린다. 위를 향한 정도(u_y)가 클수록 많이: 정수리는 위로, 뒤통수 위는 뒤·위로,
# 옆은 거의 그대로(옆 폭은 앞서 줄인 상태 유지)
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
CROWN = float(os.environ.get('CROWN', '0.15'))  # 정수리에서 올리는 높이(0.1m 단위)
M = json.load(open(SRC)); H = next(m for m in M['meshes'] if m['name'] == 'hair')
hp = np.array(H['pos'], float); c = np.array([0, 7.6, 0.25])
v = hp - c; u = v / np.linalg.norm(v, axis=1)[:, None]
w = np.clip(u[:, 1], 0, 1) ** 1.6
w *= np.clip((hp[:, 1] - 7.5) / 0.4, 0, 1)  # 귀 높이 아래는 건드리지 않는다
t = np.clip((hp[:, 2] - 0.55) / 0.55, 0, 1); w *= 1 - t * t * (3 - 2 * t)  # 앞머리 선(이마 쪽)은 덜 올린다: 올리면 머리 선과 이마 사이가 떠서 살이 보인다
hp += u * (CROWN * w)[:, None]
H['pos'] = hp.tolist(); H.pop('n', None)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('crown', CROWN)
