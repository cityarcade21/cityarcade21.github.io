# 기본 표정을 얼굴 모양에 구워 넣는다(make_base_p.sh의 FHOOK으로 f.json에 바로 적용)
# EXPR='{"mouth-corner-puller":0.5,"eye-left-slit":0.15,...}' python3 expr_bake.py <f.json>
import json, os, sys
import numpy as np
E = json.loads(os.environ.get('EXPR') or '{}'); F = sys.argv[1]
if E:
    M = json.load(open(F))
    for m in M['meshes']:
        mo = m.get('morph') or {}; P = np.array(m['pos'], float); shp = P.shape; P = P.reshape(-1, 3)
        for k, w in E.items():
            if k in mo: P[np.array(mo[k]['i'])] += w * np.array(mo[k]['d'], float).reshape(-1, 3)
        m['pos'] = np.round(P.reshape(shp), 4).tolist()
    json.dump(M, open(F, 'w'), separators=(',', ':')); print('expr', E)
