# 롱폼 「The Concrete Room」 모션 영상(2026-12-13 단셀6, 사용자 선택 1 "모션 영상", 5·10분 판 전체). 맨몸 영상이라 결과는 스크래치에만
# 장면표는 longform.py 스틸의 자리·자세·세트를 키로 두고, 대본 줄(beat)마다 자세를 섞고 카메라를 바꾼다. 목소리 Kokoro(tts.py), 입 모양 talkshape.js(기본 B),
# 게임 모델(옷 입은 베스·세리나, 픽시·딥다크)은 공용 mouth.js(GMOUTH)로 입을 벌린다
# python3 lf_motion.py <5|10> lines <목소리 폴더>          → <폴더>/lines.json (그다음 tts.py)
# python3 lf_motion.py <5|10> meta  <목소리 폴더> <meta.json>
# python3 lf_motion.py <5|10> frames <목소리 폴더> <out.json> [f0:f1 | t1,t2..]  → 프레임 목록(mk_ep1.py로 spec). 묶음은 lf_motion.sh
import json, sys, os, math, glob, subprocess, tempfile
import numpy as np
G0 = os.path.dirname(os.path.abspath(__file__))
VER, MODE, VDIR = sys.argv[1], sys.argv[2], sys.argv[3]; ARGS = sys.argv[4:]
sys.argv = [sys.argv[0], '/dev/null', VER]
_src = open(G0 + '/longform.py').read(); exec(_src[:_src.index('def v5():')])
FPS = 24; NMOD = 5
def sm(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
J = lambda v: [round(float(x), 4) for x in v]
# ---------- 자세 섞기(selfie_motion.py와 같음, 사람 수만 늘림) ----------
def _ik(a, b, x):
    o = {}
    for k in set(a) | set(b):
        va, vb = a.get(k), b.get(k)
        if va is None or vb is None: o[k] = vb if x >= 0.5 else va; continue
        if isinstance(va, list):
            v = np.array(va) * (1 - x) + np.array(vb) * x
            if k in ('p', 'hd', 'hu'): v = nv(v)
            o[k] = [round(float(t), 4) for t in v]
        else: o[k] = round(float(va) * (1 - x) + float(vb) * x, 3)
    return o
def _fm(a, b, x):
    da, db = dict((k, v) for k, v in a), dict((k, v) for k, v in b)
    return [[k, round(da.get(k, 0) * (1 - x) + db.get(k, 0) * x, 3)] for k in set(da) | set(db) if da.get(k, 0) * (1 - x) + db.get(k, 0) * x > 0.01]
def mixp(a, b, x):
    if x <= 0: return json.loads(json.dumps(a))
    if x >= 1: return json.loads(json.dumps(b))
    o = {'look': None, 'ik': {s: _ik(a['ik'][s], b['ik'][s], x) for s in 'lr'}, 'arms': {'l': {}, 'r': {}},
         'hl': b['hl'] if x >= 0.5 else a['hl'], 'hr': b['hr'] if x >= 0.5 else a['hr'], 'fm': _fm(a['fm'], b['fm'], x)}
    for k in ('lean', 'extra'): o[k] = [round(a[k][j] * (1 - x) + b[k][j] * x, 3) for j in range(3)]
    for k in ('kneeL', 'kneeR', 'hip'): o[k] = round(a[k] * (1 - x) + b[k] * x, 3)
    return o
def FM(f):
    if f is None: return (('neutral', 1),)
    if isinstance(f, str): return ((f, 1),)
    return f
def Q(l=None, r=None, fm=None, **kw): return pose(None, l, r, FM(fm), **kw)
# ---------- 사람 ----------
WHO = {'K': 0, 'B': 1, 'S': 2, 'P': 3, 'D': 4}
VKEY = {'K': 'kay', 'B': 'bess', 'S': 'se', 'P': 'px', 'D': 'dd'}
EN = {'K': 'K', 'B': 'BESS', 'S': 'SERENA', 'P': 'PIXIE', 'D': 'DEEPDARK'}
KO = {'K': 'K', 'B': '베스', 'S': '세리나', 'P': '픽시', 'D': '딥다크'}
FH0 = {0: 1.56, 1: 1.56, 2: 1.56, 3: 1.45, 4: 1.62}
def LN_(who, en, ko, **kw): return dict(kind='line', who=who, en=en, ko=ko, **kw)
def A(dur, **kw): return dict(kind='act', dur=dur, **kw)
SC = []
def SCN(title, place, beats, set_post='', base=None, fh=None, clothed=False, fx=None, wide=None, yo=None, noblink=(), raise_=None):
    pl = {i: place.get(i, FARP[i]) for i in range(NMOD)}
    SC.append(dict(title=title, place=pl, beats=beats, post=set_post, base=base or {}, fh={**FH0, **(fh or {})}, clothed=clothed, fx=fx, wide=wide, yo=yo or {}, noblink=noblink, raise_=raise_ or {}))
def AIMC(i, d=1.0, side=0.25, dy=0.0, tdy=0.0, fov=30, push=0.07): return ('aim', i, d, side, dy, tdy, fov, push)
def FIX(c, t, fov, push=0.04): return ('fix', c, t, fov, push)
ASPV = 1080 / 1920 if os.environ.get('REELK') else ASPL   # 릴스 세로로 찍을 때는 세로 비율로 맞춤(단셀10)
def FRC(c, pts, pad=1.12, push=0.04):
    c_, t_, f_ = FR(c, pts, ASPV, pad); return ('fix', c_, t_, f_, push, 'n')
# ---------- 다양한 샷(2026-12-14 단셀10, 스킬 shot-variety) ----------
# AIMC(사람, 앞으로 거리, 옆, 위, 목표 높이, 화각): 그 사람 머리 기준, 그 사람이 보는 쪽에서
def CFACE(i, side=0.15, fov=24): return AIMC(i, 0.62, side, 0.02, 0.0, fov)          # 얼굴샷
def CECU(i, side=0.08): return AIMC(i, 0.6, side, 0.0, 0.03, 19)                    # 근접샷(눈·입)
def CBUST(i, side=0.25): return AIMC(i, 1.0, side, 0.0, -0.25, 30)                   # 상체샷
def CSIDE(i, s=1): return AIMC(i, 0.12, 0.95 * s, 0.0, -0.1, 30)                     # 측면샷(s=-1 반대쪽)
def CHIGH(i, side=0.2): return AIMC(i, 0.75, side, 0.95, -0.25, 34)                  # 위에서
def CLOW(i, side=0.2): return AIMC(i, 0.9, side, -0.5, -0.12, 32)                     # 아래에서
def CBACK(i, side=0.3): return AIMC(i, -1.1, side, 0.2, -0.15, 34)                   # 후방샷(뒤통수 너머)
def _hd(pl, h): return np.array(WTF(pl, h), float)
def COTS(pa, ha, pb, hb, side=0.28, fov=30):   # 어깨 너머 샷: A 어깨 뒤에서 B를 봄
    a, b = _hd(pa, ha), _hd(pb, hb); d = (a - b) / (np.linalg.norm(a - b) + 1e-6); l = np.array([-d[2], 0, d[0]])
    return ('fix', J(a + d * 0.55 + l * side + np.array([0, 0.1, 0])), J(b - np.array([0, 0.08, 0])), fov, 0.03, 'c')
def CPOV(pa, ha, pb, hb, fov=46, side=0.0, fwd=0.12):   # 캐릭터의 눈으로 본 샷: A 눈 자리에서 B를 봄(side: 옆으로, fwd: 앞으로 — 손 소품이 렌즈 앞에 오면 비킴)
    a, b = _hd(pa, ha), _hd(pb, hb); d = (b - a) / (np.linalg.norm(b - a) + 1e-6); l = np.array([-d[2], 0, d[0]])
    return ('fix', J(a + d * fwd + l * side), J(b - np.array([0, 0.1, 0])), fov, 0.02, 'n')
WTF = lambda pl, h: W(pl, [0, h, 0.02])
# ---------- 5분 판 ----------
def v5():
    BOOK = "HOLD(4,'l','book');"
    # 1 오프닝: 옥상, 딥다크의 마법책 쪽으로 다가가는 픽시 → 눈빛 → 무릎 → 셋이 낄낄 → K
    dd = [0.75, -0.35, -105]; px = [-0.15, -0.15, 78]
    tri = {0: [-1.55, -1.5, 35], 1: [-0.95, -1.75, 22], 2: [-0.35, -1.85, 8]}
    pl = {**tri, 3: px, 4: dd}
    wide1 = FRC((0.9, 1.45, 3.6), [[-1.6, 1.75, -1.5], [-1.6, 0.0, -1.5], [0.9, 1.8, -0.35], [0.9, 0, -0.35], [-0.15, 0.0, -0.15]])
    PXR = ARM([0.25, -0.2, 0.9], [1, -0.4, 0], [0, 0.4, 0.9], None, 'open')   # 책 쪽으로 손 뻗기
    DDB = ARM([0.15, -0.7, 0.5], [1, -0.4, 0], [0, 0.3, 1], None, 'grip')
    base = {4: Q(DDB, None, 'aloof'), 3: Q(None, None), 0: Q(LA('HIPR'), None, 'smug'), 1: Q(BA('CROSS')[0], BA('CROSS')[1], 'aloof'), 2: Q(None, None, 'aloof')}
    SCN('1 그 눈빛', pl, [
        A(2.8, cam=FRC((1.6, 1.3, 2.2), [[-0.3, 1.6, -0.15], [0.9, 1.8, -0.35], [-0.3, 0, -0.15], [0.9, 0, -0.35]], 1.25), p={3: Q(PXR, None, lean=(8, 0, 0))}, lk={3: [0.85, 0.95, -0.25]}),
        LN_('D', "Touch it, little one. I dare you.", "만져 봐, 꼬맹이. 어디 한번.", cam=AIMC(4, 1.0, 0.3), p={4: Q(DDB, None, 'glare')}, to=3),
        A(1.8, cam=AIMC(3, 1.0, -0.3, fov=32), p={3: Q(None, None, lean=(-4, 0, 0))}, shake={3: 1.6}, lk={3: WTF(dd, 1.62)}),
        A(2.2, cam=wide1, yo={3: KNEELU}, fh={3: 1.0}, p={0: Q(LA('HIPR'), RA('POINTF'), 'smug'), 1: Q(BA('CROSS')[0], BA('CROSS')[1], (('smug', 0.8), ('wide', 0.3))), 2: Q(LA('SHUSH'), None, 'smug')},
          shake={0: 2.5, 1: 2.5, 2: 2.5}, lk={3: [0.6, 0.3, -0.3]}),
        LN_('K', "Get up, Pixie. You'll get grass on your knees.", "일어나, 픽시. 무릎에 풀 묻어.", cam=AIMC(0, 1.05, 0.3), to=3),
    ], "SET('roof');WINGS(3,1);" + BOOK, base, clothed=True)
    # 2 픽시의 복수: 볼이 빨개져 일어나 손가락을 튕김 → 회색 가루 → K "하지—" → 암전
    px = [1.0, 0.3, -110]; tri = {0: [-0.7, -0.2, 70], 1: [-0.3, -0.6, 60], 2: [-0.75, -0.95, 55]}
    wide2 = FRC((0.8, 1.45, 3.1), [[-1.2, 1.8, -0.9], [1.1, 1.75, 0.3], [-1.0, 0.0, -0.2], [1.1, 0.0, 0.3]])
    def fx2(sc, bi, bt, bu, ps):
        if bi >= 2 or (bi == 1 and bu > 0.45): return "SET('roof',{dust:[-0.55,-0.55,%.2f]});" % (0.45 + 0.35 * min(1, (bt if bi == 1 else 1.5) / 1.2))
        return ''
    SCN('2 픽시의 복수', {**tri, 3: px}, [
        A(2.2, cam=AIMC(3, 1.0, 0.25, fov=32), p={3: Q(None, None)}, lk={3: WTF(tri[1], 1.5)}, wings=1),
        A(1.5, cam=wide2, p={3: Q(None, RA('SNAP'))}, lk={3: WTF(tri[1], 1.4)}),
        LN_('K', "Pixie, don't—", "픽시, 하지—", cam=wide2, p={0: Q(LA('STOP'), RA('STOP'), 'wide'), 1: Q(LA('GASP'), None, 'wide'), 2: Q(None, RA('PUSH2'), 'frown')}, to=3, tail=0.1),
        A(1.4, black=1, cam=wide2),
    ], "SET('roof');WINGS(3,1);", {0: Q(None, None, 'aloof'), 1: Q(None, None, 'smug'), 2: Q(None, None, 'aloof'), 3: Q()}, clothed=True, fx=fx2)
    # 3 깨어남: 맨 콘크리트 방. 세리나가 먼저 깨어 앉고 K를 깨움
    kp = [-0.2, 0.35, 90]; sp_ = [0.8, 0.05, -100]; bp = [-1.1, -1.2, 30]
    two = FRC((1.35, 0.95, 2.1), [[-1.0, 0.2, 0.35], [0.7, 1.05, 0.2], [0.3, 0.0, 0.35]], 1.25)
    est = FIX((1.7, 2.1, 2.2), (-0.2, 0.3, -0.3), 52, 0.06)
    SREACH = ARM([-0.3, -0.75, 0.6], [-1, -0.4, 0], [0, -0.3, 1])
    KF = WTF(kp, 0.3)
    SCN('3 깨어남', {0: kp, 2: sp_, 1: bp}, [
        A(2.6, cam=est, yo={2: SIDE}, p={2: Q(None, None, 'blink')}),
        A(1.4, cam=AIMC(2, 0.95, -0.25, fov=34), yo={2: SITB}, fh={2: 0.85}, p={2: Q(None, None, 'wide')}, lk={2: [-1.5, 1.4, -1.5]}),
        LN_('S', "K. K, wake up.", "K. K, 일어나.", cam=AIMC(2, 0.95, -0.25, fov=34), p={2: Q(SREACH, None, 'wide')}, lk={2: KF}),
        LN_('K', "Five more minutes.", "5분만 더.", cam=two, lk={2: KF}),
        LN_('S', "There's no door.", "문이 없어.", cam=AIMC(2, 0.95, -0.25, fov=34), p={2: Q(None, None, (('wide', 0.7), ('frown', 0.3)))}, lk={2: KF}),
        A(1.2, cam=two, p={0: Q(None, None, 'wide')}, lk={2: KF}),
        LN_('K', "...Okay. Now I'm awake.", "…그래. 이제 깼어.", cam=two, p={0: Q(None, None, 'annoy')}),
        LN_('S', "This is Pixie.", "픽시 짓이야.", cam=AIMC(2, 0.95, -0.25, fov=34), p={2: Q(None, None, 'frown')}, lk={2: KF}),
        LN_('K', "Of course it is.", "당연하지.", cam=two, p={0: Q(None, None, 'aloof')}),
    ], "SET('room',{bulb:0.9});", {0: Q(None, None, 'blink'), 1: Q(None, None, 'blink'), 2: Q()}, yo={0: SIDE, 1: LIMP}, fh={0: 0.3, 2: 0.85}, wide=two, noblink=(0, 1))
    # 4 불을 먹는 벽
    GF = [[-0.55, 0.45, 175], [0.55, 0.5, -175], [0.0, 0.0, 180]]; WT = np.array([0.0, 1.35, WALL])
    shp = np.array([GF[2][0], 1.42, GF[2][1]]) - leftv(GF[2]) * 0.17; v = WT - shp
    d = nv([float(np.dot(v, leftv(GF[2]))), float(v[1]), float(np.dot(v, fwdv(GF[2])))])
    FA = (side(list(d * 0.9), [-1, -0.6, -0.2], list(0.55 * np.array([0, 1, 0]) + 0.6 * d), list(0.3 * np.array([0, 1, 0]) - d)), 'open')
    fd = nv(WT - np.array([0, 1.56, 0]))
    firecam = FIX((1.7, 1.25, -0.1), (-0.15, 1.25, -1.0), 50)
    def fx4(sc, bi, bt, bu, ps):
        p = "window.FIREHAND='r';window.FIREDIR=%s;window.FIREEND=0.9;window.SMOKEC=new __S.T.Vector3(0,1.35,%.3f);" % (json.dumps(J(fd)), WALL + 0.05)
        return p + ("FIRE(2,%.3f);" % (bt - 0.35) if bi == 1 and bt > 0.35 else "")
    SCN('4 불을 먹는 벽', {i: GF[i] for i in range(3)}, [
        LN_('S', "Stand back. I'll open it.", "물러서. 내가 열게.", cam=AIMC(2, 1.1, 0.3), p={2: Q(None, None, 'glare'), 0: Q(None, None, 'wide'), 1: Q(LA('GASP'), None, 'wide')}),
        A(3.0, cam=firecam, p={2: Q(None, FA, 'glare')}, lk={0: list(WT), 1: list(WT), 2: list(WT)}),
        LN_('K', "The wall ate it.", "벽이 먹었네.", cam=AIMC(0, 1.0, -0.25), p={0: Q(None, None, 'aloof'), 2: Q(None, None, 'annoy')}, lk={0: list(WT)}),
        LN_('S', "It's not working. Nothing ever works when I need it.", "안 돼. 필요할 때면 꼭 안 돼.", cam=AIMC(2, 1.05, 0.25), p={2: Q(None, None, 'sad')}, lk={2: W(GF[2], [0.2, 0.7, 1.0])}),
    ], "SET('room');", {0: Q(None, None, 'wide'), 1: Q(None, None, 'wide'), 2: Q()}, fx=fx4, wide=firecam)
    # 5 셀카 타임
    G3 = {1: [-0.36, 0.05, 8], 2: [0.0, 0.0, 0], 0: [0.36, 0.05, -8]}; ph3 = W(G3[1], [-0.42, 1.78, 0.52]); mid3 = [0.0, 1.52, 0.05]
    selw = FRC((-0.6, 1.6, 2.2), [[-0.85, 1.85, 0], [0.55, 1.85, 0], [-0.6, 0.85, 0], [0.55, 0.85, 0]])
    BPH = Q(LA('HIPR'), SELF_R, (('smug', 0.8), ('wide', 0.3)), extra=(0, 0, 8))
    G19_ = {0: [-0.6, -0.4, 10], 1: [0.0, -0.5, 0], 2: [0.6, -0.4, -10]}; PH19 = [0.0, 0.32, 1.6]
    jcam = FRC((1.0, 1.3, 1.9), [[-0.8, 2.25, -0.4], [0.8, 2.25, -0.4], [-0.8, 0.0, -0.4], [0.8, 0.0, -0.5]], 1.1)
    def fx5(sc, bi, bt, bu, ps):
        if bi < 5: return "PHONE(1,'r',%s,1);" % json.dumps(mid3)
        post = "PHONEAT([0,0.32,1.6],[0,1.15,-0.4],{bottle:0});__S.ph.bt.visible=true;__S.ph.bt.position.set(0,0,1.63);__S.ph.bt.scale.setScalar(0.9);"
        if bi == 6:
            j = max(0.0, math.sin(math.pi * (bt - 0.25) / 0.7)) if 0.25 <= bt < 0.95 else 0.0
            for i, (kl, kr) in enumerate(((30, 24), (26, 30), (34, 20))): ps[i]['kneeL'] = round(kl * j, 2); ps[i]['kneeR'] = round(kr * j, 2)
            post += "JUMP(0,%.3f);JUMP(1,%.3f);JUMP(2,%.3f);" % (0.34 * j, 0.3 * j, 0.4 * j)
        return post
    SCN('5 셀카 타임', G3, [
        LN_('B', "Okay. We have no exit plan. So... selfie!", "좋아. 탈출 계획은 없어. 그러니까… 셀카!", cam=AIMC(1, 1.0, 0.3, fov=32), p={1: BPH}, lk={1: ph3}),
        LN_('K', "Seriously?", "진심이야?", cam=AIMC(0, 1.0, 0.25), p={0: Q(None, None, 'aloof')}),
        A(1.1, cam=selw, p={1: BPH, 0: Q(LA('CHEEK'), RA('VSIGN'), (('pout', 0.8),)), 2: Q(LA('HEART'), None, 'sexy', extra=(0, 0, -10))}, lk={0: ph3, 1: ph3, 2: ph3}),
        A(1.0, cam=selw, p={0: Q(None, RA('CHEEK'), (('wide', 0.5), ('pout', 0.8)), extra=(0, 0, -6)), 2: Q(LA('BLOWKISS'), None, 'pout', extra=(0, 0, -10))}, lk={0: ph3, 1: ph3, 2: ph3}),
        A(1.0, cam=selw, p={0: Q(LA('VSIGN'), RA('VSIGN'), 'smug'), 2: Q(None, RA('CHEEK'), 'sexy', extra=(0, 0, -8))}, lk={0: ph3, 1: ph3, 2: ph3}),
        LN_('B', "Pose! Pose! Jump!", "포즈! 포즈! 점프!", cam=jcam, place=G19_, p={0: Q(BA('ARMSUPV')[0], BA('ARMSUPV')[1], 'wide'), 1: Q(LA('HIPR'), RA('VSIGN'), 'smug'), 2: Q(LA('VSIGN'), RA('VSIGN'), 'smug')},
          seq=[(0.7, {0: Q(LA('HEART'), RA('HIPR'), 'pout'), 1: Q(BA('HEARTUP')[0], BA('HEARTUP')[1], 'pout'), 2: Q(BA('BEHINDHEAD')[0], BA('BEHINDHEAD')[1], 'sexy')})],
          lk={0: PH19, 1: PH19, 2: PH19}, tail=0.1),
        A(1.3, cam=jcam, p={0: Q(BA('ARMSUPV')[0], BA('ARMSUPV')[1], (('wide', 0.8), ('pout', 0.3)), lean=(-6, 0, 0)), 1: Q(LA('FISTUP'), RA('FISTUP'), 'wide'), 2: Q(LA('FISTUP'), RA('VSIGN'), 'sexy')}, lk={0: PH19, 1: PH19, 2: PH19}, tr=0.18),
    ], "SET('room');", {0: Q(), 1: BPH, 2: Q()}, fx=fx5, wide=selw)
    # 6~8 진실 게임: 전구 아래 둘러앉음
    C3 = {0: [-0.55, 0.3, 120], 1: [0.55, 0.3, -120], 2: [0.0, -0.55, 0]}
    circ = FIX((0.0, 2.05, 1.95), (0.0, 0.45, -0.1), 50)
    two02 = FIX((-0.15, 1.15, 1.35), (-0.3, 0.65, -0.15), 44)
    sitp = {i: Q() for i in range(3)}; yo3 = {i: SITB for i in range(3)}; fh3 = {0: 0.85, 1: 0.85, 2: 0.85}
    SCN('6 진실 게임', C3, [
        A(2.4, cam=circ, p={1: Q(None, None, 'annoy')}),
        LN_('B', "I'm bored. Truth game. No lying. Princess rules.", "심심해. 진실 게임. 거짓말 금지. 공주 규칙.", cam=AIMC(1, 0.95, 0.25), p={1: Q(None, RA('INDEXUP'), 'smug')}),
        LN_('B', "Princess rules mean I go first. K. Is it true Blackray sent you flowers?", "공주 규칙은 내가 먼저란 뜻이야. K. 블랙레이가 너한테 꽃 보낸 거 진짜야?", cam=AIMC(1, 0.95, 0.25), p={1: Q(None, RA('POINTF'), 'smug')}, to=0),
        LN_('K', "He sends everyone flowers.", "걔는 아무한테나 꽃 보내.", cam=AIMC(0, 0.95, -0.25), p={0: Q(None, None, 'aloof'), 1: Q()}, to=1),
        LN_('B', "He doesn't send me flowers.", "나한텐 안 보내던데.", cam=AIMC(1, 0.95, 0.25), p={1: Q(None, None, (('pout', 0.8), ('sad', 0.4)))}, to=0),
    ], "SET('room',{bulb:0.75});", sitp, yo=yo3, fh=fh3, wide=circ)
    SCN('7 K의 차례', C3, [
        LN_('S', "My turn to ask. K. Is there someone you like?", "내가 물을게. K. 좋아하는 사람 있어?", cam=AIMC(2, 0.95, 0.25), p={2: Q(None, None, 'focus')}, to=0),
        A(2.2, cam=AIMC(0, 0.9, -0.2, fov=28, push=0.12), p={0: Q(None, None, (('sad', 0.4), ('aloof', 0.4)))}, lk={0: W(C3[0], [-0.9, 1.4, 0.6]), 1: WTF(C3[0], 0.85), 2: WTF(C3[0], 0.85)}),
        LN_('K', "No.", "아니.", cam=AIMC(0, 0.95, -0.25), p={0: Q(None, None, 'aloof')}, to=2, tail=0.5),
        LN_('B', "Liar. Your ear turned red.", "거짓말. 귀 빨개졌어.", cam=AIMC(1, 0.95, 0.25), p={1: Q(None, RA('POINTF'), 'smug')}, to=0),
        LN_('K', "It's cold in here.", "여기 추워서 그래.", cam=AIMC(0, 0.95, -0.25), p={0: Q(None, None, 'annoy', extra=(-25, 0, 0)), 1: Q(None, None, 'smug')}, lk={0: W(C3[0], [0.8, 0.9, 0.6])}),
        A(2.4, cam=AIMC(2, 0.9, 0.2, fov=30, push=0.1), p={2: Q(None, None, 'sad')}, lk={2: W(C3[2], [0, 0.35, 0.35])}),
    ], "SET('room',{bulb:0.75});", sitp, yo=yo3, fh=fh3, wide=circ)
    SCN('8 세리나의 차례', C3, [
        LN_('K', "Fine. Serena. Same question.", "좋아. 세리나. 같은 질문.", cam=AIMC(0, 0.95, -0.25), p={0: Q(None, None, 'focus'), 2: Q(None, None, 'sad')}, to=2, lk={2: W(C3[2], [0, 0.35, 0.35])}),
        A(2.6, cam=two02, lk={2: W(C3[2], [-0.7, 0.7, 0.6])}),
        LN_('S', "There is someone.", "있어.", cam=AIMC(2, 0.95, 0.25), p={2: Q(None, None, 'sad')}, lk={2: W(C3[2], [-0.4, 0.5, 0.6])}, tail=0.7),
        LN_('S', "I can never tell.", "절대 말 못 해.", cam=AIMC(2, 0.95, 0.25), lk={2: W(C3[2], [-0.4, 0.5, 0.6])}),
        LN_('B', "Is it Blackray? It's Blackray, isn't it. Everyone likes Blackray.", "블랙레이야? 블랙레이지? 다들 블랙레이 좋아하잖아.", cam=AIMC(1, 0.95, 0.25), p={1: Q(None, RA('POINTF'), 'smug')}, to=2),
        LN_('S', "Stop it, Bess!", "그만해, 베스!", cam=AIMC(2, 0.95, 0.25), p={2: Q(None, RA('STOP'), 'frown'), 1: Q(None, None, 'wide')}, to=1),
    ], "SET('room',{bulb:0.75});", sitp, yo=yo3, fh=fh3, wide=circ)
    # 9 좁아지는 방: 벽이 천천히 다가옴, 전구 깜빡임
    G9 = {0: [-0.38, 0.1, 25], 1: [0.0, -0.15, 0], 2: [0.4, 0.1, -25]}
    w9 = FIX((0.15, 1.3, 1.35), (0.0, 1.15, -0.4), 62, 0.0)
    def fx9(sc, bi, bt, bu, ps):
        u = sc['lt'] / sc['dur']; s = 1 - 0.38 * sm(u)
        fl = 0.55 + 0.25 * math.sin(sc['lt'] * 23) * math.sin(sc['lt'] * 7.3) - (0.35 if (sc['lt'] * 1.7) % 2.3 < 0.12 else 0)
        return "SET('room',{s:%.4f,bulb:%.3f});" % (s, max(0.2, fl))
    SCN('9 좁아지는 방', G9, [
        A(2.8, cam=w9, p={0: Q(None, None, 'wide'), 1: Q(None, None, 'wide'), 2: Q(None, None, 'frown')}, lk={0: [-1.4, 1.6, -0.5], 1: [0, 2.0, -1.4], 2: [1.4, 1.5, -0.4]}),
        LN_('B', "Tell me the walls are not moving.", "벽이 안 움직인다고 해 줘.", cam=AIMC(1, 0.9, 0.2, fov=34), p={1: Q(BA('PLEAD')[0], BA('PLEAD')[1], 'wide')}, lk={0: [-1.4, 1.5, -0.5]}),
        LN_('K', "The walls are moving.", "벽이 움직여.", cam=AIMC(0, 0.9, -0.2, fov=34), p={0: Q(LA('GUARD'), None, 'wide')}, lk={0: [-1.4, 1.5, -0.5]}),
        LN_('S', "This isn't a prank anymore. Something's wrong with the spell.", "이제 장난이 아니야. 마법이 뭔가 잘못됐어.", cam=AIMC(2, 0.9, 0.2, fov=34), p={2: Q(None, RA('STOP'), 'frown')}, lk={2: [1.4, 1.4, -0.4]}),
        A(1.4, cam=w9, p={1: Q(BA('EARSCOVER')[0], BA('EARSCOVER')[1], 'wide')}),
    ], "", {i: Q() for i in range(3)}, fx=fx9, wide=w9)
    # 10 K가 앉는다(방이 반으로 줄어 있음)
    s = 0.5; z0 = -2.27 * s + 0.3; G10 = {2: [0.35, z0, -12], 0: [-0.1, z0 + 0.04, 10]}
    w10 = FIX((0.25, 0.95, 0.75), (0.12, 0.6, z0 + 0.1), 46, 0.06)
    KH = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7]); SH_ = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7])
    SCN('10 K가 앉는다', G10, [
        A(2.6, cam=w10, p={2: Q(None, None, 'sad')}, lk={2: W(G10[2], [0.1, 0.3, 0.5]), 0: WTF(G10[2], 0.82)}),
        A(1.6, cam=FIX((-0.25, 1.0, 0.6), (0.12, 0.6, z0 + 0.1), 42), p={0: Q(KH, None), 2: Q(None, SH_, 'wide')}, lk={2: W(G10[2], [0.1, 0.3, 0.5]), 0: W(G10[0], [0, 0.82, 1])}),
        LN_('S', "...What are you doing?", "…뭐 해?", cam=AIMC(2, 0.8, 0.2, fov=32), p={2: Q(None, SH_, (('wide', 0.5), ('sad', 0.3)))}, to=0),
        LN_('K', "Nothing. Just sitting.", "아무것도. 그냥 앉아 있어.", cam=AIMC(0, 0.8, -0.2, fov=32), lk={0: W(G10[0], [0, 0.85, 1])}),
        A(2.6, cam=w10, p={2: Q(None, SH_, (('sad', 0.5), ('wide', 0.3)))}, lk={2: WTF(G10[0], 0.82), 0: W(G10[0], [0, 0.85, 1])}),
    ], "SET('room',{s:0.5,bulb:0.6});", {0: Q(), 2: Q(None, None, 'sad')}, yo={0: LEGOUT, 2: SITB}, fh={0: 0.82, 2: 0.82}, wide=w10)
    # 11 세 손
    z0 = -2.27 * 0.5 + 0.32; G11 = {0: [-0.46, z0, 0], 2: [0.0, z0, 0], 1: [0.46, z0, 0]}
    HR = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7]); HL = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7])
    w11 = FIX((0.0, 1.05, 1.3), (0.0, 0.62, z0 + 0.3), 50, 0.05)
    SCN('11 세 손', {**G11, 1: [0.85, 0.15, -150]}, [
        A(2.4, cam=FIX((-0.2, 1.25, 1.45), (0.35, 0.6, -0.4), 50), lk={1: WTF(G11[2], 0.82)}, p={1: Q(None, None, 'sad')}),
        A(1.0, cam=w11, place={1: G11[1]}, yo={1: LEGOUT}, fh={1: 0.82}, p={1: Q(None, None, 'sad')}, lk={1: WTF(G11[2], 0.82), 2: WTF(G11[1], 0.82)}),
        LN_('B', "I'm sorry. For the flowers thing. And the Blackray thing. And the rooftop thing.", "미안해. 꽃 얘기도. 블랙레이 얘기도. 옥상 일도.", cam=AIMC(1, 0.85, -0.2, fov=32), p={1: Q(None, None, 'sad')}, to=2),
        A(3.0, cam=w11, p={0: Q(HL, None, 'sad'), 2: Q(HL, HR, 'sad'), 1: Q(None, HR, 'sad')}, fastblink=(1,), lk={0: WTF(G11[2], 0.82), 1: WTF(G11[2], 0.82), 2: W(G11[2], [0, 0.6, 0.8])}),
    ], "SET('room',{s:0.5,bulb:0.6});", {0: Q(KH, None, 'sad'), 2: Q(None, SH_, 'sad')}, yo={0: LEGOUT, 2: LEGOUT, 1: SITB}, fh={0: 0.82, 2: 0.82, 1: 0.85}, wide=w11)
    # 12 문: 세리나 손에서 빛이 흘러 벽에 문을 그림
    W2 = -2.27; G12 = {0: [0.46, 0.3, 180], 1: [0.0, 0.42, 180], 2: [-0.46, 0.3, 180]}
    HR = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7]); HL = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7])
    back12 = FIX((0.9, 1.35, 1.9), (0.0, 0.8, -0.3), 46, 0.05)
    hand = [-0.23, 0.4, 0.25]
    def fx12(sc, bi, bt, bu, ps):
        o = {'s': 1.0, 'bulb': 0.35}
        g = min(1, sc['lt'] / 2.0); o['glow'] = [hand]
        if bi >= 1:
            u1 = min(1, (bt / 2.0) if bi == 1 else 1); a = [-0.23, 0.02, 0.2]; b = [-0.1, 0.02, W2 + 0.02]
            seg = [[a, J(np.array(a) + (np.array(b) - np.array(a)) * u1)]]
            if bi > 1 or (bi == 1 and bt > 2.0):
                u2 = min(1, (bt - 2.0) / 0.8) if bi == 1 else 1; seg.append([b, [-0.1, 0.02 + 0.58 * u2, W2 + 0.01]])
            o['lines'] = seg
        if bi >= 5: o['open'] = [0]
        p = "SET('room',%s);" % json.dumps(o)
        if 4 == bi: p += "DOOR(%.3f,1);" % min(1, bt / 2.6)
        elif 2 <= bi < 4: p += "DOOR(0.05,1);"
        elif bi >= 5: p += "DOOR(1,%.2f);" % max(0, 1 - bt)
        return p
    SCN('12 문', G12, [
        A(2.6, cam=FIX((-0.5, 0.95, -0.85), (-0.25, 0.5, 0.25), 44, 0.08), p={2: Q(None, HR, 'wide'), 1: Q(HL, HR, 'wide'), 0: Q(HL, None, 'wide')}, lk={0: hand, 1: hand, 2: hand}),
        A(3.0, cam=back12, lk={0: [0, 0.6, W2], 1: [0, 0.6, W2], 2: [0, 0.6, W2]}),
        LN_('S', "I didn't do anything.", "난 아무것도 안 했어.", cam=AIMC(2, 0.9, 0.2, fov=34), p={2: Q(None, HR, 'wide')}, to=0),
        LN_('K', "Then don't stop.", "그럼 멈추지 마.", cam=AIMC(0, 0.9, -0.2, fov=34), p={0: Q(HL, None, 'focus')}, to=2),
        A(3.0, cam=back12, lk={0: [0, 1.0, W2], 1: [0, 1.0, W2], 2: [0, 1.0, W2]}),
        A(2.2, cam=FIX((0.5, 1.1, 0.9), (0.0, 1.0, W2), 50, 0.08), lk={0: [0, 1.2, W2], 1: [0, 1.2, W2], 2: [0, 1.2, W2]}),
    ], "", {0: Q(HL, None, 'wide'), 1: Q(HL, HR, 'wide'), 2: Q(None, HR, 'wide')}, yo={i: SITB for i in range(3)}, fh={0: 0.85, 1: 0.85, 2: 0.85}, fx=fx12, wide=back12)
    # 13 문 앞의 픽시: K가 안음
    kp = [0.0, W2 + 0.72, 180]; pp = [0.02, W2 + 0.42, 0]
    K0 = [0.2, W2 + 1.75, 175]
    KHUG = Q(ARM([-0.22, -0.2, 0.45], [1, -0.5, 0], [-0.8, 0, 0.5]), ARM([0.22, -0.25, 0.45], [-1, -0.5, 0], [0.8, 0, 0.5]), 'sad', extra=(22, 0, 0))
    PHUG = Q(ARM([-0.2, -0.45, 0.4], [1, -0.4, 0], [-0.8, 0, 0.5]), ARM([0.2, -0.45, 0.4], [-1, -0.4, 0], [0.8, 0, 0.5]), extra=(-22, 0, 0))
    hug = FIX((1.5, 1.5, W2 + 1.15), (0.0, 1.3, W2 + 0.57), 30, 0.06)
    SCN('13 문 앞의 픽시', {0: K0, 3: pp, 1: [-1.0, W2 + 1.6, 150], 2: [-0.55, W2 + 1.9, 165]}, [
        A(2.6, cam=FIX((0.9, 1.45, W2 + 2.8), (0.0, 1.15, W2 + 0.5), 44, 0.05), lk={0: WTF(pp, 1.45), 1: WTF(pp, 1.45), 2: WTF(pp, 1.45), 3: [0, 1.5, W2 + 2.5]}),
        LN_('P', "...Sorry. I didn't know it would grow.", "…미안. 이렇게 커질 줄 몰랐어.", cam=AIMC(3, 0.85, 0.2, fov=32), to=0, tail=0.6),
        A(1.0, cam=FIX((1.3, 1.6, W2 + 2.4), (0.1, 1.2, W2 + 1.0), 40), lk={3: WTF(K0, 1.56)}),
        LN_('K', "We're sorry too. We were mean.", "우리도 미안해. 우리가 못됐었어.", cam=hug, place={0: kp}, p={0: KHUG}, lk={0: WTF(pp, 1.45), 3: WTF(kp, 1.45)}),
        A(2.0, cam=hug, p={3: PHUG}, lk={0: WTF(pp, 1.45), 3: WTF(kp, 1.45)}, tr=0.9),
        LN_('P', "I hate that you're nice.", "네가 착한 게 싫어.", cam=FIX((-1.3, 1.5, W2 + 1.2), (0.0, 1.3, W2 + 0.57), 30, 0.06), lk={0: WTF(pp, 1.45), 3: WTF(kp, 1.45)}),
    ], "SET('room',{s:1,bulb:0.4,open:[0]});WINGS(3,1);", {0: Q(None, None, 'sad'), 3: Q(None, None), 1: Q(LA('HEART'), None, 'wide'), 2: Q(None, None, 'focus')})
    # 14 단체 셀카
    z = W2 + 0.55; G4 = {1: [-0.56, z + 0.06, 12], 3: [-0.19, z, 4], 0: [0.19, z, -4], 2: [0.56, z + 0.06, -12]}
    mid = [0.0, 1.5, z]; phb = W(G4[1], [-0.48, 1.74, 0.5])
    g14 = FRC((0.25, 1.55, z + 2.4), [[-0.9, 1.8, z], [0.8, 1.8, z], [-0.7, 0.9, z], [0.8, 0.9, z]], 1.08)
    BSEL = Q(LA('HIPR'), SELF_R, (('pout', 0.8),), extra=(0, 0, 8))
    lk14 = {0: phb, 1: phb, 2: phb, 3: phb}
    SCN('14 단체 셀카', G4, [
        LN_('B', "Wait. Wait! Before anyone leaves. Selfie!", "잠깐. 잠깐! 아무도 가지 마. 셀카!", cam=AIMC(1, 1.0, 0.25, fov=32), p={1: BSEL}, lk={1: phb}),
        LN_('P', "Can I be in the middle?", "나 가운데 서도 돼?", cam=AIMC(3, 0.9, 0.2, fov=32), to=0),
        LN_('K', "You're always in the middle, Pixie.", "넌 늘 가운데야, 픽시.", cam=AIMC(0, 0.95, -0.2, fov=32), to=3),
        A(1.0, cam=g14, p={3: Q(LA('VSIGN'), RA('VSIGN')), 0: Q(LA('CHEEK'), None, 'smug'), 2: Q(None, RA('VSIGN'), 'focus')}, lk=lk14),
        A(1.4, cam=('pov', [0.12, 1.42, z], 60), flash=1, lk=lk14, still=1),
    ], "SET('room',{s:1,bulb:0.3,open:[0]});PHONE(1,'r',%s,1);WINGS(3,0);" % json.dumps(mid), {1: BSEL, 3: Q(), 0: Q(None, None, 'focus'), 2: Q(None, None, 'focus')}, wide=g14)
    # 15 확대: 밖의 벤치, 세리나 혼자 사진을 열고 K만 남을 때까지 확대(사진 칸은 단체 셀카 장면을 휴대폰 시점으로 다시 찍음)
    bp = [0.15, 0.05, 0]
    SPH = Q(None, (arm([-0.15, -0.3, 0.9], [-0.8, -1, 0], [0, 0.4, 0.9], [0.1, 0.9, 0.3]), 'phone'), 'sad', lean=(12, 0, 0))
    phw = W(bp, [-0.05, 0.98, 0.35])
    def fx15(sc, bi, bt, bu, ps):
        return "{const g=__S.MS[2].g2;if(g.userData.yb==null)g.userData.yb=g.position.y+0.42;g.position.y=g.userData.yb;const pb=__S.MS[2].BB.pelvis;if(pb){if(pb.userData.pb==null)pb.userData.pb=pb.position.clone();pb.position.copy(pb.userData.pb)}g.updateWorldMatrix(true,true)};PHONE(2,'r',%s,0);" % json.dumps(W(bp, [0, 1.4, 0.2])) if bi != 1 else ''
    path = [mid, WTF(G4[1], 1.52), WTF(G4[3], 1.4), WTF(G4[0], 1.5), WTF(G4[0], 1.52)]
    SCN('15 확대', {2: bp}, [
        A(2.8, cam=FIX((1.3, 1.35, 2.6), (0.1, 0.85, 0.0), 38, 0.06), p={2: SPH}, lk={2: phw}),
        A(5.0, ref=(13, 4), cam=('zoom', path, 60, 9), photo=1, clothed=False),
        A(2.8, cam=AIMC(2, 0.85, 0.25, fov=30, push=0.1), p={2: SPH}, lk={2: phw}),
        A(1.4, cam=AIMC(2, 0.85, 0.25, fov=30, push=0.05), p={2: Q(None, None, 'sad')}, lk={2: W(bp, [0.3, 1.2, 2.0])}, tr=0.8),
    ], "SET('bench');", {2: SPH}, yo={2: SITCH}, fh={2: 0.82}, raise_={2: 0.42}, clothed=True, fx=fx15)
    # 16 쿠키: 세리나가 앉았던 바닥에 그을린 손바닥 자국
    SCN('16 표식', {}, [
        A(4.2, cam=FIX((0.1, 1.25, 1.35), (-0.46, 0.0, 0.3), 40, 0.25)),
        A(1.8, black=1, cam=FIX((0.1, 1.25, 1.35), (-0.46, 0.0, 0.3), 40, 0.0)),
    ], "SET('room',{s:1,bulb:0.3,mark:[-0.46,0.3,0.4]});", {})

