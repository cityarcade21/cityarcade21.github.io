# 롱폼 모션 10분 판 장면표(2026-12-13 단셀6). lf_motion.py가 VER=10일 때 읽어 들인다(같은 이름 공간)
# 대사 글은 docs/longform/concrete_room_10min.md에서 그대로 읽음: X(장면 번호, 그 장면의 몇 번째 대사)
import re as _re
_MD = open(os.path.abspath(G0 + '/../../../../docs/longform/concrete_room_10min.md')).read()
_TX = {}
for _blk in _re.split(r'\n## Scene ', _MD)[1:]:
    _no = int(_blk.split('.')[0]); _ls = []; _rows = _blk.split('\n')
    for _k, _r in enumerate(_rows):
        _mm = _re.match(r'\*\*([A-Z]+):\*\* (.*)', _r)
        if _mm:
            _ko = _rows[_k + 1][2:].strip() if _k + 1 < len(_rows) and _rows[_k + 1].startswith('↳') else ''
            _ls.append(({'DEEPDARK': 'D', 'PIXIE': 'P', 'BESS': 'B', 'SERENA': 'S', 'K': 'K'}[_mm.group(1)], _mm.group(2).strip(), _ko))
    _TX[_no] = _ls
def X(sc, k, **kw):
    w, en, ko = _TX[sc][k]; return LN_(w, en, ko, **kw)

