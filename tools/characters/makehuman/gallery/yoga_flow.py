# 요가 흐름 영상용 장면 만들기 (2026-12-04 사용자: 요가 12초): yoga_poses.py가 만든 자세 사이를 뼈 방향·골반 회전으로 보간한다.
# python3 yoga_poses.py 폴더 → python3 yoga_flow.py 폴더 모델.json [fps=30] → 폴더/flow.json (찍기: reel2와 같다. VW=720 VH=1280 EXTRA=yoga.js MHDIR=.. MODEL=hero_game.json python3 run.py 폴더/flow.json 폴더/f)
import json, math, sys
import os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nat
NAT = os.environ.get('NAT') == '1'   # NAT=1: 자연스러움 개선판(min-jerk 곡선, 몸→팔→손 순서로 늦게 따라오기, 숨쉬기·고개 미세·눈 깜빡임)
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


LAGS = {'spine_01': 0.0, 'spine_02': 0.03, 'spine_03': 0.06, 'neck_01': 0.09, 'head': 0.13, 'clavicle_l': 0.04, 'clavicle_r': 0.04,
        'upperarm_l': 0.07, 'upperarm_r': 0.07, 'lowerarm_l': 0.11, 'lowerarm_r': 0.11, 'hand_l': 0.16, 'hand_r': 0.16,
        'calf_l': 0.02, 'calf_r': 0.02, 'foot_l': 0.04, 'foot_r': 0.04}   # 팔로우스루: 몸통에서 멀수록 늦게 따라온다(초)


def seg(sec):  # 그 시각의 (앞 자세, 뒤 자세, 0~1)
    sec = max(FLOW[0][0], min(FLOW[-1][0], sec))
    for (ta, ia), (tb, ib) in zip(FLOW, FLOW[1:]):
        if ta <= sec <= tb:
            t = (sec - ta) / (tb - ta)
            if ia == ib: return ia, ib, 0.0
            return ia, ib, (nat.minjerk(t) if NAT else t * t * (3 - 2 * t))
    return FLOW[-1][1], FLOW[-1][1], 0.0


def qmul(a, b):
    w1, x1, y1, z1 = a; w2, x2, y2, z2 = b
    return np.array([w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2, w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2, w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2])


def at(sec):
    ia, ib, t = seg(sec); Y = blend(Yof(ia), Yof(ib), t)
    yaw = YAW.get(ia, P[ia]['o']['yaw']) + (YAW.get(ib, P[ib]['o']['yaw']) - YAW.get(ia, P[ia]['o']['yaw'])) * t
    if not NAT: return Y, yaw
    for k, lag in LAGS.items():   # 뼈마다 늦게 따라오기
        ja, jb, tj = seg(sec - lag)
        if (ja, jb, tj) == (ia, ib, t): continue
        Yj = blend(Yof(ja), Yof(jb), tj)
        if k in Yj: Y[k] = Yj[k]
        if k in Yj.get('rot', {}): Y.setdefault('rot', {})[k] = Yj['rot'][k]
    R = Y.setdefault('rot', {})   # 숨쉬기(가슴), 고개 미세 움직임
    def add(bone, ax, deg):
        q = q_of(R[bone]) if bone in R else IDQ
        R[bone] = np.round(a_of(qmul(q, q_of([*ax, deg]))), 3).tolist()
    add('spine_03', [1, 0, 0], 1.1 * nat.breath(sec)); add('spine_02', [0, 0, 1], 0.8 * nat.sway(sec))
    hn = nat.headnoise(sec); add('head', [0, 1, 0], 1.4 * hn[0]); add('head', [1, 0, 0], 0.9 * hn[1])
    return Y, yaw


shots = []
for f in range(int(FLOW[-1][0] * FPS)):
    Y, yaw = at(f / FPS)
    o = {'yaw': round(yaw, 2), 'hl': 'open', 'hr': 'open', 'd': 5.4, 'cy': 1.0, 'post': 'yoga(' + json.dumps(Y) + ',o);o.ty=0.85;o.tz=0'}   # 카메라 높이·바닥선 고정(자세마다 몸 중심으로 맞추면 바닥이 흔들린다)
    shots.append({'P': {'face': nat.face_blink(f / FPS) if NAT else {}}, 'mood': 'sunset', 'o': o})
json.dump(shots, open(S + '/flow.json', 'w')); print(len(shots), 'frames @%dfps' % FPS)
