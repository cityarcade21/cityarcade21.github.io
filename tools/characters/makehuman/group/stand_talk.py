# 1화 서서 가리고 대화 15초(극장5, 사용자: "그냥 서서 가리고 시작 / 어떻게 된거야 / 픽시의 장난이군 / 어떻게하지 / 잭이 어떻게하겠지(케이) / 다양한 포즈 각도 근접샷으로 15초")
# 대사(영어, 목소리 tts.py): 베스 What happened? · 세리나 This is Pixie's prank. · 베스 What do we do? · 케이 Jack will figure something out.
# 셋 다 선 채 가림(motion_ep1 STC, 베스 가슴은 BSTC 값. 손·무릎 기본값은 아래 D_CRO·D_CH·D_LEGS·D_KNEE, 예전 값은 STAND_OLD=1) — 시선·표정·몸 기울기가 다른 선 키 여럿을 BLEND로 잇고, 말하는 사람 입은 TALK(목소리 세기)
# 1) EXPO=1 python3 stand_talk.py <makehuman> <S>/ss.json search <목소리 폴더>   → group.js(1080×1920) → 컷마다 노출 0·가림 없는 카메라
# 2) python3 stand_talk.py <makehuman> <S>/sr.json render <목소리 폴더> stand_talk_pick.json → group.js → python3 stand_talk.py - <S>/out.wav sound <목소리 폴더> → 자막 합치기
import json, os, sys, math, glob
G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
import numpy as np
import motion_ep1 as M
E = M.E
E.shots.clear()
T = 15.0; FPS = 24
KK = sys.argv[4] if len(sys.argv) > 4 else None
WHO = {'kay': 0, 'bess': 1, 'se': 2}
LS = json.loads(os.environ.get('LS', '[2.0, 5.0, 8.0, 11.0]'))   # 대사 시작
PS = M.PS
H = [[p[0], 1.5, p[1]] for p in PS]   # 머리 자리
# 기본값(어려운 일 23, 2026-12-13): 전신 정면·±45도 54장(시각 6개)+90장(시각 10개) 노출 0인 값. STAND_OLD=1이면 예전 기본값(극장6·7 영상을 찍은 값)
OLD = os.environ.get('STAND_OLD') == '1'
D_CRO = '[null,null,null]' if OLD else '[{"ax":1,"dx":-0.562,"dy":0.697,"dz":0.154,"tx":0.233,"tz":0.264,"ux":0.003,"c":-12.66,"pa":85.232,"cl":-9.563,"cf":11.722,"c4":-11.556,"sp":-10.5},{"ax":1,"dx":0.305,"dy":0.796,"dz":0.245,"tx":-0.019,"tz":0.282,"ux":-0.037,"c":-11.604,"pa":98.006,"cl":-9.152,"cf":9.289,"c4":-11.945,"sp":-13.587},{"ax":1,"dx":0.264,"dy":0.556,"dz":0.166,"tx":0.098,"tz":0.24,"ux":-0.026,"c":-12.584,"pa":62.701,"cl":-10,"cf":12,"c4":-4.909,"sp":-12.282}]'
D_CH = '[null,null,null]' if OLD else '[{"dx":0.12,"dy":0.02,"dz":-0.11},{"dx":0.12},{"dx":0.12,"dy":0,"dz":-0.05}]'
D_LEGS = '[0,0,0]' if OLD else '[3,3,3]'
D_KNEE = '[null,null,null]' if OLD else '[[14,-2,30,45,10,"l",35],[14,-2,30,45,10,"l",35],[14,-2,30,45,10,"l",35]]'
STC = [list(c) for c in M.STC]
STC[1] = [('r', 'chest', json.loads(os.environ.get('BSTC', '{"dy":0.04,"dz":-0.03,"hand":"coverflat"}'))), STC[1][1]]
for i, o in enumerate(json.loads(os.environ.get('CRO', D_CRO))):   # 아래 가리기 손(전신 컷에서 세리나 손가락 틈)
    if o is not None: STC[i] = [STC[i][0], (STC[i][1][0], 'crotch', o)]
for i, o in enumerate(json.loads(os.environ.get('CH', D_CH))):   # 가슴 가리기 손 값 덧씌움(dx 바깥쪽으로·dy·dz·hl)
    if o is not None: STC[i] = [(STC[i][0][0], 'chest', dict(STC[i][0][2], **o)), STC[i][1]]
