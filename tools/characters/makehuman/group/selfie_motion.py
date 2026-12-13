# 단체 셀카 릴스 움직이는 판(2026-12-13 단셀3, 사용자: "사진기반말고 모션으로"). 맨몸 영상이라 결과는 스크래치에만
# selfie.py의 장면 틀(자리·자세)을 키로 두고 사이를 섞어 움직임. 릴스 A(글자형)·B(픽시 시점)·C(대사형)
# python3 selfie_motion.py <out.json> <A|B|C> <목소리 폴더 kk> [meta|all|t1,t2..]
#   → HELPX="$(cat fx_ep2.js fx_ep3.js wrist.js gest_hands.js wake.js haircol.js fx_ep1n.js selfie.js)" python3 mk_ep1.py <makehuman> out.json spec.json
#   → python3 selfie.py --async spec.json → group.js(VW 1080 VH 1920). 묶음은 selfie_motion.sh
import json, sys, os, math
import numpy as np
G0 = os.path.dirname(os.path.abspath(__file__)); os.chdir(G0)
OUTM, REEL, VDIR = sys.argv[1], sys.argv[2], sys.argv[3]; MODE = sys.argv[4] if len(sys.argv) > 4 else 'all'
os.environ.setdefault('ASPECT', '0.5625')
_argv = sys.argv; sys.argv = [_argv[0], '/dev/null']
_src = open(G0 + '/selfie.py').read(); _src = _src[:_src.index("if os.environ.get('DIAG')")]
exec(_src)
sys.argv = _argv
if 'side' not in dir():
    src6 = open(G0 + '/anim6.py').read(); exec(src6[src6.index('# ---------- 팔 자세'):src6.index('# ---------- 목소리')])
