# 공주 캐릭터 3D 시안 (2026-12-11, 사용자 선택: 콘셉트 시안 docs/mockups/princess_char.png 후보 A 정통 드레스)
# python3 make_princess.py <기본 몸 폴더(room1009/outfits)> <출력폴더> <looks/이름.json>
# 결과: <출력>/princess.json + 그림. 사진: MHDIR=<출력> MODEL=princess.json python3 ../gallery/run.py ../jack/stand_shots.json <접두어>
# 지금은 케이의 게임용 기본 몸(base.json)을 빌려 쓴다(얼굴은 케이). 드레스는 ../outfits/cocktail.py를 길게 뽑은 뒤 종 모양으로 부풀린다.
# 드레스 속 다리 면은 지운다(걷거나 뛰어도 치마를 뚫고 나올 다리가 없음). scipy·PIL 필요
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../outfits'))
from garment import Body, vnormals, mesh_json, top_weights

D, OUT, LOOKF = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
L = dict(nk=3, hem=-7.7, rh=4.6, bell=2.2, fold=0.14, nf=12, puff=0.75, glove=0.55,
         gown=[255, 143, 192], bodice=[232, 71, 143], panel=[255, 222, 236], trim=[255, 195, 77],
         hair=[122, 74, 42], eye=[120, 78, 40], tiara=[255, 200, 70], gem=[255, 79, 163], bun=1, tiara_h=0.42)
L.update(json.load(open(LOOKF)))
YW = 2.8; NK = L['nk']; HEM = L['hem']
env = dict(os.environ, HEM=str(HEM), NK=str(NK), SLEEVE='1' if NK >= 3 else '0', FL='0.3', FLF='1.15', FOLD='0.0',
           HEMFOLLOW='0.1', PELM='0.7', TOPC='5.0', TOPS='5.0')
subprocess.run([sys.executable, os.path.join(H, '../outfits/cocktail.py'), D + '/base.json', OUT + '/gown_raw.json'], env=env, check=True, stdout=subprocess.DEVNULL)
B = json.load(open(D + '/base.json')); G = json.load(open(OUT + '/gown_raw.json')); bd = Body(B); g = G['meshes'][0]
P = np.array(g['pos'], float); F = np.array(g['idx']).reshape(-1, 3); UV = np.array(g['uv'], float)
C, R = 64, (52 if NK < 3 else 64); nb = R * (C + 1)

# 1) 치마를 종 모양으로: 허리 바로 아래에서 빨리 퍼지고 밑단은 거의 곧게 + 큰 주름
sk = np.zeros(len(P), bool); sk[:nb] = P[:nb, 1] < YW
zc = P[:nb][P[:nb, 1] < HEM + 0.2][:, 2].mean()
x, z = P[sk, 0], P[sk, 2] - zc; r = np.hypot(x, z); th = np.arctan2(x, z)
t = np.clip((YW - P[sk, 1]) / (YW - HEM), 0, 1)
rw = np.percentile(r[t < 0.03], 50)
bell = rw + (L['rh'] - rw) * (1 - (1 - t) ** L['bell'])
rn = np.maximum(r, bell) + L['fold'] * t ** 1.1 * (np.sin(L['nf'] * th + 0.7) + 0.35 * np.sin(2 * L['nf'] * th))
P[sk, 0] = np.sin(th) * rn; P[sk, 2] = zc + np.cos(th) * rn

# 2) 퍼프 소매: 캡 소매를 팔 축에서 바깥으로 부풀린다
if NK >= 3 and L['puff'] > 0:
    for sd in 'lr':
        b = bd.bone('upperarm_' + sd); h0 = np.array(b['head']); ax = np.array(b['tail']) - h0; ln = np.linalg.norm(ax); ax /= ln
        s = np.arange(len(P)) >= nb; s &= (P[:, 0] > 0) == (h0[0] > 0)
        q = P[s] - h0; tt = q @ ax; rad = q - tt[:, None] * ax
        lo, hi = tt.min(), tt.max(); u = (tt - lo) / (hi - lo)
        k = 1 + L['puff'] * np.sin(np.pi * np.clip(u, 0, 1)) ** 0.8
        P[s] = h0 + tt[:, None] * ax + rad * k[:, None]
