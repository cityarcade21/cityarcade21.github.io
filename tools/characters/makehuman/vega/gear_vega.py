# 베가 머리 줄·은판·어깨 덮개 더하기: python3 gear_vega.py <r.json> <출력.json> <출력폴더>
# crest: 머리 가운데 살갗을 부풀린 흰 줄. plate: 머리 오른쪽(-x) 얇은 은판. gear: 왼어깨 덮개(공) + 호박색 점. 그림 vg_gear.png(은|강철|호박|흰)
import sys, json, os, numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); OUT = sys.argv[2]; OD = sys.argv[3]
B = [b['name'] for b in d['bones']]; bi = {n: i for i, n in enumerate(B)}; BH = {b['name']: np.array(b['head']) for b in d['bones']}
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
U_SIL, U_STL, U_AMB, U_WHT = [0.125, 0.5], [0.375, 0.5], [0.625, 0.5], [0.875, 0.5]
LOOK = dict(body='suit', crest=0.2, crestH=0.16, crestcol='w', plate=1)
if os.environ.get('VG_LOOK'): LOOK.update(json.load(open(os.environ['VG_LOOK'])))
g = np.zeros((8, 32, 3), np.uint8); g[:, :8] = [176, 184, 198]; g[:, 8:16] = [62, 68, 82]; g[:, 16:24] = LOOK.get('trim', [255, 190, 70]); g[:, 24:] = [244, 241, 250]
Image.fromarray(g).save(OD + '/vg_gear.png')
key = np.round(P, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
nrm = np.zeros((inv.max() + 1, 3)); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
for k in range(3): np.add.at(nrm, inv[I[:, k]], fn)
nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9; N = nrm[inv]
x, y, z = P.T; hd = (sw * (si == bi['head'])).sum(1) > 0.5

def shell(sel, off, uv, name, smooth=6):
    use = np.where(sel)[0]; tri = I[sel[I].all(1)]; remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
    hp = P[use] + N[use] * off[use][:, None]
    ku = inv[use]; uk, kinv = np.unique(ku, return_inverse=True); tr_ = kinv[remap[tri]]
    nb = [set() for _ in uk]
    for a_, b_, c_ in tr_:
        nb[a_].update((b_, c_)); nb[b_].update((a_, c_)); nb[c_].update((a_, b_))
    Q = np.zeros((len(uk), 3)); np.add.at(Q, kinv, hp); Q /= np.bincount(kinv)[:, None]
    for _ in range(smooth):
        A = np.array([Q[list(n)].mean(0) if n else Q[i] for i, n in enumerate(nb)]); Q = Q + 0.4 * (A - Q)
    return dict(name=name, pos=Q[kinv].round(4).tolist(), uv=[uv] * len(use), idx=remap[tri].ravel().tolist(), tex='vg_gear.png', alpha=False, order=0,
                skinIndex=si[use].ravel().tolist(), skinWeight=sw[use].ravel().tolist())
out = []
# 머리 줄: 가운데 선을 따라 따로 짠 매끈한 띠(2026-12-11 다듬기: 살갗을 부풀린 껍질은 앞 끝이 각졌음). 이마 위 → 정수리 → 목덜미
cw = LOOK['crest']; HV = P[hd & (np.abs(x) < 0.12)]; cy_, cz_ = 8.3, 0.2
th = np.arctan2(HV[:, 2] - cz_, HV[:, 1] - cy_); rr = np.hypot(HV[:, 2] - cz_, HV[:, 1] - cy_)
fr_ = HV[:, 2] > cz_; t0 = th[fr_][np.argmin(np.abs(HV[fr_, 1] - 8.6))]; t1 = th[~fr_][np.argmin(np.abs(HV[~fr_, 1] - 7.7))]
if t1 > 0: t1 -= 2 * np.pi
NS = 28; CV, CT = [], []
for i in range(NS + 1):
    t = i / NS; a_ = t0 + (t1 - t0) * t; da = np.abs((th - a_ + np.pi) % (2 * np.pi) - np.pi); r = rr[da < 0.12].max() if (da < 0.12).any() else rr[np.argmin(da)]
    h = LOOK['crestH'] * np.sin(np.pi * t) ** 0.6; wv = cw * (0.55 + 0.45 * np.sin(np.pi * t) ** 0.5)
    for xx, dr in ((-wv, -0.1), (-wv * 0.85, h * 0.7), (-wv * 0.45, h), (wv * 0.45, h), (wv * 0.85, h * 0.7), (wv, -0.1)):
        CV.append([xx, cy_ + (r + dr) * np.cos(a_), cz_ + (r + dr) * np.sin(a_)])
    if i:
        for j in range(5):
            p0 = (i - 1) * 6 + j; p1 = i * 6 + j; CT += [(p0, p1, p1 + 1), (p0, p1 + 1, p0 + 1)]
CV = np.array(CV); CT = [tt if np.dot(np.cross(CV[tt[1]] - CV[tt[0]], CV[tt[2]] - CV[tt[0]]), CV[list(tt)].mean(0) - np.array([0, cy_, cz_])) > 0 else (tt[0], tt[2], tt[1]) for tt in CT]
out.append(dict(name='crest', pos=CV.round(4).tolist(), uv=[U_WHT if LOOK['crestcol'] == 'w' else U_AMB] * len(CV), idx=np.array(CT).ravel().tolist(), tex='vg_gear.png', alpha=False, order=0,
                skinIndex=[bi['head'], 0, 0, 0] * len(CV), skinWeight=[1, 0, 0, 0] * len(CV)))
if LOOK['plate']:
    lim = 8.34 + 0.75 * np.clip(z - 0.35, 0, 2) - 0.3 * np.clip(-z, 0, 1)
    px_ = np.abs(x) if LOOK['plate'] == 2 else -x
    on = hd & (px_ > cw + 0.02) & (y > lim - 0.04) & (y > 7.92)
    out.append(shell(on, 0.045 * np.clip((y - lim + 0.04) / 0.1, 0.3, 1), U_SIL, 'plate', 8))
# 어깨 덮개: 공 + 호박색 점
def sphere(c, r, uv, V, T, UVs, n=10):
    o = len(V)
    for i in range(n + 1):
        th = np.pi * i / n
        for j in range(n * 2):
            ph = np.pi * j / n; V.append(c + r * np.array([np.sin(th) * np.cos(ph), np.cos(th), np.sin(th) * np.sin(ph)])); UVs.append(uv)
    for i in range(n):
        for j in range(n * 2):
            a = o + i * n * 2 + j; b = o + i * n * 2 + (j + 1) % (n * 2); T += [(a, b, a + n * 2), (b, b + n * 2, a + n * 2)]
# 장갑판(2026-12-11 사용자: "옷이 아니고 사이보그로"): 가슴·골반·위팔·아래팔·허벅지·정강이에 두께 있는 판을 올리고, 관절·배·목은 속 뼈대(칠)가 드러나게 둔다
if LOOK.get('plates'):
    pc = np.zeros((4, 16, 3), np.uint8); pc[:, :8] = LOOK.get('platecol', [58, 62, 78]); pc[:, 8:] = LOOK.get('trim', [63, 240, 255]); Image.fromarray(pc).save(OD + '/vg_plate.png')
    def wsum(pred):
        ok = np.array([pred(n) for n in B]); return (sw * ok[si]).sum(1)
    FING = ('hand', 'index', 'middle', 'ring', 'pinky', 'thumb')
    w_hand = wsum(lambda n: n.startswith(FING)); w_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm'))); w_leg = wsum(lambda n: n.startswith(('thigh', 'calf', 'foot', 'ball')))
    TH = LOOK.get('plateH', 0.1)
    def bev(t, a, b, w=0.14): return np.clip(np.minimum(t - a, b - t) / w, 0, 1) ** 0.5   # 끝에서 몸으로 내려앉는 모서리
    def plate(sel, off, name, glow=None):
        o_ = shell(sel, off, [0.25, 0.5], name, 2); o_['tex'] = 'vg_plate.png'
        if glow is not None:
            use = np.where(sel)[0]; o_['uv'] = [[0.75, 0.5] if glow[i] else [0.25, 0.5] for i in use]
        out.append(o_)
    tor = (w_arm < 0.3) & (w_hand < 0.1) & (w_leg < 0.5) & ~hd
    # 가슴판(앞뒤 한 벌) + V 빛 줄
    sel = tor & (y > 4.7) & (y < 6.5); vn = 6.25 - 0.9 * np.clip(1 - np.abs(x) / 0.85, 0, 1)
    plate(sel, TH * bev(y, 4.7, 6.5), 'armor_chest')
    FB = np.where(tor & (z > 0.3) & (y > 4.9) & (y < 6.6))[0]; VV, VT_, VS, VW = [], [], [], []
    NV_ = 40
    for i in range(NV_ + 1):
        xx = -1.12 + 2.24 * i / NV_; yc = 6.22 - 0.85 * max(0, 1 - abs(xx) / 0.85)
        for dy in (-0.075, 0.075):
            dd = (P[FB, 0] - xx) ** 2 + (P[FB, 1] - yc - dy) ** 2; k = FB[np.argsort(dd)[:3]]
            VV.append([xx, yc + dy, P[k, 2].max() + TH + 0.035]); VS.append(si[k[0]]); VW.append(sw[k[0]])
        if i: o = (i - 1) * 2; VT_ += [(o, o + 2, o + 3), (o, o + 3, o + 1)]
    VV = np.array(VV); VV[:, 2] = np.convolve(np.pad(VV[:, 2], 4, mode='edge'), np.ones(9) / 9, 'valid')
    out.append(dict(name='armor_glow', pos=VV.round(4).tolist(), uv=[[0.75, 0.5]] * len(VV), idx=np.array(VT_).ravel().tolist(), tex='vg_plate.png', alpha=False, order=0,
                    skinIndex=np.array(VS).ravel().tolist(), skinWeight=np.array(VW).ravel().tolist()))
    # 골반판
    sel = (w_arm < 0.3) & (w_hand < 0.1) & (y > 0.75) & (y < 2.55)
    plate(sel, TH * bev(y, 0.75, 2.55), 'armor_hip', (np.abs(y - 2.3) < 0.1) & (np.abs(x) < 0.3) & (z > 0.4))
    SH = BH['upperarm_l']; EL = BH['lowerarm_l']; HA = BH['hand_l']; le = np.linalg.norm(EL - SH); lh = le + np.linalg.norm(HA - EL)
    for sg, nm in ((1, 'l'), (-1, 'r')):
        s = np.linalg.norm(P - SH * np.array([sg, 1, 1]), axis=1); ar = (sg * x > 0) & (w_arm > 0.5) & (w_hand < 0.3)
        plate(ar & (s > 0.6) & (s < le - 0.3), TH * 0.8 * bev(s, 0.6, le - 0.3), 'armor_ua_' + nm)
        plate(ar & (s > le + 0.3) & (s < lh - 0.25), TH * 0.8 * bev(s, le + 0.3, lh - 0.25), 'armor_fa_' + nm)
        lg = (sg * x > 0) & (w_leg > 0.5)
        lx = np.where(y < -2.3, 1.5, 1.0 + 0.25 * (2.5 - y) / 4.8); la = np.degrees(np.arctan2(np.abs(x) - lx, z - 0.25))
        plate(lg & (y > -2.45) & (y < 0.55), TH * bev(y, -2.45, 0.55), 'armor_th_' + nm, (la > 78) & (la < 96) & (y < 0.2) & (y > -2.1))
        plate(lg & (y > -5.75) & (y < -3.45), TH * bev(y, -5.9, -3.45), 'armor_sh_' + nm)
for sg in ((1, -1) if LOOK['body'] != 'suit' else (1,)):
    V, T, UVs = [], [], []
    cen = BH['upperarm_l'] * np.array([sg, 1, 1]) + np.array([0.12 * sg, 0.05, 0]); c2 = cen + np.array([0.12 * sg, 0.05, 0.47])
    sphere(cen, 0.56, U_STL, V, T, UVs); sphere(c2, 0.15, U_AMB, V, T, UVs, 6)
    V = np.array(V); T = np.array(T)
    for k, (a, b, c) in enumerate(T):
        cc = cen if a < 11 * 20 else c2; n_ = np.cross(V[b] - V[a], V[c] - V[a])
        if np.dot(n_, (V[a] + V[b] + V[c]) / 3 - cc) < 0: T[k] = (a, c, b)
    ua = bi['upperarm_l' if sg > 0 else 'upperarm_r']
    out.append(dict(name='gear' if sg > 0 else 'gear2', pos=V.round(4).tolist(), uv=UVs, idx=T.ravel().tolist(), tex='vg_gear.png', alpha=False, order=0,
                    skinIndex=[ua, 0, 0, 0] * len(V), skinWeight=[1, 0, 0, 0] * len(V)))
for mm in d['meshes']:
    if mm['name'] == 'shoes':
        sp_ = np.array(mm['pos']); top = sp_[:, 1].max(); k = sp_[:, 1] > top - 0.3; sp_[k, 1] += 0.22 * np.clip((sp_[k, 1] - top + 0.3) / 0.25, 0, 1); mm['pos'] = sp_.round(4).tolist()
# 같은 그림을 쓰는 부품은 한 덩어리로(게임에서 그리는 횟수 줄임): armor(판 + 가슴 빛 줄), gear(머리 줄·은판·어깨 덮개)
def merge(name, parts):
    if not parts: return []
    M = dict(name=name, pos=[], uv=[], idx=[], tex=parts[0]['tex'], alpha=False, order=0, skinIndex=[], skinWeight=[])
    for q in parts:
        o = len(M['pos']); M['pos'] += q['pos']; M['uv'] += q['uv']; M['idx'] += [i + o for i in q['idx']]; M['skinIndex'] += q['skinIndex']; M['skinWeight'] += q['skinWeight']
    return [M]
out = merge('armor', [o for o in out if o['name'].startswith('armor')]) + merge('gear', [o for o in out if not o['name'].startswith('armor')])
d['meshes'] += out
json.dump(d, open(OUT, 'w')); print('gear', [(o['name'], len(o['pos'])) for o in out])