FPS = 24
def sm(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def nv(v): v = np.array(v, float); return v / (np.linalg.norm(v) + 1e-9)
# ---------- 자세 섞기 ----------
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
def lookdef(pl): return W(pl, [0, 1.5, 2.0])
def mixp(a, b, x, pl):
    la = a['look'] if a['look'] is not None else lookdef(pl); lb = b['look'] if b['look'] is not None else lookdef(pl)
    o = {'look': [round(float(t), 4) for t in np.array(la) * (1 - x) + np.array(lb) * x],
         'ik': {s: _ik(a['ik'][s], b['ik'][s], x) for s in 'lr'}, 'arms': {'l': {}, 'r': {}},
         'hl': b['hl'] if x >= 0.5 else a['hl'], 'hr': b['hr'] if x >= 0.5 else a['hr'], 'fm': _fm(a['fm'], b['fm'], x)}
    for k in ('lean', 'extra'): o[k] = [round(a[k][j] * (1 - x) + b[k][j] * x, 3) for j in range(3)]
    for k in ('kneeL', 'kneeR', 'hip'): o[k] = round(a[k] * (1 - x) + b[k] * x, 3)
    return o
def at(keys, t, pl, tr=0.4):   # keys: [(시각, [세 사람 자세])]  다음 키 시각 tr초 전부터 섞음
    k = 0
    for j in range(1, len(keys)):
        if t >= keys[j][0] - tr: k = j
    if k == 0: return [mixp(p, p, 0, pl[i]) for i, p in enumerate(keys[0][1])]
    x = sm((t - (keys[k][0] - tr)) / tr)
    return [mixp(keys[k - 1][1][i], keys[k][1][i], x, pl[i]) for i in range(3)]
def P(look=None, l=None, r=None, fm=(('neutral', 1),), **kw): return pose(look, l, r, fm, **kw)
DNP = lambda look=None, fm=(('neutral', 1),), **kw: pose(look, None, None, fm, **kw)
BULB = [0, 1.95, 1.2]   # 전구 쪽을 보되 고개를 너무 젖히지 않게(젖히면 뒷머리가 찢어짐)
# ---------- 장면(clip): 함수(t) → (자리, 자세들, post, 카메라) ----------
CL = {}
# 1 넓게: 셋이 두리번 → 케이가 휴대폰을 듦
GW = [[-0.42, 0.05, 12], [0.0, -0.05, 0], [0.42, 0.05, -12]]
phW = W(GW[0], [-0.48, 1.74, 0.5]); midW = [0.0, 1.52, 0.05]
KW = [(0, [DNP(BULB, (('wide', 0.6),)), DNP(W(GW[1], [-1.2, 2.0, 1.0]), (('frown', 0.4),)), DNP(W(GW[2], [1.5, 1.6, 0.4]), (('aloof', 0.5),))]),
      (1.1, [DNP(W(GW[0], [1.2, 1.5, 1.5]), (('aloof', 0.6),)), DNP(BULB, (('wide', 0.5),)), DNP(W(GW[2], [-1.0, 1.0, -1.0]), (('frown', 0.4),))]),
      (2.2, [P(phW, LA('HIPR'), SELF_R, (('smug', 0.8),), extra=(0, 0, 8)), DNP(phW, (('wide', 0.5),)), DNP(phW, (('brow', 0.5),))])]
def c_wide(t, cam=None):
    ps = at(KW, t, GW); post = ("PHONE(0,'r',%s,1);SCREEN(1,%s,70);" % (json.dumps(midW), json.dumps(midW))) if t > 1.6 else ''
    k = 0.05 * t; c = (0.35 - k * 0.5, 1.75, 2.0 - k * 2); return GW, ps, post, cam or FR(c, BODY(GW[0]) + BODY(GW[2]), pad=1.12)
CL['wide'] = (c_wide, 3.6)
# 2 셋 셀카(휴대폰 시점): 포즈가 바뀜
K2 = [(0, [P(phW, LA('HIPR'), SELF_R, (('smug', 1),), extra=(0, 0, 8)), P(phW, None, RA('CHEEKPOKE'), (('wide', 0.5), ('pout', 0.8)), extra=(0, 0, -6)), P(phW, LA('BLOWKISS'), None, (('pout', 1),), extra=(0, 0, -10))]),
      (1.2, [P(phW, LA('VSIGN'), SELF_R, (('pout', 0.8),), extra=(0, 0, 10)), P(phW, LA('BUNNY'), RA('BUNNY'), (('pout', 1),), extra=(0, 0, 6)), P(phW, None, RA('CHEEK'), (('sexy', 1),), extra=(0, 0, -8))]),
      (2.4, [P(phW, LA('HIPR'), SELF_R, (('smug', 0.8), ('wide', 0.3)), extra=(0, 0, 8)), P(phW, BA('HEARTUP')[0], BA('HEARTUP')[1], (('pout', 0.8),), extra=(0, 0, -4)), P(phW, LA('HEARTUP'), RA('HIPR'), (('sexy', 1),), extra=(0, 0, -10))])]
def c_sel(t, cam=None):
    ps = at(K2, t, GW); w = [round(0.02 * math.sin(t * 2.3), 3), round(1.52 + 0.015 * math.sin(t * 1.7), 3), 0.05]
    post = "PHONE(0,'r',%s,1);" % json.dumps(w) + ("POV(%s,70);" % json.dumps(w) if cam is None else "SCREEN(1,%s,70);" % json.dumps(w))
    return GW, ps, post, cam or ((0, 1.5, 3), (0, 1.3, 0), 40)
CL['sel'] = (c_sel, 3.6)
# 3 베스 가까이: 머리 넘기기 → 볼
camB = None
K3 = [(0, [P(phW, LA('HIPR'), SELF_R, (('smug', 0.6),), extra=(0, 0, 8)), P(None, LA('HAIRTUCK'), None, (('sexy', 1),), extra=(0, 0, 6)), DNP(phW)]),
      (1.0, [P(phW, LA('HIPR'), SELF_R, (('smug', 0.6),), extra=(0, 0, 8)), P(None, LA('CHEEK'), RA('HIPR'), (('aloof', 0.7),), extra=(0, 0, -6)), DNP(phW)])]
def c_bess(t, cam=None):
    ps = at(K3, t, GW); ps[1]['look'] = W(GW[1], [0.15, 1.6, 1.0])
    return GW, ps, "PHONE(0,'r',%s,1);AIM(1,'head',[%.3f,0.03,0.8],-0.14,34);" % (json.dumps(midW), 0.22 - 0.06 * t), ((0, 1.5, 3), (0, 1.3, 0), 34)
CL['bess'] = (c_bess, 2.6)
# 4 케이 가까이: 휴대폰 내리고 시큰둥
K4 = [(0, [P(phW, LA('HIPR'), SELF_R, (('aloof', 0.8),), extra=(0, 0, 8)), DNP(), DNP()]),
      (0.9, [P(None, BA('CROSS')[0], BA('CROSS')[1], (('aloof', 1),), extra=(0, 0, -4)), DNP(), DNP()])]
def c_kei(t, cam=None):
    ps = at(K4, t, GW, 0.6); ps[0]['look'] = W(GW[0], [-0.1, 1.58, 1.0])
    post = ("PHONE(0,'r',%s,1);" % json.dumps(midW)) if t < 0.9 else ''
    return GW, ps, post + "AIM(0,'head',[%.3f,-0.08,1.0],-0.08,38);" % (-0.22 + 0.05 * t), ((0, 1.5, 3), (0, 1.3, 0), 34)
CL['kei'] = (c_kei, 2.6)
# 5 세리나 마법으로 벽(문) 열기 → 벽이 불을 먹음(실패)
WALLZ = -2.27
GF = [[-0.55, 0.45, 175], [0.55, 0.5, -175], [0.0, 0.0, 180]]
FI0, FI1 = 0.55, 0.9
WT = np.array([0.0, 1.35, WALLZ])
def fire_arm(i, pl):
    sh = np.array([pl[0], 1.42, pl[1]]) - leftv(pl) * 0.17; v = WT - sh
    d = nv([float(np.dot(v, leftv(pl))), float(v[1]), float(np.dot(v, fwdv(pl)))]); up = np.array([0, 1.0, 0])
    return side(list(d * 0.9), [-1, -0.6, -0.2], list(0.55 * up + 0.6 * d), list(0.3 * up - d))
FA = (fire_arm(2, GF[2]), 'open')
K5 = [(0, [DNP(W(GF[2], [0, 1.5, 0])), DNP(W(GF[2], [0, 1.5, 0])), DNP(list(WT), (('frown', 0.6), ('focus', 0.4)))]),
      (0.45, [DNP(list(WT), (('wide', 0.5),)), DNP(list(WT), (('wide', 0.5),)), P(list(WT), None, FA, (('glare', 1),))]),
      (1.7, [DNP(list(WT), (('aloof', 0.8),)), DNP(W(GF[2], [0, 1.5, 0]), (('brow', 0.6),)), DNP(list(WT), (('annoy', 0.7),))])]
def c_fire(t, cam=None):
    ps = at(K5, t, GF, 0.35); hs = np.array([GF[2][0], 1.56, GF[2][1]]); fd = nv(WT - hs)
    post = "window.FIREHAND='r';window.FIREDIR=%s;window.FIREEND=%.2f;window.SMOKEC=new __S.T.Vector3(0,1.35,%.3f);FIRE(2,%s);" % (
        json.dumps([round(float(x), 4) for x in fd]), FI1, WALLZ + 0.05, 'null' if t < FI0 or t > FI0 + FI1 + 1.8 else '%.3f' % (t - FI0))
    return GF, ps, post, cam or ((1.35, 1.15, -1.75), (-0.15, 1.3, -0.5), 62)
CL['fire'] = (c_fire, 2.8)
# 6 타이머: 생수병에 기댄 휴대폰 앞에서 포즈가 빠르게 바뀌고 다 같이 점프
PH6 = [0.0, 0.32, 1.6]
def ps6(a, b, c): return [P(PH6, *a), P(PH6, *b), P(PH6, *c)]
K6 = [(0, ps6((BA('ARMSUPV')[0], BA('ARMSUPV')[1], (('wide', 0.6),)), (LA('HIPR'), RA('VSIGN'), (('smug', 1),)), (LA('HANDONHEAD'), RA('HIPR'), (('sexy', 1),)))),
      (0.6, ps6((LA('HEARTUP'), RA('HIPR'), (('pout', 1),)), (BA('HEARTUP')[0], BA('HEARTUP')[1], (('pout', 0.8),)), (LA('VSIGN'), RA('VSIGN'), (('smug', 0.8),)))),
      (1.2, ps6((BA('BEHINDHEAD')[0], BA('BEHINDHEAD')[1], (('sexy', 1),)), (LA('BLOWKISS'), RA('HIPR'), (('pout', 1),)), (BA('ARMSUPV')[0], BA('ARMSUPV')[1], (('wide', 0.6),)))),
      (1.8, ps6((LA('FISTUP'), RA('VSIGN'), (('sexy', 1),)), (BA('UP')[0], BA('UP')[1], (('smug', 1),)), (BA('ARMSUPV')[0], BA('ARMSUPV')[1], (('wide', 0.8), ('pout', 0.3)))))]
def c_timer(t, cam=None):
    ps = at(K6, t, G19, 0.25)
    j = max(0.0, math.sin(math.pi * (t - 2.2) / 0.7)) if 2.2 <= t < 2.9 else 0.0
    for i, h in enumerate((0.34, 0.3, 0.4)):
        ps[i]['kneeL'] = round(ps[i]['kneeL'] * 0 + 30 * j, 2); ps[i]['kneeR'] = round(26 * j, 2)
    post = "for(const [i,h] of [[0,%.3f],[1,%.3f],[2,%.3f]]){JUMP(i,h)};" % (0.34 * j, 0.3 * j, 0.4 * j)
    post += "PHONEAT([0,0.32,1.6],[0,1.15,-0.4],{bottle:0});__S.ph.bt.visible=true;__S.ph.bt.position.set(0,0,1.63);__S.ph.bt.scale.setScalar(0.9);"
    if cam is None: post += "POV([0,1.25,-0.45],74);"
    return G19, ps, post, cam or ((0, 1.5, 3), (0, 1.3, 0), 40)
CL['timer'] = (c_timer, 3.0)
# 7 찍은 사진 보기: 휴대폰을 들어 셋이 들여다봄
scr7 = W(G18[0], [0, 1.15, 0.35])
K7 = [(0, [P(scr7, LOOKPH[0], LOOKPH[1], (('wide', 0.3),), lean=(4, 0, 0)), DNP(scr7, lean=(2, 0, 0)), DNP(scr7, lean=(2, 0, 0))]),
      (1.0, [P(scr7, LOOKPH[0], LOOKPH[1], (('wide', 0.5),), lean=(10, 0, 0)), P(scr7, LA('CHEEK'), None, (('pout', 0.6), ('wide', 0.5)), lean=(14, 0, 0)), P(scr7, None, RA('BLOWKISS'), (('smug', 1),), lean=(14, 0, 0))])]
def c_look(t, cam=None):
    ps = at(K7, t, G18, 0.8)
    post = "PHONE(0,'b',%s,1);SCREENIMG('/mh0/sel_shot2.png');" % json.dumps(W(G18[0], [0, 1.62, 0.05]))
    return G18, ps, post, cam or FR(W(G18[0], [-0.26 + 0.03 * t, 1.7, -0.24]), [scr7, face(G18[1], 1.55), face(G18[2], 1.5)], pad=1.06)
CL['look'] = (c_look, 2.6)
# 8 끝: 케이가 카메라를 가리킴(A) / 베스가 위의 픽시를 올려다봄(B)
def c_endk(t, cam=None):
    ps = at([(0, [DNP(), DNP(), DNP()]), (0.5, [P(W(GW[0], [0.05, 1.58, 1.0]), LA('HIPR'), RA('POINTCAM'), (('smug', 0.8),), extra=(0, 0, 6)), DNP(), DNP()])], t, GW)
    ps[0]['look'] = W(GW[0], [0.05, 1.58, 1.0])
    return GW, ps, "AIM(0,'head',[0.05,-0.2,%.3f],-0.22,46);" % (1.25 - 0.1 * t), ((0, 1.5, 3), (0, 1.3, 0), 36)
CL['endk'] = (c_endk, 2.0)
def c_endb(t, cam=None):
    up = W(GW[1], [0.0, 1.95, 0.8])
    ps = at([(0, [DNP(), DNP(up), DNP()]), (0.6, [DNP(), P(up, BA('CROSS')[0], BA('CROSS')[1], (('aloof', 0.9),)), DNP()])], t, GW)
    return GW, ps, "AIM(1,'head',[0.0,0.3,1.0],-0.2,42);", ((0, 1.5, 3), (0, 1.3, 0), 40)
CL['endb'] = (c_endb, 3.2)
# 픽시 시점 카메라(B): 위에서 살짝 흔들리며 내려다봄
def pxcam(t, tg, back=(0.3, 2.12, 1.25), fov=56):
    c = (back[0] + 0.04 * math.sin(t * 2.6), back[1] + 0.05 * math.sin(t * 1.9), back[2] + 0.03 * math.sin(t * 1.3)); return (c, tg, fov)
# ---------- 릴스 대본(2026-12-13 단셀3: 세 편 모두 말하기 넣음, 길이는 대사에 맞춤) ----------
# 한 줄: (사람, 영어, 한글 자막, 장면, 장면 안 시작, 카메라종류, 뒤 여유초). 사람 None이면 말 없는 칸(영어 자리에 길이). px = 픽시(목소리만, 화면 밖)
LINES = {
 'A': [('kay', "Pixie locked us in.", '픽시가 우리를 가뒀어', 'wide', 0.0, None, 0.2),
       ('se', "Escape plan?", '탈출 계획은?', 'wide', 1.4, None, 0.1),
       ('bess', "None. So... selfie!", '없어. 그러니까… 셀카!', 'sel', 0.0, None, 0.3),
       ('bess', "A princess needs good lighting.", '공주는 조명이 생명이야', 'bess', 0.2, None, 0.2),
       ('kay', "This is our best idea?", '이게 최선이야?', 'kei', 0.1, None, 0.2),
       ('se', "Fine. I'll open the door.", '좋아. 내가 문 열어 볼게', 'fire', 0.0, None, 0.6),
       ('kay', "The wall ate it.", '벽이 먹었네', 'fire', 1.9, None, 0.2),
       ('bess', "Pose! Pose! Jump!", '포즈! 포즈! 점프!', 'timer', 0.4, None, 0.4),
       ('se', "Send it to Pixie.", '픽시한테 보내자', 'look', 0.4, None, 0.2),
       ('kay', "You're next.", '다음은 너야', 'endk', 0.2, None, 0.7)],
 'B': [('px', "I locked them up to punish them.", '벌 주려고 가뒀는데', 'wide', 0.6, 'px', 0.2),
       ('px', "Why are they taking selfies?", '왜 셀카를 찍고 있어?', 'sel', 0.2, 'px', 0.1),
       ('bess', "Chin up, Kay.", '턱 들어, 케이', 'sel', 1.6, 'px', 0.2),
       ('px', "Matching poses, too?", '포즈까지 맞춰서?', 'timer', 0.0, 'px', 0.3),
       ('se', "She'll be so jealous.", '걔 엄청 샘날걸', 'look', 0.2, 'px', 0.1),
       ('px', "...Without me?", '…나만 빼고?', 'look', 1.4, 'px', 0.3),
       (None, 1.3, None, 'timer', 1.7, None, 0),
       ('bess', "Let us out, Pixie.", '픽시, 꺼내 줘', 'endb', 0.0, None, 0.3),
       ('px', "...Maybe tomorrow.", '…내일쯤?', 'endb', 1.8, None, 0.8)],
 'C': [('se', "Okay. Door's gone.", '문이 없어졌어', 'fire', 1.5, None, 0.45),
       ('kay', "Great. Pixie's still mad.", '픽시 아직 화났네', 'kei', 0.1, None, 0.45),
       ('bess', "Then we document it. Phone!", '그럼 기록해. 폰!', 'bess', 0.0, None, 0.45),
       ('kay', "Seriously?", '진심이야?', 'sel', 0.0, None, 0.45),
       ('bess', "Pose. Pose. Pose.", '포즈, 포즈, 포즈', 'timer', 0.0, None, 0.9),
       ('se', "Send it to her. She'll want in.", '픽시한테 보내. 끼고 싶어질걸', 'look', 0.3, None, 0.45),
       ('kay', "Pixie. Your turn.", '픽시. 다음은 너야', 'endk', 0.2, None, 0.8)],
}
WHO = {'kay': 0, 'bess': 1, 'se': 2, 'px': -1}; NM = {'kay': 'K', 'bess': '베스', 'se': '세리나', 'px': '픽시'}
import glob, soundfile as sf
env = {}; aud = {}
def load_lines(LN):
    for n in range(len(LN)):
        fs = sorted(glob.glob(f'{VDIR}/l{n:02d}_*.wav'))
        if not fs: continue
        a, sr = sf.read(fs[0]); aud[n] = (a, sr); hop = sr // FPS; k = len(a) // hop
        r = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(k)]); env[n] = np.clip(r / (np.percentile(r, 90) + 1e-6), 0, 1.2)