UP = [0.1, 2.4, -0.3]
# 키: 사람마다 (시선, 표정, 기울기)
K = {
    'k0': [([-1.6, 1.9, 1.6], [['wide', 0.5]], [0, 0, 0]), ([1.0, 0.5, 1.0], [['frown', 0.6]], [0, 0, 0]), ([1.6, 1.6, 1.2], [['glare', 0.6]], [0, 0, 0])],   # 두리번 · 베스는 자기 몸을 내려다봄
    'k1': [(H[1], [['wide', 0.4]], [0.03, 0, 0]), (H[2], [['wide', 0.6], ['frown', 0.4]], [0, 0, 0.03]), ([-1.4, 1.8, 1.0], [['focus', 0.6]], [0, 0, 0])],   # 베스 "What happened?"
    'k2': [(H[2], [['frown', 0.4]], [0, 0, 0]), (H[2], [['wide', 0.3]], [0, 0, 0]), (UP, [['glare', 1]], [0, 0, -0.03])],   # 세리나 위를 보며 "This is Pixie's prank."
    'k3': [([-0.2, 0.8, 1.4], [['sad', 0.5], ['frown', 0.35]], [0, 0, 0.02]), (H[0], [['frown', 0.7], ['sad', 0.3]], [-0.03, 0, 0]), (H[1], [['focus', 0.5]], [0, 0, 0])],   # 베스 "What do we do?" · 케이 생각
    'k4': [(H[1], [['smile', 0.5]], [0.02, 0, 0.02]), (H[0], [['wide', 0.3]], [0, 0, 0]), (H[0], [['aloof', 0.6]], [0, 0, 0])],   # 케이 "Jack will figure something out."
}
LEAN = json.loads(os.environ.get('LEAN', '[0,0,0]'))   # 사람마다 윗몸 앞으로 숙임(도)
LEGS = json.loads(os.environ.get('LEGS', D_LEGS))   # 사람마다 다리 더 모음(도, STANDPOST 5.5도에 더함)
LEGJS = "window.LEGADD=(i,a)=>{use(i);const {BB,qa,Z}=__S;for(const [n,sg] of [['l',1],['r',-1]]){BB['thigh_'+n].quaternion.multiply(qa(Z,-sg*a));BB['foot_'+n].quaternion.multiply(qa(Z,sg*a))}__S.g2.updateWorldMatrix(true,true)};window.LEGK=(i,n,f,a,k,r,t,y)=>{use(i);const {BB,qa,X,Y,Z,T}=__S;const sg=n=='l'?1:-1;BB['thigh_'+n].quaternion.multiply(qa(Z,-sg*a)).multiply(qa(Y,-sg*r)).multiply(qa(X,-f));BB['calf_'+n].quaternion.multiply(qa(X,k));BB['foot_'+n].quaternion.multiply(qa(X,f-k+t)).multiply(qa(Z,sg*a));if(y){const F=BB['foot_'+n];F.parent.updateWorldMatrix(true,false);const pq=F.parent.getWorldQuaternion(new T.Quaternion());F.quaternion.premultiply(pq).premultiply(qa(new T.Vector3(0,1,0),sg*y)).premultiply(pq.clone().invert())}__S.g2.updateWorldMatrix(true,true)};"
KNEE = json.loads(os.environ.get('KNEE', D_KNEE))   # 사람마다 한쪽 무릎 넣어 서기 [허벅지 앞으로, 안으로, 무릎 굽힘, 허벅지 안쪽 돌림, 발끝 내림, 다리 'l'|'r'(기본 l: EXPO 점이 x -0.2쪽이라 왼 무릎이 덮음), 발끝 바깥으로 되돌림(안쪽 돌림 때문에 발끝이 안으로 도는 것을 세로축으로 되돌림)](도)
# 극장7 대사 판(VAR=C 베스 공주병 · D 케이·잭 떡밥): 키 표정·시선만 바꿈(가리기·몸 그대로)
VARS = {
    'C': {'k1': [None, (H[2], [['glare', 0.8], ['frown', 0.5]], None), None],   # 베스 "How dare she! I'm a princess!"
          'k2': [None, (H[2], [['glare', 0.7]], [0, 0, 0.02]), (H[1], [['aloof', 0.8]], [0, 0, -0.02])],   # 세리나 "Not in here, you're not." 베스를 보며 시큰둥
          'k3': [None, (H[2], [['frown', 0.8], ['wide', 0.3]], [-0.02, 0, 0]), None]},   # 베스 "Then do some magic!" 세리나에게
    'D': {'k1': [None, (UP, [['glare', 1]], [0, 0, 0]), None],   # 베스 "That tiny brat!" 위를 노려봄
          'k2': [None, (H[2], [['sad', 0.4]], None), ([0.9, 0.6, 1.4], [['sad', 0.7], ['frown', 0.3]], [0, 0, 0.02])],   # 세리나 "We shouldn't have laughed." 고개 숙임
          'k3': [None, (H[0], [['wide', 0.5], ['sad', 0.4]], [-0.03, 0, 0]), None]},   # 베스 "Who's coming for us?" 케이를 봄
}
for n, row in VARS.get(os.environ.get('VAR', ''), {}).items():
    for i, v in enumerate(row):
        if v: K[n][i] = (v[0], v[1], v[2] if v[2] is not None else K[n][i][2])