N = vnormals(P, F); gi = np.unique(np.round(P, 4), axis=0, return_inverse=True)[1].ravel()
A = np.zeros((gi.max() + 1, 3)); np.add.at(A, gi, N); N = A[gi]; N /= np.linalg.norm(N, axis=1)[:, None] + 1e-12
# 치마는 골반에만 묶는다(다리를 따라 좌우로 갈라지지 않게). 허리 아래 조금은 원래 묶음과 섞는다
SI = np.array(g['skinIndex']).reshape(-1, 4); SW = np.array(g['skinWeight'], float).reshape(-1, 4)
WD = np.zeros((len(P), bd.NB)); np.add.at(WD, (np.arange(len(P))[:, None], SI), SW)
m_ = np.zeros(len(P)); m_[sk] = np.clip(t / 0.2, 0, 1); m_ = (m_ * m_ * (3 - 2 * m_))[:, None]
PW = np.zeros_like(WD); PW[:, bd.bn.index('pelvis')] = 1; WD = (1 - m_) * WD + m_ * PW
top, tw = top_weights(WD, bd.NB); g['skinIndex'] = top.ravel().tolist(); g['skinWeight'] = np.round(tw, 3).ravel().tolist()
g['pos'] = np.round(P, 4).tolist(); g['n'] = np.round(N, 2).ravel().tolist(); g['tex'] = 'gown.jpg'; g['name'] = 'gown'

# 3) 드레스 그림: u 0=등 가운데·0.5=앞 가운데, v는 높이(위 0.02 → 밑단 0.88), 소매 v 0.92~0.98
S = 1024; YMAX = {0: 5.15, 2: 5.3}.get(NK, 6.9); vw = 0.02 + 0.86 * (YMAX - YW) / (YMAX - HEM)
uu, vv = np.meshgrid((np.arange(S) + .5) / S, (np.arange(S) + .5) / S)
img = np.zeros((S, S, 3)) + L['gown']
ts = np.clip((vv - vw) / (0.88 - vw), 0, 1)
img *= (0.93 + 0.07 * np.sin(L['nf'] * 2 * np.pi * (uu - 0.5) + 0.7 + np.pi))[..., None] ** (ts[..., None] * 1.0)   # 주름 골은 조금 어둡게
pw = 0.018 + 0.034 * ts; dp = np.abs(uu - 0.5)
img = np.where(((dp < pw) & (vv > vw))[..., None], L['panel'], img)
img = np.where(((np.abs(dp - pw) < 0.004) & (vv > vw))[..., None], L['trim'], img)
img = np.where((vv < vw)[..., None], L['bodice'], img)
img = np.where(((vv < vw) & (dp < 0.012))[..., None], np.array(L['bodice']) * 0.82, img)        # 윗판 앞 가운데 선
img = np.where((np.abs(vv - vw) < 0.007)[..., None], L['trim'], img)                           # 금색 허리띠
sc = 0.862 - 0.012 * np.abs(np.sin(uu * np.pi * 28))                                              # 밑단 흰 물결 레이스
img = np.where(((vv > sc) & (vv < 0.9))[..., None], [255, 255, 255], img)
img = np.where(((vv > sc - 0.006) & (vv <= sc))[..., None], L['trim'], img)
img = np.where((vv > 0.9)[..., None], L['gown'], img)
img = np.where(((vv > 0.972) & (vv < 0.985))[..., None], [255, 255, 255], img)                 # 소매 끝 흰 단
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)[::-1]).save(OUT + '/gown.jpg', quality=90)   # 그림 줄은 아래가 v=0

# 4) 긴 장갑: 몸 그림에서 팔꿈치 위까지 흰색으로 칠한다
body = bd.mesh; bt = Image.open(os.path.join(D, body['tex'])).convert('RGB'); W_, H_ = bt.size; dr = ImageDraw.Draw(bt)
gl = bd.bonew(('lowerarm', 'hand', 'lowertwist', 'index', 'middle', 'pinky', 'ring', 'thumb')) > 0.5
for sd in 'lr':
    b = bd.bone('upperarm_' + sd); h0 = np.array(b['head']); ax = np.array(b['tail']) - h0; ln = np.linalg.norm(ax)
    tt = (bd.P - h0) @ ax / ln / ln
    gl |= (bd.bonew(('upperarm_' + sd, 'lowerarm_' + sd)) > 0.6) & (tt > L['glove'])
if L['glove'] < 1:
    buv = np.array(body['uv'], float)
    for f in bd.F[gl[bd.F].all(1)]:
        dr.polygon([(buv[i, 0] * W_, (1 - buv[i, 1]) * H_) for i in f], fill=(246, 244, 240), outline=(246, 244, 240))
