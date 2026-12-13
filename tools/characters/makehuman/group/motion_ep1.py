# 1화 깨어남: 사람마다 다른 동작으로 쓰러짐→앉음, 셋 다 한 무릎 세워 일어섬(2026-12-13 극장2, 사용자 선택 4)
#  케이 B(네발 → 무릎 꿇기 → 옆으로 앉기), 베스 C(웅크려 굴러 무릎 끌어안기), 세리나 A(팔로 짚고 옆으로 앉기), 일어서기 A(한 무릎)
# python3 motion_ep1.py <makehuman> <spec.json> shots   → 확인 사진(사람마다 6장 + 일어서기 6장)
# 키 하나에 세 사람 상태를 같이 저장(KEY)하고, 사람마다 다른 시각표(SEG)로 BLEND한다. EXPO=1이면 노출 점검 공
import json, os, sys, re, math, subprocess
G = os.path.dirname(os.path.abspath(__file__))
expo = os.environ.get('EXPO')
import ep1b as E
import motion_cand as C
from ep1b import bd, cover, mirror, CL, KCS
E.shots.clear()
P0, PSIT, PS = E.PL0, E.PLSIT, E.PLS
mid = lambda a, b: [(x + y) / 2 for x, y in zip(a, b)]
# 웅크려 엎드림(무릎을 가슴 밑으로, 아래팔을 바닥에): 가슴이 허벅지에 닿아 어느 쪽에서도 안 보임 — 케이 B의 네발 대신
CHILD = dict(pelvis=[1, 0, 0, 40], **E.sp([0, 0.45, 0.89], [0, 0.3, 0.95], [0, 0.15, 0.99], [0, 0.2, 0.98], [0, 0.35, 0.94]),
             **E.sym(thigh=[0.08, -0.55, 0.83], calf=[0.02, -0.1, -0.99], foot=[0, -0.5, -0.86]),
             upperarm_l=[0.25, -0.9, 0.35], lowerarm_l=[0.05, -0.1, 0.99], hand_l=[0, -0.2, 0.98],
             upperarm_r=[-0.25, -0.9, 0.35], lowerarm_r=[-0.05, -0.1, 0.99], hand_r=[0, -0.2, 0.98])
HUGT = dict(C.HUG, thigh_l=[-0.04, 0.9, 0.42], thigh_r=[0.04, 0.9, 0.42])   # 더 꼭 끌어안음(가슴·아래가 허벅지 뒤로)
# 일어서기 전: 앉은 채 무릎을 세우고 발을 엉덩이 쪽으로 당김(한 무릎 세워 일어서기의 준비)
PREP = dict(E.SIT, **E.sym(thigh=[-0.05, 0.78, 0.62], calf=[0.0, -0.96, -0.28], foot=[0, -0.3, 0.95]))
# 한 무릎 꿇기: 세운 다리 허벅지를 거의 수평으로(ep1b KNEEL은 세운 다리가 더 길어 꿇은 무릎이 바닥에서 떴음, 2026-12-13 극장3)
KNEEL = dict(E.KNEEL, thigh_l=[0.1, -0.96, -0.25], calf_l=[0, 0.02, -1], thigh_r=[-0.1, 0.02, 1], calf_r=[0, -0.96, 0.28], foot_r=[0, -0.25, 1])   # 베스·세리나
KNEELK = dict(E.KNEEL, calf_l=[0, 0.06, -1], thigh_r=[-0.1, 0.03, 0.99], calf_r=[0, -1, -0.04], foot_r=[0, -0.25, 1])   # 케이(같은 값이면 꿇은 다리 발이 바닥 밑으로 감)
FETB, FET2B = C.roll(HUGT, -80), C.roll(HUGT, -40)    # 베스는 반대쪽(LIMP)으로 누움
PUSHS, MERMS = mirror(C.PUSH), mirror(C.MERM)            # 세리나: LIMP로 눕고 왼팔로 짚음, 오른팔로 가슴
# 가리기는 자료로: (팔, 'chest'|'crotch', 값). 중간 프레임에서도 두 키가 같은 팔·자리면 값을 섞어 COVER를 다시 푼다(손이 몸을 따라가게)
KC = {'dy': 0.8, 'dz': -0.07, 'dx': -0.55}
SIT0 = [('l', 'chest', {'dy': 0.02}), ('r', 'crotch', dict(KCS))]
SIT1 = [('r', 'chest', {'dy': 0.1, 'hand': 'coverflat'}), ('l', 'crotch', {})]
SIT2 = [('r', 'chest', {'dy': 0.02}), ('l', 'crotch', {})]
K_CH = [('l', 'chest', {})]
S_CH = [('r', 'chest', {'dy': 0.06})]
S_CH2 = [('r', 'chest', {'dy': 0.03})]
RISE = [[('l', 'chest', {'dy': 0.08}), ('r', 'crotch', dict(KC))], [('r', 'chest', {'dy': 0.06, 'hand': 'coverflat'}), ('l', 'crotch', {'dy': 0.05})], [('r', 'chest', {}), ('l', 'crotch', {})]]
STC = [[('l', 'chest', {'dy': -0.1, 'dz': -0.03}), ('r', 'crotch', {'dy': 0.9, 'dz': -0.07, 'dx': -0.55})], [('r', 'chest', {'dy': -0.1, 'dz': -0.03, 'hand': 'coverflat'}), ('l', 'crotch', {'dy': -0.06})],
       [('r', 'chest', {'dy': -0.1}), ('l', 'crotch', {'dy': -0.06, 'dx': -0.07})]]
