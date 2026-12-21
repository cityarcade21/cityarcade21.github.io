# Room1009 가슴 모션 '옷 끌어올리기'용 옷 밑 몸 만들기 (2026-12-18 페이블36, 사용자 "베스 롱티·미도리 목폴라에도 넣기")
# 한 벌 모델(chars/<인물>/<옷>_game.json)은 옷에 덮인 몸 면이 잘려 있어 옷을 끌어올리면 속이 비어 보인다(케이는 K.bodyFull이 숨긴 면을 되살림).
# 그래서 옷 밑 몸만 따로 파일로 만들어 Room1009만 불러 쓴다(다른 게임이 읽는 _game.json은 그대로). 끌어올린 동안에만 보임.
#   python3 tools/room1009/make_under.py   → chars/midori/turtleneck_under.json (베스 롱티판은 2026-12-18 사용자 요청으로 뺌: 이 파일의 예전 판은 커밋 fe0f131)
# - 베스: 게임 몸이 온몸 5,600면이라 촘촘한 살 채움(chars/bess/outfits/mh140.json의 skin, 댄스 옷과 같은 몸)을 씀. 다리·발은 낮은 면 몸을 숨기고(hide) 촘촘한 살로 바꿔 그림(always = 늘 그릴 면 수).
#   팔은 게임 몸 그대로 둠(이음매는 소매 속).
# - 미도리: 게임 몸 점은 다 있고 면만 빠져 있으므로 chars/midori/midori_game.json(같은 점, 모든 면)에서 빠진 면을 가져옴.
# 파일: {always, hide:[시작,개수…], meshes:[{name:'under', pos, uv, n, idx, skinIndex, skinWeight, src(미도리만: 게임 몸 점 번호)}]}  면은 높이(가운데 y) 순서.
# 몸(키·가슴·허리 등)을 바꾸면 다시 돌릴 것. apex = 가슴 가장 앞 점 높이 → room1009/index.html COPN1의 DH를 더해 끌어올릴 밑단 높이로 씀(몸이 바뀌어도 따라감).
import json, numpy as np
R = lambda a, k=4: [round(float(x), k) for x in a]
ARM = ('upperarm', 'lowerarm', 'lowertwist', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
LEG = ('thigh', 'calf', 'foot', 'ball')

def arrs(m):
    return (np.array(m['pos'], float).reshape(-1, 3), np.array(m['uv'], float).reshape(-1, 2), np.array(m['idx']).reshape(-1, 3),
            np.array(m['skinIndex']).reshape(-1, 4), np.array(m['skinWeight'], float).reshape(-1, 4))

def gw(I, W, F, bn, names):   # 면마다 그 뼈 무리의 무게(세 점 평균)
    sel = np.array([n.startswith(names) for n in bn])
    return (W * sel[I]).sum(1)[F].mean(1)

def normals(P, F):   # 같은 자리 점(이음매)을 묶어 계산 → 이음매에 줄이 안 생김
    _, inv = np.unique(np.round(P, 4), axis=0, return_inverse=True); inv = inv.ravel()
    fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]]); N = np.zeros((inv.max() + 1, 3))
    for k in range(3): np.add.at(N, inv[F[:, k]], fn)
    N = N[inv]; return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9)

def pack(P, UV, N, F, I, W, order, src=False):   # src: 게임 몸의 점 번호(뼈 무게를 화면에서 몸과 똑같이 맞추는 데 씀 — Room1009는 몸 무게를 불러온 뒤 고르게 손봄)
    F = F[order]; used = np.unique(F); re = -np.ones(len(P), int); re[used] = np.arange(len(used))
    return {**({'src': used.tolist()} if src else {}), 'name': 'under', 'tex': 'body.jpg', 'order': 0, 'pos': [R(p) for p in P[used]], 'uv': [R(u) for u in UV[used]], 'n': R(N[used].ravel(), 3),
            'idx': re[F].ravel().tolist(), 'skinIndex': I[used].ravel().tolist(), 'skinWeight': R(W[used].ravel())}

