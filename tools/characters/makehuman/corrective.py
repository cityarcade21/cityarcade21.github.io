# 주먹 쥘 때만 켜지는 모양 보정(모프) 두 가지 (2026-12-04, 주먹 다듬기 방법 3번)
#  knuckle: 손가락 뿌리 마디 네 개를 손등 쪽으로 볼록하게(주먹 쥔 손등의 도드라진 마디뼈). 웨이트를 매끄럽게 하면서 뭉툭해진 것을 되살림
#  webfill: 엄지와 검지 사이 오목한 곳을 바깥으로 채움
# fight.js의 fist()가 P.kn(기본 1), P.wf(기본 1)만큼 켠다. reweight.py 다음, palmfill.py와 같은 단계에서 한 번만 돌린다.
# python3 corrective.py 모델.json   환경 변수: KN_A=0.1(마디 1cm) KN_R=0.16  WF_A=0.2  WF_R=0.28. 2026-12-04 비교: 효과는 작음(마디는 손가락과 같이 돌아가 위가 아니라 앞으로 나옴), 흠은 없음
import json, os, sys
import numpy as np

KA = float(os.environ.get('KN_A', 0.1)); KR = float(os.environ.get('KN_R', 0.16))
WA = float(os.environ.get('WF_A', 0.2)); WR = float(os.environ.get('WF_R', 0.28))
p = sys.argv[1]; M = json.load(open(p)); B = {b['name']: np.array(b['head']) for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]; X = np.array(body['pos'])


def add(name, items):
    idx, dd = [], []
    for i, d in items: idx.append(int(i)); dd += [float(round(x, 5)) for x in d]
    body['morph'][name] = {'i': idx, 'd': dd}; print(name, len(idx), 'verts')


kn, wf = {}, {}
for s, sgn in (('l', -1), ('r', 1)):
    h, I, K = B['hand_' + s], B['index_01_' + s], B['pinky_01_' + s]
    palm = np.cross(I - h, K - h) * sgn; palm /= np.linalg.norm(palm); dors = -palm      # 손바닥 바깥 / 손등 쪽
    for f in ('index', 'middle', 'ring', 'pinky'):
        J = B[f + '_01_' + s]; c = J + dors * 0.12                                     # 마디 위 피부 근처
        d = np.linalg.norm(X - c, axis=1); sel = np.where((d < KR) & ((X - J) @ dors > 0))[0]
        for i in sel:
            w = 0.5 + 0.5 * np.cos(np.pi * d[i] / KR); kn[i] = kn.get(i, 0) + dors * KA * w
    # 엄지와 검지 사이: 엄지 둘째 마디와 검지 뿌리 사이, 손 중심에서 바깥(엄지 쪽) 방향으로
    T2 = B['thumb_02_' + s]; c = (T2 + I) / 2; ctr = (h + (I + K) / 2) / 2
    out = c - ctr; out -= palm * (out @ palm); out /= np.linalg.norm(out)
    d = np.linalg.norm(X - c, axis=1); sel = np.where(d < WR)[0]
    for i in sel:
        w = 0.5 + 0.5 * np.cos(np.pi * d[i] / WR); wf[i] = wf.get(i, 0) + out * WA * w
add('knuckle', kn.items()); add('webfill', wf.items())
json.dump(M, open(p, 'w'), separators=(',', ':'))