HG = 'HUGH'
def cvjs(i, cv): return 'HUGH(%d);' % i if cv == HG else ''.join("COVER(%d,'%s','%s',%s);" % (i, a, k, json.dumps(o)) for a, k, o in cv)
# 키: 이름 → 사람마다 (자리, 몸, 가리기, 표정, 엉덩이 바닥)
KEYS = {
    'lie': [(P0[0], E.LIMPM, [], CL, 1), (P0[1], E.LIMP, [], CL, 1), (P0[2], E.LIMP, [], CL, 1)],
    'k1': [(P0[0], CHILD, [], [['wide', 0.5]], 0), (P0[1], FETB, HG, [['blink', 0.4]], 1), (P0[2], PUSHS, S_CH, [['glare', 0.5]], 1)],
    'k2': [(PSIT[0], C.SEIZA, SIT0, [['wide', 0.8]], 0), (mid(P0[1], PSIT[1]), FET2B, HG, [['frown', 0.4]], 1), (PSIT[2], MERMS, S_CH2, [['glare', 0.8]], 1)],
    'k3': [(PSIT[0], C.MERM, K_CH, [['wide', 0.8]], 1), (PSIT[1], C.HUG, HG, [['frown', 0.6]], 1), (PSIT[2], E.SIT, SIT2, [['glare', 1]], 1)],
    'sit': [(PSIT[0], E.SIT, SIT0, [['wide', 0.6]], 1), (PSIT[1], E.SIT, SIT1, [['aloof', 1]], 1), (PSIT[2], E.SIT, SIT2, [['glare', 1]], 1)],
    'prep': [(PSIT[0], PREP, SIT0, [['wide', 0.5]], 1), (PSIT[1], PREP, SIT1, [['frown', 0.5]], 1), (PSIT[2], PREP, SIT2, [['glare', 1]], 1)],
    'kneel': [(PS[0], KNEELK, RISE[0], [['wide', 0.5]], 0), (PS[1], mirror(KNEEL), RISE[1], [['frown', 0.7]], 0), (PS[2], KNEEL, RISE[2], [['glare', 1]], 0)],
    'stand': [(PS[0], None, STC[0], [['wide', 0.6]], 0), (PS[1], None, STC[1], [['aloof', 1]], 0), (PS[2], None, STC[2], [['glare', 1]], 0)],
}
STAND = {0: {'look': [0.65, 1.5, 0.25]}, 1: {'look': [-0.55, 1.5, 0.2]}, 2: {'look': [-0.55, 1.5, 0.2]}}
for name, ps in KEYS.items():
    st = {i: dict(STAND[i], fm=ps[i][3]) for i in range(3) if ps[i][1] is None}
    E.S(name, [p[0] for p in ps], [bd(p[1], p[3]) if p[1] is not None else None for p in ps], [0, 1, 3], [0, 1, 0], 40,
        [cvjs(i, p[2]) for i, p in enumerate(ps)] + ["window.__SITF=%s;" % json.dumps([p[4] for p in ps])], stand=st or None)
