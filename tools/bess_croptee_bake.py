# 베스 크롭티+스키니진 한 벌 모델 굽기 (2026-12-18 페이블36, 사용자 "베스는 원피스 말고 상의만 있는 걸로", "D 크롭티는 흰색 하의는 베이지색")
# 만드는 순서(저장소 뿌리에서, pip install scipy):
#  ① 케이 몸에 옷: cd tools/characters/makehuman/outfits && NAME=croptee KC=96 CREW=1 NECK=6.1 FDROP=0.55 CW=2.0 CPOW=0.5 NK=crop TOPHEM=2.75 SLEND=0.5 SKINNY=1 POFF=0.03 LOOSE=0 WAIST=2.6 PUSH=0 FOLLOW=1
#     python3 knitwide.py ../../../../room1009/outfits/base.json <스크래치>/croptee.json  /  그림 ZIP=0 python3 tex_knitwide.py <스크래치>/croptee_bess.jpg '#f3f1ec' '#cfb994'
#  ② 베스 몸으로: 옷을 room1009/outfits/croptee.json, 그림을 chars/kay/outfits/croptee_01.jpg에 잠깐 두고 ROOM=1 python3 tools/fit_other.py bess croptee → chars/bess/outfits/r_croptee.json (잠깐 둔 두 파일은 지움. 끝의 KeyError는 목록 단계라 무시)
#  ③ python3 tools/bess_croptee_bake.py → chars/bess/croptee_game.json(한 벌 모델) + croptee.jpg + croptee_under.json(가슴 모션 끌어올리기용 윗옷 밑 몸)
# 몸 = 롱티 모델의 머리·손·발 + 촘촘한 살(mh140.json skin의 점 전부, 면은 옷에 안 덮인 것만). 구두는 롱티의 살색 하이힐.
# under: 윗옷에 덮여 빠진 살 면(밑단 조금 아래 ~ 가슴 위), src = 한 벌 모델 몸 점 번호(뼈 무게를 화면 몸과 맞춤, make_under.py와 같은 형식)
import json, shutil, numpy as np
D = 'chars/bess/'; G = json.load(open(D + 'longtee_game.json')); O = json.load(open(D + 'outfits/r_croptee.json')); S = json.load(open(D + 'outfits/mh140.json'))
bn = [b['name'] for b in G['bones']]; R = lambda a, k=4: [round(float(x), k) for x in a]
A = lambda m: (np.array(m['pos'], float).reshape(-1, 3), np.array(m['uv'], float).reshape(-1, 2), np.array(m['idx']).reshape(-1, 3))
body = next(m for m in G['meshes'] if m['name'] == 'body'); bP, bU, bF = A(body); nb = len(bP)
full = next(m for m in S['meshes'] if m['name'] == 'skin'); fP, fU, fF = A(full)
vis = next(m for m in O['meshes'] if m['name'] == 'skin'); vP, vU, vF = A(vis)
# fit_other가 새로 옮긴 살(vis)은 표준화 전 몸통 모양이라 지금 베스 몸(mh140 skin: BUST36·SHOULDER·WAIST·BODYFIT이 들어감)과 최대 1.5cm 다름. 두 살은 점 구성·그림 자리(uv)가 같으므로
# uv로 짝을 찾고(같은 uv가 여럿이면 가까운 점), 그 차이만큼 옷 점도 가까운 살 점 8개의 평균 이동량으로 옮김
from scipy.spatial import cKDTree
from collections import defaultdict
um = defaultdict(list)
for i, u in enumerate(np.round(fU, 5)): um[tuple(u)].append(i)
mp = np.array([min(um[tuple(u)], key=lambda j: np.sum((fP[j] - p) ** 2)) if tuple(u) in um else -1 for p, u in zip(vP, np.round(vU, 5))]); assert (mp >= 0).all(), ('살 점이 mh140과 다름', int((mp < 0).sum()))
DV = fP[mp] - vP; kt = cKDTree(vP)
def follow(P):
    d, i = kt.query(P, k=8); w = 1 / (d + .02) ** 2; w /= w.sum(1, keepdims=True); return P + (DV[i] * w[:, :, None]).sum(1)
