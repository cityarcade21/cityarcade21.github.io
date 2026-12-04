# 복싱 릴스용 이어지는 움직임 장면 만들기 (2026-12-04 사용자: 릴스 영상, 이어지는 움직임으로)
# python3 reel_frames.py 출력폴더 [FPS]  → 출력폴더/reel.json (장면마다 한 컷)
# boxing30_poses.py의 자세 조각(가드·잽·원투·훅)을 열쇠 자세로 쓰고, 그 사이를 뼈 방향끼리 섞어(정규화한 선형 보간) 중간 자세를 만든다
# 카메라는 첫 장면에서 정한 자리에 고정(window.__cam)해서 화면이 흔들리지 않게 한다
# 찍기: VW=720 VH=1280 EXTRA=yoga.js MODEL=hero_game.json MHDIR=모델폴더 python3 run.py 출력폴더/reel.json 접두어
import json, os, sys, runpy
import numpy as np

OUT = sys.argv[1]; FPS = int(sys.argv[2]) if len(sys.argv) > 2 else 15
G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boxing30_poses.py'), run_name='lib') if False else None
# boxing30_poses.py는 실행하면 파일을 쓰므로, 필요한 정의만 가져오려고 임시 폴더로 실행한다
import tempfile
sys_argv = sys.argv; sys.argv = ['x', tempfile.mkdtemp()]
G = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'boxing30_poses.py'))
sys.argv = sys_argv
legs, body, GL, GR, JAB, CROSS, LHOOK = (G[k] for k in ('legs', 'body', 'GL', 'GR', 'JAB', 'CROSS', 'LHOOK'))

GUARD = dict(**legs(), **body(0.15, -20, 18), **GL, **GR)
K_JAB = dict(**legs(0.9, heel=0.4), **body(0.15, -35, 28), **JAB, **GR)
K_CROSS = dict(**legs(0.8, heel=0.6), **body(0.2, 30, -25), **GL, **CROSS)
K_HOOK = dict(**legs(1.2, heel=0.2), **body(0.2, 35, -25), **LHOOK, **GR)
# (장면 번호, 자세): 15fps 기준 3초 = 45장. 펀치는 빠르게(4장), 돌아오기는 조금 천천히
KEYS = [(0, GUARD), (5, GUARD), (9, K_JAB), (13, GUARD), (18, K_CROSS), (23, GUARD), (28, K_HOOK), (34, GUARD), (44, GUARD)]
KEYS = [(round(f * FPS / 15), p) for f, p in KEYS]


def ease(t): return t * t * (3 - 2 * t)


def mix(a, b, t):
    o = {}
    for k in a:
        if k == 'rot':
            o[k] = {n: [a[k][n][0], a[k][n][1], a[k][n][2], a[k][n][3] * (1 - t) + b[k][n][3] * t] for n in a[k]}
        elif isinstance(a[k], list):
            v = np.array(a[k], float) / np.linalg.norm(a[k]) * (1 - t) + np.array(b[k], float) / np.linalg.norm(b[k]) * t
            o[k] = (v / np.linalg.norm(v)).round(4).tolist()
        else: o[k] = a[k]
    return o


shots = []
for f in range(KEYS[-1][0] + 1):
    i = max(j for j in range(len(KEYS)) if KEYS[j][0] <= f); fa, pa = KEYS[i]
    if i + 1 < len(KEYS): fb, pb = KEYS[i + 1]; t = ease((f - fa) / (fb - fa))
    else: pb, t = pa, 0
    Y = mix(pa, pb, t)
    post = 'yoga(' + json.dumps(Y) + ',o);if(!window.__cam)window.__cam={tx:o.tx,ty:o.ty,tz:o.tz,cy:o.cy,d:o.d};Object.assign(o,window.__cam)'
    shots.append({'P': {'face': {}}, 'mood': 'day', 'o': {'yaw': 35, 'zoom': 1.55, 'hl': 'fist', 'hr': 'fist', 'post': post}})
json.dump(shots, open(os.path.join(OUT, 'reel.json'), 'w'))
print(len(shots), 'frames at', FPS, 'fps')