def v10():
    BOOK = "HOLD(4,'l','book');"
    # 1 오프닝(옥상, 옷)
    dd = [0.75, -0.35, -105]; px = [-0.15, -0.15, 78]
    tri = {0: [-1.55, -1.5, 35], 1: [-0.95, -1.75, 22], 2: [-0.35, -1.85, 8]}
    wide1 = FRC((0.9, 1.45, 3.6), [[-1.6, 1.75, -1.5], [-1.6, 0.0, -1.5], [0.9, 1.8, -0.35], [0.9, 0, -0.35], [-0.15, 0.0, -0.15]])
    PXR = ARM([0.25, -0.2, 0.9], [1, -0.4, 0], [0, 0.4, 0.9], None, 'open')
    DDB = ARM([0.15, -0.7, 0.5], [1, -0.4, 0], [0, 0.3, 1], None, 'grip')
    base = {4: Q(DDB, None, 'aloof'), 3: Q(None, None), 0: Q(LA('HIPR'), None, 'smug'), 1: Q(BA('CROSS')[0], BA('CROSS')[1], 'aloof'), 2: Q(None, None, 'aloof')}
    laugh = {0: 2.5, 1: 2.5, 2: 2.5}
    # 다리 힘 풀려 털썩 주저앉음(발뒤꿈치에 엉덩이, 등 살짝 구부정, 2026-12-14 단셀10 사용자: 딥다크 쪽으로 꿇는 게 아님)
    KNEELS = dict(**sp([0, 1, 0.22], [0, 1, 0.16], [0, 1, 0.1]), **sym(thigh=[0.12, -0.2, 1], calf=[0.02, -0.15, -1], foot=[0, 0.45, -0.9]))
    pxk = [-0.15, -0.15, 15]
    # 다양한 샷(2026-12-14 단셀10, 스킬 shot-variety): 단체·2인·3인·상체·얼굴·근접·시점·어깨 너머·후방·측면·위·아래를 섞음
    K_, B_, S_ = tri[0], tri[1], tri[2]; pxs = [-0.15, -0.15, 215]
    trio3 = [W(K_, [0, 1.62, 0]), W(K_, [0, 0.9, 0]), W(S_, [0, 1.62, 0]), W(S_, [0, 0.9, 0]), W(B_, [0, 1.75, 0])]
    SCN('1 그 눈빛', {**tri, 3: px, 4: dd}, [
        A(2.8, cam=FRC((2.4, 3.3, 2.8), [[-1.6, 1.7, -1.6], [-1.6, 0.0, -1.6], [0.9, 1.8, -0.35], [-0.3, 0, 0.1], [-0.4, 0, -1.9]], 1.1), p={3: Q(PXR, None, lean=(8, 0, 0))}, lk={3: [0.85, 0.95, -0.25]}, mh={2: 'model'}),   # 단체샷, 위에서
        X(1, 0, cam=CLOW(4, -0.4), p={4: Q(DDB, None, 'glare')}, to=3),   # 아래에서(딥다크 위압감)
        X(1, 1, cam=CPOV(dd, 1.68, px, 1.38), sub='low', p={3: Q(LA('STOP'), RA('STOP'), lean=(-4, 0, 0))}, shake={3: 1.6}, to=4),   # 딥다크 눈으로 본 픽시
        A(1.6, cam=FRC((1.9, 1.0, 1.7), [W(pxk, [0, 0.85, 0]), W(pxk, [0, 0, 0]), W(dd, [0, 1.75, 0]), W(dd, [0, 0, 0])], 1.15), place={3: pxk}, yo={3: KNEELS}, fh={3: 0.8}, p={3: Q(None, None, 'wide')}, lk={3: [0.1, 1.0, 2.5]}),   # 2인샷, 측면
        X(1, 2, cam=FRC((-0.75, 1.5, 0.5), trio3, 1.25), p={1: Q(LA('PALMSUP'), None, (('smug', 0.5), ('wide', 0.4)))}, lk={0: WTF(px, 0.8), 2: WTF(px, 0.8)}, to=3),   # 3인샷
        X(1, 3, cam=COTS(dd, 1.68, S_, 1.62), p={2: Q(LA('HIPR'), None, 'smug')}, to=4),   # 딥다크 어깨 너머 세리나
        X(1, 4, cam=CFACE(0), p={0: Q(None, RA('OFFER'), 'neutral')}, to=3),   # 얼굴샷
        A(1.3, cam=CBACK(1), yo={3: None}, fh={3: 1.45}, p={3: Q(None, None, 'wide')}, lk={3: [-0.9, 1.6, -1.7]}),   # 후방샷(베스 뒤에서 일어나는 픽시)
        A(1.0, cam=CECU(4), p={4: Q(DDB, None, 'glare')}, to=3),   # 근접샷(딥다크 눈빛)
        A(1.2, cam=CHIGH(3), yo={3: KNEELS}, fh={3: 0.8}, p={3: Q(None, None, 'wide')}, lk={3: [0.1, 1.0, 2.5]}, shake={3: 1.6}),   # 위에서(다시 주저앉는 픽시)
        A(1.6, cam=FRC((-0.7, 0.9, 0.3), trio3, 1.1), shake={0: 0.8, 1: 0.8, 2: 0.8}, p={0: Q(LA('HIPR'), None, 'smug'), 1: Q(BA('CROSS')[0], BA('CROSS')[1], 'smug'), 2: Q(None, None, 'smug')}),   # 3인샷, 아래에서(비웃음)
        X(1, 5, cam=CPOV(B_, 1.6, pxs, 0.8), sub='top', place={3: pxs}, p={3: Q(LA('HIPR'), RA('HIPR'), 'frown')}, to=1),   # 베스 눈으로 본 픽시
    ], "SET('roof');WINGS(3,1);" + BOOK, base, fh={3: 1.45}, clothed=True)
    # 2 픽시의 복수
    px2 = [1.0, 0.3, -110]; tri2 = {0: [-0.7, -0.2, 70], 1: [-0.3, -0.6, 60], 2: [-0.75, -0.95, 55]}
    wide2 = FRC((0.8, 1.45, 3.1), [[-1.2, 1.8, -0.9], [1.1, 1.75, 0.3], [-1.0, 0.0, -0.2], [1.1, 0.0, 0.3]])
    def fx2(sc, bi, bt, bu, ps):
        if bi >= 4 or (bi == 3 and bu > 0.45): return "SET('roof',{dust:[-0.55,-0.55,%.2f]});" % (0.45 + 0.35 * min(1, (bt if bi == 3 else 1.5) / 1.2))
        return ''
    SCN('2 픽시의 복수', {**tri2, 3: px2}, [
        A(1.8, cam=AIMC(3, 1.0, 0.25, fov=32), lk={3: WTF(tri2[1], 1.5)}, wings=1),
        X(2, 0, cam=AIMC(3, 1.0, 0.25, fov=32), to=1, wings=1),
        X(2, 1, cam=wide2, p={3: Q(None, RA('POINTF'))}, to=1),
        A(1.5, cam=wide2, p={3: Q(None, RA('SNAP'))}, lk={3: WTF(tri2[1], 1.4)}),
        X(2, 2, cam=wide2, p={0: Q(LA('STOP'), RA('STOP'), 'wide'), 1: Q(LA('GASP'), None, 'wide'), 2: Q(None, RA('PUSH2'), 'frown')}, to=3, tail=0.1),
        A(1.4, black=1, cam=wide2),
    ], "SET('roof');WINGS(3,1);", {0: Q(None, None, 'aloof'), 1: Q(None, None, 'smug'), 2: Q(None, None, 'aloof'), 3: Q()}, clothed=True, fx=fx2)
    # 3 깨어남(+ 베스가 깨어 신발·출구·체면 타령)
    kp = [-0.2, 0.35, 90]; sp_ = [0.8, 0.05, -100]; bp = [-1.1, -1.2, 30]
    two = FRC((1.35, 0.95, 2.1), [[-1.0, 0.2, 0.35], [0.7, 1.05, 0.2], [0.3, 0.0, 0.35]], 1.25)
    est = FIX((1.7, 2.1, 2.2), (-0.2, 0.3, -0.3), 52, 0.06)
    SREACH = ARM([-0.3, -0.75, 0.6], [-1, -0.4, 0], [0, -0.3, 1]); KF = WTF(kp, 0.3)
    bcam = FIX((0.2, 1.15, 0.2), (-1.1, 0.75, -1.2), 40, 0.06)
    SCN('3 깨어남', {0: kp, 2: sp_, 1: bp}, [
        A(2.6, cam=est, yo={2: SIDE}, p={2: Q(None, None, 'blink')}),
        A(1.4, cam=AIMC(2, 0.95, -0.25, fov=34), yo={2: SITB}, fh={2: 0.85}, p={2: Q(None, None, 'wide')}, lk={2: [-1.5, 1.4, -1.5]}),
        X(3, 0, cam=AIMC(2, 0.95, -0.25, fov=34), p={2: Q(SREACH, None, 'wide')}, lk={2: KF}),
        X(3, 1, cam=two, lk={2: KF}),
        X(3, 2, cam=AIMC(2, 0.95, -0.25, fov=34), p={2: Q(None, None, (('wide', 0.7), ('frown', 0.3)))}, lk={2: KF}),
        A(1.0, cam=two, p={0: Q(None, None, 'wide')}, lk={2: KF}),
        X(3, 3, cam=two, p={0: Q(None, None, 'annoy')}),
        X(3, 4, cam=bcam, yo={1: SITB}, fh={1: 0.85}, p={1: Q(LA('HEADHANDS') if False else None, None, (('wide', 0.8), ('frown', 0.4)))}, lk={1: [-0.4, 1.4, 0.5], 0: [-1.1, 1.0, -1.2]}),
        X(3, 5, cam=two, p={0: Q(None, None, 'aloof')}, to=1),
        X(3, 6, cam=bcam, p={1: Q(None, None, (('pout', 0.8), ('annoy', 0.4)))}, to=0),
        X(3, 7, cam=AIMC(2, 0.95, -0.25, fov=34), p={2: Q(None, None, 'frown')}, lk={2: KF}),
        X(3, 8, cam=two, p={0: Q(None, None, 'aloof')}),
    ], "SET('room',{bulb:0.9});", {0: Q(None, None, 'blink'), 1: Q(None, None, 'blink'), 2: Q()}, yo={0: SIDE, 1: LIMP}, fh={0: 0.3, 2: 0.85}, wide=two, noblink=(0,))
    # 4 불을 먹는 벽(+ 베이글, 트림, 두 번째·세 번째 불, K의 위로)
    GF = [[-0.55, 0.45, 175], [0.55, 0.5, -175], [0.0, 0.0, 180]]; WT = np.array([0.0, 1.35, WALL])
    shp = np.array([GF[2][0], 1.42, GF[2][1]]) - leftv(GF[2]) * 0.17; v = WT - shp
    d = nv([float(np.dot(v, leftv(GF[2]))), float(v[1]), float(np.dot(v, fwdv(GF[2])))])
    FA = (side(list(d * 0.9), [-1, -0.6, -0.2], list(0.55 * np.array([0, 1, 0]) + 0.6 * d), list(0.3 * np.array([0, 1, 0]) - d)), 'open')
    fd = nv(WT - np.array([0, 1.56, 0])); firecam = FIX((1.7, 1.25, -0.1), (-0.15, 1.25, -1.0), 50)
    def fx4(sc, bi, bt, bu, ps):
        p = "window.FIREHAND='r';window.FIREDIR=%s;window.FIREEND=0.9;window.SMOKEC=new __S.T.Vector3(0,1.35,%.3f);" % (json.dumps(J(fd)), WALL + 0.05)
        if bi == 3 and bt > 0.35: p += "FIRE(2,%.3f);" % (bt - 0.35)
        if bi == 6:
            for st in (0.25, 1.55):
                if st <= bt < st + 1.25: p += "FIRE(2,%.3f);" % (bt - st)
        return p
    SCN('4 불을 먹는 벽', {i: GF[i] for i in range(3)}, [
        X(4, 0, cam=AIMC(2, 1.1, 0.3), p={2: Q(None, None, 'glare'), 0: Q(None, None, 'wide'), 1: Q(None, None, 'wide')}, mh={0: 'holdarm', 1: 'shycover', 2: 'sidelook'}),
        X(4, 1, cam=AIMC(1, 1.0, 0.25), p={1: Q(LA('HIPR'), None, 'smug')}, to=2),
        X(4, 2, cam=AIMC(2, 1.1, 0.3), p={2: Q(None, None, 'aloof')}, to=1),
        A(3.0, cam=firecam, p={2: Q(None, FA, 'glare')}, lk={0: list(WT), 1: list(WT), 2: list(WT)}, mh={0: 'curious', 1: 'omg'}),
        X(4, 3, cam=AIMC(0, 1.0, -0.25), p={0: Q(None, None, 'aloof'), 2: Q(None, None, 'annoy')}, lk={0: list(WT)}),
        X(4, 4, cam=AIMC(1, 1.0, 0.25), p={1: Q(LA('GASP'), None, 'wide')}, lk={1: list(WT)}),
        LN_(*_TX[4][5], cam=firecam, p={2: Q(None, FA, 'glare')}, lk={0: list(WT), 1: list(WT), 2: list(WT)}, tail=2.4),
        X(4, 6, cam=AIMC(2, 1.05, 0.25), p={2: Q(None, None, 'sad')}, lk={2: W(GF[2], [0.2, 0.7, 1.0])}, shake={2: 0.8}, mh={0: 'embarrassed', 1: 'holdarm'}),
        X(4, 7, cam=AIMC(0, 1.0, -0.25), p={0: Q(None, RA('SHOULDERTOUCH') if 'SHOULDERTOUCH' in G else None, 'focus'), 2: Q(None, None, 'sad')}, to=2),
    ], "SET('room');", {0: Q(None, None, 'wide'), 1: Q(None, None, 'wide'), 2: Q()}, fx=fx4, wide=firecam)
    FRAME2 = ((L(arm([-0.13, 0.50, 0.50], [-0.6, -1, 0], [1, 0, 0], [0, 0, 1])), 'point'), (arm([-0.13, 0.66, 0.50], [-0.6, -1, 0], [1, 0, 0], [0, 0, 1]), 'point'))   # 손가락 네모: 오른손 위 모서리·왼손 아래 모서리, 검지는 안쪽으로
    # 5 빠져나갈 틈 없음(예전 신호 없음): K가 휴대폰을 높이 들고, 베스는 책상다리로 립스틱
    kp5 = [-0.7, -1.6, 160]; bp5 = [0.55, 0.1, -40]; spl = [1.4, -1.5, -60]
    phk = W(kp5, [-0.2, 1.7, 0.6]); UPPH = (arm([-0.15, 0.62, 0.38], [-1, 0, 0], [0, 1, 0.1], [0, 0, 1]), 'flat')   # 휴대폰 대신 벽에 손바닥(2026-12-13 단셀7)
    BLIP = Q(LA('HAIRTUCK'), None, 'pout')   # 손가락으로 머리 빗기
    w5 = FRC((1.3, 1.35, 2.4), [[-0.9, 2.2, -1.6], [0.9, 1.0, 0.1], [0.6, 0, 0.1], [-0.7, 0.0, -1.6]])
    def fx5b(sc, bi, bt, bu, ps): return ""
    SCN('5 신호 없음', {0: kp5, 1: bp5, 2: spl}, [
        A(2.4, cam=w5, lk={0: phk, 1: W(bp5, [0, 0.95, 0.35])}),
        X(5, 0, cam=FIX((0.25, 1.55, -0.45), (-0.7, 1.65, -1.6), 40, 0.06), lk={0: phk}, p={0: Q(None, UPPH, 'annoy', lean=(-8, 0, 0))}),
        X(5, 1, cam=FIX((0.35, 1.5, -0.2), (-0.7, 1.55, -1.6), 30, 0.06), place={0: [-0.7, -1.6, 36]}, p={0: Q(None, None, 'brow')}, to=1),
        X(5, 2, cam=AIMC(1, 0.95, -0.25, fov=34), lk={1: W(bp5, [0, 0.95, 0.35])}),
        X(5, 3, cam=FIX((0.35, 1.5, -0.2), (-0.7, 1.55, -1.6), 30, 0.06), p={0: Q(None, None, 'aloof')}, to=1),
        X(5, 4, cam=AIMC(1, 0.95, -0.25, fov=32, push=0.12), p={1: Q(LA('HIPR'), RA('HAIRTUCK'), (('smug', 0.6), ('sad', 0.3)))}, to=0, tail=1.0),
    ], "", {0: Q(None, UPPH, 'annoy', lean=(-8, 0, 0)), 1: BLIP, 2: Q(None, None, 'aloof')}, yo={1: CROSSL, 2: SITB}, fh={1: 0.85, 2: 0.85}, fx=fx5b, wide=w5)
    SC[-1]['post'] = "SET('room',{bulb:0.85});"
    # 6 춤 타임(2026-12-13 단셀7, 사용자 선택 1: 휴대폰 없는 셀카 대신 엉덩이 춤. 셋이 조금씩 다르게, 점프 금지)
    G3 = {1: [-0.6, 0.05, 10], 2: [0.0, 0.0, 0], 0: [0.6, 0.05, -10]}; mid3 = [0.0, 1.52, 0.05]   # 춤추느라 팔꿈치가 닿지 않게 간격 넓힘
    selw = FRC((-0.6, 1.6, 2.2), [[-0.85, 1.85, 0], [0.55, 1.85, 0], [-0.6, 0.0, 0], [0.55, 0.0, 0]])
    BPH = Q(LA('HIPR'), RA('POINTUP'), (('smug', 0.8), ('wide', 0.3)), extra=(0, 0, 8))
    # 사람마다 춤 버릇: (빠르기 Hz, 엉덩이 흔들기 도, 박자 어긋남, 무릎 굽힘 도, 윗몸 반대로 기울기 비율, 고개 까딱 도)
    DANCE = {0: (0.85, 6.0, 0.0, 7.0, 0.55, 3.0),    # 케이: 작고 무심하게
             1: (1.1, 9.0, 1.3, 10.0, 0.8, 5.0),     # 베스: 크게, 공주처럼
             2: (0.75, 7.0, 2.6, 8.0, 0.45, 2.0)}    # 세리나: 느리고 부드럽게
    # 엉덩이 춤 패치(2026-12-13 사용자 "엉덩이춤패치"): 메인 게임 승인판 kayShake(dance/hips.js)를 그대로, 사람마다 빠르기·탄력·손을 다르게
    HIPP = {0: dict(speed=1.5, bounce=0.5, hand='none'),    # 케이: 메인 게임 빠르기
            1: dict(speed=1.65, bounce=0.7, hand='none'),   # 베스: 조금 빠르고 탄력 있게
            2: dict(speed=1.4, bounce=0.35, hand='none')}   # 세리나: 느리고 부드럽게
    # 손은 춤(kayShake) 대신 직접 몸 겉에 놓음(2026-12-13 사용자: 골반·허리·허벅지 손이 다 사라짐 → 몸 뒤·속으로 들어가지 않게)
    RTH = arm([-0.03, -0.88, 0.36], [-1, 0, -0.3], [0.15, -1, 0.25], [0, 0, -1])                  # 허벅지 앞
    RPV = arm([-0.05, -0.80, 0.14], [-1, 0, -0.4], [0.5, -0.6, 0.3], [0.3, 0, -1])                  # 골반 앞(엉덩이뼈)
    DARM = {0: Q(LA('HIPR'), RA('HIPR'), (('aloof', 0.6), ('smug', 0.3))),                          # 케이: 허리
            1: Q((L(RTH), 'flat'), (RTH, 'flat'), (('smug', 0.8), ('pout', 0.3))),                  # 베스: 허벅지
            2: Q((L(RPV), 'flat'), (RPV, 'flat'), (('smug', 0.5),))}                                 # 세리나: 골반
    DARM2 = DARM
    def fx6(sc, bi, bt, bu, ps):
        if not (3 <= bi <= 11): return ""
        t = sc.get('_t', bt) - sc['beats'][3]['t0'] if 't0' in sc['beats'][3] else sc.get('_t', bt)
        for i in range(3): ps[i]['kneeL'] = 0; ps[i]['kneeR'] = 0; ps[i]['hip'] = 0
        # 케이 허리 손: 높은 허리(옆구리, 2026-12-14 사용자 선택 C). 끄려면 KWAIST=0
        return ''.join("HIPDANCE(%d,%.3f,%s);" % (i, t + 0.37 * i, json.dumps(o)) for i, o in HIPP.items()) + ("THIGHHAND(0,%s);" % os.environ.get('KWAIST', '{f:-0.38,side:3.0,gap:0.02}') if os.environ.get('KWAIST') != '0' else "") + "THIGHHAND(1,{side:0.05,gap:0.02});THIGHHAND(2,{f:0.08,side:0.5,gap:0.02});"   # 베스 손(허벅지 앞, 후보 A)·세리나 손(골반 앞~허벅지 시작, 후보 C)을 춤 뒤 살에 붙임
    lk3 = {0: mid3, 1: mid3, 2: mid3}
    SCN('6 춤 타임', G3, [
        X(6, 0, cam=AIMC(1, 1.0, 0.3, fov=32), p={1: BPH}, lk={1: [0.0, 1.5, 1.6]}),
        X(6, 1, cam=AIMC(0, 1.0, 0.25), p={0: Q(None, None, 'aloof')}),
        X(6, 2, cam=AIMC(1, 1.0, 0.3, fov=32), p={1: Q(LA('HIPR'), RA('HIPR'), 'smug')}),
        # 춤: 앞·뒤·옆·가까이·낮은 각도로 컷을 나눔(2026-12-13 사용자: 풀샷만 말고 다양하게)
        A(1.8, cam=FIX((0.0, 1.15, 2.3), (0.0, 0.85, 0.0), 48, 0.05), p=DARM, lk=lk3),                       # 정면 전체
        A(1.6, cam=FIX((0.35, 1.05, -1.9), (0.0, 0.8, 0.0), 46, 0.04), p=DARM2, lk=lk3),                      # 뒤
        A(1.5, cam=FIX((1.95, 1.05, 1.35), (-0.1, 0.85, 0.0), 46, 0.04), p=DARM, lk=lk3),                        # 옆(케이 쪽)
        A(1.5, cam=FIX(tuple(W(G3[1], [0.55, 1.0, 1.45])), W(G3[1], [0.0, 0.85, 0.0]), 40, 0.06), p=DARM2, lk=lk3),   # 베스 가까이(허벅지 잡고 굽힘)
        X(6, 3, cam=AIMC(1, 1.0, 0.3, fov=34), p=DARM, lk=lk3, tail=0.3),                                     # "왼쪽! 오른쪽!" 베스 얼굴
        A(1.4, cam=FIX(tuple(W(G3[2], [-0.35, 1.45, 1.2])), W(G3[2], [0.0, 1.25, 0.0]), 36, 0.05), p=DARM, lk=lk3),    # 세리나 가까이
        A(1.3, cam=AIMC(0, 0.9, 0.25, fov=34), p=DARM2, lk=lk3),                                                # 케이 가까이
        A(1.6, cam=FIX((-1.7, 0.5, 1.6), (0.0, 0.95, 0.0), 46, 0.05), p=DARM, lk=lk3),                        # 낮은 각도 비스듬히
        A(1.4, cam=FIX((-0.4, 1.05, -1.8), (0.0, 0.85, 0.2), 44, 0.04), p=DARM2, lk=lk3),                     # 뒤 비스듬히
        X(6, 4, cam=AIMC(2, 1.0, -0.25), p={0: Q(None, None, 'aloof'), 1: Q(LA('HIPR'), None, 'smug'), 2: Q(None, RA('HIPR'), 'smug')}, to=0, mh={0: 'atease'}),
        X(6, 5, cam=AIMC(0, 1.0, 0.25), p={0: Q(LA('HIPR'), None, 'aloof', extra=(0, -6, 0))}, to=2),
        X(6, 6, cam=AIMC(1, 1.0, 0.3, fov=32), p={1: Q(LA('HIPR'), RA('POINTUP'), 'annoy')}, lk={1: [0.0, 1.95, 1.2]}),
    ], "SET('room');", {0: Q(), 1: BPH, 2: Q()}, fx=fx6, wide=selw)
    # 7 지켜보는 픽시: 원룸 물그릇(셀카 장면이 물에 비침 = <S>/m/kei/bowl.png)
    pp7 = [0.2, -1.05, 180]
    PB = Q(ARM([0.35, -0.6, 0.7], [1, -0.4, 0], [0, -0.3, 1]), ARM([-0.35, -0.6, 0.7], [-1, -0.4, 0], [0, -0.3, 1]), lean=(10, 0, 0))
    bowl = [0.2, 0.84, -1.6]
    SCN('7 지켜보는 픽시', {3: pp7}, [
        A(2.4, cam=FIX((-0.6, 1.2, -2.3), (0.2, 1.1, -1.2), 52, 0.06), lk={3: bowl}),
        X(7, 0, cam=AIMC(3, 0.9, 0.25, fov=34, dy=-0.35), lk={3: bowl}),
        A(1.4, cam=FIX((-0.6, 1.2, -2.3), (0.2, 1.0, -1.5), 40, 0.12), lk={3: bowl}),
        X(7, 1, cam=AIMC(3, 0.9, -0.25, fov=34, dy=-0.35), lk={3: bowl}),
        X(7, 2, cam=AIMC(3, 0.85, 0.2, fov=30, dy=-0.35, push=0.12), lk={3: bowl}, tail=1.0),
    ], "SET('apt',{bowl:'calm',bowlimg:'/mh0/bowl.png'});await BOWLWAIT();WINGS(3,1);", {3: PB})
    # 8~10 진실 게임
    C3 = {0: [-0.55, 0.3, 120], 1: [0.55, 0.3, -120], 2: [0.0, -0.55, 0]}
    circ = FIX((0.0, 2.05, 1.95), (0.0, 0.45, -0.1), 50)
    two02 = FIX((-0.15, 1.15, 1.35), (-0.3, 0.65, -0.15), 44)
    sitp = {i: Q() for i in range(3)}; yo3 = {i: SITB for i in range(3)}; fh3 = {0: 0.85, 1: 0.85, 2: 0.85}
    cB = AIMC(1, 0.95, 0.25); cK = AIMC(0, 0.95, -0.25); cS = AIMC(2, 0.95, 0.25)
    room75 = "SET('room',{bulb:0.75});"
    SCN('8 진실 게임', C3, [
        A(2.4, cam=circ, p={1: Q(None, None, 'annoy')}),
        X(8, 0, cam=cB, p={1: Q(None, RA('INDEXUP'), 'smug')}),
        X(8, 1, cam=cK, p={0: Q(None, None, 'aloof')}, to=1),
        X(8, 2, cam=cB, p={1: Q(None, RA('POINTF'), 'smug')}, to=0),
        X(8, 3, cam=cK, p={1: Q()}, to=1),
        X(8, 4, cam=cB, p={1: Q(None, None, (('pout', 0.8), ('sad', 0.4)))}, to=0),
        X(8, 5, cam=cK, p={0: Q(None, None, 'aloof')}, to=1),
        X(8, 6, cam=cB, p={1: Q(None, None, (('smug', 0.5), ('sad', 0.4)))}, to=0),
    ], room75, sitp, yo=yo3, fh=fh3, wide=circ)
    SCN('9 K의 차례', C3, [
        X(9, 0, cam=cS, p={2: Q(None, None, 'focus')}, to=0),
        A(2.2, cam=AIMC(0, 0.9, -0.2, fov=28, push=0.12), p={0: Q(None, None, (('sad', 0.4), ('aloof', 0.4)))}, lk={0: W(C3[0], [-0.9, 1.4, 0.6]), 1: WTF(C3[0], 0.85), 2: WTF(C3[0], 0.85)}),
        X(9, 1, cam=cK, p={0: Q(None, None, 'aloof')}, to=2, tail=0.5),
        X(9, 2, cam=cB, p={1: Q(None, RA('POINTF'), 'smug')}, to=0),
        X(9, 3, cam=cK, p={0: Q(None, None, 'annoy', extra=(-25, 0, 0)), 1: Q(None, None, 'smug')}, lk={0: W(C3[0], [0.8, 0.9, 0.6])}),
        X(9, 4, cam=cB, p={1: Q(None, RA('POINTUP'), 'smug')}, to=0),
        X(9, 5, cam=cK, p={0: Q(None, None, 'annoy')}, lk={0: W(C3[0], [0.8, 0.9, 0.6])}),
        A(2.4, cam=AIMC(2, 0.9, 0.2, fov=30, push=0.1), p={2: Q(None, None, 'sad')}, lk={2: W(C3[2], [0, 0.35, 0.35])}),
    ], room75, sitp, yo=yo3, fh=fh3, wide=circ)
    def fx10(sc, bi, bt, bu, ps):
        if bi == 6: return "SET('room',{bulb:%.3f});" % (0.75 + 0.2 * math.sin(bt * 9) * math.exp(-bt))
        return ''
    SCN('10 세리나의 차례', C3, [
        X(10, 0, cam=cK, p={0: Q(None, None, 'focus'), 2: Q(None, None, 'sad')}, to=2, lk={2: W(C3[2], [0, 0.35, 0.35])}),
        A(2.4, cam=two02, lk={2: W(C3[2], [-0.7, 0.7, 0.6])}),
        X(10, 1, cam=cS, p={2: Q(None, None, 'sad')}, lk={2: W(C3[2], [-0.4, 0.5, 0.6])}, tail=0.7),
        X(10, 2, cam=cB, p={1: Q(LA('PALMSUP') if False else None, RA('POINTF'), 'wide')}, to=2),
        X(10, 3, cam=cS, lk={2: W(C3[2], [-0.4, 0.5, 0.6])}),
        X(10, 4, cam=cB, p={1: Q(None, RA('POINTF'), 'smug')}, to=2),
        X(10, 5, cam=cS, p={2: Q(None, RA('STOP'), 'frown'), 1: Q(None, None, 'wide')}, to=1, tail=1.2),
        X(10, 6, cam=cB, p={1: Q(None, None, 'sad')}, to=2),
        X(10, 7, cam=cS, p={2: Q(None, None, 'sad')}, lk={2: W(C3[2], [0.3, 0.5, 0.6])}),
    ], room75, sitp, yo=yo3, fh=fh3, wide=circ, fx=fx10)
    # 11 좁아지는 방
    G9 = {0: [-0.38, 0.1, 25], 1: [0.0, -0.15, 0], 2: [0.4, 0.1, -25]}
    w9 = FIX((0.15, 1.3, 1.35), (0.0, 1.15, -0.4), 62, 0.0)
    def fx11(sc, bi, bt, bu, ps):
        u = sc['lt'] / sc['dur']; s = 1 - 0.2 * sm(u)
        fl = 0.55 + 0.25 * math.sin(sc['lt'] * 23) * math.sin(sc['lt'] * 7.3) - (0.35 if (sc['lt'] * 1.7) % 2.3 < 0.12 else 0)
        return "SET('room',{s:%.4f,bulb:%.3f});" % (s, max(0.2, fl))
    SCN('11 좁아지는 방', G9, [
        A(2.8, cam=w9, p={0: Q(None, None, 'wide'), 1: Q(None, None, 'wide'), 2: Q(None, None, 'frown')}, lk={0: [-1.4, 1.6, -0.5], 1: [0, 2.0, -1.4], 2: [1.4, 1.5, -0.4]}, mh={0: 'curious', 1: 'omg', 2: 'holdarm'}),
        X(11, 0, cam=AIMC(1, 0.9, 0.2, fov=34), p={1: Q(BA('PLEAD')[0], BA('PLEAD')[1], 'wide')}, lk={0: [-1.4, 1.5, -0.5]}),
        X(11, 1, cam=AIMC(0, 0.9, -0.2, fov=34), p={0: Q(LA('GUARD'), None, 'wide')}, lk={0: [-1.4, 1.5, -0.5]}),
        X(11, 2, cam=AIMC(2, 0.9, 0.2, fov=34), p={2: Q(None, RA('STOP'), 'frown')}, lk={2: [1.4, 1.4, -0.4]}),
        A(1.4, cam=w9, p={1: Q(BA('EARSCOVER')[0], BA('EARSCOVER')[1], 'wide')}, mh={0: 'embarrassed', 2: 'sidelook'}),
    ], "", {i: Q() for i in range(3)}, fx=fx11, wide=w9)
    # 12 남 탓: 베스가 돌아섬(방 0.8)
    bp12 = [0.45, -0.2, -150]; kp12 = [-0.35, 0.2, 120]; sp12 = [-1.0, -1.1, 40]
    w12 = FIX((-0.2, 1.5, 1.9), (0.05, 1.3, -0.1), 40, 0.04)
    SCN('12 남 탓', {1: bp12, 0: kp12, 2: sp12}, [
        X(12, 0, cam=AIMC(1, 1.0, 0.25), p={1: Q(None, RA('POINTF'), 'frown')}, to=0),
        X(12, 1, cam=AIMC(0, 1.0, -0.25), p={0: Q(None, None, 'annoy')}, to=1, mh={0: 'holdarm'}),
        X(12, 2, cam=AIMC(1, 1.0, 0.25), p={1: Q(BA('CROSS')[0], BA('CROSS')[1], 'frown')}, to=0),
        X(12, 3, cam=AIMC(0, 1.0, -0.25), p={0: Q(None, None, 'sad')}, to=1),
        X(12, 4, cam=AIMC(1, 1.0, 0.25), p={1: Q(BA('CROSS')[0], BA('CROSS')[1], 'sad')}, lk={1: W(bp12, [0.4, 1.3, 1.5])}),
        X(12, 5, cam=AIMC(0, 1.0, -0.25), p={0: Q(None, RA('OFFER'), 'sad')}, to=1),
        X(12, 6, cam=w12, p={1: Q(BA('CROSS')[0], BA('CROSS')[1], (('sad', 0.8), ('frown', 0.4)), extra=(10, 0, 0))}, lk={1: W(bp12, [0.2, 1.4, 1.5])}, mh={0: 'shoulder'}),
        A(2.0, cam=w12, place={1: [0.45, -0.2, 30]}, p={1: Q(BA('CROSS')[0], BA('CROSS')[1], 'sad')}, lk={1: [1.0, 1.4, 1.5]}),
        A(1.6, cam=AIMC(0, 0.9, 0.5, fov=32, push=0.08), p={0: Q(None, RA('OFFER'), (('sad', 0.8), ('wide', 0.2)))}, lk={0: WTF([0.45, -0.2, 30], 1.56)}),
    ], "SET('room',{s:0.8,bulb:0.7});", {0: Q(None, None, 'sad'), 1: Q(), 2: Q(None, None, 'sad')}, yo={2: SITB}, fh={2: 0.85})
    # 13 세리나의 기억: 구석에 등 돌려 앉음 → 번쩍(불타는 집) → "엄마…?"
    s13 = 0.65; sp13 = [-0.25, -2.27 * s13 + 0.55, 180]
    SCN('13 세리나의 기억', {2: sp13, 0: [0.6, 0.4, -150], 1: [0.95, 0.0, -120]}, [
        A(2.4, cam=FIX((0.7, 1.4, 0.9), (-0.2, 0.6, -0.9), 46, 0.08), lk={2: W(sp13, [0, 0.6, 0.6])}),
        A(2.0, cam=FIX((-0.55, 0.95, -1.38), (-0.25, 0.88, -0.93), 52, 0.12), memory=1, p={2: Q(None, None, 'wide')}, lk={2: W(sp13, [0, 0.95, 1.0])}),
        X(13, 0, cam=FIX((-0.55, 0.95, -1.38), (-0.25, 0.88, -0.93), 48, 0.08), p={2: Q(None, None, (('wide', 0.6), ('sad', 0.6)))}, lk={2: W(sp13, [0.2, 0.95, 1.0])}, tail=0.8),
        A(2.0, cam=FIX((-0.55, 0.95, -1.38), (-0.25, 0.85, -0.93), 48, 0.05), p={2: Q(None, None, 'sad')}, yo={2: KNEELU if False else SITB}, lk={2: W(sp13, [0, 0.4, 0.6])}, shake={2: 0.6}),
    ], "SET('room',{s:%.2f,bulb:0.55});" % s13, {2: Q(None, None, 'sad'), 0: Q(None, None, 'sad'), 1: Q(None, None, 'sad')}, yo={2: SITB, 0: SITB, 1: SITB}, fh={0: 0.85, 1: 0.85, 2: 0.85})
    # 14 당황한 픽시: 물그릇이 회색으로 끓음
    pp14 = [0.2, -1.1, 180]
    PO = Q(ARM([0.3, -0.25, 0.9], [1, -0.4, 0], [0, 0.4, 0.9], [0, -1, 0], 'open'), ARM([-0.3, -0.25, 0.9], [-1, -0.4, 0], [0, 0.4, 0.9], [0, -1, 0], 'open'), lean=(14, 0, 0))
    SCN('14 당황한 픽시', {3: pp14}, [
        A(1.6, cam=FIX((0.95, 1.2, -2.3), (0.2, 1.1, -1.2), 54, 0.06), lk={3: bowl}),
        X(14, 0, cam=AIMC(3, 0.9, 0.25, fov=34, dy=-0.35), p={3: PO}, lk={3: bowl}, shake={3: 1.0}),
        A(1.6, cam=FIX((0.95, 1.2, -2.3), (0.2, 1.1, -1.2), 54, 0.06), p={3: PO}, seq=[(0.8, {3: Q(None, None, lean=(6, 0, 0))})], lk={3: bowl}),
        X(14, 1, cam=AIMC(3, 0.85, -0.2, fov=30, dy=-0.3, push=0.12), p={3: Q(None, None, lean=(4, 0, 0))}, lk={3: W(pp14, [0.3, 1.0, 1.0])}, tail=0.9),
    ], "SET('apt',{bowl:'boil'});WINGS(3,1);", {3: PB})
    # 15 K가 앉는다(방 반)
    s = 0.5; z0 = -2.27 * s + 0.3; G10 = {2: [0.35, z0, -12], 0: [-0.1, z0 + 0.04, 10]}
    w10 = FIX((0.25, 0.95, 0.75), (0.12, 0.6, z0 + 0.1), 46, 0.06)
    KH = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7]); SH_ = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7])
    SCN('15 K가 앉는다', {**G10, 1: [-0.9, 0.2, 140]}, [
        A(2.6, cam=w10, p={2: Q(None, None, 'sad')}, lk={2: W(G10[2], [0.1, 0.3, 0.5]), 0: WTF(G10[2], 0.82)}),
        A(1.6, cam=FIX((-0.25, 1.0, 0.6), (0.12, 0.6, z0 + 0.1), 42), p={0: Q(KH, None), 2: Q(None, SH_, 'wide')}, lk={2: W(G10[2], [0.1, 0.3, 0.5]), 0: W(G10[0], [0, 0.82, 1])}),
        X(15, 0, cam=AIMC(2, 0.8, 0.2, fov=32), p={2: Q(None, SH_, (('wide', 0.5), ('sad', 0.3)))}, to=0),
        X(15, 1, cam=AIMC(0, 0.8, -0.2, fov=32), lk={0: W(G10[0], [0, 0.85, 1])}),
        X(15, 2, cam=AIMC(0, 0.8, -0.2, fov=30, push=0.1), lk={0: W(G10[0], [0.2, 0.85, 1])}),
        X(15, 3, cam=AIMC(2, 0.8, 0.2, fov=32), p={2: Q(None, SH_, (('sad', 0.5), ('wide', 0.3)))}, to=0),
        A(2.4, cam=w10, p={2: Q(None, SH_, (('sad', 0.5), ('wide', 0.3)))}, lk={2: WTF(G10[0], 0.82), 0: W(G10[0], [0, 0.85, 1])}),
    ], "SET('room',{s:0.5,bulb:0.6});", {0: Q(), 2: Q(None, None, 'sad'), 1: Q(None, None, 'sad')}, yo={0: LEGOUT, 2: SITB, 1: SITB}, fh={0: 0.82, 2: 0.82, 1: 0.85}, wide=w10)
    # 16 세 손
    z0 = -2.27 * 0.5 + 0.32; G11 = {0: [-0.46, z0, 0], 2: [0.0, z0, 0], 1: [0.46, z0, 0]}
    HR = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7]); HL = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7])
    w11 = FIX((0.0, 1.05, 1.3), (0.0, 0.62, z0 + 0.3), 50, 0.05)
    held = {0: Q(HL, None, 'sad'), 2: Q(HL, HR, 'sad'), 1: Q(None, HR, 'sad')}
    SCN('16 세 손', {**G11, 1: [0.85, 0.15, -150]}, [
        A(2.4, cam=FIX((-0.2, 1.25, 1.45), (0.35, 0.6, -0.4), 50), lk={1: WTF(G11[2], 0.82)}, p={1: Q(None, None, 'sad')}),
        A(1.0, cam=w11, place={1: G11[1]}, yo={1: LEGOUT}, fh={1: 0.82}, p={1: Q(None, None, 'sad')}, lk={1: WTF(G11[2], 0.82), 2: WTF(G11[1], 0.82)}),
        X(16, 0, cam=AIMC(1, 0.85, -0.2, fov=32), p={1: Q(None, None, 'sad')}, to=2),
        A(2.6, cam=w11, p=held, fastblink=(1,), lk={0: WTF(G11[2], 0.82), 1: WTF(G11[2], 0.82), 2: W(G11[2], [0, 0.6, 0.8])}),
        X(16, 1, cam=AIMC(1, 0.85, -0.2, fov=32), to=2),
        X(16, 2, cam=AIMC(0, 0.85, 0.2, fov=32), p={0: Q(HL, None, 'focus')}, to=1),
        X(16, 3, cam=AIMC(2, 0.85, 0.2, fov=32), p={2: Q(HL, HR, (('sad', 0.4), ('focus', 0.4)))}, to=1),
        A(1.8, cam=w11, lk={0: WTF(G11[2], 0.82), 1: WTF(G11[2], 0.82), 2: W(G11[2], [0, 0.6, 0.8])}),
    ], "SET('room',{s:0.5,bulb:0.6});", {0: Q(KH, None, 'sad'), 2: Q(None, SH_, 'sad')}, yo={0: LEGOUT, 2: LEGOUT, 1: SITB}, fh={0: 0.82, 2: 0.82, 1: 0.85}, wide=w11)
    # 17 문(+ 베스가 찍음)
    W2 = -2.27; G12 = {0: [0.46, 0.3, 180], 1: [0.0, 0.42, 180], 2: [-0.46, 0.3, 180]}
    back12 = FIX((0.9, 1.35, 1.9), (0.0, 0.8, -0.3), 46, 0.05); hand = [-0.23, 0.4, 0.25]
    BFILM = Q(HL, HR, 'wide')   # 손가락 네모 뺌(2026-12-13 단셀7)
    def fx17(sc, bi, bt, bu, ps):
        o = {'s': 1.0, 'bulb': 0.35, 'glow': [hand]}
        if bi >= 1:
            u1 = min(1, (bt / 2.0) if bi == 1 else 1); a = [-0.23, 0.02, 0.2]; b = [-0.1, 0.02, W2 + 0.02]
            seg = [[a, J(np.array(a) + (np.array(b) - np.array(a)) * u1)]]
            if bi > 1 or (bi == 1 and bt > 2.0):
                u2 = min(1, (bt - 2.0) / 0.8) if bi == 1 else 1; seg.append([b, [-0.1, 0.02 + 0.58 * u2, W2 + 0.01]])
            o['lines'] = seg
        if bi >= 9: o['open'] = [0]
        p = "SET('room',%s);" % json.dumps(o)
        if bi == 8: p += "DOOR(%.3f,1);" % min(1, bt / 2.6)
        elif 2 <= bi < 8: p += "DOOR(%.3f,1);" % (0.05 + 0.12 * (bi - 2) / 6)
        elif bi >= 9: p += "DOOR(1,%.2f);" % max(0, 1 - bt)
        return p
    SCN('17 문', G12, [
        A(2.6, cam=FIX((-0.5, 0.95, -0.85), (-0.25, 0.5, 0.25), 44, 0.08), p={2: Q(None, HR, 'wide'), 1: Q(HL, HR, 'wide'), 0: Q(HL, None, 'wide')}, lk={0: hand, 1: hand, 2: hand}),
        A(3.0, cam=back12, lk={0: [0, 0.6, W2], 1: [0, 0.6, W2], 2: [0, 0.6, W2]}),
        X(17, 0, cam=AIMC(2, 0.9, 0.2, fov=34), p={2: Q(None, HR, 'wide')}, to=0),
        X(17, 1, cam=AIMC(0, 0.9, -0.2, fov=34), p={0: Q(HL, None, 'focus')}, to=2),
        X(17, 2, cam=AIMC(1, 0.9, 0.2, fov=34), p={1: Q(HL, HR, 'wide')}, lk={1: [0, 1.0, W2]}),
        X(17, 3, cam=AIMC(0, 0.9, -0.2, fov=34), p={0: Q(HL, None, 'annoy')}, to=1),
        X(17, 4, cam=AIMC(1, 0.9, 0.2, fov=34), p={1: Q(HL, HR, 'pout')}, to=0),
        A(1.6, cam=back12, p={1: BFILM}, lk={0: [0, 1.0, W2], 1: [0, 1.0, W2], 2: [0, 1.0, W2]}),
        A(3.0, cam=back12, lk={0: [0, 1.0, W2], 1: [0, 1.0, W2], 2: [0, 1.0, W2]}),
        A(2.2, cam=FIX((0.5, 1.1, 0.9), (0.0, 1.0, W2), 50, 0.08), lk={0: [0, 1.2, W2], 1: [0, 1.2, W2], 2: [0, 1.2, W2]}),
    ], "", {0: Q(HL, None, 'wide'), 1: Q(HL, HR, 'wide'), 2: Q(None, HR, 'wide')}, yo={i: SITB for i in range(3)}, fh={0: 0.85, 1: 0.85, 2: 0.85}, fx=fx17, wide=back12)
    # 18 문 앞의 픽시(+ K "알아.")
    kp18 = [0.0, W2 + 0.72, 180]; pp = [0.02, W2 + 0.42, 0]; K0 = [0.2, W2 + 1.75, 175]
    KHUG = Q(ARM([-0.22, -0.2, 0.45], [1, -0.5, 0], [-0.8, 0, 0.5]), ARM([0.22, -0.25, 0.45], [-1, -0.5, 0], [0.8, 0, 0.5]), 'sad', extra=(22, 0, 0))
    PHUG = Q(ARM([-0.2, -0.45, 0.4], [1, -0.4, 0], [-0.8, 0, 0.5]), ARM([0.2, -0.45, 0.4], [-1, -0.4, 0], [0.8, 0, 0.5]), extra=(-22, 0, 0))
    hug = FIX((1.5, 1.5, W2 + 1.15), (0.0, 1.3, W2 + 0.57), 30, 0.06); hug2 = FIX((-1.3, 1.5, W2 + 1.2), (0.0, 1.3, W2 + 0.57), 30, 0.06)
    lkh = {0: WTF(pp, 1.45), 3: WTF(kp18, 1.45)}
    SCN('18 문 앞의 픽시', {0: K0, 3: pp, 1: [-1.0, W2 + 1.6, 150], 2: [-0.55, W2 + 1.9, 165]}, [
        A(2.6, cam=FIX((0.9, 1.45, W2 + 2.8), (0.0, 1.15, W2 + 0.5), 44, 0.05), lk={0: WTF(pp, 1.45), 1: WTF(pp, 1.45), 2: WTF(pp, 1.45), 3: [0, 1.5, W2 + 2.5]}, mh={0: 'atease', 3: 'modest', 1: 'ohmy', 2: 'shycover'}),
        X(18, 0, cam=AIMC(3, 0.85, 0.2, fov=32), to=0, tail=0.6),
        A(1.0, cam=FIX((1.3, 1.6, W2 + 2.4), (0.1, 1.2, W2 + 1.0), 40), lk={3: WTF(K0, 1.56)}),
        X(18, 1, cam=hug, place={0: kp18}, p={0: KHUG}, lk=lkh),
        A(2.0, cam=hug, p={3: PHUG}, lk=lkh, tr=0.9),
        X(18, 2, cam=hug2, lk=lkh),
        X(18, 3, cam=hug, lk=lkh, tail=0.9),
    ], "SET('room',{s:1,bulb:0.4,open:[0]});WINGS(3,1);", {0: Q(None, None, 'sad'), 3: Q(None, None), 1: Q(LA('HEART'), None, 'wide'), 2: Q(None, None, 'focus')})
    # 19 단체 셀카(+ "베스." "에피소드 2!")
    z = W2 + 0.55; G4 = {1: [-0.56, z + 0.06, 12], 3: [-0.19, z, 4], 0: [0.19, z, -4], 2: [0.56, z + 0.06, -12]}
    mid = [0.0, 1.5, z]; phb = W(G4[3], [-0.45, 1.45, 0.5])   # 휴대폰은 픽시가 듦(2026-12-13 단셀7)
    g14 = FRC((0.25, 1.55, z + 2.4), [[-0.9, 1.8, z], [0.8, 1.8, z], [-0.7, 0.9, z], [0.8, 0.9, z]], 1.08)
    BSEL = Q(LA('HIPR'), SELF_R, (('pout', 0.8),), extra=(0, 0, 8)); lk14 = {0: phb, 1: phb, 2: phb, 3: phb}
    SCN('19 단체 셀카', G4, [
        X(19, 0, cam=AIMC(1, 1.0, 0.25, fov=32), p={3: BSEL}, lk={1: WTF(G4[3], 1.4)}),
        X(19, 1, cam=AIMC(0, 0.95, -0.2, fov=32), p={0: Q(None, None, 'annoy')}, to=1),
        X(19, 2, cam=AIMC(1, 1.0, 0.25, fov=32), lk={1: WTF(G4[3], 1.4)}),
        X(19, 3, cam=AIMC(3, 0.9, 0.2, fov=32), to=0),
        X(19, 4, cam=AIMC(0, 0.95, -0.2, fov=32), p={0: Q(None, None, 'focus')}, to=3),
        A(1.0, cam=g14, p={3: Q(LA('VSIGN'), SELF_R), 1: Q(LA('VSIGN'), None, 'smug'), 0: Q(LA('CHEEK'), None, 'smug'), 2: Q(None, RA('VSIGN'), 'focus')}, lk=lk14, mh={2: 'fashion1'}),
        A(1.4, cam=('pov', [0.12, 1.42, z], 60), flash=1, lk=lk14),
    ], "SET('room',{s:1,bulb:0.3,open:[0]});PHONE(3,'r',%s,1);" % json.dumps(mid), {3: BSEL, 1: Q(), 0: Q(None, None, 'focus'), 2: Q(None, None, 'focus')}, wide=g14)
    # 20 확대(+ "절대 안 돼.")
    bp20 = [0.15, 0.05, 0]
    SPH = Q(None, (arm([-0.15, -0.3, 0.9], [-0.8, -1, 0], [0, 0.4, 0.9], [0.1, 0.9, 0.3]), 'phone'), 'sad', lean=(12, 0, 0))
    phw = W(bp20, [-0.05, 0.98, 0.35])
    def fx20(sc, bi, bt, bu, ps):
        return "{const g=__S.MS[2].g2;if(g.userData.yb==null)g.userData.yb=g.position.y+0.42;g.position.y=g.userData.yb;const pb=__S.MS[2].BB.pelvis;if(pb){if(pb.userData.pb==null)pb.userData.pb=pb.position.clone();pb.position.copy(pb.userData.pb)}g.updateWorldMatrix(true,true)};" + ("PHONE(2,'r',%s,0);" % json.dumps(W(bp20, [0, 1.4, 0.2])) if bi < 3 else '')
    path = [mid, WTF(G4[1], 1.52), WTF(G4[3], 1.4), WTF(G4[0], 1.5), WTF(G4[0], 1.52)]
    sel_si = len(SC) - 1
    SCN('20 확대', {2: bp20}, [
        A(2.8, cam=FIX((1.3, 1.35, 2.6), (0.1, 0.85, 0.0), 38, 0.06), p={2: SPH}, lk={2: phw}),
        A(5.0, ref=(sel_si, 6), cam=('zoom', path, 60, 9), photo=1, clothed=False),
        A(2.8, cam=AIMC(2, 0.85, 0.25, fov=30, push=0.1), p={2: SPH}, lk={2: phw}),
        X(20, 0, cam=AIMC(2, 0.85, 0.25, fov=28, push=0.06), p={2: Q(None, None, 'sad')}, lk={2: W(bp20, [0.3, 1.2, 2.0])}, tr=0.8, tail=1.2),
    ], "SET('bench');", {2: SPH}, yo={2: SITCH}, fh={2: 0.82}, raise_={2: 0.42}, clothed=True, fx=fx20)
    # 21 쿠키: 빈 방, 문이 벽으로 사라짐 → 손바닥 자국
    def fx21(sc, bi, bt, bu, ps):
        if bi == 0: return "SET('room',{s:1,bulb:0.35});DOOR(1,%.3f);" % max(0, 1 - bt / 2.4)
        return "SET('room',{s:1,bulb:0.3,mark:[-0.46,0.3,0.4]});"
    SCN('21 표식', {}, [
        A(2.8, cam=FIX((0.6, 1.4, 0.8), (0.0, 1.0, W2), 50, 0.05)),
        A(4.2, cam=FIX((0.1, 1.25, 1.35), (-0.46, 0.0, 0.3), 40, 0.25)),
        A(1.8, black=1, cam=FIX((0.1, 1.25, 1.35), (-0.46, 0.0, 0.3), 40, 0.0)),
    ], "", {}, fx=fx21)