SEGS = []; VOX = []   # SEGS: (t0, t1, 장면, 장면 시작, 글자, 아래, 카메라종류), VOX: (t0, t1, 줄 번호, 사람)
LN = []; t = 0.0; LEAD = 0.25
for who, en, ko, cl, s0, cm, tail in LINES[REEL]:
    if who is None: SEGS.append((t, t + en, cl, s0, None, None, cm)); t += en; continue
    n = len(LN); LN.append([who, 'en-gb' if who == 'bess' else 'en-us', en])
    fs = sorted(glob.glob(f'{VDIR}/l{n:02d}_*.wav')); d = (sf.info(fs[0]).duration if fs else 1.5)
    SEGS.append((t, t + LEAD + d + tail, cl, s0, f'{NM[who]}: {en}', ko, cm)); VOX.append((t + LEAD, t + LEAD + d, n, WHO[who])); t += LEAD + d + tail
load_lines(LN)
DUR = round(SEGS[-1][1], 3)
# 입 모양(2026-12-13 "말할때입모양패치"): 공용 mouth.js(feats·track)로 소리 → 벌림 open·오므림 round(+오·우, -이·에) → MakeHuman 얼굴 단위
import subprocess, tempfile
TRK = {}
for n, (a, sr) in aud.items():
    tf = tempfile.NamedTemporaryFile(suffix='.f32', delete=False); np.asarray(a, np.float32).tofile(tf.name)
    TRK[n] = json.loads(subprocess.run(['node', G0 + '/talkshape.js', tf.name, str(sr), str(FPS)], capture_output=True, text=True).stdout); os.unlink(tf.name)
