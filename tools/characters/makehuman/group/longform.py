# 롱폼 「The Concrete Room」 스틸(2026-12-13 단셀5, 사용자: "5분 10분 20분 각각 스샷 10장씩, 롱폼사이즈")
# python3 longform.py <out.json> <5|10|20> [컷 번호들]  → mk_ep1.py(HELPX에 lf_sets.js) → group.js(VW 1920 VH 880, 아래 200은 자막 칸)
# 모델 순서: 0 케이 1 베스 2 세리나 3 픽시(게임 모델) 4 딥다크(게임) 5 잭 6 블랙레이 7 네이비스 8 오크 (5·10분 판은 0~4만)
# 자막(영어 위·한국어 아래)은 lf_sub.py가 SUBS로 얹는다. 표정은 웃음·윙크 금지 규칙대로
import json, sys, os, math
import numpy as np
G0 = os.path.dirname(os.path.abspath(__file__))
OUT_, VER = sys.argv[1], sys.argv[2]; SEL_ = sys.argv[3] if len(sys.argv) > 3 else None
sys.argv = [sys.argv[0], '/dev/null']
src = open(G0 + '/selfie.py').read(); exec(src[:src.index('# 셋이 붙어 서서')])
e1 = open(G0 + '/ep1b.py').read(); exec(e1[e1.index('def sym'):e1.index('def mirror')])
NM = 5 if VER in ('5', '10') else 9
ASPL = 1920 / 880
FARP = [[50 + 10 * k, 50, 0] for k in range(9)]
shots = []; SUBS = []
BASE = ("SET('room');window.__LOG='';CAMUP([0,1,0]);FIRE(2,null);GLINT(1,0);PH_OFF();DOOR(0,0);PIXIE(null,0);for(let i=0;i<3;i++){JUMP(i,0);BOUNCE(i,0)};"
        "__S.MS.forEach((m,i)=>{HOLD(i,'l',null);HOLD(i,'r',null);if(m.wings)m.wings.visible=false;if(i<3)BOTTLE(i,0)});")

def SH(title, place, poses, post, cam, tgt=None, fov=None, sub=('', ''), pad=1.12, pts=None):
    pl = [place.get(i, FARP[i]) for i in range(NM)]
    ps = [poses.get(i, pose()) for i in range(NM)]
    if pts is not None: cam, tgt, fov = FR(cam, pts, ASPL, pad)
    shots.append({"title": title, "place": pl, "poses": ps, "post": BASE + post, "cam": list(cam), "tgt": list(tgt), "fov": fov})
    SUBS.append(list(sub))

def YO(i, Y): return "use(%d);yoga(%s,{});" % (i, json.dumps(Y))
SITB = {k: v for k, v in SIT.items() if k not in ('neck_01', 'head')}
KNEELU = dict(**sp([0, 1, 0.05], [0, 1, 0.08], [0, 1, 0.08]), **sym(thigh=[0.06, -1, 0.12], calf=[0, -0.08, -1], foot=[0, -0.3, -0.95]))
CROSSL = dict(**sp([0, 1, 0.05], [0, 1, 0.08], [0, 1, 0.08]), thigh_l=[0.62, 0.05, 0.78], calf_l=[-0.85, -0.05, 0.5], foot_l=[-0.3, 0, 0.9],
              thigh_r=[-0.62, 0.05, 0.78], calf_r=[0.85, -0.12, 0.45], foot_r=[0.3, 0, 0.9])
LEGOUT = dict(**sp([0, 1, -0.05], [0, 1, 0.02], [0, 1, 0.05]), **sym(thigh=[0.1, 0.02, 1], calf=[0.08, -0.1, 1], foot=[0.15, 0.95, 0.25]))   # 벽에 기대 다리 뻗고 앉음
SITCH = dict(**sp([0, 1, 0.02], [0, 1, 0.05], [0, 1, 0.05]), **sym(thigh=[0.12, 0.0, 1], calf=[0.02, -1, 0.02], foot=[0.05, -0.2, 1]))       # 의자·벤치에 앉음
def ARM(t, p, hd, palm=None, h='relax'): return (arm(list(nv(t) * 0.92), p, hd, palm), h)
def face_(pl, h=1.56): return W(pl, [0, h, 0.02])
WALL = -2.27