KN = list(KEYS)
# 사람마다 (시작, 끝, 키A, 키B, 팔 앞서기)
SEG = {0: [(2.0, 3.4, 'lie', 'k1', 1.6), (3.4, 4.6, 'k1', 'k2', 2.5), (4.6, 5.4, 'k2', 'k3', 2.0), (5.4, 6.2, 'k3', 'sit', 2.0), (9.6, 10.4, 'sit', 'prep', 1.6), (10.4, 11.3, 'prep', 'kneel', 1.6), (11.3, 12.4, 'kneel', 'stand', 1.6)],
       1: [(4.0, 5.0, 'lie', 'k1', 1.5), (5.0, 5.8, 'k1', 'k2', 1.5), (5.8, 6.8, 'k2', 'k3', 1.5), (6.8, 7.6, 'k3', 'sit', 2.5), (9.8, 10.6, 'sit', 'prep', 1.6), (10.6, 11.5, 'prep', 'kneel', 1.6), (11.5, 12.6, 'kneel', 'stand', 1.6)],
       2: [(5.5, 6.6, 'lie', 'k1', 2.5), (6.6, 7.6, 'k1', 'k2', 2.0), (7.6, 8.4, 'k2', 'k3', 2.0), (9.5, 10.3, 'sit', 'prep', 1.6), (10.3, 11.2, 'prep', 'kneel', 1.6), (11.2, 12.3, 'kneel', 'stand', 1.6)]}
ss = lambda u: u * u * (3 - 2 * u)
def state(i, t):
    sg = SEG[i]; ka = sg[0][2]
    for (t0, t1, a, b, lead) in sg:
        if t < t0: return [ka, ka, 0, 0]
        if t <= t1:
            r = (t - t0) / (t1 - t0); return [a, b, ss(r), ss(min(1, r * lead))]
        ka = b
    if ka == 'k3' and i == 2: ka = 'sit'
    return [ka, ka, 0, 0]
def recover(i, st):   # 두 키의 가리기가 같은 팔·자리면 값을 섞어 다시 풂
    a, b, u, ua = st
    if a == b or not (0 < u < 1): return ''   # 팔이 먼저 끝나도(ua=1) 몸이 아직 움직이는 동안은 가리기를 다시 풂(2026-12-13 어려운 일 19: 그 사이 손이 몸에서 어긋나 틈이 보였음)
    A, B = KEYS[a][i][2], KEYS[b][i][2]
    if A == HG or B == HG or not A or not B: return ''
    out = ''
    for (sa, ka, oa) in A:
        for (sb, kb, ob) in B:
            if sa == sb and ka == kb:
                o = {k: oa.get(k, 0) + (ob.get(k, 0) - oa.get(k, 0)) * ua for k in set(oa) | set(ob) if k != 'hand'}
                if 'hand' in ob: o['hand'] = ob['hand']
                out += "COVER(%d,'%s','%s',%s);" % (i, sa, ka, json.dumps(o))
    return out
def frame(t, camjs):
    sts = [state(i, t) for i in range(3)]
    js = "(()=>{BLEND(%s);" % json.dumps(sts) + ''.join(recover(i, st) for i, st in enumerate(sts))
    if expo: js += "EXPOCLR();EXPO();"
    return js + camjs + "})()"
