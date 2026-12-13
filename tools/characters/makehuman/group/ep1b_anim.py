# 1화 깨어남 움직이는 영상(2026-12-13 촬영10-2): ep1b.py 자세를 키로 저장(anim_key.js)하고 사이를 이어 프레임마다 찍는다
# python3 ep1b_anim.py <makehuman> <spec.json> [fps=24] [프레임 거르기 step=1]  → group.js(VW 1080 VH 1920, HELPX에 anim_key.js) → 앞 NK장은 키(버림)
# EXPO=1이면 프레임마다 노출 점검 공을 붙임
import json, os, sys, math, subprocess
G = os.path.dirname(os.path.abspath(__file__))
expo = os.environ.pop('EXPO', None)
import ep1b as E
E.shots.clear()
P0, PSIT, PS = E.PL0, E.PLSIT, E.PLS
bd, CL = E.bd, E.CL
K = []
def key(name, place, bodies, covers=(), stand=None):
    E.S(name, place, bodies, [0, 1, 3], [0, 1, 0], 40, covers, stand); K.append(name)
key('lie', P0, [bd(E.LIMPM, CL), bd(E.LIMP, CL), bd(E.LIMPM, CL)])
key('keio', P0, [bd(E.LIMPM, [['blink', 0.5], ['brow', 0.25]]), bd(E.LIMP, CL), bd(E.LIMPM, CL)])
key('besso', P0, [bd(E.LIMPM, [['blink', 0.3], ['brow', 0.3]]), bd(E.LIMP, [['blink', 0.3], ['frown', 0.3]]), bd(E.LIMPM, CL)])
key('merm', PSIT, [bd(E.MERM, [['wide', 0.6]]), bd(E.MERMM, [['frown', 0.5]]), bd(E.MERMM, [['glare', 0.6]])], ["COVER(0,'l','chest',{});", "COVER(1,'r','chest',{\"hand\":\"coverflat\"});", "COVER(2,'r','chest',{});"])   # 옆으로 앉아 한 팔로 짚음(중간)
key('keisitd', [PSIT[0], P0[1], P0[2]], [bd(E.SITD, [['wide', 1]]), bd(E.LIMP, CL), bd(E.LIMPM, CL)], [E.SITC[0]])
key('sit', PSIT, [bd(E.SIT, [['wide', 0.7]]), bd(E.SIT, [['aloof', 1]]), bd(E.SIT, [['glare', 1]])], E.SITC)
key('rise', PS, [bd(E.KNEEL, [['wide', 0.5]]), bd(E.CROUCH, [['frown', 0.7]]), bd(E.KNEEL, [['glare', 1]])], E.RISE)
key('stand', PS, [None] * 3, E.STC, stand={0: {'look': [0.65, 1.5, 0.25], 'fm': [['wide', 0.6]]}, 1: {'look': [-0.55, 1.5, 0.2], 'fm': [['aloof', 1]]}, 2: {'look': [-0.55, 1.5, 0.2], 'fm': [['glare', 1]]}})
keyshots = list(E.shots)
T = 20.0
# 사람마다 (시작, 끝, 키A, 키B, 팔 앞서기)
SEG = {0: [(3.6, 4.6, 'lie', 'keio', 1), (6.2, 6.9, 'keio', 'besso', 1), (8.4, 9.3, 'besso', 'merm', 2.2), (9.3, 10.1, 'merm', 'keisitd', 1.5), (10.4, 11.0, 'keisitd', 'sit', 1), (15.8, 16.9, 'sit', 'rise', 1.4), (16.9, 17.9, 'rise', 'stand', 1.0)],
       1: [(6.0, 6.8, 'keio', 'besso', 1), (11.3, 12.3, 'besso', 'merm', 2.2), (12.3, 13.2, 'merm', 'sit', 1.5), (15.9, 17.0, 'sit', 'rise', 1.4), (17.0, 18.0, 'rise', 'stand', 2.6)],
       2: [(11.5, 12.5, 'besso', 'merm', 2.2), (12.5, 13.4, 'merm', 'sit', 1.5), (15.7, 16.8, 'sit', 'rise', 1.4), (16.8, 17.8, 'rise', 'stand', 2.6)]}
