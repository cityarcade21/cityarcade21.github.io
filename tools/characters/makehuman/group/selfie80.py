# 단체 셀카 80장 더(2026-12-13 단체셀카2, 사용자 "80장 더"): selfie.py의 도구를 그대로 쓰고 컷을 틀(6가지)에서 골라 만든다
# SELFIE_PY=selfie80.py bash selfie.sh <S> <이름> [컷들]   (모델·찍기는 selfie.sh 그대로)
# 틀: A 셋 셀카 17 · B 둘 셀카 14 · C 혼자 셀카 12 · D 찍어 주기(휴대폰 시점) 13 · E 찍는 장면(3인칭) 6 · F 타이머 전신 8 · H 캐릭터 시선 10
import json, sys, os, math, random
G0 = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1] == '--async':
    exec(open(G0 + '/selfie.py').read()); sys.exit()
src = open(G0 + '/selfie.py').read()
exec(src[:src.index('# ---- 1 찍는 장면')])
shots.clear()
OUTF = OUT
rnd = random.Random(int(os.environ.get('SEED80', '2026')))
FIX = json.loads(os.environ.get('FIX80', '{}'))   # {"컷번호": 다른 씨앗} 다시 고를 컷

NAME = ['케이', '베스', '세리나']
FACE = [(('sexy', 1),), (('pout', 1),), (('smug', 1),), (('pout', 0.8), ('wide', 0.4)), (('sexy', 0.8), ('wide', 0.3)),
        (('smug', 0.7), ('focus', 0.4)), (('neutral', 1),), (('pout', 0.6), ('sexy', 0.6))]
# 셀카는 얼굴 가까운 손동작만(팔을 멀리 뻗으면 옆 사람 얼굴을 가려 어지러움, 첫 판 1~22번)
ONE = ['VSIGN', 'VSIGN2', 'CHEEK', 'HAIRTUCK', 'BLOWKISS', 'CHEEKPOKE', 'HANDONHEAD', 'SHUSH', 'HAIRTWIRL', 'EARRING', 'CHINTAP', None, None]
TWO = ['HEART', 'FLOWER', 'BUNNY', 'CHINBOTH', 'ANTLER']
BODYP = ['BEHINDHEAD', 'HEARTUP', 'ARMSUPV', 'STRETCHUP', 'HIPS', 'CROSS', 'HANDONHEAD', 'HIPR', 'HAIRBACK', 'SIDESTRETCH', 'VICTORY', 'TADA']

def ok(n): return n in G
ONE = [n for n in ONE if n is None or ok(n)]; TWO = [n for n in TWO if ok(n)]; BODYP = [n for n in BODYP if ok(n)]

def free_arms(r, side_busy=None):
    """한 사람의 두 팔: 두 손 동작 또는 한 손씩. side_busy='r'|'l'이면 그 팔은 휴대폰"""
    if side_busy is None and r.random() < 0.35:
        n = r.choice(TWO); a = BA(n); return a[0], a[1]
    def one(s):
        n = r.choice(ONE)
        if n is None: return None
        return RA(n) if s == 'r' else LA(n)
    return (None if side_busy == 'l' else one('l')), (None if side_busy == 'r' else one('r'))


NEAR1 = [n for n in ['VSIGN', 'CHEEK', 'HAIRTUCK', 'BLOWKISS', 'CHEEKPOKE', 'HANDONHEAD', 'SHUSH', 'VSIGN2', 'EARRING'] if ok(n)]
NEAR2 = [n for n in ['FLOWER', 'BUNNY', 'HEART', 'CHINBOTH'] if ok(n)]
def slot_arms(r, outer, busy=None, mid=False):
    """셀카에서 줄 선 사람 팔: 옆 사람 쪽(안쪽) 팔은 내리고 바깥 팔만 얼굴 가까운 동작. 가운데 사람은 두 손 얼굴 동작이나 팔 내림.
    outer='r'|'l'(바깥 팔), busy=휴대폰 든 팔"""
    if mid:
        if r.random() < 0.5: a = BA(r.choice(NEAR2)); return a[0], a[1]
        return None, None
    inner = 'l' if outer == 'r' else 'r'; arms = {'l': None, 'r': None}
    if busy:   # 휴대폰은 바깥 팔, 안쪽 팔은 내림(카메라 앞을 크게 가로질러 가림)
        pass
    else:
        if r.random() < 0.25: a = BA(r.choice(NEAR2)); return a[0], a[1]
        if r.random() < 0.8: n = r.choice(NEAR1); arms[outer] = RA(n) if outer == 'r' else LA(n)
    return arms['l'], arms['r']

