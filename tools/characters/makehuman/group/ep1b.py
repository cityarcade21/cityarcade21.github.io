# 1화 새판 "깨어남" 사진(2026-12-13 촬영10): 셋이 바닥에 쓰러져 자다가 깨어나 옷이 없음을 알고 손으로 가리며 일어남
# python3 ep1b.py <out.json> [컷 번호들 0,3,..]  → HELPX="$(cat fx_ep2.js wrist.js gest_hands.js wake.js haircol.js)" python3 mk_ep1.py <makehuman> out.json spec.json → group.js(VW 1080 VH 1400)
# 0 케이 1 베스 2 세리나. 몸 방향은 g2 기준(x 인물 왼쪽, y 위, z 앞), pelvis=[축,각도]. 배경은 1화와 같은 콘크리트 방
import json, sys, os

def sym(**kw):
    o = {}
    for k, v in kw.items(): o[k + '_l'] = v; o[k + '_r'] = [-v[0], v[1], v[2]]
    return o

def sp(*d): return dict(zip(['spine_01', 'spine_02', 'spine_03', 'neck_01', 'head'], d))

# ---- 몸 자세 ----
# 똑바로 누움(머리 -z), 고개 옆으로
SUP = dict(pelvis=[1, 0, 0, -90], **sp([0, 0, -1], [0, 0, -1], [0, 0, -1], [0, 0.05, -1], [0.35, 0.1, -1]),
           **sym(thigh=[0.07, 0, 1], calf=[0.04, 0, 1], foot=[0.45, 0.8, 0.35], upperarm=[0.4, -0.02, 0.9], lowerarm=[0.3, 0, 0.95], hand=[0.1, 0, 1]))
SUP['upperarm_l'] = [0.75, -0.02, -0.2]; SUP['lowerarm_l'] = [0.5, 0, -0.85]; SUP['hand_l'] = [0.3, 0, -1]   # 왼팔은 머리 옆으로
# 오른쪽으로 모로 누움(머리 -x, 몸 앞 +z), 무릎 굽힘
SIDE = dict(pelvis=[0, 0, 1, 90], **sp([-1, 0, 0.02], [-1, 0, 0.05], [-1, 0, 0.08], [-1, 0, 0.12], [-1, 0.05, 0.15]),
            thigh_l=[0.0, -0.05, 1], calf_l=[0.75, -0.05, -0.66], foot_l=[0.4, 0, 0.9],
            thigh_r=[0.1, 0, 1], calf_r=[0.8, 0, -0.6], foot_r=[0.4, 0, 0.9],
            upperarm_l=[0.25, -0.45, 0.85], lowerarm_l=[0.75, -0.3, 0.6], hand_l=[0.6, -0.4, 0.7],
            upperarm_r=[-0.3, 0, 1], lowerarm_r=[-0.9, 0, 0.4], hand_r=[-1, 0, 0.2])
# 엎드림 비슷하게 반쯤(배 아래, 머리 +z, 고개 옆) — 세리나
PRONE = dict(pelvis=[1, 0, 0, 90], **sp([0, 0, 1], [0, 0, 1], [0, 0, 1], [0, 0, 1], [0.5, 0, 1]),
             thigh_l=[0.15, 0, -1], calf_l=[0.1, 0, -1], foot_l=[0, -0.9, -0.4],
             thigh_r=[-0.35, 0, -0.94], calf_r=[-0.1, 0.4, -0.9], foot_r=[0, -0.9, -0.4],
             upperarm_l=[0.95, 0, 0.3], lowerarm_l=[0.2, 0, 1], hand_l=[0, 0, 1],
             upperarm_r=[-0.9, 0, 0.4], lowerarm_r=[-0.2, 0, 1], hand_r=[0, 0, 1])