def v5():
    # 1 오프닝: 옥상, 딥다크가 노려보고 픽시가 무릎 꿇음, 뒤에서 셋이 웃음
    dd = [0.75, -0.35, -105]; px = [-0.15, -0.15, 78]
    tri = {0: [-1.55, -1.5, 35], 1: [-0.95, -1.75, 22], 2: [-0.35, -1.85, 8]}
    P = {3: pose(face_(dd, 1.6), ARM([0.2, -0.6, 0.6], [1, -0.5, 0], [0, 0.5, 0.8]), ARM([-0.2, -0.6, 0.6], [-1, -0.5, 0], [0, 0.5, 0.8]), (('sad', 1),)),
         4: pose(face_(px, 1.0), ARM([0.15, -0.7, 0.5], [1, -0.4, 0], [0, 0.3, 1], None, 'grip'), None, (('glare', 1),)),
         0: pose(face_(px, 0.9), LA('HIPR'), RA('POINTF'), (('smug', 1),)), 1: pose(face_(px, 0.9), BA('CROSS')[0], BA('CROSS')[1], (('smug', 0.8), ('wide', 0.3))),
         2: pose(face_(px, 0.9), LA('SHUSH'), None, (('smug', 0.6),))}
    SH('5-1 그 눈빛', {**tri, 3: px, 4: dd}, P, "SET('roof');" + YO(3, KNEELU) + "HOLD(4,'l','book');", (0.9, 1.45, 3.6),
       pts=[[-1.6, 1.75, -1.5], [-1.6, 0.0, -1.5], [0.9, 1.8, -0.35], [0.9, 0, -0.35], [-0.15, 0.0, -0.15]],
       sub=("K: Get up, Pixie. You'll get grass on your knees.", "K: 일어나, 픽시. 무릎에 풀 묻어."))
    # 2 깨어남: 세리나가 앉아 K를 깨움
    kp = [-0.2, 0.35, 90]; sp_ = [0.8, 0.05, -100]
    P = {0: pose(None, None, None, (('blink', 0.85),)), 2: pose(face_(kp, 0.3), ARM([-0.3, -0.75, 0.6], [-1, -0.4, 0], [0, -0.3, 1]), None, (('wide', 0.7),)),
         1: pose(None, None, None, (('blink', 1),))}
    SH('5-2 깨어남', {0: kp, 2: sp_, 1: [-1.1, -1.2, 30]}, P, YO(0, SIDE) + YO(2, SITB) + YO(1, LIMP), (1.35, 0.95, 2.1),
       pts=[[-1.0, 0.2, 0.35], [0.7, 1.05, 0.2], [0.3, 0.0, 0.35]], pad=1.25,
       sub=("SERENA: There's no door.", "세리나: 문이 없어."))
    # 3 불을 먹는 벽
    GF = [[-0.55, 0.45, 175], [0.55, 0.5, -175], [0.0, 0.0, 180]]; WT = np.array([0.0, 1.35, WALL])
    shp = np.array([GF[2][0], 1.42, GF[2][1]]) - leftv(GF[2]) * 0.17; v = WT - shp
    d = nv([float(np.dot(v, leftv(GF[2]))), float(v[1]), float(np.dot(v, fwdv(GF[2])))])
    FA = (side(list(d * 0.9), [-1, -0.6, -0.2], list(0.55 * np.array([0, 1, 0]) + 0.6 * d), list(0.3 * np.array([0, 1, 0]) - d)), 'open')
    P = {0: pose(list(WT), None, None, (('wide', 0.6),)), 1: pose(list(WT), LA('GASP'), None, (('wide', 0.8),)), 2: pose(list(WT), None, FA, (('glare', 1),))}
    hs = np.array([0, 1.56, 0]); fd = nv(WT - hs)
    SH('5-3 불을 먹는 벽', {i: GF[i] for i in range(3)}, P, "window.FIREHAND='r';window.FIREDIR=%s;window.FIREEND=0.9;window.SMOKEC=new __S.T.Vector3(0,1.35,%.3f);FIRE(2,0.75);" % (json.dumps([round(float(x), 4) for x in fd]), WALL + 0.05),
       (1.7, 1.25, -0.1), (-0.15, 1.25, -1.0), 50, sub=("K: The wall ate it.", "K: 벽이 먹었네."))
    # 4 셀카 타임: 타이머 점프(옆에서)
    G19 = [[-0.6, -0.4, 10], [0.0, -0.5, 0], [0.6, -0.4, -10]]; PH19 = [0.0, 0.32, 1.6]
    P = {0: pose(PH19, BA('ARMSUPV')[0], BA('ARMSUPV')[1], (('wide', 0.8), ('pout', 0.3)), kl=30, kr=24, lean=(-6, 0, 0)),
         1: pose(PH19, LA('FISTUP'), RA('FISTUP'), (('wide', 0.6),), kl=26, kr=30),
         2: pose(PH19, LA('FISTUP'), RA('VSIGN'), (('sexy', 1),), kl=34, kr=20)}
    SH('5-4 포즈 점프', {i: G19[i] for i in range(3)}, P, "for(const [i,h] of [[0,0.34],[1,0.3],[2,0.4]]){JUMP(i,h)};BOUNCE(0,0.3);BOUNCE(1,0.3);BOUNCE(2,0.34);PHONEAT([0,0.32,1.6],[0,1.15,-0.4],{bottle:0});__S.ph.bt.visible=true;__S.ph.bt.position.set(0,0,1.63);__S.ph.bt.scale.setScalar(0.9);",
       (2.3, 1.2, 2.6), pts=[[-0.7, 2.25, -0.4], [0.7, 0.3, -0.4], [0, 0.0, 1.6]], sub=("BESS: Pose! Pose! Jump!", "베스: 포즈! 포즈! 점프!"))
    # 5 세리나의 차례: 전구 아래 둘러앉음
    C3 = [[-0.55, 0.3, 120], [0.55, 0.3, -120], [0.0, -0.55, 0]]
    mid = [0, 0.75, 0]
    P = {0: pose(face_(C3[2], 0.85), None, None, (('focus', 0.6),)), 1: pose(face_(C3[2], 0.85), None, None, (('wide', 0.6),)),
         2: pose(W(C3[2], [0.3, 0.2, 0.6]), None, None, (('sad', 0.8),), extra=(0, 0, 0))}
    SH('5-5 세리나의 차례', {i: C3[i] for i in range(3)}, P, "".join(YO(i, SITB) for i in range(3)), (0.25, 1.1, 1.75),
       (0.0, 0.62, -0.45), 46, sub=("SERENA: There is someone. I can never tell.", "세리나: 있어. 절대 말 못 해."))
    # 6 좁아지는 방: 벽이 다가옴, 셋이 붙어 섬
    s = 0.62; G = [[-0.38, 0.1, 25], [0.0, -0.15, 0], [0.4, 0.1, -25]]
    P = {0: pose([-1.4, 1.5, -0.5], LA('GUARD'), None, (('wide', 1),)), 1: pose([0, 1.6, -1.4], BA('EARSCOVER')[0], BA('PLEAD')[1], (('wide', 1),)),
         2: pose([1.4, 1.4, -0.4], None, RA('STOP'), (('frown', 1),))}
    SH('5-6 좁아지는 방', {i: G[i] for i in range(3)}, P, "SET('room',{s:%s,bulb:0.45});" % s, (0.15, 1.3, 1.35), (0.0, 1.15, -0.4), 62,
       sub=("K: The walls are moving.", "K: 벽이 움직여."))
    # 7 세 손: 벽에 기대 셋이 손을 잡음
    s = 0.5; z0 = -2.27 * s + 0.32; G = [[-0.46, z0, 0], [0.0, z0, 0], [0.46, z0, 0]]
    HR = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7]); HL = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7])
    P = {0: pose(face_(G[1], 0.85), HL, None, (('sad', 0.5),)), 1: pose(face_(G[2], 0.85), HL, HR, (('sad', 1),)), 2: pose(face_(G[0], 0.82), None, HR, (('wide', 0.4),))}
    SH('5-7 세 손', {i: G[i] for i in range(3)}, P, "SET('room',{s:%s,bulb:0.6});" % s + "".join(YO(i, LEGOUT) for i in range(3)), (0.0, 1.05, 1.3), (0.0, 0.62, z0 + 0.3), 50,
       sub=("BESS: I'm sorry. For the flowers thing. And the rooftop thing.", "베스: 미안해. 꽃 얘기도. 옥상 일도."))
    # 8 문: 빛이 손에서 흘러 벽에 문을 그림
    s = 1.0; W2 = -2.27 * s; G = [[-0.46, 0.3, 180], [0.0, 0.42, 180], [0.46, 0.3, 180]]
    HR = ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7]); HL = ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7])
    P = {0: pose([0, 1.0, W2], HL, None, (('wide', 0.8),)), 1: pose([0, 1.0, W2], HL, HR, (('wide', 1),)), 2: pose([0, 1.0, W2], None, HR, (('wide', 0.6),))}
    SH('5-8 빛의 문', {0: G[2], 1: G[1], 2: G[0]}, P, "SET('room',{s:%s,bulb:0.35,lines:[[[-0.23,0.02,0.2],[-0.1,0.02,%.2f]],[[-0.1,0.02,%.2f],[-0.1,0.6,%.2f]]],glow:[[-0.23,0.4,0.25]]});" % (s, W2 + 0.02, W2 + 0.02, W2 + 0.01) + "".join(YO(i, SITB) for i in range(3)) + "DOOR(1,1);",
       (0.9, 1.35, 1.9), (0.0, 0.8, -0.3), 46, sub=("K: Then don't stop.", "K: 그럼 멈추지 마."))
    # 9 문 앞의 픽시: K가 픽시를 안음
    s = 1.0; W2 = -2.27 * s; kp = [0.0, W2 + 0.72, 180]; pp = [0.02, W2 + 0.42, 0]
    P = {0: pose(face_(pp, 1.45), ARM([-0.22, -0.2, 0.45], [1, -0.5, 0], [-0.8, 0, 0.5]), ARM([0.22, -0.25, 0.45], [-1, -0.5, 0], [0.8, 0, 0.5]), (('sad', 0.6),), extra=(22, 0, 0)),
         3: pose(face_(kp, 1.45), ARM([-0.2, -0.45, 0.4], [1, -0.4, 0], [-0.8, 0, 0.5]), ARM([0.2, -0.45, 0.4], [-1, -0.4, 0], [0.8, 0, 0.5]), (('sad', 1),), extra=(-22, 0, 0)),
         1: pose(face_(kp, 1.5), LA('HEART'), None, (('wide', 0.5),)), 2: pose(face_(kp, 1.5), None, None, (('focus', 0.6),))}
    SH('5-9 픽시를 안음', {0: kp, 3: pp, 1: [-1.0, W2 + 1.6, 150], 2: [-0.55, W2 + 1.9, 165]}, P, "SET('room',{s:%s,bulb:0.4,open:[0]});" % s,
       (1.5, 1.5, W2 + 1.15), (0.0, 1.3, W2 + 0.57), 30, sub=("PIXIE: I hate that you're nice.", "픽시: 네가 착한 게 싫어."))
    # 10 단체 셀카: 문간, 픽시 가운데
    s = 1.0; W2 = -2.27 * s; z = W2 + 0.55
    G4 = {1: [-0.56, z + 0.06, 12], 3: [-0.19, z, 4], 0: [0.19, z, -4], 2: [0.56, z + 0.06, -12]}
    mid = [0.0, 1.5, z]; phb = W(G4[1], [-0.48, 1.74, 0.5])
    P = {1: pose(phb, LA('HIPR'), SELF_R, (('pout', 0.8),), extra=(0, 0, 8)), 3: pose(phb, LA('VSIGN'), RA('VSIGN'), (('wide', 0.6),)),
         0: pose(phb, LA('CHEEK'), None, (('smug', 0.6),)), 2: pose(phb, None, RA('VSIGN'), (('focus', 0.5),))}
    SH('5-10 단체 셀카', G4, P, "SET('room',{s:%s,bulb:0.3,open:[0]});PHONE(1,'r',%s,1);" % (s, json.dumps(mid)), (0.25, 1.55, z + 2.4),
       pts=[[-0.9, 1.8, z], [0.8, 1.8, z], [-0.7, 0.9, z], [0.8, 0.9, z]], pad=1.08, sub=("K: You're always in the middle, Pixie.", "K: 넌 늘 가운데야, 픽시."))

