#!/usr/bin/env python3
"""유진 게임 모델(2026-12-18 유진4): 맨몸 모델(make_final.sh <재료> <출력> N) + 옷(garment 도구 출력) → 한 벌 모델.
python3 -I tools/eugene_game.py <맨몸 eugene.json> <옷.json> <저장.json>
옷의 hide(몸 삼각형 [시작,개수]…)로 옷 밑 몸 면을 숨기고 옷 조각을 붙인다. 그림 파일은 저장 폴더에 따로 둔다.
옷(사용자 선택 2026-12-18, 새로 만든 첫 시안 B·C 그대로): 
  eugene_game.json = 끈 없는 짧은 칵테일 드레스: outfits/cocktail.py <맨몸> <옷> + tex_cocktail.py cocktail_01.jpg '#f2e6d8'
  cardi_game.json = 앞 열린 긴 니트 카디건(한쪽 어깨 흘러내림, 안은 맨몸): outfits/cardi.py + tex_knit.py cardi_01.jpg '#efe6d6'
"""
import json, sys
B, O, D = sys.argv[1:4]
M = json.load(open(B)); G = json.load(open(O))
b = next(m for m in M['meshes'] if m['name'] == 'body'); nf = len(b['idx']) // 3; kill = bytearray(nf)
h = G.get('hide', [])
for i in range(0, len(h), 2):
    for j in range(h[i + 1]): kill[h[i] + j] = 1
# 숨긴 허벅지 면 다시 그리기(2026-12-18 페이블, 댄스 드레스 밑단 톱니의 진짜 원인): 춤출 때 밑단이 들리면 숨긴 몸 면의 들쭉날쭉한 경계가
# 밑단 아래로 드러나 배경이 톱니로 비쳤음(치마 무게 탓 아님). dance.js의 SK 처리(촘촘한 몸 .3)와 같은 식을 파일에 미리 넣음:
#   밑단+0.3 허벅지 길이(짧은 옷은 엉덩이 관절-0.4 허벅지 중 높은 쪽) 아래에서 세 점 모두 허벅지·종아리 몫 > THK 인 면은 그림,
#   그 띠에서 다리 사이(|x|<.6)에 혼자 남는 사타구니 면(몫 <= THK)은 숨김. 켜려면 THK=.3(드레스)
import os
THK = float(os.environ.get('THK', 9))   # 기본 꺼짐(카디건은 그대로). 드레스는 THK=.3
bn = [x['name'] for x in M['bones']]; leg = [bn.index(n) for n in ('thigh_l', 'thigh_r', 'calf_l', 'calf_r')]
P = b['pos'] if isinstance(b['pos'][0], list) else [b['pos'][i:i + 3] for i in range(0, len(b['pos']), 3)]
SI, SW, I = b['skinIndex'], b['skinWeight'], b['idx']
lw = lambda v: sum(SW[4 * v + j] for j in range(4) if SI[4 * v + j] in leg)
hy = M['bones'][leg[0]]['head'][1]; lk = hy - M['bones'][leg[2]]['head'][1]; hem = 9e9
for g in G['meshes']:
    Q = g['pos'] if isinstance(g['pos'][0], list) else [g['pos'][i:i + 3] for i in range(0, len(g['pos']), 3)]
    for q in Q:
        if hy - lk * 1.05 < q[1] < hem: hem = q[1]
yk = max(hy - .4 * lk, hem + .3 * lk); back = 0
if h and hem < hy and THK < 1:
    for f in range(nf):
        a, c, d = I[3 * f:3 * f + 3]
        if kill[f] and P[a][1] < yk and min(lw(a), lw(c), lw(d)) > THK: kill[f] = 0; back += 1
    for f in range(nf):
        a, c, d = I[3 * f:3 * f + 3]
        if not kill[f] and max(P[a][1], P[c][1], P[d][1]) < yk and min(P[a][1], P[c][1], P[d][1]) > hem - .25 * lk \
                and max(abs(P[a][0]), abs(P[c][0]), abs(P[d][0])) < .6 and min(lw(a), lw(c), lw(d)) <= THK: kill[f] = 1
    print('다시 그린 허벅지 면', back, '밑단 y', round(hem, 3), '기준 y', round(yk, 3))
b['idx'] = [b['idx'][3 * f + k] for f in range(nf) if not kill[f] for k in range(3)]
M['meshes'] += G['meshes']; M['EUGENE'] = G.get('shape', '')
json.dump(M, open(D, 'w'), separators=(',', ':'))
print(D, '숨긴 몸 면', sum(kill), '/', nf)

# 치마 통 무게(2026-12-18 유진4, 댄스 드레스 밑단 톱니): dance.js tubeSkirt와 같은 계산을 모델 파일에 미리 넣음(모든 게임에 같게).
# 옷 조각에 TUBE=[높이 몫, 앞 z, 뒤 골반 몫]을 주면 허벅지 몫을 좌우 반반으로, 아래 앞쪽은 골반 몫을 허벅지로.
def tube(M, m, PC, FR, BK=0.0):
    bn = [b['name'] for b in M['bones']]; pv, tl, tr = bn.index('pelvis'), bn.index('thigh_l'), bn.index('thigh_r')
    sm = lambda x: 0 if x <= 0 else 1 if x >= 1 else x * x * (3 - 2 * x)
    P = m['pos']; P = P if isinstance(P[0], list) else [P[i:i + 3] for i in range(0, len(P), 3)]
    y0 = min(p[1] for p in P); y1 = max(p[1] for p in P); SI, SW = m['skinIndex'], m['skinWeight']
    for v, p in enumerate(P):
        a = th = 0; ot = []
        for j in range(4):
            b, w = SI[4 * v + j], SW[4 * v + j]
            if b == pv: a += w
            elif b in (tl, tr): th += w
            elif w > 0: ot.append([b, w])
        if a + th <= 0: continue
        lo = 1 - sm((p[1] - (y0 + (y1 - y0) * PC)) / ((y1 - y0) * .3)); mv = a * lo * sm((p[2] - FR) / .6); a -= mv; th += mv
        bk = BK * (a + th) * lo * (1 - sm((p[2] - FR) / .6))
        if a < bk: th -= bk - a; a = bk
        o = sorted([[pv, a], [tl, th / 2], [tr, th / 2]] + ot, key=lambda e: -e[1])[:4]; t = sum(e[1] for e in o)
        for j in range(4):
            SI[4 * v + j] = o[j][0] if j < len(o) else 0; SW[4 * v + j] = o[j][1] / t if j < len(o) else 0
import os
if os.environ.get('TUBE'):
    a = [float(x) for x in os.environ['TUBE'].split(',')]
    for m in G['meshes']: tube(M, m, *a)
    json.dump(M, open(D, 'w'), separators=(',', ':')); print('치마 통 무게', a)
