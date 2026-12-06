# 서로 다른 복싱 동작 30가지 (2026-12-04 사용자: 서로 다른 동작 30장)
# python3 boxing30_poses.py 출력폴더 → boxing30.json, boxing30_names.json
# 찍기: VW=600 VH=600 EXTRA=yoga.js MODEL=hero_game.json MHDIR=모델폴더 python3 run.py 출력폴더/boxing30.json 접두어
# 오소독스(왼발·왼손 앞) 기준. 방향은 인물 기준: x = 인물의 왼쪽, y = 위, z = 인물의 앞. 자세는 낮게, 가드는 높게(사용자 요청)
import json, sys
S = sys.argv[1]
P = []


def sh(name, Y, yaw, mood='day', hl='fist', hr='fist'):
    o = {'yaw': yaw, 'zoom': 1.12, 'hl': hl, 'hr': hr, 'post': 'yoga(' + json.dumps(Y) + ',o)'}
    P.append((name, {'P': {'face': {}}, 'mood': mood, 'o': o}))


def legs(bend=1.0, wide=1.0, heel=0.0, back=0.0):  # back: 체중을 뒷발로(+)
    b, w = bend * 1.3 + 0.7, max(wide, 1.3) * 1.1
    return dict(thigh_l=[0.16 * w, -1, (0.15 + 0.3 * b) * w + back * 0.3], calf_l=[0.06, -1, -0.28 * b], foot_l=[0.15, -0.25, 1],
                thigh_r=[-0.18 * w, -1, (-0.3 + 0.3 * b) * w - back * 0.2], calf_r=[-0.05, -1, -0.35 - 0.18 * b], foot_r=[-0.5, -0.35 - heel, 0.8 - heel * 0.4])


def body(lean=0.15, twist=-20, head=18, side=0.0, nod=8):
    sp = [side, 1, lean]
    return dict(spine_01=sp, spine_02=sp, spine_03=sp, neck_01=[side * 0.5, 1, 0.15], head=[side * 0.3, 1, 0.1],
                rot={'spine_02': [0, 1, 0, twist], 'neck_01': [0, 1, 0, head * 0.5], 'head': [1, 0, 0, nod]})


def mirror(Y):  # 사우스포: 좌우 바꾸기
    o = {}
    for k, v in Y.items():
        if k == 'rot': o[k] = {kk: [vv[0], -vv[1], -vv[2], vv[3]] if vv[1] else [vv[0], vv[1], vv[2], vv[3]] for kk, vv in v.items()}; continue
        if not isinstance(v, list) or len(v) != 3: o[k] = v; continue
        n = k[:-2] + ('_r' if k.endswith('_l') else '_l') if k[-2:] in ('_l', '_r') else k
        o[n] = [-v[0], v[1], v[2]]
    return o


L = lambda u, f, h: dict(upperarm_l=u, lowerarm_l=f, hand_l=h)
R = lambda u, f, h: dict(upperarm_r=u, lowerarm_r=f, hand_r=h)
GL = L([0.22, -0.5, 0.84], [-0.05, 0.95, 0.3], [0, 0.9, 0.4])
GR = R([-0.2, -0.62, 0.76], [0.02, 0.98, 0.15], [0, 0.95, 0.3])
HL = L([0.2, -0.55, 0.82], [-0.02, 0.98, 0.18], [0, 1, 0.2])
HR = R([-0.2, -0.55, 0.82], [0.02, 0.98, 0.18], [0, 1, 0.2])
JAB = L([0.02, 0.1, 1], [-0.02, 0.08, 1], [0, 0, 1])
CROSS = R([0.05, 0.12, 1], [0.08, 0.1, 1], [0, 0, 1])
LHOOK = L([0.85, 0.08, 0.5], [-0.72, 0.05, 0.7], [-0.6, 0, 0.8])
RHOOK = R([-0.85, 0.08, 0.5], [0.72, 0.05, 0.7], [0.6, 0, 0.8])
LUP = L([0.25, -0.6, 0.75], [-0.02, 0.98, 0.2], [0, 0.8, 0.6])
RUP = R([-0.25, -0.6, 0.75], [0.02, 0.98, 0.2], [0, 0.8, 0.6])
STD = dict(**legs(), **body())