def apex(P):   # 가슴 가장 앞 점 높이(목 아래 ~ 골반 위, 몸통 너비 안)
    t = (np.abs(P[:, 0]) < 1.6) & (P[:, 1] > P[:, 1].max() * .3) & (P[:, 1] < P[:, 1].max() * .68); return float(P[np.argmax(np.where(t, P[:, 2], -9)), 1])

def save(path, d):
    d['apex'] = round(d['apex'], 3); print('가슴 높이', d['apex'], end=' ')
    json.dump(d, open(path, 'w'), separators=(',', ':')); m = d['meshes'][0]
    print(path, len(m['pos']), '점', len(m['idx']) // 3, '면', '늘 그림', d['always'], '숨김 범위', len(d['hide']) // 2)

# ── 미도리 목폴라
A = json.load(open('chars/midori/midori_game.json')); B = json.load(open('chars/midori/turtleneck_game.json')); bn = [b['name'] for b in B['bones']]
P, UV, Fb, I, W = arrs(next(m for m in B['meshes'] if m['name'] == 'body')); Fa = arrs(next(m for m in A['meshes'] if m['name'] == 'body'))[2]
N = normals(P, Fa); have = {tuple(f) for f in Fb.tolist()}; miss = np.array([tuple(f) not in have for f in Fa.tolist()])
cy = P[Fa][:, :, 1].mean(1); tn = next(m for m in B['meshes'] if m['name'] == 'turtleneck'); tv = np.array(tn['uv'], float).reshape(-1, 2)[:, 1] < .31
AP = apex(P); YLO, YHI = .3, AP + 1.1          # 허벅지(엉덩이 내밀기에서 청바지를 엉덩이 밑까지 내림, 2026-12-21 룸1009호15) ~ 끌어올린 밑단 조금 위
keep = miss & (gw(I, W, Fa, bn, ARM) < .5) & (cy > YLO) & (cy < YHI)
order = np.where(keep)[0][np.argsort(cy[keep])]
save('chars/midori/turtleneck_under.json', {'apex': AP, 'always': 0, 'hide': [], 'meshes': [pack(P, UV, N, Fa, I, W, order, True)]})

# ── 베스 정장 치마(2026-12-18 룸1009옷끌어올리기2, 엉덩이 내밀기에서 치마 걷어 올리기): 롱티판과 같은 방법(촘촘한 살 mh140 skin, 다리는 낮은 면 몸을 숨기고 바꿔 그림)
G = json.load(open('chars/bess/suit_game.json')); bn = [b['name'] for b in G['bones']]
S = json.load(open('chars/bess/outfits/mh140.json')); sk = next(m for m in S['meshes'] if m['name'] == 'skin')
P, UV, F, I, W = arrs(sk); N = normals(P, F); cy = P[F][:, :, 1].mean(1)
bP, _, bF, bI, bW = arrs(next(m for m in G['meshes'] if m['name'] == 'body'))
hid = np.zeros(len(bF), bool); h = S['hide']
for i in range(0, len(h), 2): hid[h[i]:h[i] + h[i + 1]] = True
hid = hid[:len(bF)] & (gw(bI, bW, bF, bn, LEG) > .5); ytop = bP[bF[hid]][:, :, 1].max() if hid.any() else -9
keep = (gw(I, W, F, bn, ARM) < .5) & (cy < 3.5)            # 재킷 뒷자락을 올리는 높이까지
alw = keep & (gw(I, W, F, bn, LEG) > .5) & (cy < ytop)
order = np.concatenate([np.where(alw)[0][np.argsort(cy[alw])], np.where(keep & ~alw)[0][np.argsort(cy[keep & ~alw])]])
hide = []; i = 0
while i < len(hid):
    if hid[i]:
        j = i
        while j < len(hid) and hid[j]: j += 1
        hide += [i, j - i]; i = j
    else: i += 1
save('chars/bess/suit_under.json', {'apex': apex(P), 'always': int(alw.sum()), 'hide': hide, 'meshes': [pack(P, UV, N, F, I, W, order)]})

# ── 미도리 승무원 치마·정장 치마(2026-12-18 룸1009옷끌어올리기2, 치마 걷어 올리기): 목폴라와 같은 방법(게임 몸에서 빠진 면, src = 몸 점 번호)
for fn in ('kal', 'suit'):
    B = json.load(open('chars/midori/%s_game.json' % fn)); bn = [b['name'] for b in B['bones']]
    P, UV, Fb, I, W = arrs(next(m for m in B['meshes'] if m['name'] == 'body'))
    N = normals(P, Fa); have = {tuple(f) for f in Fb.tolist()}; miss = np.array([tuple(f) not in have for f in Fa.tolist()])
    cy = P[Fa][:, :, 1].mean(1); keep = miss & (gw(I, W, Fa, bn, ARM) < .5) & (cy < (apex(P) + 1.1 if fn == 'kal' else 3.6))   # kal은 가슴 끌어올리기(2026-12-20 룸1009호18)에도 써서 가슴 위까지
    save('chars/midori/%s_under.json' % fn, {'apex': apex(P), 'always': 0, 'hide': [], 'meshes': [pack(P, UV, N, Fa, I, W, np.where(keep)[0][np.argsort(cy[keep])], src=True)]})

# ── 미도리 브라수트·제복(2026-12-19 룸1009호15, 가슴 모션에서 재킷과 브라까지 벌림, 엉덩이 내밀기에서 바지 내림): 몸통·다리에서 빠진 면
for fn in ('brasuit', 'officer'):
  B = json.load(open('chars/midori/%s_game.json' % fn)); bn = [b['name'] for b in B['bones']]
  P, UV, Fb, I, W = arrs(next(m for m in B['meshes'] if m['name'] == 'body'))
  N = normals(P, Fa); have = {tuple(f) for f in Fb.tolist()}; miss = np.array([tuple(f) not in have for f in Fa.tolist()])
  cy = P[Fa][:, :, 1].mean(1); keep = miss & (gw(I, W, Fa, bn, ARM) < .5)
  save('chars/midori/%s_under.json' % fn, {'apex': apex(P), 'always': 0, 'hide': [], 'meshes': [pack(P, UV, N, Fa, I, W, np.where(keep)[0][np.argsort(cy[keep])], src=True)]})

# ── 베스 롱티(2026-12-21 룸1009호15, 엉덩이 내밀기에서 뒷자락 걷어 올리기): 정장 치마와 같은 방법
G = json.load(open('chars/bess/longtee_game.json')); bn = [b['name'] for b in G['bones']]
P, UV, F, I, W = arrs(sk); N = normals(P, F); cy = P[F][:, :, 1].mean(1)
bP, _, bF, bI, bW = arrs(next(m for m in G['meshes'] if m['name'] == 'body'))
hid = np.zeros(len(bF), bool); h = S['hide']
for i in range(0, len(h), 2): hid[h[i]:h[i] + h[i + 1]] = True
hid = hid[:len(bF)] & (gw(bI, bW, bF, bn, LEG) > .5); ytop = bP[bF[hid]][:, :, 1].max() if hid.any() else -9
keep = (gw(I, W, F, bn, ARM) < .5) & (cy < 3.5)
alw = keep & (gw(I, W, F, bn, LEG) > .5) & (cy < ytop)
order = np.concatenate([np.where(alw)[0][np.argsort(cy[alw])], np.where(keep & ~alw)[0][np.argsort(cy[keep & ~alw])]])
hide = []; i = 0
while i < len(hid):
    if hid[i]:
        j = i
        while j < len(hid) and hid[j]: j += 1
        hide += [i, j - i]; i = j
    else: i += 1
save('chars/bess/longtee_under.json', {'apex': apex(P), 'always': int(alw.sum()), 'hide': hide, 'meshes': [pack(P, UV, N, F, I, W, order)]})