visF = mp[vF]; fs = {tuple(sorted(f)) for f in visF.tolist()}; hidden = np.array([tuple(sorted(f)) not in fs for f in fF.tolist()])
hd = np.zeros(len(bF), bool); h = O['hide']
for i in range(0, len(h), 2): hd[h[i]:h[i] + h[i + 1]] = True
_, inv = np.unique(np.round(fP, 4), axis=0, return_inverse=True); inv = inv.ravel(); fn = np.cross(fP[fF[:, 1]] - fP[fF[:, 0]], fP[fF[:, 2]] - fP[fF[:, 0]]); N = np.zeros((inv.max() + 1, 3))
for k in range(3): np.add.at(N, inv[fF[:, k]], fn)
N = N[inv]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
nest = lambda a: a if a and isinstance(a[0], list) else [list(x) for x in np.array(a).reshape(-1, 3 if len(a) % 3 == 0 and a is not None else 2).tolist()]
B = dict(body); B['pos'] = [list(p) for p in body['pos']] + [R(p) for p in fP]; B['uv'] = [list(u) for u in body['uv']] + [R(u) for u in fU]
B['n'] = list(body['n']) + R(N.ravel(), 3); B['idx'] = bF[~hd].ravel().tolist() + (visF + nb).ravel().tolist()
B['skinIndex'] = list(body['skinIndex']) + list(full['skinIndex']); B['skinWeight'] = list(body['skinWeight']) + list(full['skinWeight'])
ct = dict(next(m for m in O['meshes'] if m['name'] == 'croptee')); ct['tex'] = 'croptee.jpg'; ct['pos'] = [R(p) for p in follow(np.array(ct['pos'], float).reshape(-1, 3))]; print('옷 옮긴 양 최대', round(float(np.abs(DV).max()), 3))
J = {k: v for k, v in G.items() if k != 'meshes'}
J['meshes'] = [B] + [m for m in G['meshes'] if m['name'] in ('eyes', 'brows', 'lashes', 'hair', 'tiara')] + [ct] + [m for m in G['meshes'] if m['name'] == 'heels']
json.dump(J, open(D + 'croptee_game.json', 'w'), separators=(',', ':')); shutil.copy(D + 'outfits/croptee_01.jpg', D + 'croptee.jpg')
print('croptee_game.json 몸 점', len(B['pos']), '면', len(B['idx']) // 3, '옷', len(ct['pos']), [m['name'] for m in J['meshes']])
# 윗옷 밑 몸
I = np.array(full['skinIndex']).reshape(-1, 4); W = np.array(full['skinWeight'], float).reshape(-1, 4)
arm = np.array([n.startswith(('upperarm', 'lowerarm', 'lowertwist', 'hand')) for n in bn]); aw = (W * arm[I]).sum(1)[fF].mean(1)
t = (np.abs(fP[:, 0]) < 1.6) & (fP[:, 1] > fP[:, 1].max() * .3) & (fP[:, 1] < fP[:, 1].max() * .68); AP = float(fP[np.argmax(np.where(t, fP[:, 2], -9)), 1])
cP = np.array(ct['pos'], float).reshape(-1, 3); cV = np.array(ct['uv'], float).reshape(-1, 2)[:, 1] < .31; hem = cP[cV, 1].min(); cy = fP[fF][:, :, 1].mean(1)
keep = hidden & (aw < .5) & (cy > hem - .3) & (cy < AP + 1.1); order = np.where(keep)[0][np.argsort(cy[keep])]; F = fF[order]; used = np.unique(F); re = -np.ones(len(fP), int); re[used] = np.arange(len(used))
U = {'apex': round(AP, 3), 'always': 0, 'hide': [], 'meshes': [{'src': (used + nb).tolist(), 'name': 'under', 'tex': 'body.jpg', 'order': 0, 'pos': [R(p) for p in fP[used]], 'uv': [R(u) for u in fU[used]],
     'n': R(N[used].ravel(), 3), 'idx': re[F].ravel().tolist(), 'skinIndex': I[used].ravel().tolist(), 'skinWeight': R(W[used].ravel())}]}
json.dump(U, open(D + 'croptee_under.json', 'w'), separators=(',', ':')); print('croptee_under.json 가슴 높이', U['apex'], '밑단', round(float(hem), 2), len(used), '점', len(F), '면')