if VER == '10': exec(open(G0 + '/lf_motion10.py').read())
{'5': v5, '10': lambda: v10()}[VER]()

# ---------- 시간표 ----------
LEAD = 0.22; TAIL = 0.45; TITLE = 3.0; TR = 0.45
LN = []
for sc in SC:
    for b in sc['beats']:
        if b['kind'] == 'line': b['n'] = len(LN); LN.append([VKEY[b['who']], 'en-gb' if b['who'] == 'B' else 'en-us', b['en']])
if MODE == 'lines':
    os.makedirs(VDIR, exist_ok=True); json.dump(LN, open(VDIR + '/lines.json', 'w'), ensure_ascii=False, indent=0); print(len(LN), 'lines'); sys.exit()
import soundfile as sf
def vdur(n):
    fs = sorted(glob.glob(f'{VDIR}/l{n:02d}_*.wav')); return sf.info(fs[0]).duration if fs else 1.5
t = TITLE; VOX = []; SUB = []; BEATS = []
for si, sc in enumerate(SC):
    sc['t0'] = t
    for bi, b in enumerate(sc['beats']):
        if b['kind'] == 'line':
            d = vdur(b['n']); b['dur'] = LEAD + d + b.get('tail', TAIL)
            VOX.append((round(t + LEAD, 3), round(t + LEAD + d, 3), b['n'], WHO[b['who']]))
            SUB.append((round(t, 3), round(t + b['dur'], 3), '%s: %s' % (EN[b['who']], b['en']), '%s: %s' % (KO[b['who']], b['ko'])))
        b['t0'] = t; t += b['dur']; BEATS.append((si, bi))
    sc['dur'] = t - sc['t0']
