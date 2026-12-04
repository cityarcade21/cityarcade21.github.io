# 영화·드라마 복싱 "느낌"을 참고한 자세 10개 (2026-12-04 사용자: 범죄도시 1·2·3, 넷플릭스 사냥개들 복싱을 보고 비슷하게)
# 영상을 보거나 베끼지 않고, 유튜브 쇼츠 미리보기에 적힌 콤보 설명(슬립·위빙 뒤 훅, 뒷목 잡고 라이트 어퍼, 레프트 훅 한 방 K.O.)과
# 두 작품의 잘 알려진 스타일(묵직한 한 방 / 가벼운 스텝과 빠른 콤비네이션)만 참고해 새로 만든 자세다
# python3 boxing_style_poses.py 출력폴더 → boxing_style.json, boxing_style_names.json  (찍기는 boxing_poses.py와 같음)
import json, sys
S = sys.argv[1]
P = []


def sh(name, Y, yaw, mood='day', hl='fist', hr='fist', close=None):
    post = 'yoga(' + json.dumps(Y) + ',o)'
    if close: post += ';focus(o,"neck_01",%s,%s)' % close  # 상반신 근접: 가슴 위(목)을 보고 거리, 높이
    o = {'yaw': yaw, 'zoom': 1.12, 'hl': hl, 'hr': hr, 'post': post}
    (C if close else P).append((name, {'P': {'face': {}}, 'mood': mood, 'o': o}))


C = []


def legs(bend=1.0, wide=1.0, heel=0.0):  # 왼발 앞. wide: 앞뒤 간격, heel: 뒷발 뒤꿈치 들기
    b, w = bend * 1.3 + 0.7, max(wide, 1.3) * 1.1  # 2026-12-04 사용자: 자세가 너무 높다 → 전체를 더 낮고 넓게
    return dict(thigh_l=[0.16 * w, -1, (0.15 + 0.3 * b) * w], calf_l=[0.06, -1, -0.28 * b], foot_l=[0.15, -0.25, 1],
                thigh_r=[-0.18 * w, -1, (-0.3 + 0.3 * b) * w], calf_r=[-0.05, -1, -0.35 - 0.18 * b], foot_r=[-0.5, -0.35 - heel, 0.8 - heel * 0.4])


def body(lean=0.12, twist=-20, head=18, side=0.0, nod=0):  # side: 옆으로 기울이기(+ = 인물 왼쪽), nod: 턱 당기기(도)
    sp = [side, 1, lean]
    return dict(spine_01=sp, spine_02=sp, spine_03=sp, neck_01=[side * 0.5, 1, 0.15], head=[side * 0.3, 1, 0.1],
                rot={'spine_02': [0, 1, 0, twist], 'neck_01': [0, 1, 0, head * 0.5], 'head': [1, 0, 0, nod]})


# 가드(2026-12-04 사용자: 가드 잘 올리고): 팔꿈치는 갈비뼈 앞에 붙이고 아래팔을 세워 주먹이 광대·눈 높이
GL = dict(upperarm_l=[0.22, -0.5, 0.84], lowerarm_l=[-0.12, 0.95, 0.3], hand_l=[0, 0.9, 0.4])    # 앞손(왼손): 조금 더 앞
GR = dict(upperarm_r=[-0.18, -0.62, 0.76], lowerarm_r=[0.02, 0.98, 0.15], hand_r=[0, 0.95, 0.3])  # 뒷손(오른손): 오른뺨 옆(얼굴을 뚫지 않게 살짝 바깥)
HIGH_L = dict(upperarm_l=[0.2, -0.55, 0.82], lowerarm_l=[-0.02, 0.98, 0.18], hand_l=[0, 1, 0.2])  # 하이가드: 두 주먹이 이마·눈 앞
HIGH_R = dict(upperarm_r=[-0.2, -0.55, 0.82], lowerarm_r=[0.02, 0.98, 0.18], hand_r=[0, 1, 0.2])

# 범죄도시 느낌: 더 낮고 넓은 자세, 턱 당긴 하이가드, 피했다가 몸통을 크게 돌려 묵직한 훅·어퍼 한 방
MB = dict(bend=2.1, wide=1.45)
BD1 = dict(upperarm_l=[0.85, 0.05, 0.5], lowerarm_l=[-0.7, 0.05, 0.7], hand_l=[-0.6, 0, 0.8])
BD4 = dict(upperarm_r=[-0.85, 0.08, 0.5], lowerarm_r=[0.75, 0.05, 0.65], hand_r=[0.6, 0, 0.8])
BD5 = dict(upperarm_l=[0.1, 0.15, 1], lowerarm_l=[-0.1, 0.3, 0.95], hand_l=[0, 0.1, 1],
           upperarm_r=[-0.25, -0.6, 0.75], lowerarm_r=[0.02, 0.98, 0.2], hand_r=[0, 0.8, 0.6])
