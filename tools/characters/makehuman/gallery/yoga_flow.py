# 요가 흐름 영상용 장면 만들기 (2026-12-04 사용자: 요가 12초): yoga_poses.py가 만든 자세 사이를 뼈 방향·골반 회전으로 보간한다.
# python3 yoga_poses.py 폴더 → python3 yoga_flow.py 폴더 모델.json [fps=30] → 폴더/flow.json (찍기: reel2와 같다. VW=720 VH=1280 EXTRA=yoga.js MHDIR=.. MODEL=hero_game.json python3 run.py 폴더/flow.json 폴더/f)
import json, math, sys
import numpy as np
S = sys.argv[1]; M = json.load(open(sys.argv[2])); FPS = int(sys.argv[3]) if len(sys.argv) > 3 else 30
P = json.load(open(S + '/yoga.json')); names = json.load(open(S + '/yoga_names.json'))
REST = {}
for b in M['bones']:
    v = np.array(b['tail']) - np.array(b['head']); REST[b['name']] = (v / np.linalg.norm(v)).tolist()
FLOW = [(0.0, 10), (1.0, 10), (2.6, 11), (4.4, 12), (6.4, 6), (8.3, 7), (9.8, 6), (12.0, 10)]   # (초, 자세 번호). 끝은 처음과 같아 반복 재생이 이어진다


YAW = {6: 35, 7: 35}   # 넓은 자세는 비스듬히 돌려 폭을 줄이고 더 가까이 찍는다


def Yof(i):
    post = P[i]['o']['post']; return json.loads(post[len('yoga('):post.rindex(',o)')])


def q_of(a):  # [ax,ay,az,deg] → 사원수
    ax = np.array(a[:3], float); ax /= np.linalg.norm(ax); h = math.radians(a[3]) / 2
    return np.array([math.cos(h), *(ax * math.sin(h))])


def a_of(q):
    q = q / np.linalg.norm(q); w = max(-1, min(1, q[0])); ang = 2 * math.acos(w); s = math.sqrt(max(1e-12, 1 - w * w))
    ax = q[1:] / s if s > 1e-6 else np.array([1, 0, 0]); return [*ax.tolist(), math.degrees(ang)]


def slerp(a, b, t):
    d = float(np.dot(a, b))
    if d < 0: b = -b; d = -d
    if d > 0.9995: r = a + (b - a) * t; return r / np.linalg.norm(r)
    th = math.acos(d); return (math.sin((1 - t) * th) * a + math.sin(t * th) * b) / math.sin(th)


IDQ = np.array([1.0, 0, 0, 0])


def blend(A, B, t):
    Y = {}
    for k in set(A) | set(B):
        if k in ('pelvis', 'rot', 'pad'): continue
        a = np.array(A.get(k, REST.get(k, [0, 1, 0])), float); b = np.array(B.get(k, REST.get(k, [0, 1, 0])), float)
        v = a / np.linalg.norm(a) * (1 - t) + b / np.linalg.norm(b) * t; Y[k] = (v / np.linalg.norm(v)).round(4).tolist()
    qa_ = q_of(A['pelvis']) if 'pelvis' in A else IDQ; qb_ = q_of(B['pelvis']) if 'pelvis' in B else IDQ
    Y['pelvis'] = np.round(a_of(slerp(qa_, qb_, t)), 3).tolist()
    ra, rb = A.get('rot', {}), B.get('rot', {}); R = {}
    for k in set(ra) | set(rb):
        R[k] = np.round(a_of(slerp(q_of(ra[k]) if k in ra else IDQ, q_of(rb[k]) if k in rb else IDQ, t)), 3).tolist()
    if R: Y['rot'] = R
    Y['pad'] = 0.004
    return Y


def at(sec):
    for (ta, ia), (tb, ib) in zip(FLOW, FLOW[1:]):
        if ta <= sec <= tb:
            t = (sec - ta) / (tb - ta); t = t * t * (3 - 2 * t) if ia != ib else 0
            return blend(Yof(ia), Yof(ib), t), YAW.get(ia, P[ia]['o']['yaw']) + (YAW.get(ib, P[ib]['o']['yaw']) - YAW.get(ia, P[ia]['o']['yaw'])) * t
    return blend(Yof(FLOW[-1][1]), Yof(FLOW[-1][1]), 0), YAW.get(FLOW[-1][1], P[FLOW[-1][1]]['o']['yaw'])


shots = []
for f in range(int(FLOW[-1][0] * FPS)):
    Y, yaw = at(f / FPS)
    o = {'yaw': round(yaw, 2), 'hl': 'open', 'hr': 'open', 'd': 5.4, 'cy': 1.0, 'post': 'yoga(' + json.dumps(Y) + ',o);o.ty=0.85;o.tz=0'}   # 카메라 높이·바닥선 고정(자세마다 몸 중심으로 맞추면 바닥이 흔들린다)
    shots.append({'P': {'face': {}}, 'mood': 'sunset', 'o': o})
json.dump(shots, open(S + '/flow.json', 'w')); print(len(shots), 'frames @%dfps' % FPS)
