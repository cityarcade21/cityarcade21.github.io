# 잭 옷 ① 흰 셔츠 + 검은 슬랙스 + 벨트 (2026-12-10, "잭 의상" 세션). 지금 게임 옷을 케이 옷 방식(기본 몸 + 옷 파일)으로 다시 만든다.
# 남의 옷 파일을 쓰지 않고 몸 단면을 재서 직접 짠다(../outfits/garment.py).
# 잭 몸을 케이 크기·위치로 잠깐 옮겨(골반·목 높이 맞춤) 케이 옷 도구의 높이 숫자를 그대로 쓰고, 다 짠 옷은 다시 잭 크기로 되돌린다.
# python3 suit.py <잭 기본몸 game json> <출력 옷 json>
# 메시 3개: shirt(흰 셔츠, 넣어 입음, 윗단추 하나 풂, 긴 소매) · pants(검은 슬랙스) · belt(검은 가죽 + 은색 버클)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'outfits'))
from garment import (Body, hull_radius, smooth_rows, grid_mesh, hide_faces, runs, mesh_json, torso_tube, sleeve,
                     near_weights, combine, shoulder_section)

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
for b in M['bones']:
    for k in ('head', 'tail'):
        if k in b: b[k] = fw(b[k]).tolist()
B = Body(M)
trunk = ~B.isarm & ~B.ishead

NECK = E('NECK', 6.25); YV = E('YV', 5.55); VK = E('VK', 0.5)          # 목 높이, 윗단추 하나 푼 작은 V 바닥
WAIST = E('WAIST', 1.66); BW = E('BW', 0.30)                            # 벨트 윗선(앞), 벨트 폭 (원래 옷: 앞 30.2cm → 케이 좌표 1.66)
HEM = WAIST - E('TUCKD', 0.35)                                           # 셔츠 끝단: 바지 속에 넣음
OFF = E('OFF', 0.07); ANKLE = E('ANKLE', -6.85); POFF = E('POFF', 0.06)

# ---- 셔츠 몸판
ytop = lambda p: min(NECK, YV + np.sin(min(p, np.pi / 2)) * 1.0 / VK) if p < np.pi / 2 else NECK
T = torso_tube(B, ytop, HEM, OFF, FLARE=0.0, C=int(E('TC', 48)), R=int(E('TR', 30)), top=NECK + 0.1, hem_ease=0.0, hang_from=None,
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
# 긴 소매: 손목까지, 끝 커프스는 조금 두툼하게
SL1 = E('SL1', 1.95)
off = lambda t: E('SLO', 0.09) + 0.03 * t + 0.035 * np.clip((t - (SL1 - 0.22)) / 0.04, 0, 1) - 0.03 * np.clip((t - 1.55) / 0.2, 0, 1) - E('SHTUCK', 0.2) * np.clip((0.12 - t) / 0.25, 0, 1)   # 소매 머리는 조여서 몸판 어깨 속으로 넣는다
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
      lparts.append(grid_mesh(Xl, np.tile(np.arange(CL) / CL, (RL, 1)), np.tile(np.linspace(0.02, 0.98, RL)[:, None], (1, CL))) + (np.ones(RL * (CL + 1)),))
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
CB = 48; thb = np.pi + 2 * np.pi * np.arange(CB) / CB; yb = np.linspace(WAIST + 0.01, WAIST - BW, 4)
Xb = np.zeros((len(yb), CB, 3))
for i, y in enumerate(yb):
    q = B.section(y); cz = np.median(q[:, 1]); r = hull_radius(q, np.array([0, cz]), thb)
    r = smooth_rows(r[None].copy(), 3)[0] + POFF + E('TUCK', 0.06) + E('BOFF', 0.07)
    Xb[i, :, 0] = np.sin(thb) * r; Xb[i, :, 1] = y; Xb[i, :, 2] = cz + np.cos(thb) * r
bpos, buv, bF = grid_mesh(Xb, np.tile(np.arange(CB) / CB, (len(yb), 1)), np.tile(np.linspace(0.97, 0.03, len(yb))[:, None], (1, CB)))
BWt = near_weights(B, bpos, trunk)

# ---- 숨길 몸
pit = (np.abs(B.P[:, 0]) > E('PITX', 0.75)) & (np.abs(B.P[:, 0]) < 2.15) & (B.P[:, 1] > 4.4) & (B.P[:, 1] < E('PITY', 6.5)) & ~B.ishead   # 어깨 위 살까지(팔을 내리면 몸판과 소매 사이로 비치던 곳)
inside = T['inside'] & (np.abs(B.P[:, 0]) < 1.55)
hid = set(hide_faces(B, spos[:nt], sF[:len(f0)], inside=inside, margin_ring=False).tolist())
hid |= set(np.nonzero((pit | arm_in | leg_in)[B.F].all(1))[0].tolist())
waist_in = (B.P[:, 1] < WAIST + 0.05) & (B.P[:, 1] > HEM - 0.4) & ~B.isarm   # 셔츠 끝~벨트 사이 살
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
if NOSHIRT: meshes = meshes[1:]
print('shirt', len(spos), 'pants', len(ppos), 'belt', len(bpos), 'tris', len(sF) + len(pF) + len(bF), 'hidden body faces', len(hid))
json.dump({'shape': 'bare' if NOSHIRT else 'suit', 'meshes': meshes, 'hide': runs(hid)}, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
