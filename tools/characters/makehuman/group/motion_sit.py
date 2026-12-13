# 1화 깨어남 새 시작(2026-12-13 극장3, 사용자: "앉아있다가 정신차리는걸로 시작, 앉아있으면 이미 많이 가려짐, 스샷부터")
# 셋 다 무릎을 끌어안고 고개 숙여 졸다(doze) → 차례로 고개 들어 깸(awake) → 무릎 세움(prep) → 한 무릎(kneel) → 섬(stand). motion_ep1.py 키·BLEND를 그대로 씀
# python3 motion_sit.py <makehuman> <out.json> shots [pick.json]   → 스크린샷 후보(시각 SHOT마다 넓은 카메라 WV 5개) / pick 있으면 고른 것만
import json, os, sys
G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
import motion_ep1 as M
import motion_cand as C
E = M.E
HUGC = dict(C.HUG, **E.sym(thigh=[-0.1, 0.82, 0.56], calf=[-0.12, -0.93, 0.35], foot=[-0.05, -0.35, 0.93]))   # 무릎·발을 모음(정강이 틈으로 아래가 보이던 것)
DOZE = dict(HUGC, **E.sp([0, 0.85, 0.52], [0, 0.8, 0.6], [0, 0.75, 0.66], [0, 0.45, 0.89], [0, 0.2, 0.98]))   # 고개를 무릎 쪽으로 떨굼
PSF = [[x, z, float(os.environ.get("YAW%d" % i, [0, -10, 0][i]))] for i, (x, z, _) in enumerate(M.PSIT)]   # 앉은 동안 셋 다 앞(카메라 쪽)을 봄(극장4 사용자: "앉은 옆모습이 이상, 셋 다 앞모습") → prep에서 서로 쪽으로 돌아섬
FACE_UP = [[['wide', 0.6]], [['frown', 0.6]], [['glare', 0.8]]]
# 극장4 사용자 선택 A: 다리 앞으로 세워 앉아 고개 떨굼(E.SIT, 팔로 가슴·아래 가림 SIT0~2). SITPOSE=hug면 예전 무릎 끌어안기
HEADDOWN = E.sp([0, 1, 0.08], [0, 0.97, 0.25], [0, 0.85, 0.52], [0, 0.55, 0.83], [0, 0.3, 0.95])
if os.environ.get('SITPOSE') == 'hug': POSE = [(DOZE, HUGC, lambda i: M.HG)]
else: POSE = [(dict(E.SIT, **HEADDOWN), E.SIT, lambda i: [M.SIT0, M.SIT1, M.SIT2][i])]
for name, body, fm in [('doze', POSE[0][0], lambda i: [['blink', 1]]), ('awake', POSE[0][1], lambda i: FACE_UP[i])]:
    cv = POSE[0][2]
    M.KEYS[name] = [(PSF[i], body, cv(i), fm(i), 1) for i in range(3)]
    E.S(name, PSF, [M.bd(body, fm(i)) for i in range(3)], [0, 1, 3], [0, 1, 0], 40, [M.cvjs(i, cv(i)) for i in range(3)] + ["window.__SITF=[1,1,1];"])
# 무릎 세움 → 한 무릎 사이 중간 키(2026-12-13 어려운 일 19): 바로 섞으면 꿇는 다리 허벅지가 앞으로 뻗은 자세를 지나가 다리가 들리고 몸이 떴다.
# tuck = 꿇을 다리 무릎을 앞 바닥에 내리고 정강이를 접어 발뒤꿈치에 앉음, 다른 다리는 무릎 세운 채. 여기서 kneel로는 무릎·정강이가 바닥에 붙은 채 엉덩이만 올라감
def TUCK(K): return dict(K, thigh_l=[0.1, float(os.environ.get('TKY', -0.38)), 0.92], calf_l=[0, 0.02, -1], thigh_r=[-0.08, 0.72, 0.69], calf_r=[0, -0.97, -0.24], foot_r=[0, -0.25, 1])
TK = [TUCK(M.KNEELK), M.mirror(TUCK(M.KNEEL)), TUCK(M.KNEEL)]; TKF = [[['wide', 0.5]], [['frown', 0.6]], [['glare', 1]]]
M.KEYS['tuck'] = [(M.PS[i], TK[i], M.RISE[i], TKF[i], 0) for i in range(3)]
E.S('tuck', M.PS, [M.bd(TK[i], TKF[i]) for i in range(3)], [0, 1, 3], [0, 1, 0], 40, [M.cvjs(i, M.RISE[i]) for i in range(3)] + ["window.__SITF=[0,0,0];"])
M.KN = list(M.KEYS)
# 사람마다 (시작, 끝, 키A, 키B, 팔 앞서기): 케이 → 베스 → 세리나 차례로 깸, 5.5초부터 셋이 일어섬
LEADS = float(os.environ.get('LEADS', 1.6))   # 한 무릎→섬 팔 앞서기
TKT = float(os.environ.get('TKT', 0.5))   # prep→tuck 길이(초), 나머지는 tuck→kneel
def seg(w0, a0, p0, k0, s0, s1): return [(w0, w0 + 0.8, 'doze', 'awake', 1.0), (a0, p0, 'awake', 'prep', 1.6), (p0, p0 + TKT, 'prep', 'tuck', 1.6), (p0 + TKT, k0, 'tuck', 'kneel', 1.0), (k0, s1, 'kneel', 'stand', LEADS)]
M.SEG = {0: seg(1.6, 5.6, 6.4, 7.3, 7.3, 8.4), 1: seg(2.6, 5.8, 6.6, 7.5, 7.5, 8.6), 2: seg(3.4, 5.5, 6.3, 7.2, 7.2, 8.3)}
# 베스 한 무릎 아래 손(극장4 영상): 앞 카메라에서 7.3~7.7초 손 아래 틈 → 가리기 값 고침(recover가 중간 프레임에서 이 값으로 다시 풂)
if os.environ.get('BCV'): M.RISE[1][1][2].update(json.loads(os.environ['BCV']))
# 베스 선 자세 가슴 손 위 가장자리 1~4픽셀(극장4 영상, 앞 멀리 카메라) → 섬 키에 들어간 뒤 COVER를 BSTC 값으로 다시 풂
BSTC = os.environ.get('BSTC', '{"dy":0.04,"dz":-0.03,"hand":"coverflat"}')   # 원래 STC[1] dy -0.1
_fr = M.frame
def _frame(t, camjs):
    js = _fr(t, camjs)
    if BSTC and M.state(1, t)[1] == 'stand' and M.state(1, t)[2] > 0.95 or (BSTC and M.state(1, t)[0] == 'stand'):
        js = js.replace("(()=>{", "(()=>{", 1).replace(camjs, "COVER(1,'r','chest',%s);" % BSTC + camjs, 1)
    return js