sh('범죄도시 1 묵직한 하이가드', dict(**legs(**MB), **body(0.45, -15, 15, nod=15), **HIGH_L, **HIGH_R), 30, mood='night')
sh('범죄도시 2 슬립으로 피하기', dict(**legs(**MB), **body(0.45, -20, 15, side=-0.8, nod=12), **HIGH_L, **HIGH_R), 15, mood='night')
sh('범죄도시 3 위빙 뒤 레프트 훅', dict(**legs(2.4, 1.45), **body(0.55, 45, -30, side=0.25, nod=8), **BD1, **HIGH_R), 25, mood='night')
sh('범죄도시 4 라이트 훅 한 방', dict(**legs(1.9, 1.45, heel=0.5), **body(0.4, -55, 45, nod=8), **HIGH_L, **BD4), 40, mood='sunset')
sh('범죄도시 5 뒷목 잡고 라이트 어퍼', dict(**legs(2.2, 1.45, heel=0.35), **body(0.4, 30, -20, nod=10), **BD5), 95, mood='sunset', hl='soft')
# 사냥개들 느낌: 뒤꿈치 든 가벼운 스텝, 빠른 잽·원투, 바디, 레프트 훅 K.O.
sh('사냥개들 1 가벼운 스텝 가드', dict(**legs(0.9, 0.95, heel=0.45), **body(0.1, -25, 22), **GL, **GR), 25)
sh('사냥개들 2 잽', dict(**legs(0.8, 1.05, heel=0.45), **body(0.12, -35, 28),
   upperarm_l=[0.02, 0.1, 1], lowerarm_l=[-0.02, 0.08, 1], hand_l=[0, 0, 1], **GR), 65)
sh('사냥개들 3 원투 스트레이트', dict(**legs(0.7, 1.1, heel=0.6), **body(0.2, 30, -25), **GL,
   upperarm_r=[0.05, 0.12, 1], lowerarm_r=[0.08, 0.1, 1], hand_r=[0, 0, 1]), 35)
sh('사냥개들 4 레프트 바디', dict(**legs(2.2, 1.1, heel=0.3), **body(0.5, 15, -10, side=0.25),
   upperarm_l=[0.55, -0.7, 0.45], lowerarm_l=[-0.3, -0.1, 0.95], hand_l=[-0.2, 0, 1], **GR), 20)
sh('사냥개들 5 레프트 훅 K.O.', dict(**legs(1.2, 1.1, heel=0.5), **body(0.18, 40, -35, side=-0.1),
   upperarm_l=[0.4, 0.12, 0.9], lowerarm_l=[-0.95, 0.1, 0.3], hand_l=[-1, 0, 0.1], **GR), 25, mood='sunset')

# 상반신 근접(주먹과 얼굴이 크게)
sh('근접 1 범죄도시 하이가드', dict(**legs(**MB), **body(0.45, -15, 15, nod=15), **HIGH_L, **HIGH_R), 20, mood='sunset', close=(1.75, 0.05))
sh('근접 2 범죄도시 슬립', dict(**legs(**MB), **body(0.45, -20, 15, side=-0.8, nod=12), **HIGH_L, **HIGH_R), 0, close=(1.75, 0.05))
sh('근접 3 범죄도시 라이트 훅', dict(**legs(1.9, 1.45, heel=0.5), **body(0.4, -55, 45, nod=8), **HIGH_L, **BD4), 35, mood='sunset', close=(1.75, 0.05))
sh('근접 4 사냥개들 잽', dict(**legs(0.8, 1.05, heel=0.45), **body(0.12, -35, 28), upperarm_l=[0.02, 0.1, 1], lowerarm_l=[-0.02, 0.08, 1], hand_l=[0, 0, 1], **GR), 22, close=(2.1, 0.05))
sh('근접 5 사냥개들 원투', dict(**legs(0.7, 1.1, heel=0.6), **body(0.2, 30, -25), **GL, upperarm_r=[0.05, 0.12, 1], lowerarm_r=[0.08, 0.1, 1], hand_r=[0, 0, 1]), -8, close=(2.1, 0.05))
sh('근접 6 사냥개들 레프트 훅', dict(**legs(1.2, 1.1, heel=0.5), **body(0.18, 40, -35, side=-0.1), upperarm_l=[0.4, 0.12, 0.9], lowerarm_l=[-0.95, 0.1, 0.3], hand_l=[-1, 0, 0.1], **GR), 20, mood='sunset', close=(1.75, 0.05))
json.dump([p for _, p in C], open(S + '/boxing_close.json', 'w'), ensure_ascii=False)
json.dump([n for n, _ in C], open(S + '/boxing_close_names.json', 'w'), ensure_ascii=False)
json.dump([p for _, p in P], open(S + '/boxing_style.json', 'w'), ensure_ascii=False)
json.dump([n for n, _ in P], open(S + '/boxing_style_names.json', 'w'), ensure_ascii=False)
print(len(P))