DUR = round(t, 3); NF = int(round(DUR * FPS))
# ---------- 상태(자리·자세·앉기)를 박자마다 이어 받기 ----------
for sc in SC:
    pl = dict(sc['place']); ps = {i: sc['base'].get(i, Q()) for i in range(NMOD)}; yo = dict(sc['yo']); fh = dict(sc['fh'])
    for b in sc['beats']:
        b['prev'] = (dict(pl), {i: ps[i] for i in ps})
        pl.update(b.get('place', {})); yo.update(b.get('yo', {})); fh.update(b.get('fh', {}))
        yo = {k: v for k, v in yo.items() if v is not None}   # yo={사람: None}이면 다시 섬(2026-12-14 단셀10)
        for i, p in b.get('p', {}).items(): ps[i] = p
        b['pl'] = dict(pl); b['ps'] = dict(ps); b['yoS'] = dict(yo); b['fhS'] = dict(fh)
        b['cut'] = bool(b.get('place')) or bool(b.get('yo'))
# ---------- 입 모양 ----------
aud = {}; TRK = {}
def load_trk():
    for (t0, t1, n, w) in VOX:
        fs = sorted(glob.glob(f'{VDIR}/l{n:02d}_*.wav'))
        if not fs: continue
        a, sr = sf.read(fs[0]); tf = tempfile.NamedTemporaryFile(suffix='.f32', delete=False); np.asarray(a, np.float32).tofile(tf.name)
        TRK[n] = json.loads(subprocess.run(['node', G0 + '/talkshape.js', tf.name, str(sr), str(FPS)], capture_output=True, text=True).stdout); os.unlink(tf.name)