ss = lambda u: u * u * (3 - 2 * u)
def state(i, t):
    sg = SEG[i]; ka = sg[0][2]
    for (t0, t1, a, b, lead) in sg:
        if t < t0: return [ka, ka, 0, 0]
        if t <= t1:
            r = (t - t0) / (t1 - t0); return [a, b, ss(r), ss(min(1, r * lead))]
        ka = b
    return [ka, ka, 0, 0]
def vf(f):   # 1080x1400 화각 → 1080x1920 화각(가로 같게)
    return round(2 * math.degrees(math.atan(math.tan(math.radians(f / 2)) * (1080 / 1400) / (1080 / 1920))), 1)
lerp = lambda a, b, u: [x + (y - x) * u for x, y in zip(a, b)]
def cam(t):
    if t < 3.0: u = t / 3.0; return ('S', lerp([0.2, 3.1, 2.3], [0.15, 2.6, 1.8], ss(u)), [0.05, 0.1, -0.05], vf(50))
    if t < 5.7: u = (t - 3.0) / 2.7; return ('L', 0, 'head', lerp([-0.2, 0.0, 0.8], [-0.18, 0.0, 0.68], u), 0, vf(26))
    if t < 8.3: u = (t - 5.7) / 2.6; return ('L', 1, 'head', lerp([0.3, 0.05, 0.75], [0.27, 0.05, 0.64], u), 0, vf(30))
    if t < 10.1: return ('L', 0, 'spine_03', [0.25, 0.9, -1.3], 0.2, vf(40))   # 몸을 일으킬 때는 등 뒤에서(가리기 전 가슴이 보이지 않게)
    if t < 11.2: return ('A', 0, 'spine_03', [1.0, 0.5, 0.9], 0.2, vf(40))
    if t < 14.3: u = (t - 11.2) / 3.1; return ('S', lerp([0.1, 2.0, 2.9], [0.1, 1.8, 2.6], u), [0.05, 0.4, -0.15], vf(50))
    if t < 15.6: u = (t - 14.3) / 1.3; return ('S', lerp([0.15, 0.95, 0.75], [0.13, 0.93, 0.6], u), [0.0, 0.55, -0.8], vf(36))
    if t < 18.0: return ('S', [0.1, 1.6, 2.7], [0.05, 0.8, -0.2], vf(46))
    u = (t - 18.0) / 2.0; return ('S', lerp([0.1, 1.55, 3.0], [0.1, 1.5, 2.7], u), [0.05, 1.0, -0.25], vf(44))
if __name__ == '__main__':
    MH, out = sys.argv[1], sys.argv[2]; fps = int(sys.argv[3]) if len(sys.argv) > 3 else 24; step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    json.dump(keyshots, open(out + '.keys.json', 'w'), ensure_ascii=False)
    env = dict(os.environ, HELPX=open(G + '/fx_ep2.js').read() + open(G + '/wrist.js').read() + open(G + '/gest_hands.js').read() + open(G + '/wake.js').read() + open(G + '/anim_key.js').read())
    subprocess.run(['python3', G + '/mk_ep1.py', MH, out + '.keys.json', out], env=env, check=True, stdout=subprocess.DEVNULL)
    sp = json.load(open(out))
    import re
    sp['shots'] = [re.sub(r";return SHOOT\(.*\)\+\(window\.__LOG\|\|''\)\}\)\(\)$", ";KEY('%s');return ''})()" % K[k], s) for k, s in enumerate(sp['shots'])]
    for f in range(0, int(T * fps), step):
        t = f / fps; c = cam(t)
        js = "(()=>{BLEND(%s);" % json.dumps([state(i, t) for i in range(3)])
        if expo: js += "EXPOCLR();EXPO();"
        if c[0] == 'S': js += "return SHOOT(%s,%s,%s)})()" % (json.dumps(c[1]), json.dumps(c[2]), c[3])
        else: js += "%s(%d,'%s',%s,%s,%s);return SHOOT([0,1,3],[0,1,0],40)})()" % ('AIML' if c[0] == 'L' else 'AIM', c[1], c[2], json.dumps(c[3]), c[4], c[5])
        sp['shots'].append(js)
    json.dump(sp, open(out, 'w')); print(len(K), len(sp['shots']) - len(K))