def v10():
    # 1 픽시의 복수: 손가락을 튕기자 회색 가루가 셋을 휘감음
    px = [1.0, 0.3, -110]; tri = {0: [-0.7, -0.2, 70], 1: [-0.3, -0.6, 60], 2: [-0.75, -0.95, 55]}
    P = {3: pose(face_(tri[1], 1.4), None, RA('SNAP'), (('glare', 1),)), 0: pose(face_(px, 1.5), LA('STOP'), RA('STOP'), (('wide', 1),)),
         1: pose(face_(px, 1.5), BA('EYESCOVER')[0], BA('EYESCOVER')[1], (('wide', 1),)), 2: pose(face_(px, 1.5), None, RA('PUSH2'), (('frown', 1),))}
    SH('10-1 픽시의 복수', {**tri, 3: px}, P, "SET('roof',{dust:[-0.55,-0.55,0.75]});", (0.8, 1.45, 3.1),
       pts=[[-1.2, 1.8, -0.9], [1.1, 1.75, 0.3], [-1.0, 0.0, -0.2], [1.1, 0.0, 0.3]], sub=("K: Pixie, don't—", "K: 픽시, 하지—"))
    # 2 신호 없음: K는 휴대폰을 높이 들고, 베스는 책상다리로 립스틱
    kp = [-0.7, -1.6, 160]; bp = [0.55, 0.1, -40]
    phk = W(kp, [-0.2, 2.15, 0.25])
    UPPH = (arm([-0.15, 0.95, 0.2], [-1, 0, 0], [0, 1, 0.1], [0, 0, -1]), 'phone')
    P = {0: pose(phk, None, UPPH, (('annoy', 0.8),), lean=(-8, 0, 0)), 1: pose(W(bp, [0, 0.95, 0.35]), LA('CHEEK'), (arm([-0.25, 0.25, 0.85], [-0.8, -1, 0], [0, 0.6, 0.8], [0.2, -0.1, -1]), 'phone'), (('pout', 1),))}
    SH('10-2 신호 없음', {0: kp, 1: bp, 2: [1.4, -1.5, -60]}, P, "PHONE(0,'r',%s,0);PHONE(1,'r',%s,1);" % (json.dumps(W(kp, [0, 1.5, 2])), json.dumps(W(bp, [0, 0.85, 0.0]))) + YO(1, CROSSL) + YO(2, SITB),
       (1.3, 1.35, 2.4), pts=[[-0.9, 2.2, -1.6], [0.9, 1.0, 0.1], [0.6, 0, 0.1], [-0.7, 0.0, -1.6]], sub=("BESS: Somebody always comes for a princess.", "베스: 공주한테는 늘 누가 와."))
    # 3 셀카 타임: 셋 셀카(머리 위 하트), 3인칭
    G3 = [[-0.36, 0.05, 8], [0.0, 0.0, 0], [0.36, 0.05, -8]]; ph3 = W(G3[1], [-0.42, 1.78, 0.52]); mid3 = [0.0, 1.52, 0.05]
    P = {1: pose(ph3, LA('HIPR'), SELF_R, (('smug', 0.8), ('wide', 0.3)), extra=(0, 0, 8)), 0: pose(ph3, LA('CHEEK'), RA('VSIGN'), (('pout', 0.8),)),
         2: pose(ph3, LA('HEARTUP') if 'HEARTUP' in globals()['G'] else LA('HEART'), None, (('sexy', 1),), extra=(0, 0, -10))}
    SH('10-3 셀카 타임', {0: G3[2], 1: G3[0], 2: G3[1]}, P, "PHONE(1,'r',%s,1);" % json.dumps(mid3), (-0.6, 1.6, 2.2),
       pts=[[-0.85, 1.85, 0], [0.55, 1.85, 0], [-0.6, 0.85, 0], [0.55, 0.85, 0]], sub=("BESS: We have no exit plan. So... selfie!", "베스: 탈출 계획은 없어. 그러니까… 셀카!"))
    # 4 지켜보는 픽시: 원룸 물그릇(3번 컷이 물에 비침)
    pp = [0.2, -1.05, 180]
    P = {3: pose([0.2, 0.84, -1.6], ARM([0.35, -0.6, 0.7], [1, -0.4, 0], [0, -0.3, 1]), ARM([-0.35, -0.6, 0.7], [-1, -0.4, 0], [0, -0.3, 1]), (('sad', 0.7),), lean=(18, 0, 0))}
    SH('10-4 지켜보는 픽시', {3: pp}, P, "SET('apt',{bowl:'calm',bowlimg:'/mh0/bowl.png'});await BOWLWAIT();", (-0.6, 1.2, -2.3), (0.2, 1.1, -1.2), 52,
       sub=("PIXIE: ...Without me?", "픽시: …나만 빼고?"))
    # 5 K의 차례: 귀 빨개짐
    C3 = [[-0.55, 0.3, 120], [0.55, 0.3, -120], [0.0, -0.55, 0]]
    P = {0: pose(W(C3[0], [0.6, 0.4, 0.8]), None, None, (('annoy', 0.6),), extra=(-25, 0, 0)), 1: pose(face_(C3[0], 0.85), None, RA('POINTF'), (('smug', 1),)),
         2: pose(W(C3[2], [0.1, 0.2, 0.6]), None, None, (('sad', 0.5),))}
    SH('10-5 귀 빨개짐', {i: C3[i] for i in range(3)}, P, "".join(YO(i, SITB) for i in range(3)), (-0.1, 1.05, 1.55), (-0.15, 0.7, 0.0), 44,
       sub=("BESS: Liar. Your ear turned red.", "베스: 거짓말. 귀 빨개졌어."))
    # 6 남 탓: 베스가 돌아섬
    s = 0.8; bp = [0.45, -0.2, -150]; kp = [-0.35, 0.2, 120]
    P = {1: pose(W(bp, [0.2, 1.4, 1.5]), BA('CROSS')[0], BA('CROSS')[1], (('sad', 0.8), ('frown', 0.4)), extra=(10, 0, 0)), 0: pose(face_(bp, 1.58), None, RA('OFFER'), (('sad', 0.7),)),
         2: pose(face_(bp, 1.5), None, None, (('sad', 0.6),))}
    SH('10-6 남 탓', {1: bp, 0: kp, 2: [-1.0, -1.1, 40]}, P, "SET('room',{s:%s,bulb:0.7});" % s + YO(2, SITB), (-0.2, 1.5, 1.9), (0.05, 1.3, -0.1), 40,
       sub=("BESS: Everyone loves you, K. You never even try.", "베스: 다들 너를 좋아해, K. 넌 애쓰지도 않잖아."))
    # 7 당황한 픽시: 물그릇이 회색으로 끓음
    pp = [0.2, -1.1, 180]
    P = {3: pose([0.2, 0.84, -1.6], ARM([0.3, -0.25, 0.9], [1, -0.4, 0], [0, 0.4, 0.9], [0, -1, 0], 'open'), ARM([-0.3, -0.25, 0.9], [-1, -0.4, 0], [0, 0.4, 0.9], [0, -1, 0], 'open'), (('wide', 1), ('frown', 0.5)), lean=(14, 0, 0))}
    SH('10-7 당황한 픽시', {3: pp}, P, "SET('apt',{bowl:'boil'});", (0.95, 1.2, -2.3), (0.2, 1.1, -1.2), 54,
       sub=("PIXIE: Open. Open! I said open!", "픽시: 열려. 열려! 열리라고 했잖아!"))
    # 8 K가 앉는다: 구석에서 세리나 손을 잡음
    s = 0.5; z0 = -2.27 * s + 0.3; G = {2: [0.35, z0, -12], 0: [-0.1, z0 + 0.04, 10]}
    P = {0: pose(face_(G[2], 0.82), ARM([0.45, -0.85, 0.35], [1, 0, 0], [0.3, -0.6, 0.7]), None, (('neutral', 1),)),
         2: pose(face_(G[0], 0.82), None, ARM([-0.45, -0.85, 0.35], [-1, 0, 0], [-0.3, -0.6, 0.7]), (('wide', 0.6), ('sad', 0.3))), 1: pose(face_(G[2], 0.8), None, None, (('sad', 0.4),))}
    SH('10-8 K가 앉는다', G, P, "SET('room',{s:%s,bulb:0.6});" % s + YO(0, LEGOUT) + YO(2, SITB), (0.25, 0.95, 0.75), (0.12, 0.6, z0 + 0.1), 46,
       sub=("K: Nothing. Just sitting.", "K: 아무것도. 그냥 앉아 있어."))
    # 9 문: 빛으로 그린 진짜 문 앞에 일어선 셋
    s = 1.0; W2 = -2.27 * s; G = {0: [-0.5, W2 + 0.95, 175], 1: [0.0, W2 + 1.15, 180], 2: [0.5, W2 + 0.95, -175]}
    P = {0: pose([0, 1.2, W2], None, None, (('wide', 0.9),)), 1: pose([0, 1.2, W2], LA('GASP'), None, (('wide', 1),)), 2: pose([0, 1.2, W2], ARM([0.3, -0.3, 0.9], [1, -0.4, 0], [0, 0.3, 1], None, 'open'), None, (('wide', 0.7),))}
    SH('10-9 문', G, P, "SET('room',{s:%s,bulb:0.3});DOOR(1,1);" % s, (0.55, 1.45, 0.75), (0.0, 1.1, W2 + 0.2), 54,
       sub=("SERENA: I didn't do anything.", "세리나: 난 아무것도 안 했어."))
    # 10 단체 셀카: 휴대폰 화면 시점
    s = 1.0; W2 = -2.27 * s; z = W2 + 0.55
    G4 = {1: [-0.56, z + 0.06, 12], 3: [-0.19, z, 4], 0: [0.19, z, -4], 2: [0.56, z + 0.06, -12]}
    mid = [0.0, 1.5, z]; phb = W(G4[1], [-0.48, 1.74, 0.5])
    P = {1: pose(phb, LA('HIPR'), SELF_R, (('pout', 0.8),), extra=(0, 0, 8)), 3: pose(phb, LA('VSIGN'), RA('VSIGN'), (('wide', 0.6),)),
         0: pose(phb, LA('CHEEK'), None, (('sexy', 0.7),)), 2: pose(phb, None, RA('THUMBUP'), (('focus', 0.5),))}
    SH('10-10 셀카 화면', G4, P, "SET('room',{s:%s,bulb:0.3,open:[0]});PHONE(1,'r',%s,1);POV(%s,60);" % (s, json.dumps(mid), json.dumps([0.12, 1.42, z])), (0, 1.5, 3), (0, 1.4, 0), 40,
       sub=("BESS: Wait. Wait! Before anyone leaves. Selfie!", "베스: 잠깐. 잠깐! 아무도 가지 마. 셀카!"))