MO = json.loads(os.environ['MOUTH'] if os.environ.get('MOUTH', 'old') != 'old' else os.environ.get('MOUTHD', '{"o":0.22,"p0":0.04,"p":0.4,"u":0.25,"c":0.12,"d":0.15}'))   # 기본 = 2026-12-13 사용자 선택 B(예전 C는 o .30 p0 .05 p .5 u .3 c .15 d .2). MOUTH=old 이면 예전(소리 세기만, talk 하나)
def mouth_fm(i, t):
    for (t0, t1, n, w) in VOX:
        if w == i and t0 <= t < t1 and n in TRK:
            k = min(int((t - t0) * FPS), len(TRK[n]['open']) - 1); o = TRK[n]['open'][k]; r = TRK[n]['round'][k]
            if o < 0.02: return []
            rp, rn = max(r, 0), max(-r, 0)
            return [['xmo', round(MO['o'] * o, 3)], ['xmp', round(MO['p0'] + MO['p'] * rp * min(1, o * 2), 3)], ['xmu', round(MO['u'] * rn * min(1, o * 2), 3)],
                    ['xmc', round(MO['c'] * rn * min(1, o * 2), 3)], ['xmd', round(MO['d'] * rn * min(1, o * 2), 3)]]
    return []
def mouth(i, t):
    for (t0, t1, n, w) in VOX:
        if w == i and t0 <= t < t1: k = int((t - t0) * FPS); e = env[n]; return float(e[min(k, len(e) - 1)])
    return 0.0
