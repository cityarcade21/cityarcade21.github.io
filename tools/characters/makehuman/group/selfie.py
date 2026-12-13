# 단체 셀카 20장(2026-12-13 단체셀카1): 콘크리트 방에 갇혔지만 즐겁게. 셀카·서로 찍어 주기·찍는 장면·타이머
# python3 selfie.py <out.json> [컷 번호들]  → HELPX="$(cat fx_ep2.js wrist.js gest_hands.js selfie.js)" python3 mk_ep1.py <makehuman> out.json spec.json
#   → python3 selfie.py --async spec.json(SCREENIMG 컷을 async로) → group.js(VW 1080 VH 1440, MODELS kei,bess,ser nude.json)
# 0 케이 1 베스 2 세리나. 표정은 웃음 금지 규칙대로 미소 0.35 이하만
import json, sys, os, math
import numpy as np
G0 = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1] == '--async':
    sp = json.load(open(sys.argv[2]))
    sp['shots'] = [s.replace('(()=>{PLACE', '(async()=>{PLACE', 1) if 'SCREENIMG' in s else s for s in sp['shots']]
    sp['shots'] = [s.replace('SCREENIMG(', 'await SCREENIMG(') for s in sp['shots']]
    json.dump(sp, open(sys.argv[2], 'w')); sys.exit()
OUT = sys.argv[1]; SEL = sys.argv[2] if len(sys.argv) > 2 else None
sys.argv = [sys.argv[0], OUT, os.environ.get('KK', 'ep2'), 'meta']
src = open(G0 + '/ep2.py').read(); exec(src[:src.index("# ---------- 목소리 ----------")])
exec(open(G0 + '/gestures.py').read())

def RA(n): return G[n]['r'], G[n]['h'][1]            # 오른팔 동작
def LA(n): return L(G[n]['r']), G[n]['h'][1]         # 같은 동작을 왼팔로
def BA(n): return (G[n]['l'], G[n]['h'][0]), (G[n]['r'], G[n]['h'][1])
DN = (P['D']['l'], 'relax'), (P['D']['r'], 'relax')
# 셀카 팔(오른팔): 옆 앞 위로 뻗고 손바닥(화면)이 얼굴 쪽
SELF_R = (arm([-0.5, 0.42, 0.72], [-0.8, -1, 0], [0.05, 0.75, 0.6], [0.45, -0.2, -0.85]), 'phone')
SELF_HI = (arm([-0.3, 0.82, 0.5], [-0.9, -0.4, 0], [0, 0.85, 0.45], [0.25, -0.65, -0.7]), 'phone')   # 위에서
SELF_C = (arm([-0.2, 0.3, 0.9], [-0.6, -1, 0], [0, 0.8, 0.5], [0.1, -0.2, -1]), 'phone')            # 혼자 정면 가까이
SHOT2 = BA('CAMERA')   # 두 손으로 들고 남을 찍기

def ikd(a):
    return {k: (None if v is None else ([round(float(x), 4) for x in v] if hasattr(v, '__len__') else round(float(v), 3))) for k, v in a.items()}

def fwdv(pl): a = math.radians(pl[2]); return np.array([math.sin(a), 0, math.cos(a)])
def leftv(pl): a = math.radians(pl[2]); return np.array([math.cos(a), 0, -math.sin(a)])
def W(pl, v): return list(np.round(np.array([pl[0], 0, pl[1]]) + leftv(pl) * v[0] + np.array([0, v[1], 0]) + fwdv(pl) * v[2], 3))

def pose(look=None, l=None, r=None, fm=(('neutral', 1),), lean=(0, 0, 0), extra=(0, 0, 0), kl=0, kr=0, hip=0):
    l = l or DN[0]; r = r or DN[1]
    return {"look": look, "ik": {"l": ikd(l[0]), "r": ikd(r[0])}, "arms": {"l": {}, "r": {}}, "hl": l[1], "hr": r[1],
            "fm": [list(x) for x in fm], "lean": list(lean), "extra": list(extra), "kneeL": kl, "kneeR": kr, "hip": hip}

