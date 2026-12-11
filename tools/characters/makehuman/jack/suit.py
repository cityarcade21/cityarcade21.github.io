# 잭 옷 ① 흰 셔츠 + 검은 슬랙스 + 벨트 (2026-12-10, "잭 의상" 세션). 지금 게임 옷을 케이 옷 방식(기본 몸 + 옷 파일)으로 다시 만든다.
# 남의 옷 파일을 쓰지 않고 몸 단면을 재서 직접 짠다(../outfits/garment.py).
# 잭 몸을 케이 크기·위치로 잠깐 옮겨(골반·목 높이 맞춤) 케이 옷 도구의 높이 숫자를 그대로 쓰고, 다 짠 옷은 다시 잭 크기로 되돌린다.
# python3 suit.py <잭 기본몸 game json> <출력 옷 json>
# 메시 3개: shirt(흰 셔츠, 넣어 입음, 윗단추 하나 풂, 긴 소매) · pants(검은 슬랙스) · belt(검은 가죽 + 은색 버클)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outfits'))
from garment import (Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve,
                     near_weights, combine, shoulder_section, skirt_weights)

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
TV = os.environ.get('V', '01')   # 기본 그림 번호(색은 list.json에서 바꿈)
M = json.load(open(SRC))
# 잭 → 케이 좌표: 골반(2.48→1.18)과 목(8.07→6.16)을 맞춘다
bn = {b['name']: b for b in M['bones']}
PJ, NJ = bn['pelvis']['head'][1], bn['neck_01']['head'][1]; PK, NK = 1.18, 6.16
S_ = (NJ - PJ) / (NK - PK)
fw = lambda P: (np.asarray(P, float) - [0, PJ, 0]) / S_ + [0, PK, 0]
bw = lambda P: (np.asarray(P, float) - [0, PK, 0]) * S_ + [0, PJ, 0]
body = next(m for m in M['meshes'] if m['name'] == 'body')
body['pos'] = fw(np.array(body['pos']).reshape(-1, 3)).tolist()
HAIRP = np.vstack([fw(np.array(m['pos']).reshape(-1, 3)) for m in M['meshes'] if m['name'] == 'hair'])   # 모자 크기 재기
for b in M['bones']:
    for k in ('head', 'tail'):
        if k in b: b[k] = fw(b[k]).tolist()
B = Body(M)
trunk = ~B.isarm & ~B.ishead

NECK = E('NECK', 6.25); YV = E('YV', 5.55); VK = E('VK', 0.5)          # 목 높이, 윗단추 하나 푼 작은 V 바닥
WAIST = E('WAIST', 1.66); BW = E('BW', 0.30)                            # 벨트 윗선(앞), 벨트 폭 (원래 옷: 앞 30.2cm → 케이 좌표 1.66)
HEM = WAIST - E('TUCKD', 0.35)                                           # 셔츠 끝단: 바지 속에 넣음
LONG = E('LONG', 0)   # 2026-12-10 잭의상3: 0이 아니면 웃옷을 이 높이까지 내린 긴 옷(도포·튜닉), 바지 밖으로. 무릎 -3.1
if LONG: HEM = LONG
OFF = E('OFF', 0.07); ANKLE = E('ANKLE', -6.85); POFF = E('POFF', 0.06)

# ---- 셔츠 몸판
ytop = lambda p: min(NECK, YV + np.sin(min(p, np.pi / 2)) * 1.0 / VK) if p < np.pi / 2 else NECK
T = torso_tube(B, ytop, HEM, OFF, FLARE=E('RFLARE', 0.3) if LONG else 0.0, C=int(E('TC', 48)), R=int(E('TR', 44 if LONG else 30)), top=NECK + 0.1, hem_ease=E('HEASE', 0.15) if LONG else 0.0, hang_from=E('HANG', 1.5) if LONG else None,
               sec=shoulder_section(B, E('XSH', 1.75)), top_smooth=(4.9, 40))