for n, ks in K.items():
    st = {i: {'look': [round(x, 3) for x in ks[i][0]], 'fm': ks[i][1], 'lean': [ks[i][2][0] + LEAN[i], ks[i][2][1], ks[i][2][2]]} for i in range(3)}
    E.S(n, [list(p) for p in PS], [None] * 3, [0, 1, 3], [0, 1, 0], 40, ["LEGADD(%d,%s);" % (i, LEGS[i]) for i in range(3) if LEGS[i]] + ["LEGK(%d,'%s',%s);" % (i, KNEE[i][5] if len(KNEE[i]) > 5 else 'l', ','.join(str(x) for x in (KNEE[i] + [0, 0])[:5] + [KNEE[i][6] if len(KNEE[i]) > 6 else 0])) for i in range(3) if KNEE[i]] + [M.cvjs(i, STC[i]) for i in range(3)] + ["window.__SITF=[0,0,0];"], stand=st)
M.KEYS = {n: [(PS[i], None, STC[i], ks[i][1], 0) for i in range(3)] for n, ks in K.items()}
M.KN = list(K)
def sg(*a): return [(t0, t0 + d, x, y, 1.0) for (t0, d, x, y) in a]   # (시작, 길이, 키A, 키B)
# 고개를 먼저 돌리고 말함: 말하는 사람은 대사 0.5초 전부터, 듣는 사람은 조금 늦게
M.SEG = {0: sg((1.7, 0.8, 'k0', 'k1'), (4.9, 0.7, 'k1', 'k2'), (8.4, 0.9, 'k2', 'k3'), (10.5, 0.5, 'k3', 'k4')),
         1: sg((1.3, 0.7, 'k0', 'k1'), (4.7, 0.7, 'k1', 'k2'), (7.3, 0.7, 'k2', 'k3'), (11.3, 0.8, 'k3', 'k4')),
         2: sg((1.9, 0.8, 'k0', 'k1'), (4.3, 0.7, 'k1', 'k2'), (8.0, 0.8, 'k2', 'k3'), (11.4, 0.8, 'k3', 'k4'))}
# 목소리 세기 → 입
L = json.load(open(KK + '/lines.json')) if KK else []
ENV = {}
for n in range(len(L)):
    import soundfile as sf
    a, sr = sf.read(sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]); hop = sr // FPS; k = len(a) // hop
    r = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(k)]); ENV[n] = (np.clip(r / (np.percentile(r, 90) + 1e-6), 0, 1.2), len(a) / sr)
def talk(i, t):
    for n, (who, _, _) in enumerate(L):
        e, d = ENV[n]
        if WHO[who] == i and LS[n] <= t < LS[n] + d: return float(e[min(int((t - LS[n]) * FPS), len(e) - 1)])
    return 0.0