FAR = [[50, 50, 0], [60, 50, 0], [70, 50, 0]]
shots = []
# 릴스 크기(2026-12-13 단체셀카2): ASPECT=0.5625(1080×1920)이면 세로 화각을 넓혀 가로 폭을 예전의 90%쯤으로 유지
ASP = float(os.environ.get('ASPECT', '0.75')); FOVK = 1.0 if ASP == 0.75 else 0.75 / ASP * 0.9
def vf(f): return round(2 * math.degrees(math.atan(math.tan(math.radians(f / 2)) * FOVK)), 1)
def S(title, place, poses, post, cam=(0, 1.5, 3), tgt=(0, 1.3, 0), fov=40):
    import re
    fov = vf(fov); post = re.sub(r'POV\((\[[^\]]*\]),\s*([\d.]+)', lambda m: 'POV(%s,%s' % (m.group(1), vf(float(m.group(2)))), post)
    base = "window.__LOG='';CAMUP([0,1,0]);FIRE(2,null);GLINT(1,0);PH_OFF();for(let i=0;i<3;i++){JUMP(i,0);BOUNCE(i,0)};"
    shots.append({"title": title, "place": place, "poses": poses, "post": base + post, "cam": list(cam), "tgt": list(tgt), "fov": fov})

def FR(cam, pts, aspect=None, pad=1.15):
    aspect = aspect or ASP
    """카메라 자리에서 점들이 다 들어오게 목표·화각(세로) 계산"""
    c = np.array(cam, float); P_ = np.array(pts, float); t = P_.mean(0); f = t - c; f /= np.linalg.norm(f)
    r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f); hv = vv = 0
    for p in P_:
        d = p - c; z = d @ f; hv = max(hv, abs(d @ r) / z); vv = max(vv, abs(d @ u) / z)
    fov = 2 * math.degrees(math.atan(max(vv, hv / aspect) * pad))
    return list(cam), list(np.round(t, 3)), round(fov, 1)
def BODY(pl): return [W(pl, [0, 1.75, 0]), W(pl, [0, 0.05, 0])]
def face(pl, h=1.56): return W(pl, [0, h, 0.02])
# 셋이 붙어 서서 +z 쪽을 봄(케이 오른쪽 끝=화면 왼쪽, 베스 가운데, 세리나 왼쪽 끝)
G3 = [[-0.36, 0.05, 8], [0.0, 0.0, 0], [0.36, 0.05, -8]]
ph3 = W(G3[0], [-0.48, 1.74, 0.5])   # 케이가 든 휴대폰 근처
mid3 = [0.0, 1.52, 0.05]
# ---- 1 찍는 장면: 케이가 셀카를 들고 셋이 모임(뒤에서 어깨 너머, 화면에 셋이 보임)
P1 = [pose(ph3, LA('HIPR'), SELF_R, (('smug', 1),), extra=(0, 0, 8)),
      pose(ph3, None, RA('CHEEKPOKE'), (('wide', 0.5), ('pout', 0.8)), extra=(0, 0, -6)),
      pose(ph3, LA('BLOWKISS'), None, (('pout', 1),), extra=(0, 0, -10))]