# 앉아서 무릎 모으고 세움(몸 똑바로) — 가릴 때
SIT = dict(**sp([0, 1, 0.08], [0, 1, 0.12], [0, 1, 0.1], [0, 1, 0.12], [0, 1, 0.1]),
           thigh_l=[-0.06, 0.42, 0.9], calf_l=[0.0, -0.85, 0.45], foot_l=[0, -0.4, 0.9],
           thigh_r=[0.06, 0.42, 0.9], calf_r=[0.0, -0.85, 0.45], foot_r=[0, -0.4, 0.9])
# 팔로 짚고 상체를 반쯤 일으킴(아직 가리기 전)
PROP = dict(**sp([0, 0.95, -0.3], [0, 0.97, -0.25], [0, 0.98, -0.2], [0, 0.97, 0.25], [0, 0.82, 0.57]),
            **sym(thigh=[-0.03, 0.02, 1], calf=[0.0, 0.15, 1], foot=[0.15, 0.95, 0.25], upperarm=[0.28, -0.85, -0.45], lowerarm=[0.12, -0.95, -0.3], hand=[0.1, -0.2, -1]))
# 무릎 꿇고 엉덩이를 든 자세(일어나는 중)
KNEEL = dict(**sp([0, 1, 0.15], [0, 1, 0.2], [0, 1, 0.15], [0, 1, 0.15], [0, 1, 0.12]),
             thigh_l=[0.1, -1, 0.15], calf_l=[0, -0.08, -1], foot_l=[0, -0.6, -0.8],
             thigh_r=[-0.1, -0.35, 0.94], calf_r=[0, -1, -0.02], foot_r=[0, -0.25, 1])   # 오른 무릎 세움
# 반쯤 일어남(웅크려 선 자세)
CROUCH = dict(pelvis=[1, 0, 0, 25], **sp([0, 0.85, 0.5], [0, 0.9, 0.42], [0, 0.95, 0.3], [0, 0.95, 0.3], [0, 0.98, 0.2]),
              **sym(thigh=[-0.02, -0.55, 0.83], calf=[0.06, -0.97, -0.2], foot=[0, -0.3, 1]))


# ---- 쓰러진 자세(정신 없음: 손으로 가리지 않고, 몸이 저절로 가림. 2026-12-13 사용자) ----
# 모로 늘어짐: 위 다리 무릎이 앞으로 겹침(아래 가림), 위 팔이 가슴 앞 바닥으로 툭(가슴 가림), 아래 팔은 머리 밑
LIMP = dict(pelvis=[0.5258, -0.5258, 0.6686, 111.3], **sp([-1, 0, 0.0], [-1, 0, 0.0], [-1, -0.02, 0.0], [-1, -0.1, 0.05], [-1, -0.15, 0.1]), rot={'head': [0, 1, 0, 50]},   # 고개를 옆으로 돌려 얼굴이 보이게 · 모로 누워 앞으로 65° 엎어짐(가슴이 바닥 쪽)
            thigh_l=[0.3, -0.25, 0.92], calf_l=[0.8, -0.1, -0.55], foot_l=[0.5, -0.2, 0.8],
            thigh_r=[0.95, -0.05, 0.25], calf_r=[0.9, 0, -0.38], foot_r=[0.4, 0, 0.9],
            upperarm_l=[-0.1, -0.5, 0.85], lowerarm_l=[-0.5, -0.1, 0.85], hand_l=[-0.4, -0.1, 0.9],
            upperarm_r=[-0.3, -0.25, 0.92], lowerarm_r=[0.35, -0.05, 0.93], hand_r=[0.45, 0, 0.89])   # 아래 팔은 머리 밑이 아니라 가슴 앞 바닥으로(얼굴이 팔에 묻혀 깨지던 것, 2026-12-13)
def mirror(Y):   # 반대쪽으로 누움(왼쪽·오른쪽 바꾸고 x 뒤집기)
    o = {}
    for k, v in Y.items():
        if k == 'pelvis': o[k] = [v[0], -v[1], -v[2], v[3]]; continue
        if k == 'rot': o[k] = {n: [a[0], a[1], a[2], -a[3]] for n, a in v.items()}; continue
        k2 = k[:-2] + ('_r' if k.endswith('_l') else '_l') if k[-2:] in ('_l', '_r') else k
        o[k2] = [-v[0], v[1], v[2]]
    return o