def aim(i, off, fov, tdy=0.1, bone='pelvis'):   # 몸 방향 기준 카메라(그 프레임의 자세로). BLK: 다른 사람이 앞을 가리는지 LOG
    return "AIML(%d,'%s',%s,%s,%s);BLK(%d);return SHOOT([0,1,3],[0,1,0],40)" % (i, bone, json.dumps(off), tdy, fov, i)
BLKJS = """HANDS.coverflat2={f:[3,5,7,9],t:10,s:-12};   // 편 손인데 손가락 사이를 붙임(베스 선 자세 손가락 틈, 2026-12-13 극장3)
window.BLK=i=>{const a=window.__AIM;if(!a)return;const T=__S.T,c=new T.Vector3(...a.c),t=new T.Vector3(...a.t),d=t.clone().sub(c);const L=d.length();d.normalize();let mn=9;
 __S.MS.forEach((m,j)=>{if(j==i||m.g2.position.x>20)return;const me=m.g2.children.find(x=>x.isSkinnedMesh&&x.name=='body');for(const n of ['head','neck_01','spine_03','spine_01','pelvis','calf_l','calf_r','lowerarm_l','lowerarm_r']){
  const p=me.skeleton.bones.find(b=>b.name==n).getWorldPosition(new T.Vector3());const k=Math.max(0,Math.min(L,p.clone().sub(c).dot(d)));mn=Math.min(mn,p.distanceTo(c.clone().add(d.clone().multiplyScalar(k))))}});
 console.log('LOG blk '+mn.toFixed(3));FACE(i)};
// 얼굴이 카메라를 보는 정도(코끝-머리 방향 · 코끝→카메라, 1 정면 -1 뒤통수)와 카메라 높이각(1 바로 위)(2026-12-13 극장3: 위·뒤에서 찍힌 컷 피하기)
window.FACE=i=>{const a=window.__AIM,T=__S.T,m=__S.MS[i],me=m.g2.children.find(x=>x.isSkinnedMesh&&x.name=='body');
 if(m.__nose==null){const bd=m.M.meshes.find(x=>x.name=='body'),P=bd.pos.flat?bd.pos.flat():bd.pos,hy=m.M.bones.find(x=>x.name=='head').head[1];let z=-1e9;for(let k=0;k<P.length;k+=3)if(P[k+1]>hy&&Math.abs(P[k])<0.3&&P[k+2]>z){z=P[k+2];m.__nose=k/3}}
 m.g2.updateWorldMatrix(true,true);me.updateMatrixWorld(true);me.skeleton.update();const n=new T.Vector3();me.boneTransform(m.__nose,n);n.applyMatrix4(me.matrixWorld);
 const h=me.skeleton.bones.find(b=>b.name=='head').getWorldPosition(new T.Vector3()),c=new T.Vector3(...a.c),t=new T.Vector3(...a.t);
 const f=n.clone().sub(h).normalize().dot(c.clone().sub(n).normalize()),e=c.clone().sub(t).normalize().y;
 const pv=me.skeleton.bones.find(b=>b.name=='pelvis').getWorldPosition(new T.Vector3()),ax=h.clone().sub(pv).setY(0),cx=c.clone().sub(pv).setY(0);   // 머리 쪽 끝에서 보는 정도(누운·엎드린 몸에서 엉덩이 쪽 카메라 피하기)
 const hz=ax.length()<0.25?0:ax.normalize().dot(cx.normalize());console.log('LOG face '+f.toFixed(3)+' '+e.toFixed(3)+' '+hz.toFixed(3))};"""
def wide(c, t, f): return "console.log('LOG blk 9');console.log('LOG face 1 0 0');return SHOOT(%s,%s,%s)" % (json.dumps(c), json.dumps(t), f)
def build(MH, out, frames):
    json.dump(E.shots, open(out + '.keys.json', 'w'), ensure_ascii=False)
    env = dict(os.environ, HELPX=''.join(open(G + '/' + f).read() for f in ['fx_ep2.js', 'wrist.js', 'gest_hands.js', 'wake.js', 'haircol.js', 'fx_ep1n.js', 'anim_key.js']) + BLKJS)
    subprocess.run(['python3', G + '/mk_ep1.py', MH, out + '.keys.json', out], env=env, check=True, stdout=subprocess.DEVNULL)
    sp = json.load(open(out))
    sp['shots'] = [re.sub(r";return SHOOT\(.*\)\+\(window\.__LOG\|\|''\)\}\)\(\)$", ";KEY('%s');return ''})()" % KN[k], s) for k, s in enumerate(sp['shots'])]
    sp['shots'] += frames
    json.dump(sp, open(out, 'w')); return len(KN), len(frames)