TALKJS = "window.TALK=(i,w)=>{const F=FACES.talk;for(const [me,mk] of __S.MS[i].morphMeshes){const f=me.morphTargetInfluences;for(const k in F){const j=mk.indexOf(k);if(j>=0)f[j]+=F[k]*w*1.6}}};"
M.BLKJS += TALKJS + LEGJS
# 컷(시작, 끝, 사람): 모두 가까이. 카메라 = 1000+10×사람+방향(머리, 8방향 45도) / 3000+10×사람+방향(가슴 위까지, 거리 1.3) / 4000+10×사람+방향(아래에서 올려봄)
CUTS = [(0.0, 1.5, 0), (1.5, 3.4, 1), (3.4, 4.6, 0), (4.6, 6.4, 2), (6.4, 7.7, 1), (7.7, 9.6, 1), (9.6, 10.9, 0), (10.9, 12.8, 0), (12.8, 13.9, 2), (13.9, T, 2)]   # 극장6: 마지막을 세리나 전신 → 셋 넓은 위 컷으로 나눔
ANG = list(range(0, 360, 45))
# 전신 컷(사용자 "너무 상반신만 나오면 안 되고 전신샷도 절반"): 짝수 컷을 전신으로. 셋 전신 GW(앞·비스듬, 높이 1.2~1.6)
FULL = json.loads(os.environ.get('FULL', '[0, 2, 6, 8, 9]'))   # 극장6: 컷4(베스)는 전신이 모두 가려지거나 노출이라 근접으로
GW = [([round(d * math.sin(math.radians(a)), 2), y, round(d * math.cos(math.radians(a)) - 0.2, 2)], [0.05, 0.9, -0.2], f) for d, f in ((3.8, 50), (4.6, 44)) for y in (1.9, 2.3) for a in (-40, -20, 0, 20, 40)]   # 1.2·1.6은 아래 손 틈이 보여(노출 14~100) 위에서 내려다봄
GW += [([round(d * math.sin(math.radians(a)), 2), y, round(d * math.cos(math.radians(a)) - 0.2, 2)], [0.05, 0.85, -0.2], f) for d, y, f in ((5.6, 2.8, 36), (6.4, 3.3, 32), (5.6, 3.6, 36)) for a in (-30, -15, 0, 15, 30)]   # 6020~: 더 멀고 높은 셋 넓은 위 컷(극장6, 손 틈이 작아져 안 보이게)
def vf(f): return round(2 * math.degrees(math.atan(math.tan(math.radians(f / 2)) * (405 / 525) / (1080 / 1920))), 1)
def cam(c, t, t0, t1):
    if c // 1000 == 6: cc, tg, fv = GW[c % 1000]; return M.wide(cc, tg, fv)   # 셋 전신
    kind, p, d = c // 1000, (c % 1000) // 10, c % 10; a = math.radians(ANG[d])
    if kind == 1: return M.aim(p, [round(1.0 * math.sin(a), 2), 0.05, round(1.0 * math.cos(a), 2)], vf(30), 0, 'head')
    if kind == 3: return M.aim(p, [round(1.35 * math.sin(a), 2), 0.0, round(1.35 * math.cos(a), 2)], vf(34), -0.2, 'head')
    if kind == 5: return M.aim(p, [round(2.6 * math.sin(a), 2), 0.85, round(2.6 * math.cos(a), 2)], 42, 0.0, 'pelvis')   # 한 사람 전신
    return M.aim(p, [round(0.95 * math.sin(a), 2), -0.45, round(0.95 * math.cos(a), 2)], vf(32), -0.05, 'head')   # 4: 아래에서
def frame(t, c, t0, t1):
    cj = cam(c, t, t0, t1); js = M.frame(t, cj)
    tk = ''.join("TALK(%d,%.3f);" % (w, talk(w, t)) for w in range(3) if talk(w, t) > 0)
    return js.replace(cj, tk + cj, 1) if tk else js
if __name__ == '__main__':
    MH, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    if mode == 'sound':   # 목소리 + 방 울림 조금
        R = 48000; o = np.zeros(int(R * T)); rng = np.random.default_rng(5)
        o += np.convolve(rng.normal(0, 0.004, len(o)), np.ones(200) / 200, 'same')
        import soundfile as sf
        for n in range(len(L)):
            a, sr = sf.read(sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]); a = np.interp(np.arange(int(len(a) * R / sr)) * sr / R, np.arange(len(a)), a)
            s = int(LS[n] * R); a = a[:len(o) - s]; o[s:s + len(a)] += a * 0.9
            rv = np.zeros_like(a)
            for dl, g in ((0.045, 0.18), (0.09, 0.1), (0.14, 0.05)): k = int(dl * R); rv[k:] += a[:-k] * g
            o[s:s + len(a)] += rv
        sf.write(out, np.clip(o, -1, 1).astype(np.float32), R); sys.exit()
    fr, idx = [], []
    if mode == 'search':
        for n, (t0, t1, p) in enumerate(CUTS):
            if os.environ.get('CUTS_ONLY') and n not in eval(os.environ['CUTS_ONLY']): continue
            k = max(3, int((t1 - t0) / float(os.environ.get('STEP', 0.25))))
            cs = eval(os.environ['ONLYC']) if os.environ.get('ONLYC') else [5000 + 10 * p + d for d in range(8)] + [6000 + g for g in range(len(GW))] if n in FULL else [b * 1000 + 10 * p + d for b in (1, 3, 4) for d in range(8)]
            for c in cs:
                for j in range(k + 1):
                    t = min(t0 + (t1 - t0) * j / k, T - 0.01); fr.append(frame(t, c, t0, t1)); idx.append([n, c, t])
    else:
        pk = json.load(open(sys.argv[5]))
        for f in range(int(T * FPS)):
            t = f / FPS; n = [k for k, c in enumerate(CUTS) if c[0] <= t][-1]; t0, t1, _ = CUTS[n]
            fr.append(frame(t, pk[str(n)], t0, t1)); idx.append([n, pk[str(n)], t])
    json.dump(idx, open(out + '.idx.json', 'w')); print(*M.build(MH, out, fr))