LIMPM = mirror(LIMP)
# 옆으로 다리 모아 앉아 한 팔로 짚음(일어나는 중간, 다리가 아래를 가림. 2026-12-13 움직이는 영상) — MERM 오른팔로 짚음, MERMM 왼팔로 짚음
MERM = dict(**sp([-0.25, 0.96, 0.08], [-0.22, 0.97, 0.1], [-0.18, 0.98, 0.08], [-0.05, 0.99, 0.12], [0, 0.99, 0.12]),
            thigh_l=[-0.35, -0.12, 0.93], calf_l=[-0.55, -0.05, -0.83], foot_l=[-0.5, -0.4, -0.75],
            thigh_r=[-0.62, -0.18, 0.76], calf_r=[-0.3, -0.05, -0.95], foot_r=[-0.4, -0.4, -0.8],
            upperarm_r=[-0.4, -0.9, 0.12], lowerarm_r=[-0.25, -0.96, 0.12], hand_r=[-0.15, -0.25, 0.95])
MERMM = mirror(MERM)
# 엎드림: 배가 바닥, 고개는 옆으로, 팔은 머리 옆, 한 무릎 옆으로 굽힘
FLAT = dict(pelvis=[1, 0, 0, 90], **sp([0, 0, 1], [0, 0, 1], [0, 0.02, 1], [0, 0.02, 1], [0, 0.02, 1]),
            rot={'head': [0, 1, 0, 80]},
            thigh_l=[0.4, 0, -0.92], calf_l=[0.05, 0, -1], foot_l=[0, -0.9, -0.4],
            thigh_r=[-0.08, 0, -1], calf_r=[-0.03, 0.05, -1], foot_r=[0, -0.9, -0.4],
            upperarm_l=[0.9, 0, 0.42], lowerarm_l=[-0.25, 0, 0.97], hand_l=[-0.3, 0, 0.95],
            upperarm_r=[-0.95, 0, -0.3], lowerarm_r=[0.1, 0, -1], hand_r=[0.05, 0, -1])

FAR = [50, 0, 0]
PL0 = [[-0.8, 0.45, 10], [0.8, 0.5, -10], [0.1, -0.8, 5]]   # 누운 자리
PLS = [[-0.55, 0.2, 60], [0.65, 0.25, -60], [0.0, -0.75, 0]]
PLSIT = [[-0.78, 0.25, 60], [0.88, 0.3, -60], [0.0, -0.8, 0]]   # 앉을 때는 다리가 길게 나와 발이 겹치지 않게 더 벌림    # 앉아·서서 서로 봄(케이·베스는 비스듬히, 세리나는 둘을 봄)

def bd(Y=None, fm=None, hl='relax', hr='relax'):
    return {'Y': Y, 'fm': fm or [['neutral', 1]], 'hl': hl, 'hr': hr}

def cover(i, co=None, cr=None, sw=False):   # sw: 팔을 바꿈(아래를 가리는 팔이 카메라 쪽에 오게)
    a, b = ('l', 'r') if sw else ('r', 'l')
    return f"COVER({i},'{a}','chest',{json.dumps(co or {})});COVER({i},'{b}','crotch',{json.dumps(cr or {})});"