# 확인 사진: 사람마다 6장(그 사람 동작 시간 안), 카메라는 후보 몇 개 중 노출 점검 0인 것을 고름(search → pick)
SPAN = [(2.0, 6.2), (4.0, 7.6), (5.8, 8.4)]
CAM4 = [[0.35, 0.75, 1.9], [1.3, 0.9, 1.3], [-1.0, 1.1, 1.5], [0.2, 1.5, 1.2], [0.6, 0.5, 2.0], [-0.6, 0.5, 2.0], [1.7, 0.6, 0.4], [-1.7, 0.6, 0.4], [0.4, 1.3, -1.6], [-0.4, 1.3, -1.6]]
# 낮은 둘레 카메라(30도마다, 높이 0.35·0.8) — 앞·옆 낮은 자리에서 노출 없는 것을 찾으려고(2026-12-13 극장3)
CAM4 += [[round(1.9 * math.sin(math.radians(a)), 2), y, round(1.9 * math.cos(math.radians(a)), 2)] for y in (0.35, 0.8) for a in range(0, 360, 30)]
CAMO = {0: CAM4, 1: [[-a, b, c] for a, b, c in CAM4], 2: [[-a, b, c] for a, b, c in CAM4]}
WIDE = [([0.1, 1.6, 2.9], [0.05, 0.75, -0.2], 50), ([0.1, 2.3, 2.6], [0.05, 0.6, -0.3], 50), ([-1.6, 1.4, 2.2], [0.0, 0.7, -0.2], 50), ([1.6, 1.4, 2.2], [0.0, 0.7, -0.2], 50), ([0.1, 1.2, 3.1], [0.05, 0.8, -0.2], 48)]
def shots(pick=None):   # pick: {"i,k": 카메라 번호}
    fr, idx = [], []
    for i, (t0, t1) in enumerate(SPAN):
        for k in range(6):
            t = t0 + (t1 - t0) * k / 5
            for c, off in enumerate(CAMO[i]):
                if pick is None or pick['%d,%d' % (i, k)] == c: fr.append(frame(t, aim(i, off, 46))); idx.append('%d,%d,%d' % (i, k, c))
    for k in range(6):
        for c, w in enumerate(WIDE):
            if pick is None or pick['3,%d' % k] == c: fr.append(frame(9.5 + 3.1 * k / 5, wide(*w))); idx.append('3,%d,%d' % (k, c))
    return fr, idx
def pick(tab):   # tab: {"i,k": [[카메라, 노출 수, blk, face, 높이각], ..]} → {"i,k": 카메라}. 노출 0(없으면 가장 적은 것) 중 얼굴이 보이고·낮고·가리지 않는 것
    out = {}   # x = [카메라, 노출, blk, face, 높이각, 머리끝]. 노출 0~2 허용(영상 기준과 같게)
    for key, v in tab.items():
        mn = min(x[1] for x in v); ok = [x for x in v if x[1] <= max(mn, 2)]
        out[key] = max(ok, key=lambda x: x[3] + 0.6 * x[5] - 0.8 * max(0, x[4] - 0.45) - (0.6 if x[2] < 0.3 else 0) - 0.01 * x[1] - 0.001 * x[0])[0]
    return out
if __name__ == '__main__':
    MH, out = sys.argv[1], sys.argv[2]; pick = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
    fr, idx = shots(pick); json.dump(idx, open(out + '.idx.json', 'w'))
    print(*build(MH, out, fr))