def v20():
    # 1 잭의 정비소: 보닛 위 픽시, 렌치 든 잭
    jp = [-0.9, -0.3, 60]; pp = [0.0, -0.75, 150]
    P = {5: pose(face_(pp, 1.25), None, ARM([-0.25, -0.5, 0.75], [-1, -0.5, 0], [0, 0.4, 0.9], None, 'grip')), 3: pose(face_(jp, 1.5), ARM([0.3, -0.85, 0.2], [1, 0, 0], [0, -1, 0]), RA('HI'), (('wide', 0.5),))}
    SH('20-1 잭의 정비소', {5: jp, 3: pp}, P, "SET('garage');" + YO(3, SITCH) + "{const g=__S.MS[3].g2;g.position.y+=0.82;g.updateWorldMatrix(true,true)};HOLD(5,'r','wrench');",
       (1.5, 1.45, 2.4), pts=[[-1.2, 1.8, -0.4], [0.3, 1.9, -0.75], [-1.2, 0, -0.4], [1.6, 0.6, -1.5]], sub=("PIXIE: Hi. Hello. I'm not here for any reason.", "픽시: 안녕. 안녕하세요. 아무 이유 없이 왔어."))
    # 2 고장 난 날개: 거울 앞 픽시
    pp = [1.75, -1.6, 165]
    P = {3: pose([1.9, 1.5, -2.42], ARM([-0.1, 0.3, 0.95], [-1, -0.3, 0], [0, 0.6, 0.8], None, 'open'), None, (('sad', 1),))}
    SH('20-2 고장 난 날개', {3: pp}, P, "SET('apt');WINGS(3,1);", (0.4, 1.4, 0.6), (1.6, 1.15, -1.9), 46, sub=("PIXIE: But he said it to me first.", "픽시: 그래도 나한테 제일 먼저 말해 줬어."))
    # 3 마지막 생수병: 베스가 병을 전구에 비춰 봄
    C3 = [[-0.55, 0.3, 120], [0.55, 0.3, -120], [0.0, -0.55, 0]]
    BUP = (arm([-0.15, 0.95, 0.15], [-1, 0, 0], [0, 1, 0], [0, 0, -1]), 'grip')
    P = {1: pose([0, 2.27, 0], None, BUP, (('focus', 0.8),), lean=(-10, 0, 0)), 0: pose([0.6, 1.4, 0.3], None, None, (('aloof', 0.7),)), 2: pose([0.6, 1.4, 0.3], None, None, (('sad', 0.4),))}
    SH('20-3 마지막 생수병', {i: C3[i] for i in range(3)}, P, "".join(YO(i, SITB) for i in range(3)) + "BOTTLE(1,1);", (-0.2, 1.0, 1.7), (0.15, 0.9, 0.0), 50,
       sub=("BESS: One bottle. Three ladies. This is how kingdoms fall.", "베스: 병 하나. 숙녀 셋. 왕국은 이렇게 무너지지."))
    # 4 블랙레이의 문자: 기숙사 책상
    bp = [0.3, -1.12, 180]
    P = {6: pose(W(bp, [-0.05, 1.05, 0.35]), None, (arm([-0.15, -0.3, 0.9], [-0.8, -1, 0], [0, 0.4, 0.9], [0.1, 0.9, 0.3]), 'phone'), lean=(12, 0, 0))}
    SH('20-4 블랙레이의 문자', {6: bp}, P, "SET('dorm');" + YO(6, SITCH) + "PHONE(6,'r',%s,0);" % json.dumps(W(bp, [0, 1.4, 0.2])), (1.5, 1.3, -0.1), (0.3, 0.95, -1.4), 46,
       sub=('BLACKRAY: She always replies. Even if it\'s just "no."', 'BLACKRAY: 걔는 늘 답해. "싫어"라도.'))
    # 5 아무 데도 없는 곳: 네이비스의 화면, 빨간 점
    npl = [0.0, -0.62, 180]
    P = {7: pose([0.1, 1.45, -1.6], None, None)}
    SH('20-5 아무 데도 없는 곳', {7: npl}, P, "SET('navis');" + YO(7, SITCH), (-0.9, 1.5, 0.4), (0.15, 1.3, -1.3), 46,
       sub=("NAVIS: K's phone is not in the city. It is not in any place.", "네이비스: K의 휴대폰은 도시에 없어. 어디에도 없어."))
    # 6 베스의 마지막 영상: 생수병에 기댄 휴대폰 앞, 뒤에 선 K
    bp = [0.3, 0.1, 160]; kp = [0.5, 0.95, 170]; phl = W(bp, [0, 0.12, 0.55])
    P = {1: pose(W(bp, [0, 0.4, 0.55]), None, None, (('sad', 1),)), 0: pose(face_(bp, 0.8), None, None, (('sad', 0.8),)), 2: pose(None, None, None, (('blink', 1),))}
    SH('20-6 베스의 마지막 영상', {1: bp, 0: kp}, P, YO(1, SITB) + "PHONEAT(%s,%s,{bottle:0});__S.ph.bt.visible=true;" % (json.dumps(phl), json.dumps(W(bp, [0, 0.85, 0]))),
       (0.95, 1.0, -1.35), (0.35, 0.8, 0.35), 52, sub=("BESS: There are three left.", "베스: 이제 세 개 남았어."))
    # 7 마녀와 나무: 오크에 기댄 딥다크, 달려온 픽시
    op = [-0.6, -1.6, 20]; dd = [0.25, -1.05, -20]; pp = [1.4, 0.3, -120]
    P = {4: pose(face_(pp, 1.4), BA('CROSS')[0], BA('CROSS')[1], (('glare', 1),), lean=(-4, 0, 0)), 3: pose(face_(op, 2.0), ARM([0.4, -0.2, 0.9], [1, -0.4, 0], [0, 0.3, 1], None, 'open'), ARM([-0.4, -0.2, 0.9], [-1, -0.4, 0], [0, 0.3, 1], None, 'open'), (('wide', 1),), kl=20),
         8: pose(face_(pp, 1.4))}
    SH('20-7 마녀와 나무', {8: op, 4: dd, 3: pp}, P, "SET('park');", (1.2, 1.6, 3.6), pts=[[-1.4, 2.6, -1.6], [1.5, 1.7, 0.3], [-1.0, 0, -1.6], [1.5, 0, 0.3]],
       sub=("DEEPDARK: The opposite of anger, fairy. Figure it out.", "딥다크: 분노의 반대야, 요정. 알아서 찾아."))
    # 8 남자들이 도착: 열린 문으로 쌍검 블랙레이와 커피 든 잭
    s = 1.0; W2 = -2.27 * s
    G = {6: [-0.35, W2 + 0.45, 0], 5: [0.35, W2 + 0.3, -10], 0: [0.3, W2 + 1.4, 175], 1: [-0.45, W2 + 1.55, 170], 2: [-0.9, W2 + 1.25, 150]}
    P = {6: pose(face_(G[1], 1.5), ARM([0.5, 0.1, 0.85], [1, -0.4, 0], [0, 0.4, 0.9], None, 'grip'), ARM([-0.6, -0.1, 0.8], [-1, -0.4, 0], [0, 0.4, 0.9], None, 'grip')),
         5: pose(face_(G[0], 1.55), ARM([0.2, -0.3, 0.9], [1, -0.5, 0], [0, 0.6, 0.8], None, 'grip'), ARM([-0.2, -0.3, 0.9], [-1, -0.5, 0], [0, 0.6, 0.8], None, 'grip')),
         0: pose(face_(G[5], 1.62), None, None, (('sad', 0.6), ('wide', 0.4))), 1: pose(face_(G[6], 1.62), None, None, (('wide', 0.6),)), 2: pose(face_(G[6], 1.62), None, None, (('aloof', 0.6),))}
    SH('20-8 남자들이 도착', G, P, "SET('room',{s:%s,bulb:0.3,open:[0]});HOLD(5,'l','cup');HOLD(5,'r','cup');" % s, (0.9, 1.5, W2 + 2.9),
       pts=[[-0.9, 1.85, W2 + 1.3], [0.6, 1.85, W2 + 0.3], [-0.6, 0.6, W2 + 0.45], [0.6, 0.6, W2 + 1.4]], sub=("BLACKRAY: Nobody move! I'm here to save— oh.", "블랙레이: 꼼짝 마! 구하러 왔— 아."))
    # 9 단체 셀카: 여섯 명
    s = 1.0; W2 = -2.27 * s; z = W2 + 0.6
    G6 = {6: [-1.08, z + 0.22, 15], 1: [-0.57, z + 0.04, 10], 3: [-0.19, z, 3], 0: [0.19, z, -3], 2: [0.57, z + 0.04, -10], 5: [0.95, z + 0.12, -15]}
    mid = [0.0, 1.5, z]; phb = W(G6[1], [-0.3, 1.9, 0.5])
    P = {1: pose(phb, LA('HIPR'), SELF_HI, (('pout', 0.8),), extra=(0, 0, 8)), 3: pose(phb, LA('VSIGN'), RA('VSIGN'), (('wide', 0.6),)),
         0: pose(phb, None, None, (('smug', 0.5),)), 2: pose(phb, None, RA('VSIGN'), (('focus', 0.5),)), 6: pose(phb), 5: pose(phb, None, RA('THUMBUP'))}
    SH('20-9 단체 셀카', G6, P, "SET('room',{s:%s,bulb:0.3,open:[0]});PHONE(1,'r',%s,1);" % (s, json.dumps(mid)), (0.0, 1.6, z + 2.6),
       pts=[[-1.25, 1.9, z], [1.25, 1.9, z], [-1.1, 0.8, z], [1.1, 0.8, z]], pad=1.06, sub=("PIXIE: Can I be in the middle?", "픽시: 나 가운데 서도 돼?"))
    # 10 새벽 다섯 시의 다리: 난간에 기댄 K와 잭
    kp = [-1.55, 0.0, -90]; jp = [-1.55, 0.6, -90]
    LEAN = ARM([0.0, -0.55, 0.85], [1, -0.3, 0], [0, -0.2, 1]); LEANR = ARM([0.0, -0.55, 0.85], [-1, -0.3, 0], [0, -0.2, 1])
    P = {0: pose([-6, 1.0, -8], LEAN, LEANR, (('sad', 0.5),), lean=(12, 0, 0)), 5: pose([-6, 1.0, -6], LEAN, (arm([0.1, -0.5, 0.85], [-1, -0.3, 0], [0, 0.4, 1]), 'grip'), lean=(12, 0, 0))}
    SH('20-10 새벽의 다리', {0: kp, 5: jp}, P, "SET('bridge');HOLD(5,'r','cup');", (-0.25, 1.45, -1.7), (-1.6, 1.3, 0.3), 40,
       sub=("JACK: I fixed your car. The brakes. It's ready.", "잭: 네 차 고쳤어. 브레이크. 다 됐어."))

{'5': v5, '10': v10, '20': v20}[VER]()
sel = [int(x) for x in SEL_.split(',')] if SEL_ else range(len(shots))
json.dump([shots[k] for k in sel], open(OUT_, 'w'), ensure_ascii=False)
json.dump([SUBS[k] for k in sel], open(OUT_.replace('.json', '_sub.json'), 'w'), ensure_ascii=False)
print(len(sel), [shots[k]['title'] for k in sel])