S('1 찍는 장면(케이 셀카)', G3, P1, "PHONE(0,'r',%s,1);SCREEN(1,%s,70);" % (json.dumps(mid3), json.dumps(mid3)), *FR((-0.2, 1.95, -0.95), [ph3, face(G3[0], 1.3), face(G3[1], 1.3), face(G3[2], 1.3), W(G3[1],[0,1.75,0])], pad=1.05))
# ---- 2 그 셀카(휴대폰 시점)
S('2 셋 셀카', G3, P1, "PHONE(0,'r',%s,1);POV(%s,70);" % (json.dumps(mid3), json.dumps(mid3)))
# ---- 3 세리나가 든 셀카: 다 같이 귀여운 척(입 쭉)
G3b = [[-0.36, 0.05, 8], [0.0, 0.0, 0], [0.36, 0.05, -8]]
phS = W(G3b[2], [0.48, 1.74, 0.5]); SELF_L = (L(SELF_R[0]), 'phone'); m3 = [0.0, 1.5, 0.05]
P3 = [pose(phS, LA('FLOWER'), RA('FLOWER'), (('pout', 1), ('wide', 0.4)), extra=(0, 0, 10)),
      pose(phS, LA('BUNNY'), RA('BUNNY'), (('pout', 1),), extra=(0, 0, 6)),
      pose(phS, SELF_L, RA('CHEEKPOKE'), (('pout', 0.8), ('wide', 0.5)), extra=(0, 0, 6))]
S('3 귀여운 척', G3b, P3, "PHONE(2,'l',%s,1);POV(%s,72);" % (json.dumps(m3), json.dumps(m3)))
# ---- 4 베스가 위에서 든 셀카: 이쁜 척(올려다봄)
phB = W(G3[0], [-0.3, 2.05, 0.35])
P4 = [pose(phB, LA('HAIRTUCK'), SELF_HI, (('sexy', 1),), extra=(0, 0, 8), lean=(-4, 0, 0)),
      pose(phB, LA('VSIGN'), RA('HIPR'), (('smug', 0.8), ('wide', 0.3)), lean=(-4, 0, 0)),
      pose(phB, LA('HANDONHEAD'), RA('CHEEK'), (('sexy', 1),), extra=(0, 0, -8))]
S('4 위에서 이쁜 척', G3, P4, "PHONE(0,'r',[0,1.45,0.1],1);POV([0,1.35,0.1],76);")
# ---- 5·6·7 케이가 세리나를 찍어 줌
G5 = [[-0.2, 1.35, 180], [1.2, -0.5, -40], [0.0, -0.6, 0]]
camS = W(G5[0], [0, 1.45, 0.42])
P5 = [pose(face(G5[2], 1.2), SHOT2[0], SHOT2[1], (('focus', 1),), lean=(8, 0, 0)),
      pose(face(G5[2]), LA('HIPR'), None, (('smug', 0.6),)),
      pose(camS, LA('BEHINDHEAD'), RA('BEHINDHEAD'), (('sexy', 1),), hip=7, kl=14, lean=(-5, 0, 0), extra=(0, 0, 8))]
S('5 서로 찍어 주기(케이→세리나)', G5, P5, "PHONE(0,'b',[0,1.2,-0.6],0);SCREEN(1,[0,1.0,-0.6],58);", *FR((1.7, 1.5, 0.75), BODY(G5[0]) + BODY(G5[2])))
S('6 세리나 섹시한 척(넓게)', G5, P5, "PHONE(0,'b',[0,1.2,-0.6],0);POV([0,1.0,-0.6],58);")
P7 = [P5[0], P5[1], pose(camS, LA('BEHINDHEAD'), RA('BEHINDHEAD'), (('sexy', 1),), hip=5, kl=10, lean=(-8, 0, 0), extra=(0, 6, 6))]
S('7 세리나 가슴 보여 주기(줌인)', G5, P7, "PHONE(0,'b',[0,1.32,-0.6],0);POV([0,1.32,-0.55],24);")
# ---- 8·9 베스가 케이 뒤태를 찍음(뒤돌아 엉덩이, 어깨 너머로 봄)
G8 = [[0.0, -0.5, 180], [0.1, 1.2, 180], [1.3, 0.6, -110]]
P8 = [pose(None, LA('HIPR'), RA('HIPR'), (('sexy', 1),), hip=-8, kr=12, lean=(0, -28, 0), extra=(-42, 4, -6)),
      pose(W(G8[0], [0, 0.95, 0]), SHOT2[0], SHOT2[1], (('focus', 0.8),), lean=(6, 0, 0)),
      pose(W(G8[0], [0, 1.0, 0]), LA('CHEEK'), None, (('wide', 0.5), ('pout', 0.4)))]