def blink(i, t):
    ph = (t + i * 1.3) % (3.1 + 0.4 * i); return math.sin(math.pi * ph / 0.16) if ph < 0.16 else 0
J = lambda v: [round(float(x), 4) for x in v]
# 세리나 시선(2026-12-13 단셀4, 사용자: "세리나 시선처리개선 다른데보지않도록"): 셀카·타이머·사진 보기는 휴대폰(장면 값 그대로),
# 불 쏘는 동안은 벽, 그 밖에는 말하는 사람 얼굴(자기가 말하면 케이, 끝 장면은 카메라·위의 픽시). 0.35초 평균으로 고개를 부드럽게 돌림
def se_target(sg, lt, t, pl, ps, c):
    cl = sg[2]
    if cl in ('sel', 'timer', 'look'): return None
    if cl == 'fire' and lt < 1.7: return None
    if cl == 'wide' and lt >= 2.0: return None
    sp = [w for (t0, t1, n, w) in VOX if t0 - 0.15 <= t < t1 + 0.1]
    if sp and sp[0] in (0, 1): return face(pl[sp[0]], 1.55)
    if cl == 'endk': return list(c[0])
    if cl == 'endb': return W(GW[1], [0.0, 1.95, 0.8])
    if cl == 'bess': return face(pl[1], 1.55)
    return face(pl[0], 1.55)