M.frame = _frame
SHOT = [1.0, 2.4, 4.6, 6.3, 7.5, 9.0]   # 졸음 · 케이 깸 · 셋 다 깸 · 무릎 세움 · 한 무릎 · 섬
if os.environ.get('SHOTT'): SHOT = [float(x) for x in os.environ['SHOTT'].split(',')]   # 극장4: 한 다리 짚고 일어서기 순차 10장 SHOTT=6.0,6.3,..,8.7
WV = [([0.1, 1.9, 3.6], [0.05, 0.6, -0.2], 62), ([0.1, 1.3, 3.8], [0.05, 0.6, -0.2], 60), ([-1.9, 1.6, 2.9], [0.0, 0.6, -0.2], 62), ([1.9, 1.6, 2.9], [0.0, 0.6, -0.2], 62), ([0.1, 1.0, 3.3], [0.05, 0.55, -0.2], 64)]
import math   # 넓은 카메라 둘레 후보 더(앞쪽 -60~60도, 높이 1.4·2.0·2.6)
WV += [([round(3.4 * math.sin(math.radians(a)), 2), y, round(3.4 * math.cos(math.radians(a)) - 0.2, 2)], [0.0, 0.6, -0.2], 62) for y in (1.4, 2.0, 2.6) for a in range(-60, 61, 20)]
# 낮은 카메라(극장4, 사용자 "A·B 낮은 각도로 스샷 다시"): 높이 0.5·0.8·1.0, 목표 높이 0.5 → 26번부터
WV += [([round(3.2 * math.sin(math.radians(a)), 2), y, round(3.2 * math.cos(math.radians(a)) - 0.2, 2)], [0.0, 0.5, -0.2], 60) for y in (0.5, 0.8, 1.0) for a in range(-60, 61, 20)]
# 더 촘촘한 낮은 둘레(47번부터): 높이 0.9·1.1·1.25, -90~90도 10도마다
WV += [([round(3.2 * math.sin(math.radians(a)), 2), y, round(3.2 * math.cos(math.radians(a)) - 0.2, 2)], [0.0, 0.5, -0.2], 60) for y in (0.9, 1.1, 1.25) for a in range(-90, 91, 10)]
# 98번 자리를 좁게(104번부터): 화각 44·50, 목표 높이 0.45·0.6, 옆 35·40·45도
WV += [([round(3.2 * math.sin(math.radians(a)), 2), 1.25, round(3.2 * math.cos(math.radians(a)) - 0.2, 2)], [0.0, ty, -0.2], f) for a in (35, 40, 45) for ty in (0.45, 0.6) for f in (44, 50)]
# 앞모습 앉은 컷 넓게(116번부터): 앞 높이 1.4·1.7, 거리 3.4·3.8, 화각 72
WV += [([0.0, y, d - 0.2], [0.05, 0.5, -0.2], 72) for y in (1.4, 1.7) for d in (3.4, 3.8)]
# 왼쪽(케이·세리나)만 담는 카메라(120번부터, 극장4 영상: 7.3~7.7초 베스 꿇은 자세가 어느 쪽에서나 보여 그 순간은 베스를 화면 밖으로)
WV += [([x, y, 3.2], [-0.45, ty, -0.2], f) for x in (-0.3, -0.9) for y in (1.4, 1.8) for ty in (0.6,) for f in (40, 48)]
# 선 컷 멀리(128번부터): 앞 거리 4.2·4.8, 높이 1.5·2.1, 화각 50·58
WV += [([0.0, y, d - 0.2], [0.05, 0.9, -0.2], f) for d in (4.2, 4.8) for y in (1.5, 2.1) for f in (50, 58)]
if __name__ == '__main__':
    MH, out = sys.argv[1], sys.argv[2]; pk = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else None
    ONLY = [int(x) for x in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else None   # ONLY=0,1: 그 컷의 낮은 카메라만
    ONLYC = eval(os.environ.get('ONLYC', 'range(26, 99)'))   # 볼 카메라 번호
    fr, idx = [], []
    for k, t in enumerate(SHOT):
        for c, w in enumerate(WV):
            if (pk is None or pk[str(k)] == c) and (ONLY is None or (k in ONLY and c in ONLYC)):
                cc, tg, fv = w
                if t > 8.5: tg = [tg[0], 1.0, tg[2]]   # 선 컷은 목표를 올림
                fr.append(M.frame(t, M.wide(cc, tg, fv))); idx.append([k, c])
    json.dump(idx, open(out + '.idx.json', 'w')); print(*M.build(MH, out, fr))