if L.get('scalp'):   # 가닥 머리 사이로 살이 비치지 않게 머리카락 밑 두피를 머리색으로 칠한다
    from scipy.spatial import cKDTree
    hp_ = np.array(next(m for m in B['meshes'] if m['name'] == 'hair')['pos'], float); dh, _ = cKDTree(hp_).query(bd.P)
    sc_ = (dh < L['scalp']) & (bd.P[:, 1] > 7.0) & ~((bd.P[:, 2] > 0.55) & (bd.P[:, 1] < 7.95)); buv = np.array(body['uv'], float); col = tuple(int(c * 0.8) for c in L['hair'])
    for f in bd.F[sc_[bd.F].all(1)]:
        dr.polygon([(buv[i, 0] * W_, (1 - buv[i, 1]) * H_) for i in f], fill=col, outline=col)
bt.save(OUT + '/p_body.jpg', quality=90); body['tex'] = 'p_body.jpg'

# 5) 머리: 갈색으로 물들이고 정수리 뒤에 올림머리(둥근 쪽)
hm = next(m for m in B['meshes'] if m['name'] == 'hair'); hi = Image.open(os.path.join(D, hm['tex'])).convert('RGBA'); a = np.asarray(hi).astype(float)
lum = a[..., :3].mean(2, keepdims=True); mk_ = a[..., 3] > 128; lo_, hi_ = np.percentile(lum[mk_], 5), np.percentile(lum[mk_], 95)
tt_ = np.clip((lum - lo_) / max(hi_ - lo_, 1), 0, 1)   # 원래 그림이 검정·금발·얼룩이어도 같은 갈색 범위로(어두운 결 0.55 ~ 밝은 결 1.3)
a[..., :3] = np.clip((0.55 + 0.75 * tt_) * np.array(L['hair']), 0, 255)
Image.fromarray(a.astype(np.uint8)).save(OUT + '/p_hair.png'); hm['tex'] = 'p_hair.png'
HP = np.array(hm['pos'], float); extra = []
# 눈동자·눈썹 색: 파란 홍채를 갈색 계열로(채도 있는 곳만), 눈썹은 머리색에 맞춰 어둡게
import colorsys
if L.get('eye'):
    em = next(m for m in B['meshes'] if m['name'] == 'eyes'); ei = Image.open(os.path.join(D, em['tex'])).convert('RGBA'); hsv = np.asarray(ei.convert('RGB').convert('HSV')).astype(float)
    th_, ts_, _ = colorsys.rgb_to_hsv(*[c / 255 for c in L['eye']]); k_ = (hsv[..., 1] > 60) & (hsv[..., 0] > 70) & (hsv[..., 0] < 190)   # 파랑·초록 홍채만(흰자·실핏줄은 그대로)
    hsv[..., 0] = np.where(k_, th_ * 255, hsv[..., 0]); hsv[..., 1] = np.where(k_, np.clip(hsv[..., 1] * ts_ / 0.5, 0, 255), hsv[..., 1]); hsv[..., 2] = np.where(k_, hsv[..., 2] * L.get('eye_v', 0.9), hsv[..., 2])
    e2 = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGBA'); e2.putalpha(ei.getchannel('A')); e2.save(OUT + '/p_eyes.png'); em['tex'] = 'p_eyes.png'
bm = next((m for m in B['meshes'] if m['name'] == 'brows'), None)
if bm:
    bi = np.asarray(Image.open(os.path.join(D, bm['tex'])).convert('RGBA')).astype(float); bi[..., :3] = np.array(L['hair']) * 0.55
    Image.fromarray(bi.astype(np.uint8)).save(OUT + '/p_brows.png'); bm['tex'] = 'p_brows.png'
def ell(c, rad, nu=20, nv=12):
    u = np.linspace(0, 2 * np.pi, nu + 1); v = np.linspace(0, np.pi, nv + 1); uu_, vv_ = np.meshgrid(u, v)
    p = np.stack([np.sin(vv_) * np.sin(uu_), np.cos(vv_), np.sin(vv_) * np.cos(uu_)], -1) * rad + c
    uv = np.stack([uu_ / (2 * np.pi), vv_ / np.pi], -1); f = []
    for j in range(nv):
        for i in range(nu):
            a_ = j * (nu + 1) + i; f += [[a_, a_ + nu + 1, a_ + 1], [a_ + 1, a_ + nu + 1, a_ + nu + 2]]
    return p.reshape(-1, 3), uv.reshape(-1, 2), np.array(f)
def head_w(n):
    W = np.zeros((n, bd.NB)); W[:, bd.bn.index('head')] = 1; return W