def tilt(r): return (0, 0, r.choice([-12, -8, -4, 0, 4, 8, 12]))

shot_no = [0]
def R():
    """컷마다 따로 씨앗(FIX80으로 한 컷만 다시 고르기)"""
    k = shot_no[0]; shot_no[0] += 1
    return random.Random(FIX.get(str(k + 1), rnd.randrange(1 << 30)))

# ---- A 셋 셀카 17: 서는 차례를 바꾸고, 끝 사람이 바깥 팔로 듦(오른쪽 끝 'r', 왼쪽 끝 'l'), 보통·위에서
SLOT = [[-0.36, 0.05, 8], [0.0, 0.0, 0], [0.36, 0.05, -8]]
ORD = [(0, 1, 2), (1, 0, 2), (2, 1, 0), (0, 2, 1), (1, 2, 0), (2, 0, 1)]
for k in range(17):
    r = R(); od = ORD[k % 6]; place = [None] * 3
    for slot, who in enumerate(od): place[who] = SLOT[slot]
    end = r.choice([0, 2]); h = od[end]; hi = r.random() < 0.3
    if end == 0:
        ph = W(SLOT[0], [-0.48, 2.05 if hi else 1.74, 0.5 if not hi else 0.35]); arm_ = (SELF_HI if hi else SELF_R); s = 'r'
    else:
        ph = W(SLOT[2], [0.48, 2.05 if hi else 1.74, 0.5 if not hi else 0.35]); arm_ = ((L(SELF_HI[0]), 'phone') if hi else (L(SELF_R[0]), 'phone')); s = 'l'
    poses = []
    for i in range(3):
        sl = od.index(i); outer = 'r' if sl == 0 else 'l'
        l, rr = slot_arms(r, outer, s if i == h else None, mid=(sl == 1))
        if i == h: l, rr = (arm_ if s == 'l' else l), (arm_ if s == 'r' else rr)
        poses.append(pose(ph, l, rr, r.choice(FACE), extra=tilt(r), lean=((-4, 0, 0) if hi else (0, 0, 0))))
    tg = [0.0, 1.35 if hi else 1.52, 0.05]
    S('A%d 셋 셀카(%s 듦%s)' % (k + 1, NAME[h], ', 위에서' if hi else ''), place, poses,
      "PHONE(%d,'%s',%s,1);POV(%s,%d);" % (h, s, json.dumps(tg), json.dumps(tg), 76 if hi else r.choice([68, 72])))

# ---- B 둘 셀카 14: 볼 가까이, 남은 사람은 멀리
PAIRS = [(0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1)]
for k in range(14):
    r = R(); a, b = PAIRS[k % 6]; c = 3 - a - b
    place = [None] * 3; place[a] = [-0.17, 0.0, 10]; place[b] = [0.17, 0.0, -10]; place[c] = FAR[c]
    if r.random() < 0.5:   # b가 왼팔로
        ph = W(place[b], [0.48, 1.74, 0.5]); h, s = b, 'l'; arm_ = (L(SELF_R[0]), 'phone')
    else:                  # a가 오른팔로
        ph = W(place[a], [-0.48, 1.74, 0.5]); h, s = a, 'r'; arm_ = SELF_R
    poses = [None] * 3
    for i in (a, b):
        outer = 'r' if i == a else 'l'
        l, rr = slot_arms(r, outer, s if i == h else None)
        if i == h: l, rr = (arm_ if s == 'l' else l), (arm_ if s == 'r' else rr)
        poses[i] = pose(ph, l, rr, r.choice(FACE), extra=(0, 0, (12 if i == a else -12) + r.choice([-4, 0, 4])))
    poses[c] = pose()
    tg = [0.0, 1.52, 0.05]
    S('B%d 둘 셀카(%s·%s)' % (k + 1, NAME[a], NAME[b]), place, poses, "PHONE(%d,'%s',%s,1);POV(%s,66);" % (h, s, json.dumps(tg), json.dumps(tg)))

