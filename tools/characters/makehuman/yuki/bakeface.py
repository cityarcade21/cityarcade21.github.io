# 표정을 기본 모양에 구워 넣기 (2026-12-05): 게임용 모델은 표정 자료를 빼므로, 사용자가 고른 표정 "나"(HANDOFF_YUKI.md 25차)를 먼저 모양에 굳힌다
# python3 bakeface.py 입력.json 출력.json   (FACE='{"이름":세기,...}'로 다른 표정)
import json, os, sys
import numpy as np
F = json.loads(os.environ.get('FACE', '{"mouth-corner-puller":0.22,"eyebrows-left-inner-up":0.7,"eyebrows-right-inner-up":0.7,"eye-left-slit":0.22,"eye-right-slit":0.22}'))
M = json.load(open(sys.argv[1])); n = 0
for m in M['meshes']:
    mo = m.get('morph') or {}; P = np.array(m['pos'])
    for k, w in F.items():
        if k in mo: P[np.array(mo[k]['i'])] += w * np.array(mo[k]['d']).reshape(-1, 3); n += len(mo[k]['i'])
    m['pos'] = P.tolist()
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':')); print('bakeface: moved', n)
