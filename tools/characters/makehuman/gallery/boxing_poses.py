# 복싱 자세 10개 찍기용 자료 (2026-12-04 사용자: 복싱하는 모습 10장)
# python3 boxing_poses.py 출력폴더 → 출력폴더/boxing.json, boxing_names.json
# 찍기: VW=720 VH=720 EXTRA=yoga.js MODEL=hero_game.json MHDIR=모델폴더 python3 run.py 출력폴더/boxing.json 접두어
# 오소독스(왼발·왼손이 앞). 방향은 인물 기준: x = 인물의 왼쪽, y = 위, z = 인물의 앞
import json, sys
S = sys.argv[1]
P = []


def sh(name, Y, yaw, mood='day', **extra):
    o = {'yaw': yaw, 'zoom': 1.0, 'hl': 'fist', 'hr': 'fist', 'post': 'yoga(' + json.dumps(Y) + ',o)', **extra}
    P.append((name, {'P': {'face': {}}, 'mood': mood, 'o': o}))


def legs(bend=1.0):  # 왼발 앞, 오른발 뒤, 무릎 살짝 굽힘
    b = bend
    return dict(thigh_l=[0.14, -1, 0.15 + 0.3 * b], calf_l=[0.06, -1, -0.28 * b], foot_l=[0.15, -0.25, 1],
                thigh_r=[-0.16, -1, -0.3 + 0.3 * b], calf_r=[-0.05, -1, -0.35 - 0.18 * b], foot_r=[-0.55, -0.35, 0.8])


def body(lean=0.12, twist=-20, head=18):  # twist: 가슴을 오른쪽으로 돌림(왼어깨가 앞), head: 얼굴은 앞으로 되돌림
    return dict(spine_01=[0, 1, lean], spine_02=[0, 1, lean], spine_03=[0, 1, lean], neck_01=[0, 1, 0.15], head=[0, 1, 0.1],
                rot={'spine_02': [0, 1, 0, twist], 'neck_01': [0, 1, 0, head * 0.5], 'head': [0, 1, 0, head * 0.5]})


GL = dict(upperarm_l=[0.3, -0.72, 0.6], lowerarm_l=[-0.12, 0.85, 0.5], hand_l=[0, 0.5, 0.85])    # 왼손 가드(턱 앞)
GR = dict(upperarm_r=[-0.3, -0.85, 0.42], lowerarm_r=[0.18, 0.95, 0.25], hand_r=[0, 0.6, 0.8])   # 오른손 가드(오른뺨 옆)
JAB_L = dict(upperarm_l=[0.02, 0.08, 1], lowerarm_l=[-0.02, 0.06, 1], hand_l=[0, 0, 1])
CROSS_R = dict(upperarm_r=[0.05, 0.1, 1], lowerarm_r=[0.08, 0.08, 1], hand_r=[0, 0, 1])

sh('기본 가드', dict(**legs(), **body(), **GL, **GR), 25)
sh('잽', dict(**legs(0.8), **body(0.15, -30, 25), **JAB_L, **GR), 60)
sh('스트레이트', dict(**legs(0.6), **body(0.2, 25, -20), **GL, **CROSS_R), 35, mood='sunset')
sh('레프트 훅', dict(**legs(1.1), **body(0.12, 20, -15), upperarm_l=[0.8, 0.1, 0.55], lowerarm_l=[-0.75, 0.08, 0.65], hand_l=[-0.6, 0, 0.8], **GR), 20)
sh('라이트 어퍼컷', dict(**legs(1.6), **body(0.22, 15, -10), **GL, upperarm_r=[-0.2, -0.75, 0.6], lowerarm_r=[0.05, 0.95, 0.3], hand_r=[0, 0.7, 0.7]), 40, mood='sunset')
sh('더킹', dict(**legs(2.4), **body(1.7, -15, 40), **GL, **GR), 30)
sh('바디 훅', dict(**legs(2.0), **body(0.45, 10, -5), upperarm_l=[0.7, -0.6, 0.4], lowerarm_l=[-0.55, -0.05, 0.85], hand_l=[-0.4, 0, 0.9], **GR), 15)
sh('하이 블록', dict(**legs(), **body(0.1, -5, 5), upperarm_l=[0.12, -0.55, 0.85], lowerarm_l=[-0.12, 0.97, 0.15], hand_l=[0, 1, 0.1],
   upperarm_r=[-0.12, -0.55, 0.85], lowerarm_r=[0.12, 0.97, 0.15], hand_r=[0, 1, 0.1]), 0, mood='night')
sh('잽 정면', dict(**legs(0.8), **body(0.15, -30, 25), **JAB_L, **GR), -40, mood='night')
sh('승리 세리머니', dict(thigh_l=[0.12, -1, 0.02], calf_l=[0.05, -1, 0], foot_l=[0.2, -0.25, 1], thigh_r=[-0.12, -1, 0.02], calf_r=[-0.05, -1, 0], foot_r=[-0.2, -0.25, 1],
   spine_01=[0, 1, -0.05], spine_02=[0, 1, -0.05], spine_03=[0, 1, -0.05], neck_01=[0, 1, 0], head=[0, 1, -0.2],
   upperarm_l=[0.4, 0.92, 0.05], lowerarm_l=[0.15, 1, 0.05], hand_l=[0, 1, 0], upperarm_r=[-0.4, 0.92, 0.05], lowerarm_r=[-0.15, 1, 0.05], hand_r=[0, 1, 0]), 10, mood='sunset')

json.dump([p for _, p in P], open(S + '/boxing.json', 'w'), ensure_ascii=False)
json.dump([n for n, _ in P], open(S + '/boxing_names.json', 'w'), ensure_ascii=False)
print(len(P))