S('8 찍는 장면(베스→케이 뒤태)', G8, P8, "PHONE(1,'b',[0,0.95,-0.5],0);SCREEN(1,[0,1.0,-0.5],50);", *FR((-1.75, 1.45, 0.35), BODY(G8[0]) + BODY(G8[1])))
S('9 케이 뒤돌아 엉덩이', G8, P8, "PHONE(1,'b',[0,0.95,-0.5],0);POV([0,1.05,-0.5],50);")
# ---- 10 케이 혼자 셀카(섹시한 척, 가까이)
G10 = [[0.0, 0.0, 0], FAR[1], FAR[2]]
P10 = [pose(W(G10[0], [-0.22, 1.66, 0.55]), LA('HANDONHEAD'), SELF_C, (('sexy', 1),), lean=(-3, 0, 0), extra=(0, 0, 10))]
P10 += [pose(), pose()]
S('10 케이 혼자 셀카', G10, P10, "PHONE(0,'r',[0,1.42,0.05],1);POV([0,1.42,0.05],70);")
# ---- 11·12 타이머: 바닥의 생수병에 휴대폰을 기대 놓고 셋이 뒤돌아 엉덩이
G11 = [[-0.5, -0.35, 180], [0.0, -0.42, 180], [0.5, -0.35, 180]]
PHF = [0.0, 0.075, 0.85]
P11 = [pose(None, LA('HIPR'), RA('VSIGN'), (('sexy', 1),), hip=-6, lean=(4, 24, 0), extra=(40, 18, 4)),
       pose(None, LA('HIPR'), RA('HIPR'), (('sexy', 1),), lean=(6, -22, 0), extra=(-40, 18, -4), kr=10),
       pose(None, LA('BLOWKISS'), RA('HIPR'), (('pout', 1),), hip=6, lean=(4, -26, 0), extra=(-38, 18, -4), kl=10)]
S('11 찍는 장면(바닥 타이머)', G11, P11, "PHONEAT(%s,[0,0.85,-0.4]);" % json.dumps(PHF), *FR((1.3, 1.35, 1.75), [PHF] + BODY(G11[0]) + BODY(G11[2]), pad=1.08))
S('12 셋이 뒤돌아 엉덩이(바닥에서)', G11, P11, "PHONEAT(%s,[0,0.85,-0.4]);POV([0,0.95,-0.4],76);" % json.dumps(PHF))
# ---- 13 세리나 혼자 셀카(윙크·브이)
G13 = [FAR[0], FAR[1], [0.0, 0.0, 0]]
P13 = [pose(), pose(), pose(W(G13[2], [-0.25, 1.68, 0.55]), LA('VSIGN'), SELF_C, (('sexy', 1),), extra=(0, 0, -12))]
S('13 세리나 윙크 셀카', G13, P13, "PHONE(2,'r',[0,1.45,0.05],1);POV([0,1.45,0.05],70);")
# ---- 14 세리나가 베스를 찍음: 앞으로 숙여 가슴 강조(줌인)
G14 = [[1.4, 0.2, -90], [0.0, -0.4, 0], [0.0, 0.85, 180]]
P14 = [pose(face(G14[1]), LA('HIPR'), None, (('smug', 0.5),)),
       pose(W(G14[2], [0, 1.42, 0.4]), BA('BELLY2')[0], BA('BELLY2')[1], (('pout', 0.7), ('sexy', 0.6)), lean=(14, 0, 0), kl=12, kr=12),
       pose(W(G14[1], [0, 1.3, 0]), SHOT2[0], SHOT2[1], (('focus', 0.8),), lean=(5, 0, 0))]