MO = json.loads(os.environ.get('MOUTHD', '{"o":0.22,"p0":0.04,"p":0.4,"u":0.25,"c":0.12,"d":0.15}'))   # 사용자 선택 B
def trk(i, t):
    for (t0, t1, n, w) in VOX:
        if w == i and t0 <= t < t1 and n in TRK:
            k = min(int((t - t0) * FPS), len(TRK[n]['open']) - 1); return TRK[n]['open'][k], TRK[n]['round'][k]
    return 0.0, 0.0
def mouth_fm(o, r):
    if o < 0.02: return []
    rp, rn = max(r, 0), max(-r, 0)
    return [['xmo', round(MO['o'] * o, 3)], ['xmp', round(MO['p0'] + MO['p'] * rp * min(1, o * 2), 3)], ['xmu', round(MO['u'] * rn * min(1, o * 2), 3)],
            ['xmc', round(MO['c'] * rn * min(1, o * 2), 3)], ['xmd', round(MO['d'] * rn * min(1, o * 2), 3)]]
def blink(i, t, fast=False):
    if fast: ph = (t + i * 0.3) % 0.55; return math.sin(math.pi * ph / 0.14) if ph < 0.14 else 0
    ph = (t + i * 1.3) % (3.1 + 0.4 * i); return math.sin(math.pi * ph / 0.16) if ph < 0.16 else 0