X = T['X']; R_, C_ = X.shape[:2]; th, phi = T['th'], T['phi']
U = np.tile(np.arange(C_) / C_, (R_, 1)); V = 0.02 + 0.76 * T['s'][:, None] * np.ones((1, C_))
p0, u0, f0 = grid_mesh(X, U, V)
parts = [(p0, u0, f0, np.ones(len(p0)))]
# 깃(shirt.py와 같은 방식): 목 뒤로 돌아가는 서는 띠 + 바깥으로 접혀 내려온 깃, 앞 끝은 뾰족하게
cs = [c for c in list(range(C_ // 2 + 4, C_)) + list(range(0, C_ // 2 - 3)) if phi[c] > 0.3]
top = X[0, cs]; rad = np.stack([np.sin(th[cs]), np.zeros(len(cs)), np.cos(th[cs])], 1)
front = np.exp(-(phi[cs] / 0.8) ** 2)
r1 = top + rad * 0.03 + [0, E('CH', 0.11), 0]                  # 서는 깃 높이(2026-12-10 낮춤: 0.15는 너무 섬)
r2 = top + rad * (0.10 + 0.1 * front[:, None]) - np.array([0, 1, 0]) * (0.24 + 0.30 * front)[:, None]
Xc = np.stack([top, r1, r2]); n = len(cs)
for _ in range(int(E("CSM", 6))): Xc[:, 1:-1] = 0.25 * Xc[:, :-2] + 0.5 * Xc[:, 1:-1] + 0.25 * Xc[:, 2:]
pc, uc, fc = grid_mesh(Xc, np.tile(np.linspace(0, 1, n), (3, 1)), np.tile(np.array([0.985, 0.99, 0.995])[:, None], (1, n)), closed_u=False)
sh_ = np.full((3, n), 0.94); sh_[2] = E('CEDGE', 0.72); sh_[0] = 0.85   # 흰 깃이 몸판에 묻히지 않게 끝선을 어둡게
if os.environ.get('NOCOL') != '1': parts.append((pc, uc, fc, sh_.ravel()))   # 2026-12-10 잭의상3: NOCOL=1 깃 없음(축구 유니폼 둥근 목)
# 긴 소매: 손목까지, 끝 커프스는 조금 두툼하게. SLW: 소매 끝으로 갈수록 넓게(도포, 2026-12-10 잭의상3)
SL1 = E('SL1', 1.95)
off = lambda t: E('SLO', 0.09) + 0.03 * t + E('SLW', 0) * np.clip(t / max(SL1, 0.1), 0, 1) ** 1.5 +  0.035 * np.clip((t - (SL1 - 0.22)) / 0.04, 0, 1) - 0.03 * np.clip((t - 1.55) / 0.2, 0, 1) - E('SHTUCK', 0.2) * np.clip((0.12 - t) / 0.25, 0, 1)   # 소매 머리는 조여서 몸판 어깨 속으로 넣는다
arm_in = np.zeros(len(B.P), bool)
for sd in ('l', 'r'):
    Xs, ts, ins = sleeve(B, sd, E('SL0', -0.15), SL1, off, CS=int(E('SCS', 18)), RS=int(E('SRS', 24))); arm_in |= ins
    RS, CS = Xs.shape[:2]
    p, u, f = grid_mesh(Xs, np.tile(np.arange(CS) / CS, (RS, 1)), np.tile(np.linspace(0.80, 0.98, RS)[:, None], (1, CS)))
    cl = np.ones((RS, CS + 1)); cl[ts > SL1 - 0.2] = 0.93
    parts.append((p, u, f, cl.ravel()))
spos, suv, sF, scol, spans = combine(parts)
nt = spans[0][1]; sl = np.zeros(len(spos), bool); sl[spans[-2][0]:] = True
SW = near_weights(B, spos, trunk)
SW[sl] = near_weights(B, spos[sl], B.isarm | (B.bonew(('clavicle',)) > 0.3), k=6)
shm = (np.abs(spos[:, 0]) > 1.0) & (spos[:, 1] > 4.5) & ~sl
SW[shm] = near_weights(B, spos[shm], np.ones(len(B.P), bool))
# 2026-12-10(어려운 일 13): 잭은 팔을 옆으로 든 자세로 만들어져 팔을 많이 내린다. 소매 머리가 위팔 뼈에 통째로 묶이면 어깨 위로 계단처럼 튀어나온다
# → 몸판은 팔 뼈를 따르지 않고(쇄골·등뼈만), 소매는 어깨(t=GA0)에서 몸판과 같이 있다가 위팔 가운데(t=GA1)까지 서서히 팔 뼈로 넘어간다(케이 어깨처럼 둥글게 접힘)
armb = np.array([any(n.startswith(p_) for p_ in ('upperarm', 'lowerarm', 'uppertwist', 'lowertwist', 'hand')) for n in B.bn])
def noarm(W):
    W = W.copy(); W[:, armb] = 0; return W / (W.sum(1)[:, None] + 1e-9)
TW = noarm(near_weights(B, spos, trunk | (B.bonew(('clavicle',)) > 0.3), k=6))
SW[~sl] = noarm(SW[~sl])
if LONG: SW[:nt] = skirt_weights(B, spos[:nt], SW[:nt])   # 긴 옷자락: 다리 사이에서 갈라지지 않게
GA0, GA1 = E('GA0', 0.0), E('GA1', 0.12)   # 2026-12-10 잭의상2: 0.05·0.6은 달릴 때 등·어깨가 혹처럼 부풂 → 어깨에서 바로 팔 뼈로
for k in (1, 2):
    a_, b_ = spans[-3 + k][0], spans[-3 + k][1]; n_ = b_ - a_; RS_ = len(ts); tv = np.repeat(ts, n_ // RS_)
    g = np.clip((tv - GA0) / (GA1 - GA0), 0, 1); g = g * g * (3 - 2 * g)
    SW[a_:b_] = g[:, None] * SW[a_:b_] + (1 - g[:, None]) * TW[a_:b_]

# ---- 슬랙스: 다리마다 허리부터 구두 위까지 곧은 통(knitwide.py 바지에서 넓히기를 줄임)
CL = int(E('PCL', 22))
ang = 2 * np.pi * np.arange(CL) / CL
def legs(YT, YB, POFF, LOOSE, TUCK, RL, FLARE=0.0):
  leg_in = np.zeros(len(B.P), bool); lparts = []
  for side in (1, -1):
      ys = np.linspace(YT, YB, RL)   # 바지 허리 끝은 벨트 속에(들쭉날쭉한 끝이 벨트 위로 안 보이게)
      cen = []; rr = []
      for y in ys:
          q = B.section(y); q = q[q[:, 0] * side > -0.02]
          if len(q) < 8: q = qprev                               # 구두 속(몸이 지워진 곳)은 바로 위 단면을 그대로
          qprev = q
          ov = 0.14 * np.clip((y + 0.2) / 0.8, 0, 1)
          if y > -0.2: q = np.vstack([q, [[-side * ov, q[:, 1].min()], [-side * ov, q[:, 1].max()]]])
          c = np.array([np.median(q[:, 0]) if y < 0.6 else side * 0.6, np.median(q[:, 1])])
          cen.append(c); rr.append(hull_radius(q, c, ang))
      cen = np.array(cen); rr = np.array(rr)
      for k in range(4): cen = np.vstack([cen[:1], 0.5 * cen[1:-1] + 0.25 * (cen[2:] + cen[:-2]), cen[-1:]])
      rr = np.maximum(smooth_rows(rr.copy(), 2), rr)
      for _ in range(6):
          S = rr.copy(); S[1:-1] = 0.5 * rr[1:-1] + 0.25 * (rr[2:] + rr[:-2]); rr = np.maximum(S, rr)
      kn = int(np.searchsorted(-ys, 0.3))                       # 허벅지 아래로는 곧게 떨어지는 통(종아리에 붙지 않음)
      for i in range(kn + 1, RL):
          rr[i] = np.maximum(rr[i], rr[i - 1] * E('TAPER', 0.985)); rr[i] = 0.5 * rr[i] + 0.5 * rr[i].mean()
      Xl = np.zeros((RL, CL, 3))
      for i, y in enumerate(ys):
          r = rr[i] + POFF + LOOSE * np.clip((0.6 - y) / 2.0, 0, 1) + TUCK * np.clip((y - HEM + 0.3) / 0.3, 0, 1) + FLARE * np.clip((YT - y) / (YT - YB + 1e-9), 0, 1) ** 2   # 셔츠 끝을 덮게
          Xl[i, :, 0] = cen[i, 0] + np.sin(ang) * r; Xl[i, :, 1] = y; Xl[i, :, 2] = cen[i, 1] + np.cos(ang) * r
      gm = list(grid_mesh(np.roll(Xl[:, ::-1], 1, 1) if (side < 0 and os.environ.get('PMIR') == '1') else Xl, np.tile(np.arange(CL) / CL, (RL, 1)), np.tile(np.linspace(0.02, 0.98, RL)[:, None], (1, CL))))
      if side < 0 and os.environ.get('PMIR') == '1': gm[2] = gm[2][:, [0, 2, 1]]   # PMIR=1: 오른다리 그림을 거울로(u .25가 두 다리 모두 바깥 옆선, 2026-12-10 해병대 바지 줄)
      lparts.append(tuple(gm) + (np.ones(RL * (CL + 1)),))
      sel = (B.P[:, 0] * side > -0.05) & (B.P[:, 1] < min(YT, WAIST) - 0.1) & (B.P[:, 1] > YB + 0.15) & ~B.isarm
      yi = np.clip(np.interp(-B.P[:, 1], -ys, np.arange(RL)), 0, RL - 1).astype(int)
      d = B.P[:, [0, 2]] - cen[yi]; a = np.arctan2(d[:, 0], d[:, 1]) % (2 * np.pi); ai = np.round(a / (2 * np.pi) * CL).astype(int) % CL
      leg_in |= sel & (np.hypot(d[:, 0], d[:, 1]) < rr[yi, ai] + POFF * 0.5)
      print('leg', side, 'thigh r', round(float(rr[kn].mean()), 2), 'hem r', round(float(rr[-1].mean()), 2))
  return lparts, leg_in
SHORTS = E('SHORTS', 0)   # 0이면 긴 바지, 아니면 반바지 밑단 높이(케이 좌표, 무릎 -3.1)
lparts, leg_in = legs(WAIST - E('PTOP', 0.08), SHORTS or ANKLE, POFF, E('LOOSE', 0.05), E('TUCK', 0.06), int(E('PRL', 14 if SHORTS else 36)), E('PFLARE', 0.0))
SOCK = E('SOCK', 0)   # 양말 윗단 높이(0이면 없음)
if SOCK:
    kparts, sock_in = legs(SOCK, ANKLE, E('SKOFF', 0.06), 0.0, 0.0, 18); leg_in |= sock_in
ppos, puv, pF, pcol, pspans = combine(lparts)
PW = np.zeros((len(ppos), B.NB))
for k, side in enumerate((1, -1)):
    a_, b_ = pspans[k]
    PW[a_:b_] = near_weights(B, ppos[a_:b_], trunk & (B.P[:, 0] * side > -0.1))

# ---- 벨트: 허리 둘레 띠(바지 겉에 살짝). 버클은 그림(앞 가운데 u 0.5)
BY = WAIST + E('BELTY', 0)   # 띠 높이 옮기기(선비 세조대는 가슴)
CB = 48; thb = np.pi + 2 * np.pi * np.arange(CB) / CB; yb = np.linspace(BY + 0.01, BY - BW, 4)
Xb = np.zeros((len(yb), CB, 3))
for i, y in enumerate(yb):
    q = B.section(y); cz = np.median(q[:, 1]); r = hull_radius(q, np.array([0, cz]), thb)
    r = smooth_rows(r[None].copy(), 3)[0] + POFF + E('TUCK', 0.06) + E('BOFF', 0.07)
    Xb[i, :, 0] = np.sin(thb) * r; Xb[i, :, 1] = y; Xb[i, :, 2] = cz + np.cos(thb) * r
bpos, buv, bF = grid_mesh(Xb, np.tile(np.arange(CB) / CB, (len(yb), 1)), np.tile(np.linspace(0.97, 0.03, len(yb))[:, None], (1, CB)))
BWt = near_weights(B, bpos, trunk)

# ---- 숨길 몸
pit = (np.abs(B.P[:, 0]) > E('PITX', 0.75)) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < E('PITY', 6.5)) & ~B.ishead   # 어깨 위 살까지(팔을 내리면 몸판과 소매 사이로 비치던 곳)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55) & ((B.P[:, 1] > 0.9) if LONG else True)   # 긴 옷: 다리는 숨기지 않음(움직이면 나옴)
hid = set(hide_faces(B, spos[:nt], sF[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in | (leg_in if os.environ.get('NOPANTS') != '1' else False))[B.F].all(1))[0].tolist())   # 맨다리 옷은 다리를 숨기지 않음
waist_in = (B.P[:, 1] < WAIST + 0.05) & (B.P[:, 1] > (WAIST - 0.4 if LONG else HEM - 0.4)) & ~B.isarm   # 셔츠 끝~벨트 사이 살
hid |= set(np.nonzero(waist_in[B.F].all(1))[0].tolist())
NOSHIRT = os.environ.get('NOSHIRT') == '1'   # 2026-12-10 잭의상2: 웃통 벗은 옷(바지·벨트만, 모양 bare)
if NOSHIRT:
    hid = set(np.nonzero(leg_in[B.F].all(1))[0].tolist()) | set(np.nonzero(waist_in[B.F].all(1))[0].tolist())
hid = sorted(hid)

meshes = [mesh_json('shirt', bw(spos), suv, sF, SW, B.NB, 'shirt_' + TV + '.jpg', {'double': True, 'rough': 0.85, 'col': np.round(scol, 2).tolist()}, nsmooth=3),
          mesh_json('pants', bw(ppos), puv, pF, PW, B.NB, 'pants_' + TV + '.jpg', {'double': True, 'rough': 0.8}, nsmooth=2),
          mesh_json('belt', bw(bpos), buv, bF, BWt, B.NB, 'belt_' + TV + '.jpg', {'rough': 0.5}, nsmooth=1)]
if SOCK:
    kpos, kuv, kF, _, kspans = combine(kparts); KW = np.zeros((len(kpos), B.NB))
    for k, side in enumerate((1, -1)):
        a_, b_ = kspans[k]; KW[a_:b_] = near_weights(B, kpos[a_:b_], trunk & (B.P[:, 0] * side > -0.1))
    meshes.append(mesh_json('socks', bw(kpos), kuv, kF, KW, B.NB, 'socks_' + TV + '.jpg', {'double': True, 'rough': 0.9}, nsmooth=2))
if os.environ.get('NOPANTS') == '1': meshes = [m for m in meshes if m['name'] != 'pants']   # 맨다리(로마 병사)
CAPE = E('CAPE', 0)   # 망토 밑단 높이(0이면 없음): 어깨 위에서 등 뒤로 늘어진 반원 천
if CAPE:
    CR, CC = 30, 28; ang = np.linspace(-E('CAPEA', 1.25), E('CAPEA', 1.25), CC)   # 등 가운데 기준 좌우 각도
    yc = np.linspace(NECK - 0.05, CAPE, CR); Xp = np.zeros((CR, CC, 3))
    r0 = np.interp(yc, T['ys'], T['RR'].max(1)); r0 = np.maximum.accumulate(r0)                       # 어깨 폭에서 아래로 좁아지지 않게
    for i, y in enumerate(yc):
        tt = (yc[0] - y) / (yc[0] - CAPE); cz = np.interp(y, T['ys'], T['cz'])
        r = r0[i] + OFF + 0.12 + E('CAPEF', 0.9) * tt ** 1.3 + 0.25 * np.clip((yc[0] - y) / 0.5, 0, 1)   # 아래로 퍼짐
        a = ang * (0.55 + 0.45 * np.clip(tt * 3, 0, 1))                                         # 목 둘레는 좁게 모임
        Xp[i, :, 0] = np.sin(a) * r * 1.05; Xp[i, :, 1] = y; Xp[i, :, 2] = cz - np.cos(a) * r * (0.75 + 0.25 * tt)
    cp, cu, cf = grid_mesh(Xp, np.tile(np.linspace(0, 1, CC), (CR, 1)), np.tile(np.linspace(0.02, 0.98, CR)[:, None], (1, CC)), closed_u=False)
    CW = np.zeros((len(cp), B.NB)); hy = np.clip((cp[:, 1] - 4.0) / 2.0, 0, 1)
    for nm, w in (('spine_03', hy), ('spine_02', (1 - hy) * 0.6), ('pelvis', (1 - hy) * 0.4)): CW[:, B.bn.index(nm)] = w
    meshes.append(mesh_json('cape', bw(cp), cu, cf, CW, B.NB, 'cape_' + TV + '.jpg', {'double': True, 'rough': 0.85}, nsmooth=2))
VEST = E('VEST', 0)   # 2026-12-11 잭의상4 해병대 완전군장: 방탄조끼(값 = 셔츠 위로 띄울 거리) + 어깨 끈 + 앞 탄창 주머니 3개 + 등 배낭(PACK=1)
def box(c0, c1, u0, u1):   # 네모 상자(면마다 따로 점, 그림 u0~u1 · v 0~1)
    x0, y0, z0 = c0; x1, y1, z1 = c1; V8 = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])
    P_, U_, F_ = [], [], []
    for q in ((4, 5, 6, 7), (1, 0, 3, 2), (0, 4, 7, 3), (5, 1, 2, 6), (3, 7, 6, 2), (0, 1, 5, 4)):
        b0 = len(P_); P_ += [V8[i] for i in q]; U_ += [[u0, 0.02], [u1, 0.02], [u1, 0.98], [u0, 0.98]]; F_ += [[b0, b0 + 1, b0 + 2], [b0, b0 + 2, b0 + 3]]
    return np.array(P_), np.array(U_), np.array(F_), np.ones(len(P_))
if VEST:
    VT, VB = E('VTOP', 5.7), E('VBOT', 2.2)
    Tv = torso_tube(B, lambda p: VT, VB, OFF + VEST, FLARE=0.0, C=48, R=16, top=VT + 0.1, sec=shoulder_section(B, E('XSH', 1.75)), hem_ease=0.0)
    Xv = Tv['X']; Rv, Cv = Xv.shape[:2]
    vparts = [grid_mesh(Xv, np.tile(np.arange(Cv) / Cv, (Rv, 1)), np.tile((0.02 + 0.76 * Tv['s'])[:, None], (1, Cv))) + (np.ones(Rv * (Cv + 1)),)]
    top_ = Xv[0]; zc = top_[:, 2].mean()
    for sx in (-0.85, 0.85):   # 어깨 끈: 앞 윗단 → 어깨 위 → 뒤 윗단
        fr = [c for c in range(Cv) if top_[c, 2] > zc]; bk = [c for c in range(Cv) if top_[c, 2] <= zc]
        cf = min(fr, key=lambda c: abs(top_[c, 0] - sx)); cb = min(bk, key=lambda c: abs(top_[c, 0] - sx))
        q = B.P[trunk & (np.abs(B.P[:, 0] - sx) < 0.2) & (B.P[:, 1] > VT)]; ysh = q[:, 1].max() + OFF + VEST * 0.6; zs = np.median(q[q[:, 1] > ysh - 0.5 - OFF - VEST][:, 2])
        pts = [top_[cf], [top_[cf][0], (VT + ysh) / 2 + 0.15, (top_[cf][2] + zs) / 2 + 0.25], [sx, ysh, zs], [top_[cb][0], (VT + ysh) / 2 + 0.15, (top_[cb][2] + zs) / 2 - 0.25], top_[cb]]
        cl_ = np.array(pts); Xs2 = np.stack([cl_ - [0.27, 0, 0], cl_ + [0.27, 0, 0]], 1)
        vparts.append(grid_mesh(Xs2, np.tile(np.array([0.0, 0.06]), (5, 1)) + 0.9, np.tile(np.linspace(0.8, 0.98, 5)[:, None], (1, 2)), closed_u=False) + (np.ones(10),))
    vpos, vuv, vF, vcol, _ = combine(vparts)
    meshes.append(mesh_json('vest', bw(vpos), vuv, vF, near_weights(B, vpos, trunk), B.NB, 'vest_' + TV + '.jpg', {'double': True, 'rough': 0.85}, nsmooth=1))
    ys_ = Tv['ys']; gparts = []
    def zfront(y, x):
        i = int(np.argmin(np.abs(np.linspace(Xv[0, 0, 1], Xv[-1, 0, 1], Rv) - y))); row = Xv[i]; row = row[row[:, 2] > zc]; return row[np.argmin(np.abs(row[:, 0] - x)), 2]
    py0, py1 = E('POY0', 2.75), E('POY1', 3.75)
    for cx in (-0.78, 0.0, 0.78):   # 탄창 주머니 3개
        zf_ = max(zfront(py0, cx), zfront(py1, cx)) - 0.06; gparts.append(box((cx - 0.34, py0, zf_), (cx + 0.34, py1, zf_ + 0.42), 0.02, 0.38))
    gpos, guv, gF, _, gsp = combine(gparts); GW = near_weights(B, gpos, trunk)
    if E('PACK', 0):
        zb_ = min(Xv[Rv // 3][:, 2]) + E('PKZ', 0.4); hd = E('PKD', 1.8) / 2; hw = E('PKW', 1.25); y0, y1 = E('PKY0', 2.5), E('PKY1', 6.3)   # 둥근 배낭(둥근 네모 단면을 위아래로, 윗면은 둥글게)
        aa = 2 * np.pi * np.arange(20) / 20; ex = 2 / 5.0; sx_ = np.sign(np.sin(aa)) * np.abs(np.sin(aa)) ** ex; sz_ = np.sign(np.cos(aa)) * np.abs(np.cos(aa)) ** ex
        rows = [(y0 - 0.02, 0.05), (y0, 0.8), (y0 + 0.2, 1.0), (y1 - 0.45, 1.0), (y1 - 0.2, 0.9), (y1 - 0.05, 0.65), (y1, 0.05)]
        Xp_ = np.stack([np.stack([sx_ * hw * f, np.full(20, y), zb_ - hd + sz_ * hd * (0.6 + 0.4 * f) * (1 + 0.08 * (sz_ < 0))], 1) for y, f in rows])
        Xp_[:, :, 2] = np.minimum(Xp_[:, :, 2], zb_)   # 등 쪽 면은 평평하게
        pp_, pu_, pf_ = grid_mesh(Xp_, np.tile(0.52 + 0.46 * np.arange(20) / 20, (len(rows), 1)), np.tile(np.linspace(0.02, 0.98, len(rows))[:, None], (1, 20)))
        pu_[:, 0] = np.where(pu_[:, 0] >= 0.98, 0.98, pu_[:, 0]); pk = (pp_, pu_, pf_[:, [0, 2, 1]])   # 면 방향 뒤집음(바깥이 앞면)
        n0 = len(gpos); gpos = np.vstack([gpos, pk[0]]); guv = np.vstack([guv, pk[1]]); gF = np.vstack([gF, pk[2] + n0])
        PW_ = np.zeros((len(pk[0]), B.NB)); PW_[:, B.bn.index('spine_03')] = 0.7; PW_[:, B.bn.index('spine_02')] = 0.3; GW = np.vstack([GW, PW_])
    kparts_, kws_ = [], []
    if E('KNEE', 0):   # 무릎 보호대: 무릎 앞을 감싸는 굽은 판(위는 허벅지, 아래는 종아리 뼈를 따름). 그림 u .40~.48
        for sd in ('l', 'r'):
            th_, ca_ = B.bone('thigh_' + sd), B.bone('calf_' + sd); kp = np.array(ca_['head']); dk = np.array(ca_['tail']) - kp; dk /= np.linalg.norm(dk)
            q = B.P[(np.abs(B.P[:, 1] - kp[1]) < 0.25) & (np.sign(B.P[:, 0]) == np.sign(kp[0])) & ~B.isarm]; rk = np.percentile(np.linalg.norm((q - kp)[:, [0, 2]], axis=1), 95) + POFF + E('LOOSE', 0.05) + 0.1
            ak = np.linspace(-1.0, 1.0, 9); hk = np.linspace(-0.55, 0.4, 5)
            Xk = np.stack([np.stack([kp + dk * h + np.array([np.sin(a), 0, np.cos(a)]) * (rk + 0.04 * np.cos(h * 3)) for a in ak]) for h in hk])
            kp_, ku_, kf_ = grid_mesh(Xk, np.tile(np.linspace(0.40, 0.48, 9), (5, 1)), np.tile(np.linspace(0.03, 0.97, 5)[:, None], (1, 9)), closed_u=False)
            KWk = np.zeros((len(kp_), B.NB)); wt = np.repeat(np.linspace(0, 1, 5), 9)   # 위 2줄은 허벅지, 아래는 종아리
            KWk[:, B.bn.index('thigh_' + sd)] = 1 - np.clip(wt * 1.6, 0, 1); KWk[:, B.bn.index('calf_' + sd)] = np.clip(wt * 1.6, 0, 1)
            kparts_.append((kp_, ku_, kf_, np.ones(len(kp_)))); kws_.append(KWk)
    meshes.append(mesh_json('gear', bw(gpos), guv, gF, GW, B.NB, 'gear_' + TV + '.jpg', {'rough': 0.85}, nsmooth=0))
    GUN = int(E('GUN', 0))   # 2026-12-11 잭의상4: 멘 총(gun.py 1~10, 11 = 사실적인 긴 총열 자동소총). CARRY 1~10 = 메는 방법(아래 표)
    if GUN:
        import gun as GN
        gp_, gu_, gf_ = GN.build_real() if GUN == 11 else GN.build(GUN)
        zfr = max(p_[0][:, 2].max() for p_ in gparts); zbk = Xv[:, :, 2].min(); xsd = Xv[:, :, 0].max(); zmid = (zfr + zbk) / 2
        zpk = (zb_ - 2 * hd * 1.08) if E('PACK', 0) else zbk; pky = E('PKY1', 6.3)
        # 메는 방법: (총 뒤끝 원점, 총구 방향, 총 옆면이 보는 방향, 멜빵: cross 두 어깨·one 오른 어깨 하나·none)
        CR = {1: ((-0.3, 4.3, zfr + 0.12), (0.72, -0.69, 0), (0, 0, 1), 'cross'),        # 가슴 비스듬히, 총구 왼쪽 아래
              2: ((0.3, 4.3, zfr + 0.12), (-0.72, -0.69, 0), (0, 0, -1), 'cross'),      # 가슴 비스듬히, 총구 오른쪽 아래
              3: ((0.0, 3.2, zfr + 0.15), (0, -1, 0.05), (0, 0, 1), 'cross'),           # 가슴 가운데 세로, 총구 아래
              4: ((-0.3, 4.6, zpk - 0.15), (-0.72, -0.69, 0), (0, 0, -1), 'cross'),     # 등(배낭 위) 비스듬히
              5: ((0.9, 3.6, zpk - 0.15), (0, -1, 0), (0, 0, -1), 'cross'),             # 등 세로, 총구 아래
              6: ((0.9, 2.2, zpk - 0.15), (0, 1, 0), (0, 0, -1), 'cross'),              # 등 세로, 총구 위(어깨 너머로)
              7: ((-xsd - 0.7, 1.8, zmid + 0.2), (0, 1, 0.12), (-1, 0, 0), 'one'),      # 오른 어깨에 걸고 옆구리, 총구 위
              8: ((-xsd - 0.7, 4.4, zmid + 0.2), (0, -1, 0.1), (-1, 0, 0), 'one'),      # 오른 어깨에 걸고 옆구리, 총구 아래
              9: ((-2.0, 3.9, zfr + 0.12), (1, 0, 0), (0, 0, 1), 'cross'),              # 가슴 앞 가로
              10: ((-2.0, pky + 0.15, (zpk + zbk) / 2), (1, 0, 0), (0, 1, 0), 'none'),   # 배낭 위에 가로로 묶음
              11: ((-E('PKW', 1.25) - E('GX', 0.3), 1.8, zpk + E('PKD', 1.8) / 2 + E('GZ', 0.0)), (0, 1, E('GT', 0.0)), (-1, 0, 0), 'one')}   # 2026-12-11 잭의상5: 오른 어깨에 걸고 팔 뒤, 배낭 오른쪽 옆면에 붙여 총구 위(사용자 요청)
        o_, d_, n_, smode = CR[int(E('CARRY', 1))]
        dx = np.array(d_, float); dx /= np.linalg.norm(dx); dz = np.array(n_, float); dz -= dx * (dz @ dx); dz /= np.linalg.norm(dz); dy = np.cross(dz, dx)
        org = np.array(o_, float); tw = lambda p: org + p[0] * dx + p[1] * dy + p[2] * dz
        gp_ = org + gp_[:, :1] * dx + gp_[:, 1:2] * dy + gp_[:, 2:3] * dz
        if GUN == 11 and smode != 'none':   # 멜빵(납작한 띠): 개머리 고리·앞 고리에서 어깨로
            q = B.P[trunk & (np.abs(np.abs(B.P[:, 0]) - 0.9) < 0.2) & (B.P[:, 1] > VT)]; ys2 = q[:, 1].max() + OFF + VEST * 0.6 + 0.12; zs2 = np.median(q[q[:, 1] > ys2 - 0.9][:, 2])
            e1, e2 = tw((-3.24, 0.15, 0.3)), tw((5.76, 0.15, 0.3))
            if smode == 'cross':
                if e2[0] < e1[0] - 0.3 or (abs(e2[0] - e1[0]) <= 0.3 and e2[1] > e1[1]): e1, e2 = e2, e1   # e1 = 오른 어깨 쪽 끝
                sg = 1 if org[2] > zc else -1   # 총이 앞이면 목 뒤로, 등이면 목 앞으로 넘어감
                ctrl = [e1, np.array([-1.05, (ys2 + min(e1[1], ys2)) / 2 + 0.2, zs2 + sg * 0.75]), np.array([-1.0, ys2, zs2 + sg * 0.1]), np.array([-0.7, ys2 - 0.1, zs2 - sg * 0.55]),
                        np.array([0.7, ys2 - 0.1, zs2 - sg * 0.55]), np.array([1.0, ys2, zs2 + sg * 0.1]), np.array([1.05, (ys2 + min(e2[1], ys2)) / 2 + 0.2, zs2 + sg * 0.75]), e2]
            else:
                if e2[2] < e1[2]: e1, e2 = e2, e1
                ctrl = [e2, np.array([-1.3, ys2 - 0.4, zs2 + 0.75]), np.array([-1.0, ys2, zs2]), np.array([-1.3, ys2 - 0.4, zs2 - 0.75]), e1]
            C_ = np.array(ctrl); tt = np.linspace(0, len(C_) - 1, 60); Cl = np.stack([np.interp(tt, np.arange(len(C_)), C_[:, k]) for k in range(3)], 1)
            for _ in range(6): Cl[1:-1] = 0.25 * Cl[:-2] + 0.5 * Cl[1:-1] + 0.25 * Cl[2:]
            tg = np.gradient(Cl, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True)
            nr = Cl - np.stack([np.zeros(60), Cl[:, 1], np.full(60, zc)], 1); nr /= np.linalg.norm(nr, axis=1, keepdims=True)
            wv = np.cross(tg, nr); wv /= np.linalg.norm(wv, axis=1, keepdims=True)
            Xsl = np.stack([Cl - wv * 0.15, Cl + wv * 0.15], 1)
            sp_, su_, sf_ = grid_mesh(Xsl, np.tile(np.array([0.3, 0.45]), (60, 1)), np.full((60, 2), 0.25), closed_u=False)
            n0 = len(gp_); gp_ = np.vstack([gp_, sp_, sp_]); gu_ = np.vstack([gu_, su_, su_]); gf_ = np.vstack([gf_, sf_ + n0, sf_[:, [0, 2, 1]] + n0 + len(sp_)])
        GWn = np.zeros((len(gp_), B.NB)); GWn[:, B.bn.index('spine_03')] = 0.7; GWn[:, B.bn.index('spine_02')] = 0.3
        meshes.append(mesh_json('gun', bw(gp_), gu_, gf_, GWn, B.NB, 'gun_real.jpg' if GUN == 11 else 'gun.jpg', {'rough': 0.45}, nsmooth=0))
    if kparts_:
        kpos, kuv, kF, _, _ = combine(kparts_); meshes.append(mesh_json('knee', bw(kpos), kuv, kF, np.vstack(kws_), B.NB, 'gear_' + TV + '.jpg', {'double': True, 'rough': 0.6}, nsmooth=1))
SODE = E('SODE', 0)   # 2026-12-11 잭의상4 사무라이 갑옷: 어깨 가리개(소데). 값 = 위팔에서 띄울 거리. 위팔 바깥쪽 반 둘레를 덮는 판, 아래로 갈수록 벌어짐
if SODE:
    odp = []
    for sd in ('l', 'r'):
        sg = 1 if sd == 'l' else -1; ua = B.bone('upperarm_' + sd); a0, a1 = np.array(ua['head']), np.array(ua['tail']); d = (a1 - a0) / np.linalg.norm(a1 - a0)
        Xo, _, _ = sleeve(B, sd, E('SODE0', -0.1), E('SODE1', 0.75), lambda t: SODE + E('SODEF', 0.25) * max(t, 0), CS=32, RS=8)
        Xo = Xo[:, :32]; nrm = np.array([sg, 0.9, 0.0]); nrm -= d * (nrm @ d); nrm /= np.linalg.norm(nrm)
        sc = ((Xo - Xo.mean(1, keepdims=True)) @ nrm).mean(0); c0 = int(np.argmax(sc)); cols = [(c0 + k) % 32 for k in range(-8, 9)]
        Xo = Xo[:, cols]; RS_, CS_ = Xo.shape[:2]
        odp.append(grid_mesh(Xo, np.tile(np.linspace(0.02, 0.98, CS_), (RS_, 1)), np.tile(np.linspace(0.02, 0.98, RS_)[:, None], (1, CS_)), closed_u=False) + (np.ones(RS_ * CS_),))
    opos, ouv, oF, _, ospans = combine(odp); OW = np.zeros((len(opos), B.NB))
    for k, sd in enumerate(('l', 'r')):
        a_, b_ = ospans[k]; OW[a_:b_, B.bn.index('upperarm_' + sd)] = 1
    meshes.append(mesh_json('sode', bw(opos), ouv, oF, OW, B.NB, 'sode_' + TV + '.jpg', {'double': True, 'rough': 0.5}, nsmooth=1))
HAT = os.environ.get('HAT', '')   # gat(갓) · galea(로마 투구+붉은 깃) · helm(기사 투구, 얼굴은 보이게) · peak(정모) · cover(팔각 전투모)
if HAT:
    HP = np.vstack([B.P[B.ishead & (B.P[:, 1] > 7.2)], HAIRP[HAIRP[:, 1] > 7.2]]); C0 = np.array([0, 7.75, np.median(HP[:, 2])])
    NT = 40; tq = 2 * np.pi * np.arange(NT) / NT
    def rim(y, extra):   # 높이 y에서 머리(머리카락) 둘레 + 여유
        q = HP[np.abs(HP[:, 1] - y) < 0.12]
        if len(q) < 8: q = HP[np.abs(HP[:, 1] - y) < 0.3]
        return hull_radius(q[:, [0, 2]], C0[[0, 2]], tq) + extra
    rings = []; vs = []
    def ring(y, r, v): rings.append(np.stack([np.sin(tq) * r + C0[0], np.full(NT, y), np.cos(tq) * r + C0[2]], 1)); vs.append(v)
    top = HP[:, 1].max()
    if HAT == 'gat':
        yb_ = E('GATY', 7.9); rb_ = rim(yb_, 0.05).mean(); R2 = E('GATR', 1.45)
        ring(yb_, rb_ * 0.98, 0.0); ring(yb_ + 0.02, R2, 0.25); ring(yb_ - 0.04, R2 + 0.02, 0.3); ring(yb_ - 0.02, rb_ * 0.98, 0.35)   # 넓은 챙(위·아래 면)
        GH = E('GATH', 0.75); ring(yb_, rb_ * E('GATB', 0.62), 0.5); ring(top + GH, rb_ * E('GATT', 0.58), 0.8); ring(top + GH + 0.03, rb_ * 0.3, 0.9); ring(top + GH + 0.04, 0.01, 1.0)       # 원통 대우
    elif HAT == 'kasa':   # 2026-12-11 잭의상4 사무라이 낭인: 삿갓(낮은 원뿔, 넓은 챙). KASAR 챙 반지름, KASAH 꼭지 높이(머리 꼭대기 위)
        yb_ = E('KASAY', 7.95); rb_ = rim(yb_, 0.06).mean(); R2 = E('KASAR', 1.9); ap = top + E('KASAH', 0.45); ed = yb_ - E('KASAD', 0.25)
        ring(yb_, rb_ * 0.98, 0.0); ring(ed + 0.03, R2 * 0.97, 0.2)                       # 안쪽 면(머리 둘레 → 챙 끝)
        for k, f in enumerate(np.linspace(0, 1, 6)): ring(ed + (ap - ed) * f, max(R2 * (1 - f), 0.01), 0.3 + 0.7 * f)   # 바깥 원뿔
    elif HAT in ('peak', 'cover'):   # 2026-12-10 해병대: peak 정모(흰 윗판이 넓게 퍼짐) · cover 팔각 전투모. 앞 챙은 따로
        yb_ = E('CAPY', 7.78); r0 = rim(yb_, 0.05); r1 = rim(yb_ + 0.3, 0.06)
        oc = (1 + 0.05 * np.cos(8 * tq)) if HAT == 'cover' else 1.0
        if HAT == 'peak':
            ring(yb_, r0 * 0.99, 0.0); ring(yb_ + 0.32, r1 * 1.01, 0.3)                               # 검은 띠
            ring(top + 0.12, r1 * 1.22, 0.45); ring(top + 0.2, r1 * 1.32, 0.6); ring(top + 0.24, r1 * 1.25, 0.7)   # 위로 퍼짐
            ring(top + 0.27, r1 * 0.8, 0.85); ring(top + 0.28, 0.01 + 0 * r1, 1.0); top = top + 0.28
        else:
            ring(yb_, r0 * 0.99, 0.0); ring(yb_ + 0.3, r1 * 1.01, 0.3); ring(top + 0.05, r1 * 1.08 * oc, 0.6)
            ring(top + 0.1, r1 * 1.08 * oc, 0.75); ring(top + 0.11, r1 * 0.6 * oc, 0.9); ring(top + 0.12, 0.01 + 0 * r1, 1.0); top = top + 0.12
    else:   # 투구(bb_cap.py 방식): 머리 가운데에서 방향마다 머리·머리카락 가장 먼 거리 + HGAP, 아랫단은 앞(이마)이 높고 옆·뒤로 내려옴
        Cc = np.array([0, 7.75, C0[2]]); Dd = HP - Cc; rd = np.linalg.norm(Dd, axis=1); dn_ = Dd / rd[:, None]
        yf = E('HELMY', 7.75 if HAT == 'helm' else 7.85); drop = E('HDROP', 0.6 if HAT == 'helm' else 0.45); G = E('HGAP', 0.14)
        rim_y = lambda t: yf - drop * (1 - np.cos(t)) / 2
        X = np.zeros((13, NT, 3))
        for j in range(13):
            sj = j / 12
            for i, t in enumerate(tq):
                e0 = np.arcsin(np.clip((rim_y(t) - Cc[1]) / 1.0, -0.9, 0.9)); el = e0 + (np.pi / 2 - e0) * sj
                d = np.cos(el) * np.array([np.sin(t), 0, np.cos(t)]) + np.array([0, np.sin(el), 0]); d /= np.linalg.norm(d)
                near = dn_ @ d > np.cos(0.32)
                Rr = (rd[near] * np.clip(dn_[near] @ d, 0, 1)).max() if near.any() else 1.0
                X[j, i] = Cc + d * (Rr + G)
        for _ in range(3):
            Y_ = 0.25 * np.roll(X, 1, 1) + 0.5 * X + 0.25 * np.roll(X, -1, 1)
            keep = np.linalg.norm(Y_ - Cc, axis=2) >= np.linalg.norm(X - Cc, axis=2); X = np.where(keep[..., None], Y_, X)
        X[-1] = X[-1].mean(0)
        for i, t in enumerate(tq): X[0, i, 1] = max(X[0, i, 1], rim_y(t) - 0.02)
        for j in range(13): rings.append(X[j]); vs.append(j / 12)
        top = X[-1, 0, 1]
    Xh = np.stack(rings); RH = len(rings)
    hp_, hu_, hf_ = grid_mesh(Xh, np.tile(np.arange(NT) / NT * 0.66, (RH, 1)), np.tile(np.array(vs)[:, None], (1, NT)))
    parts_h = [(hp_, hu_, hf_)]
    if HAT == 'galea':   # 앞뒤로 선 붉은 깃 장식(얇은 판 두 겹)
        zz = np.linspace(C0[2] + 0.6, C0[2] - 0.75, 16); hh = top - 0.05 + 0.6 * np.sin(np.linspace(0.15, np.pi - 0.15, 16))
        Xc = np.stack([np.stack([np.full(16, x), np.full(16, top - 0.15), zz], 1) for x in (-0.06, 0.06)] + [np.stack([np.full(16, x), hh, zz], 1) for x in (0.06, -0.06)])
        Xc = Xc[[0, 2, 3, 1]]
        parts_h.append(grid_mesh(Xc, np.tile(np.linspace(0.0, 0.3, 16), (4, 1)) + 0.7, np.tile(np.array([0.02, 0.3, 0.6, 0.9])[:, None], (1, 16)), closed_u=False))
    if HAT in ('peak', 'cover'):   # 앞 챙: 앞쪽 반원 띠, 밖으로 나가며 조금 내려감. 그림 u .7~1
        K = 17; tv = np.linspace(-1.15, 1.15, K); rr0 = np.interp(tv % (2 * np.pi), np.append(tq, 2 * np.pi), np.append(rim(yb_, 0.06), rim(yb_, 0.06)[0]))
        L_ = E('VISL', 0.55 if HAT == 'peak' else 0.5) * np.cos(tv * 0.85) ** 0.6; dy = E('VISD', 0.18)
        Xv = np.stack([np.stack([np.sin(tv) * rr0 + C0[0], np.full(K, yb_ + 0.02), np.cos(tv) * rr0 + C0[2]], 1),
                       np.stack([np.sin(tv) * (rr0 + L_) + C0[0], yb_ - dy + 0 * tv, np.cos(tv) * (rr0 + L_) + C0[2]], 1)])
        parts_h.append(grid_mesh(Xv, np.tile(np.linspace(0.72, 0.98, K), (2, 1)), np.array([[0.1] * K, [0.9] * K]), closed_u=False))
    if HAT == 'kabuto':  # 2026-12-11 잭의상4: 투구 뒤·옆으로 퍼져 내려오는 목 가리개(시코로, 그림 u .70~.96 v 위→아래) + 앞 V자 장식(구와가타, u .975~ 금색)
        r0k = np.linalg.norm((X[0] - Cc)[:, [0, 2]], axis=1); tk = np.linspace(1.15, 2 * np.pi - 1.15, 27); rk = np.interp(tk, np.append(tq, 2 * np.pi), np.append(r0k, r0k[0]))
        yk = np.interp(tk, np.append(tq, 2 * np.pi), np.append(X[0, :, 1], X[0, 0, 1]))
        Xs_ = np.stack([np.stack([np.sin(tk) * (rk + E('SHKO', 0.55) * s_ ** 0.8) + Cc[0], yk + 0.05 - E('SHKD', 0.75) * s_, np.cos(tk) * (rk + E('SHKO', 0.55) * s_ ** 0.8) + Cc[2]], 1) for s_ in np.linspace(0, 1, 5)])
        parts_h.append(grid_mesh(Xs_, np.tile(np.linspace(0.70, 0.96, 27), (5, 1)), np.tile(np.linspace(0.02, 0.98, 5)[:, None], (1, 27)), closed_u=False))
        zf = X[0, 0, 2] + 0.03; yk0 = X[0, 0, 1] + 0.12
        for sg in (1, -1):   # V자 뿔: 이마 가운데에서 위·바깥으로, 끝으로 갈수록 가늘게
            hs = np.linspace(0, 1, 9); cx = sg * (0.06 + E('KWW', 0.75) * hs ** 1.2); cy = yk0 + E('KWH', 1.15) * hs; cz = zf + 0.12 * hs
            w_ = E('KWT', 0.24) * (1 - 0.6 * hs)
            Xk = np.stack([np.stack([cx - sg * w_ * 0.7, cy - w_ * 0.4, cz], 1), np.stack([cx + sg * w_ * 0.7, cy + w_ * 0.4, cz], 1)])
            parts_h.append(grid_mesh(Xk, np.tile(np.linspace(0.975, 0.995, 9), (2, 1)), np.array([[0.2] * 9, [0.8] * 9]), closed_u=False))
    if E('GOGGLE', 0):   # 2026-12-11 잭의상4: 헬멧 앞 이마 위에 올려 둔 고글(검은 렌즈 띠). 그림 u .7~1
        jg = 3; tv = np.linspace(-0.75, 0.75, 13) * min(1.35, 0.85 + 0.15 * E('GOGGLE', 1)); rr_ = np.linalg.norm((X[jg] - Cc)[:, [0, 2]], axis=1); rg = np.interp(tv % (2 * np.pi), np.append(tq, 2 * np.pi), np.append(rr_, rr_[0])) + 0.07
        yg = np.interp(tv % (2 * np.pi), np.append(tq, 2 * np.pi), np.append(X[jg, :, 1], X[jg, 0, 1]))
        gs = E('GOGGLE', 1)   # 값 = 고글 크기 배율
        Xg = np.stack([np.stack([np.sin(tv) * (rg + 0.03 * k * gs) + Cc[0], yg + 0.02 + dy_ * gs, np.cos(tv) * (rg + 0.03 * k * gs) + Cc[2]], 1) for k, dy_ in ((0, -0.18), (1, -0.05), (1, 0.1), (0, 0.22))])
        parts_h.append(grid_mesh(Xg, np.tile(np.linspace(0.72, 0.98, 13), (4, 1)), np.tile(np.array([0.05, 0.35, 0.65, 0.95])[:, None], (1, 13)), closed_u=False))
    if HAT == 'helm':    # 코 가리개
        zf = rim(7.6, E('HGAP', 0.2))[0] + C0[2]
        Xn = np.array([[[-0.07, 7.62, zf + 0.02], [0.07, 7.62, zf + 0.02]], [[-0.06, 7.05, zf + 0.12], [0.06, 7.05, zf + 0.12]]])
        parts_h.append(grid_mesh(Xn, np.array([[0.4, 0.45], [0.4, 0.45]]), np.array([[0.05, 0.05], [0.1, 0.1]]), closed_u=False))
    hp_, hu_, hf_, _, _ = combine([p + (np.ones(len(p[0])),) for p in parts_h])
    HW = np.zeros((len(hp_), B.NB)); HW[:, B.bn.index('head')] = 1
    meshes.append(mesh_json('hat', bw(hp_), hu_, hf_, HW, B.NB, 'hat_' + TV + '.jpg', {'double': True, 'rough': 0.6}, nsmooth=1))
SWORD = int(E('SWORD', 0))   # 2026-12-11 잭의상4 사무라이: 왼쪽 허리에 칼(1 긴 칼, 2 긴 칼+짧은 칼). 날 위로, 손잡이 앞·위, 칼집 뒤·아래. 골반 뼈를 따름
if SWORD:
    sparts = []; NS = 10; tq_ = 2 * np.pi * np.arange(NS) / NS; xs = E('SWX', 1.5) + POFF + E('LOOSE', 0.05)
    for k_, (g0, Lh, Ls) in enumerate([((xs + 0.25, WAIST + 0.1, 0.85), 2.6, 7.4), ((xs + 0.05, WAIST + 0.25, 1.1), 1.7, 4.6)][:SWORD]):
        g0 = np.array(g0); ds = np.array([0.1, -E('SWDN', 0.42), -1.0]); ds /= np.linalg.norm(ds)
        e1 = np.cross(ds, [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(e1, ds)
        stops = [(-Lh - 0.02, 0.01, 0.0), (-Lh, 0.15, 0.02), (-0.12, 0.16, 0.30), (-0.12, 0.42, 0.31), (0.0, 0.42, 0.34), (0.0, 0.15, 0.35), (0.05, 0.15, 0.36), (Ls, 0.13, 0.97), (Ls + 0.02, 0.01, 1.0)]
        Xw = np.stack([g0 + ds * t + np.cos(tq_)[:, None] * e1 * r * 0.8 + np.sin(tq_)[:, None] * e2 * r for t, r, _ in stops])
        sparts.append(grid_mesh(Xw, np.tile(np.arange(NS) / NS, (len(stops), 1)), np.tile(np.array([v_ for _, _, v_ in stops])[:, None], (1, NS))) + (np.ones(len(stops) * (NS + 1)),))
    wpos, wuv, wF, _, _ = combine(sparts); WW = np.zeros((len(wpos), B.NB)); WW[:, B.bn.index('pelvis')] = 1
    meshes.append(mesh_json('sword', bw(wpos), wuv, wF, WW, B.NB, 'sword_' + TV + '.jpg', {'rough': 0.4}, nsmooth=0))
if NOSHIRT: meshes = meshes[1:]
print('shirt', len(spos), 'pants', len(ppos), 'belt', len(bpos), 'tris', len(sF) + len(pF) + len(bF), 'hidden body faces', len(hid))
json.dump({'shape': 'bare' if NOSHIRT else 'suit', 'meshes': meshes, 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