S('14 베스 숙여 가슴 강조(줌인)', G14, P14, "PHONE(2,'b',[0,1.3,-0.4],0);POV([0,1.36,-0.3],38);")
# ---- 15 베스·케이 둘 셀카(볼 맞대고 입 쭉)
G15 = [[-0.17, 0.0, 10], [0.17, 0.0, -10], FAR[2]]
phB2 = W(G15[1], [0.48, 1.74, 0.5])
P15 = [pose(phB2, LA('VSIGN'), None, (('pout', 1),), extra=(0, 0, -12)),
       pose(phB2, (L(SELF_R[0]), 'phone'), None, (('pout', 1), ('wide', 0.3)), extra=(0, 0, 14)), pose()]
S('15 베스·케이 둘이 셀카', G15, P15, "PHONE(1,'l',[0,1.52,0.05],1);POV([0,1.52,0.05],66);")
# ---- 16 세리나가 멀리서 찍음: 케이·베스 등 맞대기(넓게)
G16 = [[-0.16, -0.9, -90], [0.16, -0.9, 90], [0.0, 1.55, 180]]
P16 = [pose(face(G16[2]), BA('CROSS')[0], BA('CROSS')[1], (('smug', 1),), extra=(0, 0, -6)),
       pose(face(G16[2]), LA('HANDONHEAD'), RA('HIPR'), (('sexy', 1),), hip=6, kl=10),
       pose(W(G16[0], [0.17, 1.2, 0]), SHOT2[0], SHOT2[1], (('focus', 0.8),))]
S('16 줌아웃: 등 맞대기', G16, P16, "PHONE(2,'b',[0,1.0,-0.9],0);POV([0,0.95,-0.9],50);")
# ---- 17 케이 숙여 두 손 무릎 짚기(베스가 찍음). 2026-12-13 단체셀카2 안어색 수정: 손 무릎 위, 다리 벌림, 고개 덜 듦, 주변 물병 치움
E = lambda k, d: json.loads(os.environ[k]) if k in os.environ else d
G17 = [[0.0, -0.55, 180], E('B17', [0.95, 0.25, 235]), [-1.3, 0.3, 100]]
P17 = [pose(None, None, None, (('sexy', 1),)),
       pose(W(G17[0], [0, 0.9, 0]), SHOT2[0], SHOT2[1], (('focus', 0.8),), lean=(6, 0, 0)),
       pose(W(G17[0], [0, 0.9, 0]), LA('CHEEK'), None, (('wide', 0.6),))]
Y17 = E('Y17', {"spine_01": [0, 0.5, 0.87], "spine_02": [0, 0.38, 0.93], "spine_03": [0, 0.32, 0.95], "neck_01": [0, 0.62, 0.78], "head": [0, 0.9, 0.44], "thigh_l": [0.16, -1, 0.75], "calf_l": [0.04, -1, -0.32], "foot_l": [0.12, -0.12, 1], "thigh_r": [-0.16, -1, 0.75], "calf_r": [-0.04, -1, -0.32], "foot_r": [-0.12, -0.12, 1], "rot": {"head": [0, 1, 0, -55]}})
BEND = "use(0);yoga(%s,{});KNEEH(0,%s,%s,%s,null,%s);__S.g2.updateWorldMatrix(true,true);HIDEB(0,-0.55,1.1);" % (json.dumps(Y17), E('KU17', 0.9), E('KF17', 0.0), E('KD17', 0.09), json.dumps(E('HD17', [-0.2, -0.6, 1])))
S('17 케이 숙여 무릎 짚기', G17, P17, BEND + "PHONE(1,'b',[0,0.9,-0.55],0);POV(%s,%s);" % (json.dumps(E('CAM17', [0, 0.95, -0.8])), E('FOV17', 66)))
if 'SIDE17' in os.environ: shots[-1:] = []; S('17 점검(옆)', G17, P17, BEND, E('SIDE17', [-1.6, 1.0, -0.6]), (0, 0.7, -0.55), 42)
# ---- 18 찍은 사진 보기: 케이가 든 휴대폰에 2번 사진, 둘이 들여다봄
G18 = [[0.0, 0.0, 0], [0.33, 0.12, -40], [-0.33, 0.12, 40]]
scr = W(G18[0], [0, 1.15, 0.35]); LOOKPH = BA('BOOK')
P18 = [pose(scr, LOOKPH[0], LOOKPH[1], (('wide', 0.5),), lean=(10, 0, 0)),
       pose(scr, LA('CHEEK'), None, (('pout', 0.6), ('wide', 0.5)), lean=(14, 0, 0)),
       pose(scr, None, RA('BLOWKISS'), (('smug', 1),), lean=(14, 0, 0))]