# ---------- 한 프레임 ----------
def where(t):
    k = 0
    for j, (si, bi) in enumerate(BEATS):
        if SC[si]['beats'][bi]['t0'] <= t + 1e-9: k = j
    return BEATS[k]
def FHW(sc, b, i): return b['fhS'][i] + sc['raise_'].get(i, 0)
def look_t(sc, b, i, pl):
    lk = b.get('lk', {}); v = None
    if i in lk:
        v = lk[i]; v = WTF(pl[v], FHW(sc, b, v)) if isinstance(v, int) else list(v)
    elif b['kind'] == 'line':
        s = WHO[b['who']]
        if i != s and pl[i] != FARP[i]: v = WTF(pl[s], FHW(sc, b, s))
        elif i == s and 'to' in b: v = WTF(pl[b['to']], FHW(sc, b, b['to']))
    if v is not None:   # POSE는 선 자세 머리 높이로 고개 각도를 재므로, 앉은 사람은 그 차이만큼 목표를 올림(누운 사람은 그대로)
        fh = b['fhS'][i]
        if 0.6 <= fh < FH0[i] - 0.05: v = [v[0], v[1] + FH0[i] - fh - sc['raise_'].get(i, 0), v[2]]
    return v
def clothed_of(sc, b): return b.get('clothed', sc['clothed'])
GAMEIDX = lambda cl: (1, 2, 3, 4) if cl else (3, 4)
def frame(t):
    si, bi = where(t); sc = SC[si]; b = sc['beats'][bi]
    if 'ref' in b:   # 앞 장면의 한 박자를 멈춘 사진처럼 다시 찍음(확대 장면)
        rs, rb = b['ref']; src = SC[rs]['beats'][rb]; u = (t - b['t0']) / b['dur']
        f = frame(src['t0'] + 0.5)
        path, f0, f1 = b['cam'][1], b['cam'][2], b['cam'][3]; x = sm(u) * (len(path) - 1); k = min(int(x), len(path) - 2); w = sm(x - k)
        tg = J(np.array(path[k]) * (1 - w) + np.array(path[k + 1]) * w); fov = f0 * (f1 / f0) ** sm(u)
        f['post'] = f['_pre']
        f['post'] += "POV(%s,%.2f);" % (json.dumps(tg), fov); f['meta'] = dict(scene=si, beat=bi, photo=1, clothed=False); return f
    bt = t - b['t0']; bu = bt / b['dur']; sc['lt'] = t - sc['t0']
    pl = b['pl']; cl = clothed_of(sc, b)
    # 자세: 박자 시작에서 tr초 동안 앞 박자 → 이 박자(자리·앉기가 바뀌면 바로). seq는 박자 안의 추가 키
    keys = [(0.0, b['ps'])] + [(dt, {**b['ps'], **pp}) for dt, pp in b.get('seq', [])]
    kk = 0
    for j, (dt, _) in enumerate(keys):
        if bt >= dt: kk = j
    tr = b.get('tr', TR)
    if kk == 0: prev = b['prev'][1]; x = 1.0 if b['cut'] or bi == 0 else sm(bt / tr)
    else: prev = keys[kk - 1][1]; x = sm((bt - keys[kk][0]) / 0.25)
    cur = keys[kk][1]
    ps = [mixp(prev[i], cur[i], x) for i in range(NMOD)]
    # 고개: 0.4초 평균으로 부드럽게(같은 장면 안)
    for i in range(NMOD):
        acc = []
        for k in range(6):
            tt = t - 0.4 * k / 5
            if tt < sc['t0']: break
            s2, b2i = where(tt); b2 = SC[s2]['beats'][b2i]
            if s2 != si: break
            v = look_t(sc, b2, i, b2['pl'])
            if v is None: v = W(b2['pl'][i], [0, FH0[i], 2.0])
            acc.append(np.array(v, float))
        ps[i]['look'] = J(np.mean(acc, 0)) if acc else J(W(pl[i], [0, FH0[i], 2.0]))
    post = sc['post'] + ''.join(YO(i, Y) for i, Y in b['yoS'].items())
    sc['_t'] = t
    if sc['fx']: post += sc['fx'](sc, bi, bt, bu, ps)
    if b.get('wings'): post += "WINGS(3,%.3f);" % (1 + 0.25 * math.sin(bt * 31))
    if os.environ.get('MHOFF') != '1':   # MakeHuman 자료실 포즈(단셀8): 박자 키 mh={사람: '이름' 또는 ('이름', 거울)}. 새로 들어오면 0.45초 섞어 들어가고, 빠지면 섞어 빠짐
        pb = sc['beats'][bi - 1].get('mh', {}) if bi > 0 and not b.get('cut') else {}
        cm = b.get('mh', {}); u = sm(bt / 0.45)
        for i in set(cm) | set(pb):
            if i in b['yoS']: continue   # 앉거나 누운 사람에게는 넣지 않음(선 자세라 몸이 일어섬)
            v = cm.get(i) or pb.get(i); nm, mr = (v, 0) if isinstance(v, str) else (v[0], v[1])
            w = (1.0 if pb.get(i) == cm.get(i) else u) if i in cm else 1 - u
            if w > 0.001: post += "MHPOSE(%d,%s,{m:%d,w:%.3f});" % (i, json.dumps('mh_' + nm), mr, w)
    gm = GAMEIDX(cl); gpost = ''
    # 게임 모델 골반 자리 되돌리기(옷 입은 세리나가 앉기(yoga)를 이어 찍으면 골반이 프레임마다 쌓여 떠오름. lf_sets YRESET은 3번 이후만 되돌림)
    post = "__S.MS.forEach((m,i)=>{if(!%s.includes(i))return;const p=m.BB.pelvis;if(!p)return;if(!p.userData.q0)p.userData.q0=p.position.clone();p.position.copy(p.userData.q0);m.g2.updateWorldMatrix(true,true)});" % json.dumps(list(gm)) + post
    for i in range(NMOD):
        fm = [x_ for x_ in ps[i]['fm'] if x_[0] not in ('talk', 'blink')]
        o, r = trk(i, t)
        if i in gm: gpost += "GMOUTH(%d,%.3f,%.3f);" % (i, min(1, o * 0.9), r)
        else: fm += [x_ for x_ in mouth_fm(o, r) if x_[1] > 0.005]
        if i not in sc.get('noblink', ()) and not any(x_[0] == 'blink' and x_[1] > 0.5 for x_ in ps[i]['fm']):
            bb = blink(i, t, i in b.get('fastblink', ()))
            if bb > 0: fm.append(['blink', round(bb, 3)])
        else: fm = [x_ for x_ in ps[i]['fm'] if x_[0] == 'blink'] + [x_ for x_ in fm if x_[0] != 'blink']
        ps[i]['fm'] = fm; ps[i]['sy'] = 0.15
        ex = ps[i]['extra']; sh = b.get('shake', {}).get(i, 0)
        ps[i]['extra'] = [round(ex[0] + 2.0 * math.sin(t * 1.3 + i) + sh * 0.6 * math.sin(t * 29 + i), 3), round(ex[1] + 1.5 * math.sin(t * 1.1 + 2 * i) + sh * math.sin(t * 17 + i), 3), ex[2]]
        if sh: ps[i]['lean'] = [round(ps[i]['lean'][0] + sh * 0.8 * abs(math.sin(t * 9 + i)), 3), ps[i]['lean'][1], ps[i]['lean'][2]]
    cam = b['cam']; c, tg, fov = (0, 1.5, 3), (0, 1.3, 0), 40; aim = ''
    if cam[0] == 'fix':
        c0, tg, fov, push = np.array(cam[1], float), cam[2], cam[3], cam[4]; c = J(c0 + (np.array(tg) - c0) * push * sm(bu))
    elif cam[0] == 'aim':
        _, i, dd, sd, dy, tdy, fov, push = cam; dd = dd * (1 - push * sm(bu)); p_ = pl[i]
        if os.environ.get('REELK'): tdy -= -0.02 if dd < 0.7 else float(os.environ.get('REELTDY', '0.2'))   # 얼굴·근접샷은 거의 그대로(넓게 잡음)   # 릴스 세로: 인물을 위로 올려 하단 고정 자막이 얼굴·가슴에 안 걸리게(단셀10)
        off = fwdv(p_) * dd + leftv(p_) * sd + np.array([0, dy, 0]); aim = "AIM(%d,'head',%s,%.3f,%.2f);" % (i, json.dumps(J(off)), tdy, fov)
    elif cam[0] == 'pov': aim = "POV(%s,%.1f);" % (json.dumps(cam[1]), cam[2])
    base = ("Object.assign(FACES,{xmo:{'mouth-open':1},xmp:{'mouth-pursing':1},xmu:{'mouth-upward-retraction':1},xmc:{'mouth-corner-puller':1},xmd:{'mouth-depression-retraction':1}});"
            + BASE.replace("SET('room');", "") + "YRESET();")
    if os.environ.get('REELK'):   # 릴스 세로로 찍기(2026-12-14 단셀10): 가까운 컷/넓은 컷 세로 화각 배율 "가까움,넓음"
        rk = [float(x) for x in os.environ['REELK'].split(',')]; cl_ = ('f' if cam[2] < 0.7 else 'c') if cam[0] == 'aim' else (cam[5] if cam[0] == 'fix' and len(cam) > 5 else 'w')
        base = "window.__RK=%.3f;" % {'c': rk[0], 'w': rk[1], 'n': 1.0, 'f': rk[2] if len(rk) > 2 else 2.4}[cl_] + base
    return {"place": [pl[i] for i in range(NMOD)], "poses": ps, "post": base + post + gpost + aim, "_pre": base + post + gpost, "cam": J(c), "tgt": J(tg), "fov": fov,
            "meta": dict(scene=si, beat=bi, clothed=cl)}