CL = [['blink', 1]]
shots = []
def S(title, place, bodies, cam, tgt, fov, covers=(), stand=None, aim=None):
    post = "window.__LOG='';EXPOCLR();CAMUP([0,1,0]);FIRE(2,null);GLINT(1,0);"
    for i, b in enumerate(bodies):
        if b is not None: post += f"BODY({i},{json.dumps(b)});"
    for c in covers: post += c
    for i, b in enumerate(bodies):   # 누운 사람 머리카락이 팔을 뚫지 않게(haircol.js가 있을 때만, 2026-12-13 어려운 일 17)
        if b is not None: post += f"window.HAIRCOL&&HAIRCOL({i});"
    if os.environ.get('EXPO'): post += 'EXPO();'
    if aim: post += ('AIML' if len(aim) > 5 else 'AIM') + '(%d,%s,%s,%s,%s);' % tuple([aim[0], json.dumps(aim[1]), json.dumps(aim[2]), aim[3], aim[4]])
    poses = []
    for i in range(3):
        st = (stand or {}).get(i, {})
        poses.append({"look": st.get('look', [0, 1.5, 3]), "fm": st.get('fm', [["neutral", 1]]), "lean": st.get('lean', [0, 0, 0]), "extra": [0, 0, 0], "hl": "relax", "hr": "relax"})
    shots.append({"place": place, "poses": poses, "post": post, "cam": cam, "tgt": tgt, "fov": fov, "title": title})

# 1 넓게 위에서: 셋 다 잠듦
LIE = []   # 쓰러져 있을 때는 가리지 않음(자세로 안 보이게)
RISE = [cover(0, None, {'dy': 0.8, 'dz': -0.07, 'dx': -0.55}, True), "COVER(1,'r','chest',{\"dy\": 0.06,\"hand\":\"coverflat\"});", cover(2)]   # 베스는 웅크려 허벅지가 아래를 가림(손을 넣으면 허벅지에 묻힘)
KCS = {'dy': 0.9, 'dz': -0.07, 'dx': -0.55}   # 케이 C안(팔 바꿈) 아래 손
SITC = [cover(0, {'dy': 0.02}, KCS, True), cover(1, {'dy': 0.1, 'hand': 'coverflat'}), cover(2, {'dy': 0.02})]   # 사용자 2026-12-13: 케이 C 팔 바꿈, 베스 B 손 펴기, 세리나 A
STC = [cover(i, {'dy': -0.1, 'dz': -0.03} if i == 0 else {'dy': -0.1, 'hand': 'coverflat'} if i == 1 else {'dy': -0.1}, {'dy': -0.06} if i else {'dy': 0.9, 'dz': -0.07, 'dx': -0.55}, i == 0) for i in range(3)]   # 서 있을 때
S('잠듦', PL0, [bd(LIMPM, CL), bd(LIMP, CL), bd(LIMPM, CL)], [0.2, 3.1, 2.3], [0.05, 0.1, -0.05], 50, LIE)
# 2 케이 얼굴 가까이: 눈을 가늘게 뜸
S('케이 깸', PL0, [bd(LIMPM, [['blink', 0.55], ['brow', 0.2]]), bd(LIMP, CL), bd(LIMPM, CL)], [0, 1, 0], [0, 0, 0], 30, LIE, aim=(0, 'head', [-0.2, 0.0, 0.75], 0, 26, 'L'))
# 3 베스 얼굴 가까이: 눈 뜸
S('베스 깸', PL0, [bd(LIMPM, [['blink', 0.3]]), bd(LIMP, [['blink', 0.35], ['frown', 0.3]]), bd(LIMPM, CL)], [0, 1, 0], [0, 0, 0], 30, LIE, aim=(1, 'head', [0.3, 0.05, 0.7], 0, 30, 'L'))
# 4 케이 팔로 짚고 일어나며 자기 몸을 내려다봄(놀람)
SITD = dict(SIT, neck_01=[0, 0.9, 0.45], head=[0, 0.7, 0.72])
S('케이 앎', [PLS[0], PL0[1], PL0[2]], [bd(SITD, [['wide', 1]]), bd(LIMP, [['blink', 0.2]]), bd(LIMPM, [['blink', 0.6]])], [0, 1, 0], [0, 0, 0], 38, [SITC[0]], aim=(0, 'spine_03', [1.0, 0.45, 0.75], 0.15, 40))
# 5 케이 앉아 가림(가까이)
S('케이 가림', [PLS[0], PL0[1], PL0[2]], [bd(SIT, [['wide', 1]]), bd(LIMP, [['blink', 0.2]]), bd(LIMPM, [['blink', 0.6]])], [0, 1, 0], [0, 0, 0], 36, [SITC[0]], aim=(0, 'spine_03', [1.0, 0.4, 0.85], 0.2, 40))
# 6 세리나 앉아 가림, 노려봄
S('세리나 가림', PLSIT, [bd(SIT, [['wide', 0.6]]), bd(SIT, [['frown', 1]]), bd(SIT, [['glare', 1]])], [0.15, 0.95, 0.75], [0.0, 0.55, -0.75], 36, SITC)
# 7 베스 앉아 가림, 무심한 척
S('베스 가림', PLSIT, [bd(SIT, [['wide', 0.6]]), bd(SIT, [['aloof', 1]]), bd(SIT, [['glare', 1]])], [0.28, 1.1, 1.4], [0.88, 0.72, 0.3], 38, SITC)
# 8 셋 다 앉아 가림, 넓게
S('셋 앉음', PLSIT, [bd(SIT, [['wide', 0.6]]), bd(SIT, [['aloof', 1]]), bd(SIT, [['glare', 1]])], [0.1, 2.0, 2.9], [0.05, 0.4, -0.15], 50, SITC)
# 9 무릎 세우고 일어나는 중
S('일어남', PLS, [bd(KNEEL, [['wide', 0.5]]), bd(CROUCH, [['frown', 0.7]]), bd(KNEEL, [['glare', 1]])], [0.1, 1.5, 2.4], [0.05, 0.7, -0.2], 46, RISE)
# 10 셋 다 서서 가림, 넓게
S('섬', PLS, [None, None, None], [0.1, 1.55, 3.0], [0.05, 1.0, -0.25], 44, STC,
  stand={0: {'look': [0.65, 1.5, 0.25], 'fm': [['wide', 0.6]]}, 1: {'look': [-0.55, 1.5, 0.2], 'fm': [['aloof', 1]]}, 2: {'look': [-0.55, 1.5, 0.2], 'fm': [['glare', 1]]}})

