# 다문 입술 사이로 이가 흰 줄로 비치는 것 고치기 (2026-12-05, 사용자 선택 "입술 사이로 이가 비치는 것 고치기")
# python3 mouthclose.py 입력.json 출력.json   (finish.sh까지 끝난 모델에)
# 까닭: 기본 모양에서 입술이 살짝 벌어져 있어 그 틈으로 이가 보였다(이를 옮기는 것은 소용없었다: 틈 높이에 윗니가 있다).
# 방법: 표정 변형 mouth-open을 K(-0.09)만큼 기본 모양에 구워 넣어 입술을 맞닿게 한다(살·이·혀 모두). -0.16부터는 아랫입술이 윗입술을 덮는다
import json, os, sys
import numpy as np
K = float(os.environ.get('K', -0.09))
M = json.load(open(sys.argv[1])); n = 0
for m in M['meshes']:
    mo = (m.get('morph') or {}).get('mouth-open')
    if not mo: continue
    P = np.array(m['pos']); P[np.array(mo['i'])] += K * np.array(mo['d']).reshape(-1, 3); m['pos'] = P.tolist(); n += len(mo['i'])
json.dump(M, open(sys.argv[2], 'w')); print('mouthclose: K', K, 'moved', n)