sh('오소독스 가드', dict(**STD, **GL, **GR), 30)
sh('사우스포 가드', mirror(dict(**STD, **GL, **GR)), -30)
sh('피커부 하이가드', dict(**legs(1.4), **body(0.35, -10, 10, nod=15), **HL, **HR), 15, mood='night')
sh('필리 쉘', dict(**legs(), **body(0.2, -35, 30, nod=12), **L([0.25, -0.9, 0.3], [-0.75, 0.05, 0.65], [-0.6, -0.1, 0.8]), **GR), 25)
sh('잽', dict(**legs(0.9, heel=0.4), **body(0.15, -35, 28), **JAB, **GR), 60)
sh('잽 바디', dict(**legs(2.0, heel=0.3), **body(0.5, -30, 25, nod=-5), **L([0.05, -0.25, 1], [0, -0.1, 1], [0, -0.05, 1]), **GR), 55)
sh('원투 스트레이트', dict(**legs(0.8, heel=0.6), **body(0.2, 30, -25), **GL, **CROSS), 35)
sh('레프트 훅', dict(**legs(1.2, heel=0.2), **body(0.2, 35, -25), **LHOOK, **GR), 20, mood='sunset')
sh('라이트 훅', dict(**legs(1.2, heel=0.5), **body(0.25, -45, 35), **GL, **RHOOK), 45, mood='sunset')
sh('레프트 어퍼컷', dict(**legs(1.6), **body(0.3, 25, -15, side=0.25), **LUP, **GR), 50)
sh('라이트 어퍼컷', dict(**legs(1.6, heel=0.4), **body(0.3, 20, -15, side=-0.2), **GL, **RUP), 50, mood='sunset')
sh('레프트 바디 훅', dict(**legs(2.2), **body(0.5, 20, -10, side=0.3), **L([0.7, -0.6, 0.4], [-0.55, -0.05, 0.85], [-0.4, 0, 0.9]), **GR), 20)
sh('라이트 바디 스트레이트', dict(**legs(2.2, heel=0.5), **body(0.55, 25, -15), **GL, **R([0.0, -0.25, 1], [0.05, -0.1, 1], [0, -0.05, 1])), 40)
sh('오버핸드 라이트', dict(**legs(1.4, heel=0.6), **body(0.45, 40, -30, side=0.3), **GL, **R([-0.3, 0.65, 0.7], [0.3, -0.25, 0.92], [0.1, -0.4, 0.9])), 45, mood='sunset')
sh('슬립 바깥쪽', dict(**legs(1.5), **body(0.35, -25, 15, side=-0.8, nod=12), **HL, **HR), 10, mood='night')
sh('슬립 안쪽', dict(**legs(1.5), **body(0.35, -10, 10, side=0.8, nod=12), **HL, **HR), -10, mood='night')
sh('더킹', dict(**legs(2.6), **body(1.6, -15, 40, nod=5), **HL, **HR), 30)
sh('위빙 (U자로 빠지기)', dict(**legs(2.6), **body(1.2, -15, 35, side=-0.6), **HL, **HR), 0)
sh('패리 (잽 쳐내기)', dict(**legs(), **body(0.15, -20, 18), **GL, **R([-0.15, -0.55, 0.82], [0.35, 0.3, 0.9], [0.4, 0, 0.9])), 30, hr='open')
sh('숄더 롤', dict(**legs(1.3, back=0.5), **body(0.15, -50, 45, side=-0.3, nod=15), **L([0.3, -0.85, 0.4], [-0.6, 0.2, 0.75], [-0.5, 0, 0.85]), **GR), 15)
sh('바디 블록 (팔꿈치 내리기)', dict(**legs(1.8), **body(0.45, -10, 10, nod=15), **L([0.12, -0.95, 0.25], [-0.05, 0.6, 0.8], [0, 0.6, 0.8]), **R([-0.12, -0.95, 0.25], [0.05, 0.6, 0.8], [0, 0.6, 0.8])), 25)
sh('클린치', dict(**legs(1.0), **body(0.4, 0, 0, nod=15), **L([0.2, 0.0, 1], [-0.7, 0.05, 0.7], [-0.8, 0, 0.5]), **R([-0.2, 0.0, 1], [0.7, 0.05, 0.7], [0.8, 0, 0.5])), 35, hl='soft', hr='soft')
sh('사이드 스텝', dict(thigh_l=[0.55, -1, 0.35], calf_l=[0.1, -1, -0.3], foot_l=[0.4, -0.25, 1], thigh_r=[-0.1, -1, 0.2], calf_r=[-0.05, -1, -0.45], foot_r=[-0.4, -0.6, 0.7],
   **body(0.2, -20, 18, side=0.25), **GL, **GR), 10)
