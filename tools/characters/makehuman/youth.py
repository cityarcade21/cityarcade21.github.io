# 얼굴을 더 앳되게(2026-12-06 사용자 요청, 20대 초중반 성인 범위 안): python3 youth.py 입력.json 출력.json   (환경 변수 S=세기 0~1.5, 항목별 EYE NOSE LOW JAW CHEEK CHIN)
# 자리(공간)에 따라 부드럽게 옮기는 변형이라 얼굴 살·눈알·속눈썹·눈썹·이·혀·머리카락에 같은 식을 적용한다(서로 어긋나지 않게).
# ① 눈 조금 크게(눈 가운데 기준) ② 코 작고 짧게 ③ 코 밑~턱 길이 줄임(아래 얼굴 짧게) ④ 턱 옆 폭(JAW 음수면 조금 넓게=둥근 얼굴) ⑤ 볼 통통하게 ⑥ 턱 끝 둥글게(덜 나오게)
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
S = float(os.environ.get('S', '1')); E = lambda k, d: float(os.environ.get(k, d)) * S
EYE, NOSE, LOW, JAW, CHEEK, CHIN = E('EYE', 0.07), E('NOSE', 0.05), E('LOW', 0.10), E('JAW', -0.02), E('CHEEK', 0.04), E('CHIN', 0.03)
M = json.load(open(SRC)); g = lambda n: next(m for m in M['meshes'] if m['name'] == n)
EP = np.array(g('eyes')['pos'], float)
EC = [(EP[s].min(0) + EP[s].max(0)) / 2 for s in (EP[:, 0] > 0, EP[:, 0] < 0)]
ey = EC[0][1]                                   # 눈 높이(7.55)
B = np.array(g('body')['pos'], float)
c = B[(np.abs(B[:, 0]) < 0.05) & (B[:, 1] > ey - 0.6) & (B[:, 1] < ey)]; NT = c[np.argmax(c[:, 2])]   # 코끝
YN, YC = NT[1] + 0.05, ey - 0.95                # 코 밑 기준 높이, 턱 끝 높이
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
gs = lambda d, r: np.exp(-(d / r) ** 2)


def eye_w(P):   # 눈마다 (가운데, 무게)
    out = []
    for c in EC:
        side = np.sign(c[0]) * P[:, 0] > 0; d = np.linalg.norm(P - c, axis=1)
        out.append((c, side * (1 - ss(0.2, 0.32, d))))
    return out


def field(P, iseye=False):
    Q = P.copy(); x, y, z = P[:, 0], P[:, 1], P[:, 2]
    head = ss(5.9, 6.3, y)                       # 목 아래로는 안 건드림
    front = ss(0.1, 0.8, z)                      # 얼굴 앞쪽만(뒤통수·목 뒤 그대로)
    # ③ 아래 얼굴 짧게: 코 밑(YN)에서 턱까지 세로로 줄이고, 턱 아래는 같은 양만큼 올렸다가 목으로 가며 사라짐
    dy = np.where(y < YN, (YN - np.maximum(y, YC)) * LOW, 0) * front * ss(YC - 0.75, YC - 0.1, y)
    Q[:, 1] += dy * head
    # ④ 턱 옆 폭: 입 높이 아래에서 가장 크고 광대 높이에서 0
    wj = (1 - ss(YN - 0.35, YN + 0.15, y)) * ss(YC - 0.5, YC, y) * front
    Q[:, 0] -= x * JAW * wj * head
    # ⑥ 턱 끝 둥글게: 턱 앞 끝을 조금 뒤로
    dc = np.sqrt((x / 0.45) ** 2 + ((y - YC - 0.1) / 0.3) ** 2 + ((z - 1.3) / 0.4) ** 2)
    Q[:, 2] -= CHIN * np.exp(-dc ** 2)
    # ⑤ 볼: 광대 아래 볼을 바깥·앞으로
    for sx in (1, -1):
        d = np.linalg.norm((P - np.array([sx * 0.55, YN - 0.2, 1.0])) / np.array([0.55, 0.5, 0.6]), axis=1); w = np.exp(-d ** 2)
        Q[:, 0] += sx * CHEEK * 0.5 * w; Q[:, 2] += CHEEK * w
    # ② 코: 코끝 둘레를 뒤로·위로, 콧방울 폭 조금 좁게
    dn = np.linalg.norm((P - NT) / np.array([0.4, 0.45, 0.5]), axis=1); wn = np.exp(-dn ** 2)
    Q[:, 2] -= NOSE * wn; Q[:, 1] += NOSE * 0.5 * wn
    # ① 눈 크게
    for c, w in eye_w(P):
        if iseye: w = (np.sign(c[0]) * P[:, 0] > 0).astype(float)   # 눈알은 통째로(eyesize.py와 같은 방식)
        Q += (P - c) * (EYE * w)[:, None]
    return Q


for m in M['meshes']:
    P = np.array(m['pos'], float)
    if P[:, 1].max() < 6.2: continue
    if m['name'] in ('earrings', 'tee'): continue
    Q = field(P, m['name'] == 'eyes')
    m['pos'] = np.round(Q, 4).tolist()
    for k, mo in (m.get('morph') or {}).items():   # 눈 둘레 표정(감기 등)도 눈 크기만큼 키워 끝까지 감기게
        if not k.startswith('eye-'): continue
        i = np.array(mo['i']); d = np.array(mo['d'], float).reshape(-1, 3); w = sum(w for _, w in eye_w(P))[i]
        mo['d'] = np.round(d * (1 + EYE * w)[:, None], 4).flatten().tolist()
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('youth S', S, 'nose tip', NT.round(3), 'YN', round(YN, 2), 'YC', round(YC, 2))