import os
if os.environ.get('DIAG'):   # 자세 점검: 한 사람씩 크게(DIAG=lie 누운 셋, cover 가리기 셋 앞에서)
    shots = []
    if os.environ['DIAG'] == 'bow':   # 상체를 숙이고 고개는 든 자세(뒷머리 찢어짐 점검): 숙임 정도 3가지 × 뒤·옆 카메라
        for k, (lz, hz) in enumerate([(0.5, -0.1), (0.75, -0.25), (0.9, -0.35)]):
            ly = (1 - lz * lz) ** 0.5; hy = (1 - hz * hz) ** 0.5
            Y = dict(SIT, **sp([0, ly, lz], [0, ly, lz], [0, ly, lz], [0, 0.95, 0.3 + hz], [0, hy, hz]))
            for cam in ([-0.35, 0.25, -0.75], [0.8, 0.2, -0.2]):
                S('bow%d' % k, PLS, [bd(Y, CL), None, None], [0, 1, 0], [0, 0, 0], 30, [], aim=(0, 'head', cam, -0.05, 30, 'L'))
    elif os.environ['DIAG'] == 'sup':   # 바로 누운 얼굴 확대(단발 옆 끝 점검): 위·옆·비스듬히
        for cam in ([0.0, 0.75, 0.05], [0.6, 0.3, 0.0], [0.45, 0.55, 0.35]):
            pl = [list(FAR) for _ in range(3)]; pl[0] = PL0[0]
            S('sup', pl, [bd(SUP, CL), None, None], [0, 1, 0], [0, 0, 0], 30, [], aim=(0, 'head', cam, 0, 28))
    elif os.environ['DIAG'] == 'knee':   # 앉은 무릎 확대(붉은 기 점검): 셋 각각
        for i in range(3):
            S('knee%d' % i, PLSIT, [bd(SIT, CL)] * 3, [0, 1, 0], [0, 0, 0], 30, [], aim=(i, 'calf_l', [0.15, 0.35, 0.6], 0, 30, 'L'))
    elif os.environ['DIAG'] == 'four':
        mc = ["COVER(0,'l','chest',{});", "COVER(1,'r','chest',{});", "COVER(2,'r','chest',{});"]
        for cm in ([2.0, 1.3, 1.5], [0.1, 2.0, 2.9], [-1.6, 1.0, -1.2]):
            S('merm', PLSIT, [bd(MERM, CL), bd(MERMM, CL), bd(MERMM, CL)], cm, [0, 0.3, 0], 55, mc)
    elif os.environ['DIAG'] == 'tw':
        for rr in [{}, {'head': [0, 1, 0, 50]}, {'neck_01': [0, 1, 0, 50]}]:
            S('tw', PLS, [bd(dict(SIT, rot=rr), CL), None, None], [0, 1, 0], [0, 0, 0], 30, [], aim=(0, 'head', [-0.2, 0.0, 0.75], 0, 26, 'L'))
    elif os.environ['DIAG'] == 'cv':   # 가리는 자세 후보 A~D(10번 '섬' 화면에서 셋 다 같은 후보)
        CR = lambda i: {'dy': -0.06} if i else {'dy': 0.06, 'dz': -0.03}
        CRS = {'dy': 0.9, 'dz': -0.07, 'dx': -0.55}
        LK = {0: [0.65, 1.5, 0.25], 1: [-0.55, 1.5, 0.2], 2: [-0.55, 1.5, 0.2]}
        CV = {'A': lambda i: cover(i, {'dy': -0.1}, CR(i)),
              'B': lambda i: cover(i, {'dy': -0.1, 'hand': 'coverflat'}, CR(i)),
              'C': lambda i: cover(i, {'dy': -0.1, 'dz': -0.03}, CRS, True),
              'D': lambda i: cover(i, {'dy': -0.1}, CR(i))}
        for k, f in CV.items():
            S('cv' + k, PLS, [None] * 3, [0.1, 1.55, 3.0], [0.05, 1.0, -0.25], 44, [f(i) for i in range(3)],
              stand={i: {'look': [LK[i][0], 0.6 if k == 'D' else 1.5, LK[i][2]], 'fm': [['wide', 0.6]]} for i in range(3)})
    elif os.environ['DIAG'] == 'lie':
        for i, (Y, c, t) in enumerate([(SUP, [-0.2, 1.9, 1.9], [-0.55, 0.1, 0.35]), (SIDE, [1.3, 1.6, 2.3], [0.75, 0.1, 0.6]), (PRONE, [0.9, 1.8, -0.6], [0.2, 0.1, -0.75])]):
            b = [None] * 3; b[i] = bd(Y, CL); pl = [list(FAR) for _ in range(3)]; pl[i] = PL0[i]
            S('lie%d' % i, pl, b, c, t, 40)
    else:
        for i in range(3):
            pl = [list(FAR) for _ in range(3)]; pl[i] = [0, 0, 0]
            S('cov%d' % i, pl, [None] * 3, [0.25, 1.25, 1.5], [0, 1.05, 0], 34, [cover(i, {'dy': -0.1}, {'dy': -0.06})], stand={i: {'look': [0, 1.5, 3]}})
        for i in range(3):
            pl = [list(FAR) for _ in range(3)]; pl[i] = [0, 0, 0]
            S('covs%d' % i, pl, [None] * 3, [1.3, 1.2, 0.9], [0, 1.0, 0], 34, [cover(i, {'dy': -0.1}, {'dy': -0.06})], stand={i: {'look': [0, 1.5, 3]}})
if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(len(shots))
    json.dump([shots[k] for k in sel], open(sys.argv[1], 'w'), ensure_ascii=False)
    print(len(sel))
