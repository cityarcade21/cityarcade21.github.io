# 쓰러짐→앉음, 앉음→일어섬 동작 후보(2026-12-13 극장2, 사용자: "쓰러졌다가 앉는 모션, 앉았다가 일어서는 모션이 전혀 없다")
# python3 motion_cand.py <makehuman> <spec.json> <후보들 LA,LB,..> [한 후보당 장수=6]
#  → group.js(VW 540 VH 700, MODELS nude.json×3) → 앞 키 장은 버리고 후보마다 6장씩 한 줄로 이어 붙여 고르게 한다
# 케이(0)만 움직이고 베스·세리나는 멀리(FAR). 중간 자세도 키(KEY)로 저장해 anim_key.js BLEND로 사슬처럼 잇는다
import json, os, sys, re, subprocess
G = os.path.dirname(os.path.abspath(__file__))
expo = os.environ.get('EXPO')
import ep1b as E
from ep1b import sp, sym, bd, cover, mirror, CL, KCS
E.shots.clear()
FAR = [50, 0, 0]
P0, PSIT, PS = E.PL0[0], E.PLSIT[0], E.PLS[0]
PM = [(a + b) / 2 for a, b in zip(P0, PSIT)]

# ---- 중간 자세(케이 기준: 누울 때 LIMPM, 짚는 팔은 오른팔, 가슴은 왼팔로) ----
# 팔로 상체를 반쯤 밀어 올림(골반은 아직 옆으로 누움, 다리는 겹친 채)
PUSH = dict(pelvis=[0, 0, 1, 55], **sp([-0.82, 0.55, 0.12], [-0.72, 0.68, 0.12], [-0.62, 0.77, 0.12], [-0.45, 0.88, 0.15], [-0.3, 0.94, 0.15]),
            thigh_l=[-0.75, 0.0, 0.66], calf_l=[-0.55, 0.0, -0.83], foot_l=[-0.5, -0.4, -0.75],
            thigh_r=[-0.88, -0.02, 0.47], calf_r=[-0.4, 0.0, -0.9], foot_r=[-0.4, -0.4, -0.8],
            upperarm_r=[-0.45, -0.88, 0.15], lowerarm_r=[-0.2, -0.97, 0.15], hand_r=[-0.15, -0.25, 0.95])
# 옆으로 다리 모아 앉아 한 팔로 짚음: ep1b MERM에서 허벅지·정강이를 바닥과 나란히(엉덩이를 바닥에 붙이면 무릎이 바닥에 묻혔음)
MERM = dict(E.MERM, thigh_l=[-0.35, -0.02, 0.94], calf_l=[-0.55, 0.0, -0.83], thigh_r=[-0.62, -0.03, 0.78], calf_r=[-0.3, 0.0, -0.95])
# 옆으로 누워 몸을 웅크림(무릎을 가슴까지, 팔로 정강이 감쌈) — HUG를 옆으로 눕힌 것
HUG = dict(**sp([0, 0.9, 0.42], [0, 0.88, 0.45], [0, 0.92, 0.38], [0, 0.95, 0.3], [0, 1, 0.1]),
           thigh_l=[-0.04, 0.82, 0.57], calf_l=[-0.05, -0.93, 0.36], foot_l=[0, -0.35, 0.94],
           thigh_r=[0.04, 0.82, 0.57], calf_r=[0.05, -0.93, 0.36], foot_r=[0, -0.35, 0.94])
def roll(Y, deg):   # 몸 전체를 z축(앞 방향)으로 굴림: 방향 벡터를 돌리고 골반 회전을 붙임
    import math
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); o = {}
    for k, v in Y.items():
        if k in ('pelvis', 'rot'): continue
        o[k] = [v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]]
    o['pelvis'] = [0, 0, 1, deg]; return o
FETAL = roll(HUG, 80)        # 옆으로 누워 웅크림
FETAL2 = roll(HUG, 40)       # 반쯤 굴러 일어남
# 네발(엎드려 손·무릎): 몸통이 바닥을 봄
ALL4 = dict(pelvis=[1, 0, 0, 75], **sp([0, 0.25, 0.97], [0, 0.2, 0.98], [0, 0.15, 0.99], [0, 0.3, 0.95], [0, 0.1, 0.99]),
            **sym(thigh=[0.06, -0.97, 0.2], calf=[0, -0.05, -1], foot=[0, -0.5, -0.85]),
            upperarm_l=[0.1, -0.97, 0.15], lowerarm_l=[0.05, -0.98, 0.1], hand_l=[0, -0.3, 0.95],
            upperarm_r=[-0.1, -0.97, 0.15], lowerarm_r=[-0.05, -0.98, 0.1], hand_r=[0, -0.3, 0.95])
# 무릎 꿇고 발뒤꿈치에 앉음
SEIZA = dict(**sp([0, 1, 0.05], [0, 1, 0.08], [0, 1, 0.08], [0, 0.98, 0.15], [0, 1, 0.1]),
             **sym(thigh=[0.05, -0.12, 0.99], calf=[0, -0.12, -0.99], foot=[0, -0.6, -0.8]))
# 무릎 서기(무릎으로 섬)
KUP = dict(**sp([0, 1, 0.05], [0, 1, 0.05], [0, 1, 0.05], [0, 0.98, 0.12], [0, 1, 0.08]),
           **sym(thigh=[0.04, -1, 0.08], calf=[0, -0.08, -1], foot=[0, -0.6, -0.8]))
# 깊게 쪼그림(발을 엉덩이 밑으로, 무릎 모음)
SQUAT = dict(pelvis=[1, 0, 0, 20], **sp([0, 0.85, 0.52], [0, 0.88, 0.47], [0, 0.93, 0.36], [0, 0.95, 0.3], [0, 0.99, 0.12]),
             **sym(thigh=[-0.02, 0.15, 0.99], calf=[0.03, -0.97, -0.25], foot=[0, -0.3, 1]))