# ---- C 혼자 셀카 12: 가까이, 오른손·왼손 번갈아
for k in range(12):
    r = R(); i = k % 3; place = [FAR[0], FAR[1], FAR[2]]; place[i] = [0.0, 0.0, 0]
    s = 'r' if (k // 3) % 2 == 0 else 'l'
    ph = W(place[i], [-0.22 if s == 'r' else 0.22, 1.66, 0.55])
    arm_ = SELF_C if s == 'r' else (L(SELF_C[0]), 'phone')
    l, rr = free_arms(r, s); l, rr = (arm_ if s == 'l' else l), (arm_ if s == 'r' else rr)
    poses = [pose(), pose(), pose()]
    poses[i] = pose(ph, l, rr, r.choice(FACE), extra=(0, 0, (10 if s == 'r' else -10) + r.choice([-4, 0, 4])), lean=(r.choice([-4, -2, 0]), 0, 0))
    tg = [0.0, 1.42 + (0.03 if i == 1 else 0), 0.05]
    S('C%d %s 혼자 셀카' % (k + 1, NAME[i]), place, poses, "PHONE(%d,'%s',%s,1);POV(%s,70);" % (i, s, json.dumps(tg), json.dumps(tg)))

# ---- D 찍어 주기 13(휴대폰 시점): 찍는 사람 p, 찍히는 사람 m, 남은 사람은 옆에서 구경하거나 같이 찍힘
TRI = [(0, 2), (2, 0), (1, 0), (0, 1), (2, 1), (1, 2)]
SUBJ = [-0.0, -0.6, 0]; SIDE = [1.2, -0.5, -40]; CAMP = [-0.2, 1.35, 180]
def body_pose(r, look):
    n = r.choice(BODYP)
    if n in ('BEHINDHEAD', 'HEARTUP', 'ARMSUPV', 'STRETCHUP', 'HIPS', 'CROSS', 'TADA', 'VICTORY', 'SIDESTRETCH', 'HAIRBACK'):
        l, rr = BA(n)
    else:
        l, rr = (LA(n), r.choice([None, RA('HIPR')])) if r.random() < 0.5 else (r.choice([None, LA('HIPR')]), RA(n))
    return pose(look, l, rr, r.choice(FACE), hip=r.choice([-7, -4, 0, 4, 7]), kl=r.choice([0, 0, 10, 14]), kr=r.choice([0, 0, 10]),
                lean=(r.choice([-6, -3, 0]), r.choice([-12, 0, 0, 12]), 0), extra=(r.choice([-15, 0, 0, 15]), 0, r.choice([-6, 0, 6])))
for k in range(13):
    r = R(); p, m = TRI[k % 6]; o = 3 - p - m
    place = [None] * 3; place[p] = CAMP; place[m] = [SUBJ[0], SUBJ[1], SUBJ[2]]
    two = r.random() < 0.4
    place[o] = [0.42, -0.62, -12] if two else SIDE
    if two: place[m] = [-0.38, -0.62, 12]
    camS = W(CAMP, [0, 1.45, 0.42])
    poses = [None] * 3
    poses[p] = pose(face(place[m], 1.2), SHOT2[0], SHOT2[1], (('focus', 1),), lean=(8, 0, 0))
    poses[m] = body_pose(r, camS)
    poses[o] = body_pose(r, camS) if two else pose(face(place[m]), LA('HIPR'), r.choice([None, RA('CHIN'), RA('THUMBUP')]), (('smug', 0.6),))
    zoom = r.random() < 0.35 and not two
    tg = [0.0, 1.38 if zoom else 1.0, -0.6]
    S('D%d %s→%s%s' % (k + 1, NAME[p], NAME[m], '·' + NAME[o] if two else ''), place, poses,
      "PHONE(%d,'b',%s,0);POV(%s,%d);" % (p, json.dumps([0, tg[1], -0.6]), json.dumps(tg), 38 if zoom else (64 if two else 56)))

# ---- E 찍는 장면 6(3인칭: 찍는 사람 + 화면 + 찍히는 사람)
for k in range(6):
    r = R(); p, m = TRI[k]; o = 3 - p - m
    place = [None] * 3; place[p] = CAMP; place[m] = [0.0, -0.6, 0]; place[o] = SIDE
    camS = W(CAMP, [0, 1.45, 0.42])
    poses = [None] * 3
    poses[p] = pose(face(place[m], 1.2), SHOT2[0], SHOT2[1], (('focus', 1),), lean=(8, 0, 0))
    poses[m] = body_pose(r, camS)
    poses[o] = pose(face(place[m]), r.choice([LA('HIPR'), LA('CHEEK'), None]), r.choice([None, RA('THUMBUP'), RA('VSIGN')]), r.choice(FACE))
    cam = r.choice([(1.7, 1.5, 0.75), (-1.6, 1.55, 0.9), (1.4, 1.7, 1.6)])
    S('E%d 찍는 장면(%s→%s)' % (k + 1, NAME[p], NAME[m]), place, poses,
      "PHONE(%d,'b',[0,1.2,-0.6],0);SCREEN(%d,[0,1.0,-0.6],58);" % (p, p), *FR(cam, BODY(place[p]) + BODY(place[m]), pad=1.1))

# ---- F 타이머 전신 8: 바닥 생수병에 휴대폰을 세우고 셋이 전신(점프 없음)
G19 = [[-0.68, -0.4, 10], [0.0, -0.5, 0], [0.68, -0.4, -10]]
PH19 = [0.0, 0.32, 1.6]
for k in range(8):
    r = R(); od = ORD[k % 6]; place = [None] * 3
    for slot, who in enumerate(od): place[who] = G19[slot]
    poses = [body_pose(r, PH19) for _ in range(3)]
    S('F%d 타이머 전신' % (k + 1), place, poses,
      "PHONEAT([0,0.32,1.6],[0,1.0,-0.4],{bottle:0});__S.ph.bt.visible=true;__S.ph.bt.position.set(0,0,1.63);__S.ph.bt.scale.setScalar(0.9);POV([0,1.0,-0.45],%d);" % r.choice([70, 74]))

# ---- H 캐릭터 시선 10(2026-12-13 사용자 "캐릭터의 시선으로 본 샷도 추가"): 보는 사람은 멀리 빼고 그 사람 눈 자리(높이 1.56)에서 찍음
EYE = [0.0, 1.56, 1.0]
KINDS = ['pose', 'close', 'chat', 'wave', 'pose', 'close', 'chat', 'wave', 'pose', 'close']
for k in range(10):
    r = R(); v = k % 3; a, b = [i for i in range(3) if i != v]; kind = KINDS[k]
    if r.random() < 0.5: a, b = b, a
    place = [None] * 3; place[v] = FAR[v]; poses = [pose(), pose(), pose()]
    if kind == 'close':     # 한 사람이 바로 앞까지 다가옴, 다른 사람은 뒤에서
        place[a] = [-0.05, 0.3, 0]; place[b] = [0.28, -0.55, -15]
        poses[a] = pose([EYE[0], 1.68, EYE[2]], *slot_arms(r, 'r' if r.random() < 0.5 else 'l'), r.choice(FACE), extra=(0, 0, r.choice([-10, 10])))   # 가까우면 고개가 숙여 보여 눈높이보다 조금 위를 봄
        poses[b] = pose(EYE, *slot_arms(r, 'l'), r.choice(FACE))
        tg = [0.05, 1.3, 0.2]; fov = 56
    elif kind == 'chat':    # 둘이 서로 보며 이야기(보는 사람은 옆에서 엿봄)
        place[a] = [-0.26, -0.35, 60]; place[b] = [0.26, -0.35, -60]
        poses[a] = pose(face(place[b]), r.choice([None, LA('HIPR')]), r.choice([None, RA('CHIN'), RA('PALMSUP') if ok('PALMSUP') else None]), r.choice(FACE))
        poses[b] = pose(face(place[a]), r.choice([None, LA('CROSS') if False else None]), r.choice([None, RA('CHEEK'), RA('HAIRTUCK')]), r.choice(FACE))
        tg = [0.0, 1.05, -0.35]; fov = 62
    else:                   # 둘이 나를 보고 포즈·손 흔들기
        place[a] = [-0.24, -0.45, 10]; place[b] = [0.24, -0.5, -10]
        for i, sd in ((a, 'r'), (b, 'l')):
            if kind == 'wave':
                n = r.choice([x for x in ['WAVE', 'BECKON', 'HI', 'BLOWKISS', 'POINTCAM'] if ok(x)]); arms = (None, RA(n)) if sd == 'r' else (LA(n), None)
                poses[i] = pose(EYE, arms[0], arms[1], r.choice(FACE))
            else:
                poses[i] = body_pose(r, EYE)
        tg = [0.0, 1.0, -0.45]; fov = 64
    S('H%d %s의 시선(%s)' % (k + 1, NAME[v], {'pose': '포즈', 'close': '가까이', 'chat': '둘이 대화', 'wave': '손 흔듦'}[kind]), place, poses, "", EYE, tg, fov)

sel = [int(x) for x in SEL.split(',')] if SEL else range(len(shots))
json.dump([shots[k] for k in sel], open(OUTF, 'w'), ensure_ascii=False)
print(len(sel), [shots[k]['title'] for k in sel][:3])