S('18 찍은 사진 보기', G18, P18, "PHONE(0,'b',%s,1);SCREENIMG('/mh0/sel_shot2.png');" % json.dumps(W(G18[0], [0, 1.62, 0.05])), *FR(W(G18[0], [-0.26, 1.7, -0.24]), [scr, face(G18[1], 1.55), face(G18[2], 1.5)], pad=1.04))
# ---- 19 타이머로 다 같이 점프
G19 = [[-0.6, -0.4, 10], [0.0, -0.5, 0], [0.6, -0.4, -10]]
PH19 = [0.0, 0.32, 1.6]
P19 = [pose(PH19, BA('ARMSUPV')[0], BA('ARMSUPV')[1], (('wide', 0.8), ('pout', 0.3)), kl=30, kr=24, lean=(-6, 0, 0)),
       pose(PH19, BA('UP')[0], BA('UP')[1], (('smug', 1),), kl=26, kr=30),
       pose(PH19, LA('FISTUP'), RA('VSIGN'), (('sexy', 1),), kl=34, kr=20)]
S('19 다 같이 점프', G19, P19, "for(const [i,h] of [[0,0.34],[1,0.3],[2,0.4]]){JUMP(i,h)};BOUNCE(0,0.3);BOUNCE(1,0.3);BOUNCE(2,0.34);PHONEAT([0,0.32,1.6],[0,1.15,-0.4],{bottle:0});__S.ph.bt.visible=true;__S.ph.bt.position.set(0,0,1.63);__S.ph.bt.scale.setScalar(0.9);POV([0,1.25,-0.45],74);")
# ---- 20 마지막 셋 셀카: 머리 위 하트
P20 = [pose(ph3, LA('HIPR'), SELF_R, (('smug', 0.8), ('wide', 0.3)), extra=(0, 0, 8)),
       pose(ph3, BA('HEARTUP')[0], BA('HEARTUP')[1], (('pout', 0.8),), extra=(0, 0, -4)),
       pose(ph3, LA('HEARTUP'), RA('HIPR'), (('sexy', 1),), extra=(0, 0, -10))]
S('20 마지막 하트 셀카', G3, P20, "PHONE(0,'r',%s,1);POV(%s,74);" % (json.dumps(mid3), json.dumps([0.0, 1.6, 0.05])))

if os.environ.get('DIAG') == 'phone':   # 휴대폰이 손에 맞게 들렸는지 가까이 보기
    S('diag selfie', G10, P10, "PHONE(0,'r',[0,1.42,0.05],1);SCREEN(1,[0,1.42,0.05],70);", (-0.9, 1.7, 0.7), (-0.35, 1.6, 0.35), 30)
    S('diag two hands', G5, P5, "PHONE(0,'b',[0,1.2,-0.6],0);SCREEN(1,[0,1.0,-0.6],58);", (-0.75, 1.6, 0.85), (-0.2, 1.4, 1.0), 32)
    shots[:] = shots[-2:]
sel = [int(x) for x in SEL.split(',')] if SEL else range(len(shots))
json.dump([shots[k] for k in sel], open(OUT, 'w'), ensure_ascii=False)
print(len(sel), [shots[k]['title'] for k in sel])