if L['bun']:
    top = HP[:, 1].max(); p, uv, f = ell(np.array([0, top - 0.02, -0.42]), np.array([0.46, 0.38, 0.46]))
    rng = np.random.default_rng(2); st = np.zeros((64, 256, 3)) + np.array(L['hair']) * 0.95
    st *= (0.8 + 0.3 * rng.random((1, 256, 1))) * (0.92 + 0.12 * rng.random((64, 256, 1)))
    Image.fromarray(np.clip(st, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)).save(OUT + '/bun.jpg')
    extra.append(mesh_json('bun', p, uv[:, ::-1], f, head_w(len(p)), bd.NB, 'bun.jpg', {'rough': 0.6}))

# 6) 티아라: 머리 위 앞쪽 반 바퀴, 뾰족한 봉우리 7개(가운데가 가장 높음)
if L['tiara_h'] > 0:
    hc = np.array([0, 0, 0.1]); n = 85; ph = np.radians(np.linspace(-80, 80, n))
    TP_ = HP if L.get('tiara_on', 'hair') == 'hair' else bd.P[bd.P[:, 1] > 7.6]     # 'skull': 머리카락이 가닥·쪽이라 울퉁불퉁할 때는 머리뼈 모양에 얹는다
    yb0 = (HP[:, 1].max() - 0.33) if L.get('tiara_on', 'hair') == 'hair' else bd.P[:, 1].max() - 0.2
    HPk = HP; HP = TP_
    hx, hz = HP[:, 0] - hc[0], HP[:, 2] - hc[2]; ha = np.arctan2(hx, hz); hr = np.hypot(hx, hz); RRt = []
    for a_ in ph:
        yb = yb0 - 0.22 * (1 - np.cos(a_)); band = (np.abs(HP[:, 1] - yb) < 0.12) & (np.abs((ha - a_ + np.pi) % (2 * np.pi) - np.pi) < 0.2)
        RRt.append(hr[band].max() if band.any() else 0.75)
    RRt = np.convolve(np.pad(RRt, 6, mode='edge'), np.ones(13) / 13, 'valid') + L.get('tiara_off', 0.03)
    pk = np.linspace(-1, 1, 7); pts = []; uvs = []
    for i, a_ in enumerate(ph):
        yb = yb0 - 0.22 * (1 - np.cos(a_)); band = (np.abs(HP[:, 1] - yb) < 0.12) & (np.abs((ha - a_ + np.pi) % (2 * np.pi) - np.pi) < 0.2)
        rr = RRt[i]
        s = a_ / ph[-1]; d = np.abs(s - pk).min() / (pk[1] - pk[0]) * 2          # 0 봉우리 ~ 1 골
        hgt = L['tiara_h'] * (0.22 + (1 - d) * (0.78 if abs(s) < 0.05 else 0.5 * (1 - 0.35 * abs(s))))
        b_ = np.array([np.sin(a_) * rr, yb, hc[2] + np.cos(a_) * rr]); pts += [b_, b_ + [0, hgt, 0] - 0.12 * hgt * np.array([np.sin(a_), 0, np.cos(a_)])]
        uvs += [[i / (n - 1), 0.9], [i / (n - 1), 0.1]]
    f = []
    for i in range(n - 1): f += [[2 * i, 2 * i + 2, 2 * i + 1], [2 * i + 1, 2 * i + 2, 2 * i + 3]]
    t_ = np.zeros((32, 256, 3)) + L['tiara']; t_[9:21, 123:133] = L['gem']; t_[24:] *= 0.8
    Image.fromarray(t_.astype(np.uint8)).save(OUT + '/tiara.jpg')
    extra.append(mesh_json('tiara', np.array(pts), np.array(uvs), np.array(f), head_w(len(pts)), bd.NB, 'tiara.jpg', {'double': True, 'rough': 0.3}))

# 7) 합치기: 드레스에 가려진 몸 면을 지우고 한 파일로
kill = set(); hd = G.get('hide', [])
for i in range(0, len(hd), 2): kill.update(range(hd[i], hd[i] + hd[i + 1]))
idx = body['idx']; body['idx'] = [v for t_i in range(len(idx) // 3) if t_i not in kill for v in idx[3 * t_i:3 * t_i + 3]]
B['meshes'] = [m for m in B['meshes'] if m['name'] not in ('slippers', 'earrings')] + [g] + extra
for m in B['meshes']:
    m.pop('morph', None); s = os.path.join(D, m['tex']); d = os.path.join(OUT, m['tex'])
    if os.path.exists(s) and not os.path.lexists(d): os.symlink(os.path.abspath(s), d)
json.dump(B, open(OUT + '/princess.json', 'w'), separators=(',', ':')); os.remove(OUT + '/gown_raw.json')
print('princess', os.path.basename(LOOKF), {m['name']: len(m['idx']) // 3 for m in B['meshes']})