sh('백스텝', dict(**legs(1.0, back=1.0), **body(-0.05, -20, 18, nod=12), **HL, **HR), 60)
sh('피벗 (뒷발 돌기)', dict(**legs(1.2, heel=0.7), **body(0.2, -60, 50), **GL, **GR), 70)
sh('스텝 인 잽', dict(thigh_l=[0.15, -1, 0.95], calf_l=[0.05, -1, -0.1], foot_l=[0.1, -0.25, 1], thigh_r=[-0.15, -1, -0.55], calf_r=[-0.05, -1, -0.5], foot_r=[-0.4, -0.7, 0.6],
   **body(0.35, -35, 28), **JAB, **GR), 70)
sh('바운스 스텝', dict(thigh_l=[0.15, -1, 0.35], calf_l=[0.05, -1, -0.3], foot_l=[0.1, -0.8, 0.6], thigh_r=[-0.15, -1, 0.0], calf_r=[-0.05, -1, -0.4], foot_r=[-0.3, -0.8, 0.6],
   **body(0.12, -20, 18), **GL, **GR, pad=0.06), 30)
sh('숨 고르기 (손 내린 섀도)', dict(**legs(0.6), **body(0.1, -15, 12, nod=0), **L([0.2, -0.8, 0.5], [0, 0.5, 0.85], [0, 0.3, 0.95]), **R([-0.2, -0.85, 0.45], [0, 0.55, 0.8], [0, 0.3, 0.95])), 25)
sh('다운 후 한쪽 무릎', dict(thigh_l=[0.15, -0.1, 1], calf_l=[0.05, -1, 0.05], foot_l=[0.1, -0.2, 1], thigh_r=[-0.12, -1, 0.15], calf_r=[-0.05, -0.05, -1], foot_r=[0, -0.9, -0.4],
   **body(0.3, -10, 10, nod=15), **L([0.25, -0.7, 0.65], [0, 0.4, 0.9], [0, 0, 1]), **R([-0.25, -0.9, 0.3], [-0.05, -1, 0.1], [0, -1, 0.1])), 40, mood='night', hr='soft')
sh('승리 (한 손 번쩍)', dict(thigh_l=[0.12, -1, 0.05], calf_l=[0.05, -1, 0], foot_l=[0.2, -0.25, 1], thigh_r=[-0.12, -1, 0.05], calf_r=[-0.05, -1, 0], foot_r=[-0.2, -0.25, 1],
   **body(-0.05, 0, 0, nod=-12), **L([0.2, -0.95, 0.2], [0, -1, 0.1], [0, -1, 0.1]), **R([-0.3, 0.95, 0.05], [-0.1, 1, 0.05], [0, 1, 0])), 15, mood='sunset')

json.dump([p for _, p in P], open(S + '/boxing30.json', 'w'), ensure_ascii=False)
json.dump([n for n, _ in P], open(S + '/boxing30_names.json', 'w'), ensure_ascii=False)
print(len(P))