SITCK = cover(0, {'dy': 0.02}, KCS, True)
CHL = "COVER(0,'l','chest',{});"
POSES = {   # 이름: (자리, 몸, 가리기, 표정)
    'lie': (P0, E.LIMPM, [], CL), 'push': (P0, PUSH, [CHL], [['wide', 0.5]]), 'merm': (PSIT, MERM, [CHL], [['wide', 0.6]]),
    'sit': (PSIT, E.SIT, [SITCK], [['wide', 0.6]]), 'fetal': (P0, FETAL, ['HUGH(0);'], [['blink', 0.4]]), 'fetal2': (PM, FETAL2, ['HUGH(0);'], [['wide', 0.5]]),
    'hug': (PSIT, HUG, ["HUGH(0);"], [['wide', 0.6]]), 'all4': (P0, ALL4, [], [['wide', 0.5]]), 'seiza': (PSIT, SEIZA, [SITCK], [['wide', 0.6]]),
    'kup': (PS, KUP, [cover(0, {'dy': -0.05}, dict(KCS, dy=0.3), True)], [['wide', 0.5]]), 'kneel': (PS, E.KNEEL, [E.RISE[0]], [['wide', 0.5]]),
    'squat': (PS, SQUAT, ["COVER(0,'l','chest',{\"dy\":0.02});"], [['wide', 0.5]]),
    'crouch': (PS, E.CROUCH, [cover(0, {'dy': 0.02}, dict(KCS, dy=0.4), True)], [['wide', 0.5]]), 'stand': (PS, None, [E.STC[0]], [['wide', 0.6]]),
}
CANDS = {   # 쓰러짐→앉음 L, 앉음→일어섬 U
    'LA': ['lie', 'push', 'merm', 'sit'],     # 팔로 짚고 옆으로 앉기
    'LB': ['lie', 'all4', 'seiza', 'merm', 'sit'],    # 네발로 엎드렸다 무릎 꿇고 앉았다가 옆으로 엉덩이를 내려 앉기
    'LC': ['lie', 'fetal', 'fetal2', 'hug', 'sit'],   # 웅크려 굴러 무릎 끌어안고 앉기
    'UA': ['sit', 'kneel', 'stand'],          # 한 무릎 세워 일어서기
    'UB': ['sit', 'squat', 'crouch', 'stand'],   # 발을 당겨 쪼그렸다 일어서기
    'UC': ['sit', 'seiza', 'kup', 'kneel', 'stand'],   # 무릎 꿇기 → 무릎 서기 → 한 무릎 → 섬
}
SITF = {'lie', 'push', 'merm', 'sit', 'hug', 'fetal', 'fetal2'}   # 엉덩이가 바닥에 닿는 자세(발을 엉덩이 높이로 맞춤)
def key(name):
    pl, Y, cv, fm = POSES[name]
    cv = cv + ["window.__SITF=[%d,0,0];" % (name in SITF)]
    place = [list(pl), FAR, FAR]
    if Y is None: E.S(name, place, [None] * 3, [0, 1, 3], [0, 1, 0], 40, cv, stand={0: {'look': [0.65, 1.5, 0.25], 'fm': fm}})
    else: E.S(name, place, [bd(Y, fm), None, None], [0, 1, 3], [0, 1, 0], 40, cv)

if __name__ == '__main__':
    MH, out, cs = sys.argv[1], sys.argv[2], sys.argv[3].split(','); n = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    names = []
    for c in cs:
        for p in CANDS[c]:
            if p not in names: names.append(p)
    for p in names: key(p)
    json.dump(E.shots, open(out + '.keys.json', 'w'), ensure_ascii=False)
    env = dict(os.environ, HELPX=''.join(open(G + '/' + f).read() for f in ['fx_ep2.js', 'wrist.js', 'gest_hands.js', 'wake.js', 'fx_ep1n.js', 'anim_key.js']))
    subprocess.run(['python3', G + '/mk_ep1.py', MH, out + '.keys.json', out], env=env, check=True, stdout=subprocess.DEVNULL)
    sp_ = json.load(open(out))
    sp_['shots'] = [re.sub(r";return SHOOT\(.*\)\+\(window\.__LOG\|\|''\)\}\)\(\)$", ";KEY('%s');return ''})()" % names[k], s) for k, s in enumerate(sp_['shots'])]
    ss = lambda u: u * u * (3 - 2 * u)
    cam = os.environ.get('CAM', '1.9,1.1,1.6')
    cx, cy, cz = map(float, cam.split(','))
    for c in cs:
        ch = CANDS[c]; m = len(ch) - 1
        for f in range(n):
            g = f / (n - 1) * m; k = min(int(g), m - 1); u = g - k
            st = [ch[k], ch[k + 1], ss(u), ss(min(1, u * 2.5))]   # 팔(가리기)이 몸보다 먼저
            js = "(()=>{BLEND(%s);" % json.dumps([st, None, None])
            if expo: js += "EXPOCLR();EXPO();"
            tx, tz = PSIT[0] * 0.6 + P0[0] * 0.4, PSIT[1] * 0.6 + P0[1] * 0.4
            ty = 0.45 + (0.4 * g / m if c[0] == 'U' else 0)
            js += "return SHOOT(%s,%s,%s)})()" % (json.dumps([tx + cx, cy + ty - 0.45, tz + cz]), json.dumps([tx, ty, tz]), 44)
            sp_['shots'].append(js)
    json.dump(sp_, open(out, 'w')); print(len(names), len(sp_['shots']) - len(names))