if MODE == 'meta':
    segs = []
    for si, sc in enumerate(SC):
        for bi, b in enumerate(sc['beats']):
            segs.append(dict(scene=si, beat=bi, t0=round(b['t0'], 3), t1=round(b['t0'] + b['dur'], 3), black=b.get('black', 0), flash=b.get('flash', 0), photo=b.get('photo', 0), memory=b.get('memory', 0),
                             clothed=clothed_of(sc, b), title=sc['title'], aim=b['cam'][0] == 'aim' or (b['cam'][0] == 'fix' and len(b['cam']) > 5 and b['cam'][5] == 'c'), subpos=b.get('sub')))   # sub='top'|'low': 릴스 세로 자막 자리 직접 정함
    json.dump({'dur': DUR, 'nf': NF, 'title': TITLE, 'segs': segs, 'subs': SUB, 'vox': VOX, 'scenes': [(sc['title'], round(sc['t0'], 3), round(sc['dur'], 3)) for sc in SC]},
              open(ARGS[0], 'w'), ensure_ascii=False, indent=0)
    print('dur', DUR, 'frames', NF, 'lines', len(LN)); sys.exit()
load_trk()
sel = ARGS[1] if len(ARGS) > 1 else None
if sel and ':' in sel: a_, b_ = sel.split(':'); ts = [f / FPS for f in range(int(a_), int(b_))]
elif sel: ts = [float(x) for x in sel.split(',')]
else: ts = [f / FPS for f in range(int(TITLE * FPS), NF)]
out = []
for tt in ts:
    tt = max(tt, TITLE); out.append(frame(tt))
[o.pop('_pre', None) for o in out]; json.dump(out, open(ARGS[0], 'w')); print(len(out))
