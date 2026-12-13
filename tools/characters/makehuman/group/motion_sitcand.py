# 1화 시작 앉은 자세 다른 후보(극장4, 사용자 "조는 자세 다른 앉은 자세 후보 3~4개"). 셋 다 앞(PSF)을 보고 고개 숙여 졺
# A 웅크려 엎드림(CHILD) · B 다리 앞으로 세워 앉기(E.SIT) · C 무릎 끌어안고 뺨을 무릎에 · D 지금(무릎 끌어안고 고개 떨굼). 정좌·인어·쪼그림은 앞에서 노출·뜸이라 뺌
# python3 motion_sitcand.py <makehuman> <out.json> [pick.json]   (EXPO=1이면 노출 공) → 키 뒤 프레임 순서 = <out>.idx.json [후보, 카메라]
import json, os, sys
G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
import motion_sit as MS
M, E, C = MS.M, MS.E, MS.C
HEADDOWN = E.sp([0, 1, 0.08], [0, 0.97, 0.25], [0, 0.85, 0.52], [0, 0.55, 0.83], [0, 0.3, 0.95])   # 허리는 세우고 고개만 떨굼
BL = lambda i: [['blink', 1]]
CANDS = {
    'cA': [(MS.PSF[i], M.CHILD, [], 0) for i in range(3)],   # 웅크려 엎드려 졺(가슴이 허벅지에 닿음)
    'cB': [(MS.PSF[i], dict(E.SIT, **HEADDOWN), [M.SIT0, M.SIT1, M.SIT2][i], 1) for i in range(3)],   # 다리 앞으로 세워 앉아 고개 숙임
    'cC': [(MS.PSF[i], dict(MS.HUGC, **E.sp([0, 0.85, 0.52], [0, 0.8, 0.6], [0, 0.75, 0.66], [0.35, 0.45, 0.82], [0.6, 0.25, 0.76])), M.HG, 1) for i in range(3)],   # 무릎 끌어안고 뺨을 무릎에 대고 옆으로 기댐
}
for name, ps in CANDS.items():
    M.KEYS[name] = [(p, b, cv, BL(i), sf) for i, (p, b, cv, sf) in enumerate(ps)]
    E.S(name, [p[0] for p in ps], [M.bd(p[1], BL(i)) for i, p in enumerate(ps)], [0, 1, 3], [0, 1, 0], 40,
        [M.cvjs(i, p[2]) for i, p in enumerate(ps)] + ["window.__SITF=%s;" % json.dumps([p[3] for p in ps])])
M.KN = list(M.KEYS)
NAMES = ['cA', 'cB', 'cC', 'doze']
CAMS = [117, 116, 118, 119, 0, 8, 15, 98]
if __name__ == '__main__':
    MH, out = sys.argv[1], sys.argv[2]; pk = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
    fr, idx = [], []
    for k, n in enumerate(NAMES):
        for c in CAMS:
            if pk is None or pk[str(k)] == c:
                cc, tg, fv = MS.WV[c]
                js = "(()=>{BLEND(%s);" % json.dumps([[n, n, 0, 0]] * 3) + ("EXPOCLR();EXPO();" if M.expo else '')
                fr.append(js + M.wide(cc, tg, fv) + "})()"); idx.append([k, c])
    json.dump(idx, open(out + '.idx.json', 'w')); print(*M.build(MH, out, fr))