def se_look(sg, lt, t, pl, ps, c):
    acc = []
    for k in range(8):
        dt = 0.35 * k / 7; tt = t - dt
        if tt < sg[0]: break
        v = se_target(sg, lt - dt, tt, pl, ps, c); acc.append(np.array(v if v is not None else ps[2]['look'], float))
    return J(np.mean(acc, 0)) if acc else None
def frame(t):
    sg = [s for s in SEGS if s[0] <= t][-1]; lt = sg[3] + (t - sg[0]); fn = CL[sg[2]][0]
    cam = None
    if sg[6] == 'px':
        tg = {'wide': (0, 1.1, 0), 'sel': (0, 1.35, 0), 'timer': (0, 1.0, -0.45), 'look': (0, 1.2, 0.1)}[sg[2]]
        back = {'timer': (0.35, 2.1, 1.1)}.get(sg[2], (0.3, 2.12, 1.25)); cam = pxcam(t, tg, back, 58 if sg[2] != 'timer' else 64)
    pl, ps, post, c = fn(lt, cam)
    for i in range(3):
        ps[i] = dict(ps[i]); fm = [x for x in ps[i]['fm'] if x[0] not in ('talk', 'blink')]
        if os.environ.get('MOUTH') == 'old':
            m = mouth(i, t)
            if m > 0.02: fm.append(['talk', round(min(m, 1), 3)])
        else: fm += [x for x in mouth_fm(i, t) if x[1] > 0.005]
        b = blink(i, t)
        if b > 0: fm.append(['blink', round(b, 3)])
        ps[i]['fm'] = fm; ps[i]['sy'] = 0.12
        if ps[i]['look'] is None: ps[i]['look'] = J(lookdef(pl[i]))
        if i == 2 and os.environ.get('SELOOK', '1') == '1':
            v = se_look(sg, lt, t, pl, ps, c)
            if v is not None: ps[i]['look'] = v
        ex = ps[i]['extra']; ps[i]['extra'] = [round(ex[0] + 2.0 * math.sin(t * 1.3 + i), 3), round(ex[1] + 1.5 * math.sin(t * 1.1 + 2 * i), 3), ex[2]]   # 살짝 고개 움직임
    base = "Object.assign(FACES,{xmo:{'mouth-open':1},xmp:{'mouth-pursing':1},xmu:{'mouth-upward-retraction':1},xmc:{'mouth-corner-puller':1},xmd:{'mouth-depression-retraction':1}});window.__LOG='';CAMUP([0,1,0]);FIRE(2,null);GLINT(1,0);PH_OFF();for(let i=0;i<3;i++){JUMP(i,0);BOUNCE(i,0)};"
    return {"place": pl, "poses": ps, "post": base + post, "cam": J(c[0]), "tgt": J(c[1]), "fov": c[2]}
if MODE == 'meta':
    json.dump({'dur': DUR, 'segs': SEGS, 'vox': VOX, 'lines': LN}, open(OUTM, 'w'), ensure_ascii=False); print('dur', DUR, 'frames', int(DUR * FPS))
else:
    ts = [float(x) for x in MODE.split(',')] if MODE != 'all' else [f / FPS for f in range(int(round(FPS * DUR)))]
    json.dump([frame(t) for t in ts], open(OUTM, 'w')); print(len(ts))
