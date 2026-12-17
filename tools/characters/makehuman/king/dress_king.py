# 왕 옷 입히기: python3 dress_king.py <리깅된 모델.json> <출력.json> <출력폴더> <왕 id>
# 1) 몸 그림(skin_base.png)에 옷을 3D 위치로 칠한다(윗옷·무늬·띠·목깃·장신구·수염 그늘)
# 2) 조각을 더한다: 긴 옷자락(skirt), 망토(cape), 수염(beard), 관·모자(hat). 그림은 칸 그림 한 장(king_gear.png)
import sys, os, json, math, numpy as np
from PIL import Image, ImageFilter
SRC, OUT, OD, KID = sys.argv[1:5]
K = json.load(open(os.environ.get('LOOKS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kings.json')))[KID]
d = json.load(open(SRC))
B = [b['name'] for b in d['bones']]; bi = {n: i for i, n in enumerate(B)}
BH = {b['name']: np.array(b['head']) for b in d['bones']}
m = [x for x in d['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos']); UV = np.array(m['uv']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
def wsum(pred):
    ok = np.array([pred(n) for n in B]); return (sw * ok[si]).sum(1)
W_hand = wsum(lambda n: n.startswith(('hand', 'index', 'middle', 'ring', 'pinky', 'thumb')))
W_head = wsum(lambda n: n == 'head')
W_neck = wsum(lambda n: n == 'neck_01')
W_leg = wsum(lambda n: n.startswith(('thigh', 'calf', 'foot', 'ball')))
W_arm = wsum(lambda n: n.startswith(('upperarm', 'lowerarm')))
W_cla = wsum(lambda n: n.startswith('clavicle'))
F = np.stack([W_hand, W_head, W_leg, W_arm, W_neck], 1)
x, y, z = P.T

# ---- 기준 자리(몸에서 잰다)
eyes = [mm for mm in d['meshes'] if mm['name'] == 'eyes'][0]; EP = np.array(eyes['pos'])
EYE_Y = EP[:, 1].mean(); EYE_Z = EP[:, 2].max()
hv = (W_head > 0.7)
TOP_Y = y[hv].max()
face = hv & (z > np.percentile(z[hv], 70))
CHIN_Y = y[hv & (z > EYE_Z - 0.6) & (np.abs(x) < 0.3)].min()
MOUTH_Y = CHIN_Y + 0.34 * (EYE_Y - CHIN_Y)
NOSE_Y = CHIN_Y + 0.58 * (EYE_Y - CHIN_Y)
FACE_Z = z[hv].max()
NECK_Y = BH['neck_01'][1]; SH_Y = BH['clavicle_l'][1]; CHEST_Y = BH['spine_03'][1] + 0.55 * (SH_Y - BH['spine_03'][1])
WAIST_Y = BH['spine_02'][1]; BELT_Y = 0.5 * (BH['spine_01'][1] + BH['spine_02'][1]); PELV_Y = BH['pelvis'][1]
KNEE_Y = BH['calf_l'][1]; ANK_Y = BH['foot_l'][1]; FLOOR_Y = y.min()
HU = (TOP_Y - CHIN_Y)   # 머리 높이(크기 기준)
HC = np.array([0, 0.5 * (TOP_Y + EYE_Y) - 0.1 * HU, np.median(z[hv])])
def head_sec(yy, band=0.08, src=None):
    """그 높이의 머리 단면 (반너비 x, 앞 z, 뒤 z)"""
    Q = src if src is not None else P[hv]
    k = np.abs(Q[:, 1] - yy) < band
    if k.sum() < 5: k = np.abs(Q[:, 1] - yy) < band * 3
    q = Q[k]; return np.abs(q[:, 0]).max(), q[:, 2].max(), q[:, 2].min()
HEADPTS = P[hv]
for mm in d['meshes']:
    if mm['name'] == 'hair': HEADPTS = np.vstack([HEADPTS, np.array(mm['pos'])[np.array(mm['pos'])[:, 1] > EYE_Y - 0.2]])
tor_m = (W_leg < .5) & (W_arm < .5) & (W_hand < .5) & (W_head < .3)
def body_sec(yy, band=0.12, legs=True):
    k = (np.abs(y - yy) < band) & (W_hand < .3) & (W_arm < .3) & (W_head < .5)
    if not legs: k &= W_leg < .5
    q = P[k]
    if len(q) < 5: return 1.0, 0.5, -0.5
    return np.abs(q[:, 0]).max(), q[:, 2].max(), q[:, 2].min()

# ---- 칸 그림(8×8칸, 한 칸 64px): 색·무늬
CELL = 64; NC = 8; ATL = np.zeros((NC * CELL, NC * CELL, 3), np.uint8); cells = {}
def cell(key, fill):
    if key in cells: return cells[key]
    n = len(cells); cx, cy = n % NC, n // NC
    yy_, xx_ = np.mgrid[0:CELL, 0:CELL] / (CELL - 1.0)
    ATL[cy * CELL:(cy + 1) * CELL, cx * CELL:(cx + 1) * CELL] = np.clip(fill(xx_, yy_), 0, 255).astype(np.uint8)
    cells[key] = (cx, cy); return cells[key]
def solid(c): return cell(('s',) + tuple(c), lambda u, v: np.ones(u.shape + (3,)) * np.array(c))
def stripes(c1, c2, n): return cell(('st', tuple(c1), tuple(c2), n), lambda u, v: np.where(((v * n) % 1 < 0.5)[..., None], np.array(c1), np.array(c2)) * np.ones(u.shape + (3,)))
def ermine(): return cell(('erm',), lambda u, v: np.where((((u * 4) % 1 - .5) ** 2 + (((v * 4) + 0.5 * (np.floor(u * 4) % 2)) % 1 - .5) ** 2 < 0.02)[..., None], np.array([20, 20, 20]), np.array([246, 244, 238])) * np.ones(u.shape + (3,)))
def fur(c): return cell(('fur',) + tuple(c), lambda u, v: np.array(c) * (0.8 + 0.4 * np.random.RandomState(1).rand(*u.shape))[..., None])
def UVc(key, u=0.5, v=0.5):
    cx, cy = key; return [(cx + 0.06 + 0.88 * u) / NC, 1 - (cy + 0.06 + 0.88 * v) / NC]
GOLD = [222, 178, 70]; GOLDM = dict(roughness=0.32, metalness=0.75)

# ---- 1) 몸 그림 칠하기
N = 2048
base = np.asarray(Image.open(OD + '/skin_base.png').convert('RGB').resize((N, N))).astype(float)
cloth_det = 0.93 + 0.07 * np.asarray(Image.fromarray((np.random.RandomState(3).rand(N // 8, N // 8) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)) / 255.
bare = set(K.get('bare', []))
TOP = K.get('top'); TRIM = np.array(K.get('trim') or [200, 170, 80.])
def col(c): return np.array(c, float)
def color(p, f, px):
    X, Y, Z = p[:, 0], p[:, 1], p[:, 2]; hand, head, leg, arm, neck = f.T
    c = base[px[:, 1], px[:, 0]].copy()
    c0 = c.copy()
    det = cloth_det[px[:, 1], px[:, 0]][:, None]
    torso = (hand < .5) & (head < .5) & (leg < .5) & (arm < .5) & (Y < NECK_Y + 0.1)
    arms = (arm >= .5) & (hand < .5)
    lap = (leg >= .5)
    ax_ = np.abs(X)
    if TOP is not None:
        t = col(TOP)
        top_m = torso & (Y < NECK_Y - 0.15 + 0.25 * (Z < 0)) & ('chest' not in bare)
        arm_m = arms & ('arms' not in bare)
        if K.get('pat') in ('cuirass',):   # 갑옷 흉갑: 팔은 맨살, 몸통만
            arm_m = arms & ('arms' not in bare) & (np.abs(X) < 2.6)
        c[top_m | arm_m] = (t * det[:, 0:1])[top_m | arm_m]
        pat = K.get('pat')
        if pat == 'roundel':   # 곤룡포 가슴·등·양 어깨 금빛 용 원
            for cx_, cy_, cz_ in [(0, CHEST_Y - 0.15, 1), (0, CHEST_Y - 0.15, -1), (1.35, SH_Y - 0.1, 0), (-1.35, SH_Y - 0.1, 0)]:
                if cz_ != 0:
                    r = np.sqrt(X ** 2 + (Y - cy_) ** 2); k = top_m & (r < 0.95) & (np.sign(Z - 0.1) == cz_)
                else:
                    r = np.sqrt((X - cx_) ** 2 + (Y - cy_) ** 2 + (np.clip(Z, -9, 9) * 0.3) ** 2); k = (top_m | arm_m) & (r < 0.6) & (Y > SH_Y - 0.8)
                ring = np.abs(r - (0.92 if cz_ else 0.57)) < 0.05
                c[k] = col(GOLD) * (0.8 + 0.3 * np.sin(np.arctan2(Y[k] - cy_, X[k] - cx_) * 3 + r[k] * 14))[:, None]
                c[k & ring] = col([250, 220, 120])
            # 옷깃(둥근 깃) 가장자리
            k = top_m & (np.abs(np.sqrt(X ** 2 * 1.4 + ((Y - NECK_Y + 0.3) * 1.2) ** 2) - 0.8) < 0.08) & (Z > 0)
            c[k] = TRIM
        elif pat == 'uniform':   # 군복: 앞 여밈 단추, 옷깃, 소매 끝, 조끼
            vest = col(K.get('vest', [240, 238, 232]))
            k = top_m & (Z > 0.2) & (np.abs(X) < 0.55 - 0.25 * np.clip((Y - BELT_Y) / (SH_Y - BELT_Y), 0, 1)) & (Y < SH_Y)
            c[k] = vest * det[k]
            lap_ = top_m & (Z > 0.2) & (np.abs(np.abs(X) - (0.62 - 0.25 * np.clip((Y - BELT_Y) / (SH_Y - BELT_Y), 0, 1))) < 0.13) & (Y > CHEST_Y - 1.0)
            c[lap_] = TRIM
            for yy_ in np.linspace(BELT_Y + 0.3, CHEST_Y + 0.4, 6):
                for sg in (-1, 1):
                    kb = top_m & (Z > 0.3) & (((X - sg * 0.8) ** 2 + (Y - yy_) ** 2) < 0.06 ** 2 * 4)
                    c[kb] = col(GOLD)
            c[top_m & (Y > NECK_Y - 0.45) & (Y < NECK_Y)] = TRIM   # 깃
            hw = BH['hand_l'][1] + 0.5
            c[arm_m & (np.linalg.norm(p - np.where(X[:, None] > 0, BH['hand_l'], BH['hand_r']), axis=1) < 1.1)] = TRIM   # 소매 끝
            ep = top_m & (np.abs(Y - SH_Y + 0.05) < 0.22) & (np.abs(np.abs(X) - 1.9) < 0.4)
            c[ep] = col(GOLD)   # 견장
        elif pat == 'ombre':   # 물든 셔츠(2026-12-16 메이파커 사진): 위 빨강→가운데 보라→아래 파랑, 앞 단추, 소매는 팔꿈치까지 걷음, 허리 앞 매듭
            O3 = [col(v) for v in K.get('ombre', [[214, 52, 70], [150, 72, 170], [80, 130, 214]])]
            def ob(yv):
                t_ = np.clip((SH_Y - yv) / max(SH_Y - (BELT_Y - 0.6), 1e-3), 0, 1)[:, None]
                return np.where(t_ < 0.5, O3[0] * (1 - 2 * t_) + O3[1] * 2 * t_, O3[1] * (2 - 2 * t_) + O3[2] * (2 * t_ - 1))
            km = top_m | arm_m; c[km] = (ob(Y) * det[:, 0:1])[km]
            if K.get('vclean'):   # 깃 둘레를 뼈 무게가 아닌 모양으로만 정해 V깃 선이 물결치지 않게(2026-12-17 메이4)
                kt = (hand < .5) & (leg < .5) & (arm < .5) & (Y < NECK_Y - 0.15 + 0.25 * (Z < 0)) & (Y > CHEST_Y - 0.6) & ('chest' not in bare)
                c[kt] = (ob(Y) * det[:, 0:1])[kt]; top_m = top_m | kt
            for yy_ in np.linspace(BELT_Y + 0.2, CHEST_Y + 0.5, 5):
                kb = top_m & (Z > 0.3) & ((X ** 2 + (Y - yy_) ** 2) < 0.028 ** 2 * 4); c[kb] = col([236, 110, 140])
            vy = Y - (CHEST_Y + 0.5); kv = top_m & (Z > 0.2) & (vy > 0) & (np.abs(X) < 0.08 + vy * 0.45)   # 앞이 V로 열린 깃
            c[kv] = c0[kv]
            hp_ = np.where(X[:, None] > 0, BH['hand_l'], BH['hand_r']); ep_ = np.where(X[:, None] > 0, BH['lowerarm_l'], BH['lowerarm_r'])
            dh = np.linalg.norm(p - hp_, axis=1); L_ = np.linalg.norm(hp_ - ep_, axis=1)
            c[arm_m & (dh < L_ * 0.92)] = c0[arm_m & (dh < L_ * 0.92)]   # 걷은 아래팔은 맨살
            kc = arm_m & (dh >= L_ * 0.92) & (dh < L_ * 1.12); c[kc] = col(K.get('cuff', [150, 180, 226])) * det[kc]   # 걷어 올린 소맷단
        elif pat == 'cardigan':   # 카디건(2026-12-16 메이파커): 앞이 열려 블라우스가 보이고, 여밈선에 단추
            bl = col(K.get('shirt', [244, 240, 232]))
            k = top_m & (Z > 0.2) & (np.abs(X) < 0.22 + 0.2 * np.clip((Y - CHEST_Y) / (NECK_Y - CHEST_Y), 0, 1)) & (Y > BELT_Y - 0.3)
            c[k] = bl * det[k]
            for yy_ in np.linspace(BELT_Y + 0.1, CHEST_Y + 0.3, 5):
                kb = top_m & (Z > 0.3) & (((X - 0.3) ** 2 + (Y - yy_) ** 2) < 0.055 ** 2 * 4); c[kb] = TRIM
            c[top_m & (Y < BELT_Y - 0.1) & (Y > BELT_Y - 0.45)] = TRIM * 0.9   # 밑단 골
            hw = BH['hand_l'][1]
            c[arm_m & (np.linalg.norm(p - np.where(X[:, None] > 0, BH['hand_l'], BH['hand_r']), axis=1) < 0.75)] = TRIM   # 소매 끝 골
        elif pat == 'lamellar' or pat == 'mail':
            u_ = (np.arctan2(X, Z) * 6) % 1; v_ = (Y * (5 if pat == 'lamellar' else 9)) % 1
            sh = 0.75 + 0.35 * np.where(pat == 'lamellar', (u_ < 0.85) * (v_ < 0.8), ((u_ * 2 % 1 - .5) ** 2 + (v_ - .5) ** 2) < 0.2)
            c[top_m | arm_m] = (t * sh[:, None])[top_m | arm_m]
            if pat == 'mail' and K.get('surcoat') is not None:
                sc = col(K['surcoat']); k = top_m & (Y < SH_Y - 0.5) & (np.abs(X) < 1.9)
                c[k] = sc * det[k]
                if K.get('lions'):   # 사자 세 마리 자리(금빛 줄)
                    for yy_ in (CHEST_Y + 0.05, CHEST_Y - 0.7, CHEST_Y - 1.45):
                        kk = k & (Z > 0) & (np.abs(Y - yy_) < 0.17) & (np.abs(X) < 0.75); c[kk] = col(GOLD)
        elif pat == 'cuirass':
            sh = 0.85 + 0.25 * np.clip(Z, -1, 1.5) / 1.5
            c[top_m] = (t[None] * sh[:, None])[top_m]
            ab = top_m & (Z > 0.2) & (Y < CHEST_Y - 0.3) & ((np.abs(X) < 0.05) | (np.abs(((Y - BELT_Y) * 2.2) % 1 - 0.5) < 0.04))
            c[ab] = t * 0.65
            c[top_m & (np.abs(Y - CHEST_Y + 0.2) < 0.05) & (Z > 0.3)] = t * 0.6
        elif pat in ('brocade', 'fleur', 'dragon', 'slash', 'deel'):
            if pat == 'brocade' or pat == 'fleur':
                u_ = (np.arctan2(X, Z + 0.3) * 5) % 1; v_ = (Y * (2.2 if pat == 'brocade' else 2.8) + 0.5 * (np.floor(np.arctan2(X, Z + 0.3) * 5) % 2)) % 1
                kk = (top_m | arm_m) & (((u_ - .5) ** 2 + (v_ - .5) ** 2) < (0.07 if pat == 'brocade' else 0.035))
                c[kk] = col(GOLD)
            if pat == 'dragon':   # 가슴 큰 금빛 용(구불 줄), 소매 끝 말굽 소매 색
                s_ = Y - CHEST_Y + 0.2; kk = top_m & (Z > 0.2) & (np.abs(s_) < 1.0) & (np.abs(X - 0.5 * np.sin(s_ * 4)) < 0.2)
                c[kk] = col(GOLD if TOP[0] < 150 else [200, 60, 40])
                kk = top_m & (Z > 0.2) & (((X - 0.45 * np.sin(s_ * 4 + 0.6)) ** 2 + (s_ - 0.75) ** 2) < 0.06)
                c[kk] = col([240, 220, 140] if TOP[0] < 150 else [230, 80, 50])
                c[arm_m & (np.linalg.norm(p - np.where(X[:, None] > 0, BH['hand_l'], BH['hand_r']), axis=1) < 0.9)] = TRIM
                c[top_m & (Y > NECK_Y - 0.45)] = TRIM
            if pat == 'slash':   # 튜더 옷: 가슴 세로 트임에 흰 천, 금 단추
                kk = (top_m | arm_m) & (np.abs(((np.arctan2(X, Z + 0.3) * 9) % 1) - .5) < 0.08) & ((Y * 3) % 1 < 0.5)
                c[kk] = col([240, 236, 226]); c[top_m & (Z > 0.2) & (np.abs(X) < 0.18) & (Y > BELT_Y)] = col(GOLD)
            if pat == 'deel':   # 몽골 델: 오른쪽으로 비스듬한 여밈
                kk = top_m & (Z > 0.2) & (np.abs((X + 0.0) - (-(Y - NECK_Y) * 0.55 - 0.1)) < 0.12) & (Y > CHEST_Y - 0.9)
                c[kk] = TRIM; c[top_m & (Y > NECK_Y - 0.35)] = TRIM
        if pat == 'suit':   # 양복: 흰 셔츠 V + 넥타이 + 깃
            vw = 0.5 - 0.42 * np.clip((SH_Y - Y) / (SH_Y - CHEST_Y + 0.8), 0, 1)
            k = top_m & (Z > 0.2) & (np.abs(X) < vw) & (Y > CHEST_Y - 0.9)
            c[k] = col(K.get('shirt', [244, 242, 236]))
            kt = k & (np.abs(X) < 0.09 + 0.04 * (Y < CHEST_Y)) & (Y < NECK_Y - 0.2); c[kt] = col(K.get('tie', [40, 30, 34]))
            kl = top_m & (Z > 0.2) & (np.abs(np.abs(X) - vw - 0.1) < 0.1) & (Y > CHEST_Y - 0.9); c[kl] = t * 0.7
            for yy_ in (BELT_Y + 0.3, BELT_Y + 0.75):
                c[top_m & (Z > 0.3) & ((X ** 2 + (Y - yy_) ** 2) < 0.012)] = t * 0.4
        if pat == 'plate':   # 판금 갑옷(은빛 띠 줄)
            sh = 0.75 + 0.3 * (np.clip(Z, -1, 1.5) / 1.5) + 0.12 * np.sin(Y * 9)
            c[top_m | arm_m] = (t[None] * sh[:, None])[top_m | arm_m]
        if pat == 'leather':
            c[top_m] = (t[None] * (0.85 + 0.15 * np.sin(Y * 20)[:, None]))[top_m]
        if pat in ('none', 'brocade', 'fleur'):
            k = top_m & (np.abs(np.sqrt(X ** 2 * 1.3 + ((Y - NECK_Y + 0.25)) ** 2) - 0.75) < 0.09) & (Z > 0)
            c[k] = TRIM
    if K.get('sash'):
        s_ = (X * 0.75 + (Y - CHEST_Y) * 0.65); kk = torso & (np.abs(s_) < 0.22) & (Y < SH_Y - 0.2) & (Y > BELT_Y)
        c[kk] = col(K['sash']) * det[kk]
    # 아랫도리(바지·장화)
    pants = col(K.get('pants') or K.get('tights') or (TOP if TOP is not None else [240, 236, 226]))
    lm = lap & ('legs' not in bare) & (not K.get('nude'))   # nude: 아랫도리 칠 안 함(메이 댄스 맨몸 바탕, 2026-12-17 메이4)
    if 'shin' in bare: lm &= Y > KNEE_Y + 0.2
    c[lm] = (pants * det[lm])
    if not K.get('nude'): c[torso & (Y < BELT_Y)] = (pants * det[torso & (Y < BELT_Y)]) if TOP is None or K.get('pants') or K.get('tights') else c[torso & (Y < BELT_Y)]
    if K.get('legpat') == 'plate':
        kk = lap & lm; c[kk] = (pants[None] * (0.75 + 0.3 * (np.clip(Z, -1, 1.5) / 1.5) + 0.12 * np.sin(Y * 9))[:, None])[kk]
    if K.get('boots'): kk = lap & (Y < KNEE_Y + 0.35); c[kk] = col(K['boots']) * det[kk]
    if K.get('sandal'):   # 샌들 끈
        kk = lap & (Y < ANK_Y + 0.9) & (((Y - ANK_Y) * 5 % 1) < 0.25); c[kk] = col(K['sandal'])
        c[lap & (Y < FLOOR_Y + 0.25)] = col(K['sandal'])
    if K.get('knot'):   # 셔츠 앞자락 매듭(허리 앞, 바지 위로 늘어진 두 끝)
        kc_ = col(K['knot'])
        kk = (hand < .5) & (arm < .5) & (head < .5) & (Z > 0.2) & (np.abs(X - 0.1) < 0.65 - 0.35 * np.clip(BELT_Y - Y, 0, 1.4)) & (Y < BELT_Y + 0.3) & (Y > BELT_Y - 0.2)
        kk &= ~((np.abs(X) < 0.08) & (Y < BELT_Y - 0.45))
        c[kk] = kc_ * det[kk]
    # 띠
    if K.get('belt'):
        kk = (hand < .5) & (arm < .5) & (np.abs(Y - BELT_Y) < 0.22) & (head < .5)
        c[kk] = col(K['belt']) * det[kk]
        if K.get('beltjade'):
            for a in np.linspace(-1.2, 1.2, 7):
                kk2 = kk & (np.abs(np.arctan2(X, Z) - a * 0.8) < 0.08); c[kk2] = col([150, 200, 170])
    # 이집트 넓은 목걸이
    if K.get('collar') == 'egypt':
        r = np.sqrt(X ** 2 + ((Y - NECK_Y) * 1.25) ** 2 * 1.0)
        kk = (torso | (neck > .3)) & (r < 1.55) & (Y < NECK_Y + 0.1) & (Y > NECK_Y - 1.4)
        band_ = (r * 7) % 1
        c[kk] = np.where((band_ < 0.5)[kk][:, None], col(GOLD), col([40, 90, 170]))
        c[kk & (np.abs(band_ - 0.5) < 0.12)] = col([190, 40, 40])
    if K.get('neckl'):   # 목걸이(진주·금)
        for rr, cc in ([(1.0, [246, 240, 230]), (1.25, GOLD)] if K['neckl'] == 1 else [(0.95, [250, 248, 242])] if K['neckl'] == 'pearl' else [(0.9, GOLD), (1.15, GOLD), (1.4, [220, 60, 60])]):
            r = np.sqrt(X ** 2 + ((Y - NECK_Y + 0.25) * 1.0) ** 2)
            kk = (torso | (neck > .3)) & (np.abs(r - rr) < 0.06) & (Z > -0.2) & (Y < NECK_Y)
            c[kk] = col(cc)
    if K.get('armband'):
        for yy_ in (SH_Y - 1.6,):
            kk = arms & (np.abs(np.where(X > 0, 1, -1) * 0 + Y - (yy_ - 0.0)) < 0.13); c[kk] = col(GOLD)
        kk = arms & (np.linalg.norm(p - np.where(X[:, None] > 0, BH['hand_l'], BH['hand_r']), axis=1) < 0.55) & (np.linalg.norm(p - np.where(X[:, None] > 0, BH['hand_l'], BH['hand_r']), axis=1) > 0.3)
        c[kk] = col(GOLD)
    if K.get('neck') == 'jabot':
        kk = (torso | (neck > .3)) & (Z > 0.2) & (np.abs(X) < 0.35) & (Y < NECK_Y + 0.05) & (Y > CHEST_Y - 0.2)
        c[kk] = col([248, 246, 240]) * (0.9 + 0.1 * np.sin(Y[kk] * 40))[:, None]
    if K.get('fleece'):
        kk = torso & (Z > 0.3) & (np.abs(X) < 0.15) & (np.abs(Y - CHEST_Y + 0.35) < 0.22); c[kk] = col(GOLD)
        kk = torso & (Z > 0) & (np.abs(np.sqrt(X ** 2 + (Y - NECK_Y + 0.3) ** 2) - 0.95) < 0.05); c[kk] = col(GOLD)
    # 수염 그늘(조각 아래 살이 비치지 않게)
    bd = K.get('beard', {}); bc = col(bd.get('col', [30, 26, 24]))
    s = bd.get('s', 'none')
    hd = (head > .4) | (neck > .4)
    if s in ('full', 'long', 'square'):
        kk = hd & (Z > HC[2] - 0.3) & (Y < MOUTH_Y + 0.05 + 0.45 * np.clip(np.abs(X) / 0.9, 0, 1)) & (Y > CHIN_Y - 0.5) & (np.abs(X) < 1.0)
        c[kk] = c[kk] * 0.4 + bc * 0.6
    if s in ('goatee', 'mus', 'thinmus', 'full', 'long', 'square'):
        th = 0.035 if s == 'thinmus' else 0.07
        kk = hd & (Z > FACE_Z - 0.55) & (np.abs(X) < 0.42) & (np.abs(Y - (MOUTH_Y + 0.14 - 0.1 * (np.abs(X) / 0.42) ** 2)) < th)
        c[kk] = bc
    if s in ('goatee',):
        kk = hd & (Z > FACE_Z - 0.6) & (np.abs(X) < 0.22) & (Y < MOUTH_Y - 0.12) & (Y > CHIN_Y - 0.1); c[kk] = bc
    # 머리털 칠(모자 아래 살이 보이는 곳·머리털 없는 왕): 이마 위·뒤통수
    hc_ = col(K.get('hairc', [30, 26, 24]))
    kk = (head > .5) & ((Y > EYE_Y + K.get('hairpaint_y', 0.55) + 0.2 * np.clip(Z - HC[2], 0, 2)) | ((Z < HC[2] - 0.35) & (Y > CHIN_Y + 0.1))) & (np.abs(X) < 2)
    if K.get('bald'): kk = kk & ~((Y > EYE_Y + 0.75) & (Z > HC[2] - 0.6))
    if K.get('hairpaint_x'): kk = kk & ((Z < HC[2] - 0.35) | (np.abs(X - K['hairpaint_x'][0]) < K['hairpaint_x'][1]) | (Y > EYE_Y + K.get('hairpaint_y2', 9)))   # 앞머리 빈 곳만 칠하기(메이, 2026-12-17)
    if not K.get('nohairpaint'): c[kk] = hc_ * (0.85 + 0.15 * det[kk])
    return c

img = np.zeros((N, N, 3)); have = np.zeros((N, N), bool)
U = np.stack([UV[:, 0] * (N - 1), (1 - UV[:, 1]) * (N - 1)], 1)
for t in I:
    a, b, cc = U[t]
    x0, y0 = np.floor(np.minimum(np.minimum(a, b), cc) - 1).astype(int).clip(0, N - 1)
    x1, y1 = np.ceil(np.maximum(np.maximum(a, b), cc) + 1).astype(int).clip(0, N - 1)
    gx, gy = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
    q = np.stack([gx.ravel() + .5, gy.ravel() + .5], 1)
    v0, v1 = b - a, cc - a; den = v0[0] * v1[1] - v1[0] * v0[1]
    if abs(den) < 1e-9: continue
    w = q - a; l1 = (w[:, 0] * v1[1] - v1[0] * w[:, 1]) / den; l2 = (v0[0] * w[:, 1] - w[:, 0] * v0[1]) / den; l0 = 1 - l1 - l2
    ins = (l0 > -1e-4) & (l1 > -1e-4) & (l2 > -1e-4)
    if not ins.any(): continue
    L = np.stack([l0, l1, l2], 1)[ins]; L = np.clip(L, 0, None); L /= L.sum(1, keepdims=True)
    p = L @ P[t]; f = L @ F[t]; px = q[ins].astype(int).clip(0, N - 1)
    img[px[:, 1], px[:, 0]] = color(p, f, px); have[px[:, 1], px[:, 0]] = True
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); mk = Image.fromarray((have * 255).astype(np.uint8))
for _ in range(8):
    blur = np.asarray(im.filter(ImageFilter.MaxFilter(3))).astype(float)
    mh = np.asarray(mk.filter(ImageFilter.MaxFilter(3))) > 0
    a = np.asarray(im).astype(float); a[~have & mh] = blur[~have & mh]; have = have | mh
    im = Image.fromarray(a.astype(np.uint8)); mk = Image.fromarray((have * 255).astype(np.uint8))
im.resize((1024, 1024), Image.LANCZOS).save(OD + '/skin.jpg', quality=92)

# ---- 1b) 옷 껍질(cloth): 옷 입은 곳의 살갗을 매끈하게 편 껍질을 몸 그림 그대로 씌운다(근육이 비치지 않게)
if K.get('cloth'):
    bare_ = set(K.get('bare', []))
    torso_v = (W_leg < .5) & (W_arm < .5) & (W_hand < .2) & (W_head < .2) & (y < NECK_Y - 0.1)
    arm_v = (W_arm >= .5) & (W_hand < .2)
    leg_v = (W_leg >= .5) & (y > ANK_Y + 0.4)
    use_m = np.zeros(len(P), bool)
    if K.get('top') is not None and 'chest' not in bare_: use_m |= torso_v
    if K.get('top') is not None and 'arms' not in bare_: use_m |= arm_v
    if K.get('pants') and 'legs' not in bare_: use_m |= leg_v | (torso_v & (y < BELT_Y))
    key_ = np.round(P, 4); _, inv_ = np.unique(key_, axis=0, return_inverse=True); inv_ = inv_.ravel()
    nrm_ = np.zeros((inv_.max() + 1, 3)); fn_ = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    for k in range(3): np.add.at(nrm_, inv_[I[:, k]], fn_)
    nrm_ /= np.linalg.norm(nrm_, axis=1, keepdims=True) + 1e-9
    tri_ = I[use_m[I].all(1)]; use = np.unique(tri_)
    remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
    ku = inv_[use]; uk, kinv = np.unique(ku, return_inverse=True)
    Q = np.zeros((len(uk), 3)); np.add.at(Q, kinv, P[use]); Q /= np.bincount(kinv)[:, None]
    Nk = nrm_[uk]; Q0 = Q.copy()
    tk = kinv[remap[tri_]]
    rr = np.concatenate([tk[:, 0], tk[:, 1], tk[:, 2], tk[:, 1], tk[:, 2], tk[:, 0]]); cc = np.concatenate([tk[:, 1], tk[:, 2], tk[:, 0], tk[:, 0], tk[:, 1], tk[:, 2]])
    pr_ = np.unique(np.stack([rr, cc], 1), axis=0); rr, cc = pr_[:, 0], pr_[:, 1]
    deg = np.bincount(rr, minlength=len(uk)).astype(float) + 1e-9
    def nbmean(Q_):
        o_ = np.zeros_like(Q_); np.add.at(o_, rr, Q_[cc]); return o_
    # 가장자리(소매 끝·목둘레)는 그대로 두어 몸에 붙게
    from collections import Counter
    ec = Counter(tuple(sorted(e)) for t_ in tk for e in ((t_[0], t_[1]), (t_[1], t_[2]), (t_[0], t_[2])))
    edge = np.zeros(len(uk), bool)
    for (a_, b_), n_ in ec.items():
        if n_ == 1: edge[a_] = edge[b_] = True
    for _ in range(K.get('cloth_smooth', 25)):
        Q = np.where(edge[:, None], Q, Q + 0.5 * (nbmean(Q) / deg[:, None] - Q))
    if K.get('cloth_normal'):   # 편 점이 옆으로 밀리면 그림(V깃 선 등)이 물결치므로 바깥 방향 이동만 남김(2026-12-17 메이4)
        Q = Q0 + Nk * ((Q - Q0) * Nk).sum(1)[:, None]
    off = K.get('cloth_off', 0.07)
    Qr = Q0.copy()
    for _ in range(K.get('cloth_flat', 0)):   # 기준 살갗을 조금 펴서 가슴 꼭지 같은 작은 돌기가 옷 위로 비치지 않게(2026-12-16 메이파커)
        Qr = np.where(edge[:, None], Qr, Qr + 0.5 * (nbmean(Qr) / deg[:, None] - Qr))
    push = np.maximum(0, ((Qr - Q) * Nk).sum(1))
    if K.get('cloth_cover'):   # 진짜 살갗도 덮기(2026-12-17 어려운 일 25 메이파커): 편 살갗만 보면 꼭지 끝이 옷을 뚫음 → 진짜 살 높이를 넘게 두고, 그 둘레를 완만하게(텐트) 이어 돌기가 덜 보이게
        pr0 = np.maximum(0, ((Q0 - Q) * Nk).sum(1)); pr = pr0.copy()
        for _ in range(int(K['cloth_cover'])):
            pr = np.where(edge, pr0, np.maximum(pr0, (nbmean(pr[:, None])[:, 0] / deg)))
        push = np.maximum(push, pr)
    push = push + off
    if K.get('cloth_taper'):   # 가장자리 몇 줄은 살에 붙게 낮춤(2026-12-17 메이4 옷매무새): 목둘레·소매 끝 껍질 가장자리가 떠서 톱니처럼 보이던 것. 그림은 몸과 같아 이음이 안 보임
        ring = np.where(edge, 0, 99).astype(float)
        for _ in range(int(K['cloth_taper'])):
            o_ = np.full(len(uk), 99.); np.minimum.at(o_, rr, ring[cc]); ring = np.minimum(ring, o_ + 1)
        push = push * np.clip(ring / float(K['cloth_taper']), 0.08, 1)
    Q = Q + Nk * push[:, None]
    m['pos_cloth'] = None
    NEWC = dict(name='cloth', pos=Q[kinv].round(4).tolist(), uv=UV[use].tolist(), idx=remap[tri_].ravel().tolist(), tex='skin.jpg', alpha=False, order=0,
                skinIndex=si[use].ravel().tolist(), skinWeight=sw[use].ravel().tolist())
    m.pop('pos_cloth')
else:
    NEWC = None
# ---- 2) 조각 만들기 도우미
NEW = []
def mesh(name, V, T, UVs, bones, mat=None, double=False):
    V = np.asarray(V, float); T = np.asarray(T, int).reshape(-1, 3)
    if isinstance(bones, str): bones = [bones] * len(V)
    six, swx = [], []
    for b_ in bones:
        if isinstance(b_, str): six += [bi[b_], 0, 0, 0]; swx += [1, 0, 0, 0]
        else:
            ks = list(b_.items())[:4]; ks += [(B[0], 0)] * (4 - len(ks)); tot = sum(v for _, v in ks)
            six += [bi[k] for k, _ in ks]; swx += [v / tot for _, v in ks]
    mt = dict(mat or {}); mt['double'] = True if double or mt.get('double') else False
    NEW.append(dict(name=name, pos=V.round(4).tolist(), uv=[list(u) for u in UVs], idx=T.ravel().tolist(), tex='king_gear.png', alpha=False, order=0,
                    skinIndex=six, skinWeight=swx, mat=mt))
def grid(rows, closed=True):
    """rows: (R, C, 3) 점. 삼각형을 이어 준다(바깥 면이 바깥을 보게 감기 방향 자동)"""
    R_, C_ = rows.shape[:2]; V = rows.reshape(-1, 3); T = []
    cc_ = C_ if closed else C_ - 1
    for i in range(R_ - 1):
        for j in range(cc_):
            a = i * C_ + j; b = i * C_ + (j + 1) % C_; c_ = a + C_; d_ = b + C_
            T += [(a, c_, b), (b, c_, d_)]
    return V, np.array(T)
def fix_out(V, T, center):
    T = T.copy()
    for k, (a, b, c_) in enumerate(T):
        n = np.cross(V[b] - V[a], V[c_] - V[a]); m_ = (V[a] + V[b] + V[c_]) / 3
        if np.dot(n, m_ - center) < 0: T[k] = (a, c_, b)
    return T
def lathe(prof, n=48, cz=None, sx=1.0, sz=1.0, top_mod=None, ang0=0.0):
    """prof: [(y, r)] 아래→위. 앞뒤 납작함 sz. top_mod(θ)로 맨 윗줄 높이를 바꿈"""
    cz = HC[2] if cz is None else cz
    th = np.linspace(0, 2 * np.pi, n, endpoint=False) + ang0
    rows = []
    for k, (yy, r) in enumerate(prof):
        yy_ = np.full(n, yy, float)
        if top_mod is not None and k == len(prof) - 1: yy_ = yy_ + top_mod(th)
        rows.append(np.stack([np.sin(th) * r * sx, yy_, cz + np.cos(th) * r * sz], 1))
    return np.array(rows), th
def uv_grid(R_, C_, key, vflip=False):
    out = []
    for i in range(R_):
        for j in range(C_):
            out.append(UVc(key, j / max(C_ - 1, 1), (i / max(R_ - 1, 1)) if not vflip else 1 - i / max(R_ - 1, 1)))
    return out
def box(c, sx_, sy_, sz_, V, T):
    o = len(V)
    for a in (-1, 1):
        for b in (-1, 1):
            for e in (-1, 1): V.append([c[0] + a * sx_, c[1] + b * sy_, c[2] + e * sz_])
    for q in [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]:
        a, b, c_, e = [o + i for i in q]; T += [(a, b, c_), (a, c_, e)]
def gem(c, r, V, T):
    o = len(V)
    for v_ in [(r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)]: V.append([c[0] + v_[0], c[1] + v_[1], c[2] + v_[2]])
    for a, b, c_ in [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]: T.append((o + a, o + b, o + c_))
def head_ring(yy, off):
    rx, zf, zb = head_sec(yy, src=HEADPTS); return rx + off, (zf - zb) / 2 + off, (zf + zb) / 2

# ---- 긴 옷자락
sk = K.get('skirt')
if sk:
    y0 = BELT_Y + 0.1
    hem = {'ankle': ANK_Y + 0.25, 'knee': KNEE_Y - 0.1, 'floor': FLOOR_Y + 0.12, 'calf': 0.5 * (KNEE_Y + ANK_Y), 'hip': PELV_Y - 0.9}[sk['hem']]
    if sk['hem'] == 'knee': hem = KNEE_Y + 0.15
    n = 56; R_ = 14; ys = np.linspace(y0, hem, R_)
    rows = []; rxs = []
    for i, yy in enumerate(ys):
        bx, bf, bb = body_sec(yy)
        t_ = i / (R_ - 1)
        rx = max(bx + 0.18, 0) + sk['flare'] * t_ ** 1.2 * 1.1
        rz_f = bf + 0.2 + sk['flare'] * t_ ** 1.3 * 1.0; rz_b = bb - 0.2 - sk['flare'] * t_ ** 1.3 * 0.9
        rxs.append(rx)
        th = np.linspace(0, 2 * np.pi, n, endpoint=False)
        cz = (rz_f + rz_b) / 2; rz = (rz_f - rz_b) / 2
        rows.append(np.stack([np.sin(th) * rx, np.full(n, yy), cz + np.cos(th) * rz], 1))
    # 위 단은 몸 안으로 살짝 묻는다
    rows = np.array(rows); rows[0, :, 0] *= 0.93; rows[0, :, 2] = (rows[0, :, 2] - rows[0, :, 2].mean()) * 0.93 + rows[0, :, 2].mean()
    # 닫힌 고리 + 이음매 복제(무늬 UV)
    rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False)
    T = fix_out(V, T, np.array([0, V[:, 1].mean(), rows[:, :, 2].mean()]))
    c_ = sk['col']; pat = sk.get('pat')
    if pat == 'strips': key = stripes(c_, [max(0, v - 50) for v in c_], 1)
    elif pat == 'pleat': key = cell(('pleat',), lambda u, v: np.array(c_) * (0.9 + 0.1 * np.sin(u * 60))[..., None])
    elif pat == 'floral': key = cell(('flo',) + tuple(c_), lambda u, v: np.where(((((u * 22) % 1 - .5) ** 2 + (((v * 16) + 0.5 * (np.floor(u * 22) % 2)) % 1 - .5) ** 2) < 0.06)[..., None], np.array(sk.get('dot', [250, 246, 236])), np.array(c_)) * np.ones(u.shape + (3,)))   # 잔꽃 무늬(2026-12-16 메이파커)
    elif pat == 'lamellar': key = cell(('lam',), lambda u, v: np.array(c_) * (0.75 + 0.35 * ((u * 24 % 1) < 0.85) * ((v * 6 % 1) < 0.8))[..., None])
    elif pat in ('brocade', 'fleur'): key = cell(('broc',) + tuple(c_), lambda u, v: np.where(((((u * 16) % 1 - .5) ** 2 + (((v * 5) + 0.5 * (np.floor(u * 16) % 2)) % 1 - .5) ** 2) < 0.05)[..., None], np.array(GOLD), np.array(c_)) * np.ones(u.shape + (3,)))
    elif pat == 'tartan': key = cell(('tar',) + tuple(c_), lambda u, v: (np.array(c_) * (0.55 + 0.45 * (((u * 8) % 1 < 0.5) ^ ((v * 4) % 1 < 0.5)))[..., None] + np.where((((u * 8) % 1 < 0.08) | ((v * 4) % 1 < 0.06))[..., None], np.array([200, 30, 30]), 0) * 0.6))
    elif pat == 'leather': key = cell(('lea',) + tuple(c_), lambda u, v: np.array(c_) * (0.7 + 0.35 * ((u * 18 % 1) < 0.88))[..., None])
    elif pat == 'waves': key = cell(('wav',), lambda u, v: np.where((v > 0.8)[..., None], np.where((np.sin(u * 120 + v * 30) > 0)[..., None], np.array([40, 60, 140]), np.array([240, 240, 240])), np.array(c_)) * np.ones(u.shape + (3,)))
    elif pat == 'dhoti': key = cell(('dho',), lambda u, v: np.where((v > 0.9)[..., None], np.array(GOLD), np.array(c_) * (0.9 + 0.1 * np.sin(u * 40))[..., None]) * np.ones(u.shape + (3,)))
    else: key = cell(('sk',) + tuple(c_), lambda u, v: np.where((v > 0.93)[..., None], np.array(TRIM), np.array(c_) * (0.92 + 0.08 * np.sin(u * 50))[..., None]) * np.ones(u.shape + (3,)))
    Rr, Cc = rows.shape[:2]
    UVs = uv_grid(Rr, Cc, key)
    # 뼈: 위는 골반, 아래로 갈수록 허벅지를 조금 섞는다
    bones = []
    for i in range(Rr):
        for j in range(Cc):
            t_ = i / (Rr - 1); wl = float(np.clip(0.5 + rows[i, j, 0] / (2 * max(rxs[min(i, len(rxs) - 1)], 0.5)), 0, 1)) ** 2
            wr = float(np.clip(0.5 - rows[i, j, 0] / (2 * max(rxs[min(i, len(rxs) - 1)], 0.5)), 0, 1)) ** 2; ss = wl + wr
            g_ = 0.2 * t_; bones.append({'pelvis': 1 - g_ + 1e-3, 'thigh_l': g_ * wl / ss + 1e-4, 'thigh_r': g_ * wr / ss + 1e-4})
    mesh('skirt', V, T, UVs, bones, double=True)

# ---- 망토
if K.get('knot'):   # 셔츠 앞자락 매듭 천 조각(2026-12-16 메이파커): 허리 앞 매듭 덩이 + 아래로 늘어진 두 자락
    kc_ = K['knot']; kkey = cell(('knot',) + tuple(kc_), lambda u, v: np.array(kc_) * (0.86 + 0.14 * np.sin(u * 9 + v * 3))[..., None] * np.ones(u.shape + (3,)))
    kx0 = 0.2; ky0 = BELT_Y - 0.15; bx_, bf_, _ = body_sec(ky0, legs=False); kz0 = bf_ + 0.08
    th = np.linspace(0, 2 * np.pi, 12, endpoint=False); ph = np.linspace(-np.pi / 2, np.pi / 2, 7)
    rows = np.array([[[kx0 + 0.34 * np.cos(a) * np.cos(b), ky0 + 0.24 * np.sin(b), kz0 + 0.12 * np.sin(a) * np.cos(b)] for a in th] for b in ph])
    V, T = grid(rows, closed=True); T = fix_out(V, T, np.array([kx0, ky0, kz0]))
    mesh('knot', V, T, [UVc(kkey, (j % 12) / 12, i / 6) for i in range(7) for j in range(12)], 'pelvis', double=True)
    def knot_front(x_, y_, z0_):
        k_ = (np.abs(P[:, 0] - x_) < 0.35) & (np.abs(P[:, 1] - y_) < 0.15) & (P[:, 2] > 0)   # 넓게 봐서 허벅지 사이 골을 건너뜀(자락이 꼬이지 않게)
        return max(P[k_, 2].max() if k_.any() else z0_ - 0.12, z0_ - 0.3)
    for sx_, ln, ang in (((-1, 0.7, 0.1), (1, 0.55, 0.06)) if K.get('knot_surf') else ((-1, 1.3, 0.35), (1, 1.0, 0.3))):   # 두 자락: 길이·기울기 조금씩 다르게(knot_surf: 짧고 넓게 늘어뜨림)
        R_ = 8; rows = []
        for i in range(R_):
            t_ = i / (R_ - 1); yy = ky0 - 0.12 - ln * t_
            _, fz, _ = body_sec(yy, legs=True)
            cx = kx0 + sx_ * (0.14 if K.get('knot_surf') else 0.22) + ang * t_ * ln * sx_; w = (0.26 * (1 - 0.3 * t_)) if K.get('knot_surf') else 0.2 * (1 - 0.5 * t_)
            if K.get('knot_surf'):   # 자락이 바지 속에 묻히지 않게 그 자리 몸 앞면 높이를 따라감(2026-12-17 메이4 옷매무새)
                rows.append([[cx + w * u_, yy, knot_front(cx + w * u_, yy, kz0) + 0.16 - 0.015 * abs(u_)] for u_ in (-1, -0.33, 0.33, 1)])
            else:
                rows.append([[cx + w * u_, yy, max(fz, kz0 - 0.12) + 0.05 - 0.02 * abs(u_)] for u_ in (-1, -0.33, 0.33, 1)])
        V, T = grid(np.array(rows), closed=False)
        mesh('knot', V, T, [UVc(kkey, j / 3, i / (R_ - 1)) for i in range(R_) for j in range(4)], 'pelvis', double=True)
cp = K.get('cape')
if cp:
    hem = {'floor': FLOOR_Y + 0.15, 'calf': 0.5 * (KNEE_Y + ANK_Y), 'knee': KNEE_Y - 0.2}[cp['hem']]
    R_ = 18; C_ = 25; ys = np.linspace(SH_Y + 0.35, hem, R_)
    wide = 1.25 if cp.get('wide') else 1.0
    rows = []
    for i, yy in enumerate(ys):
        t_ = i / (R_ - 1)
        span = np.radians(70 + 45 * min(1, t_ * 4))   # 뒤쪽을 감싸는 각(어깨에서는 좁게)
        a = np.linspace(-span, span, C_)
        bx, bf, bb = body_sec(min(yy, SH_Y - 0.3), legs=True) if yy > BELT_Y else body_sec(BELT_Y)
        rx = (2.05 if t_ < 0.05 else 2.5 + 0.6 * t_ + (0.35 if sk else 0)) * wide
        rz = 0.95 + 0.9 * t_ + (0.25 if sk else 0)
        cz = 0.15 - 0.2 * t_
        if i == 0: rx, rz = 1.35, 0.8
        rows.append(np.stack([np.sin(a) * rx, np.full(C_, yy), cz - np.cos(a) * rz], 1))
    rows = np.array(rows)
    V, T = grid(rows, closed=False)
    T = fix_out(V, T, np.array([0, V[:, 1].mean(), 0.6]))
    ck = cp['col']
    if cp.get('pat') == 'fleur':
        main = cell(('cfl',) + tuple(ck), lambda u, v: np.where(((((u * 10) % 1 - .5) ** 2 + (((v * 10) + 0.5 * (np.floor(u * 10) % 2)) % 1 - .5) ** 2) < 0.04)[..., None], np.array(GOLD), np.array(ck)) * np.ones(u.shape + (3,)))
    else: main = solid(ck)
    tk = {'ermine': ermine(), 'fur': fur([90, 70, 50]), 'gold': solid(GOLD)}.get(cp.get('trim'))
    UVs = []
    for i in range(R_):
        for j in range(C_):
            edge = (j in (0, C_ - 1) or i >= R_ - 2 or (j in (1, C_ - 2) and cp.get('trim') == 'ermine'))
            UVs.append(UVc(tk if (tk and edge) else main, j / (C_ - 1), i / (R_ - 1)))
    if cp.get('tablion'):   # 금 네모(타블리온)
        for i in range(5, 9):
            for j in range(2, 5): UVs[i * C_ + j] = UVc(solid(GOLD))
    bones = []
    for i in range(R_):
        for j in range(C_):
            t_ = i / (R_ - 1); bones.append({'spine_03': 1 - 0.6 * min(1, t_ * 1.6), 'spine_01': 0.6 * min(1, t_ * 1.6) + 1e-3})
    mesh('cape', V, T, UVs, bones, mat=(GOLDM if cp.get('metal') else None), double=True)

# ---- 수염 조각
bd = K.get('beard', {}); s = bd.get('s', 'none'); bcol = bd.get('col', [30, 26, 24])
bkey = cell(('beard',) + tuple(bcol), lambda u, v: np.array(bcol) * (0.8 + 0.35 * (np.sin(u * 90 + np.sin(v * 7) * 3) * 0.5 + 0.5))[..., None])
def beard_shell(mask_fn, th, drop, name, extra_drop=0.0, square=0.0):
    hd_ = (W_head + W_neck) > 0.6
    msk = mask_fn(x, y, z) * hd_
    use = np.where(msk > 0.02)[0]
    if len(use) < 10: return
    tri = I[(msk > 0.02)[I].all(1)]
    key = np.round(P, 4); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
    nrm = np.zeros((inv.max() + 1, 3)); fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    for k in range(3): np.add.at(nrm, inv[I[:, k]], fn)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9; Nn = nrm[inv]
    w_ = msk[use]; w_ = np.clip(w_, 0, 1); w_ = w_ * w_ * (3 - 2 * w_)
    below = np.clip((MOUTH_Y - y[use]) / (MOUTH_Y - CHIN_Y + 1e-6), 0, 1.6)
    hp = P[use] + Nn[use] * (th * w_)[:, None]
    hp[:, 1] -= drop * w_ * below ** 1.5
    hp[:, 2] += 0.35 * drop * w_ * below ** 1.5 * 0.3
    if square: hp[:, 0] *= 1 + square * w_ * below * 0.2
    remap = -np.ones(len(P), int); remap[use] = np.arange(len(use))
    t = remap[tri]
    UVs = [UVc(bkey, (xx_ + 1.2) / 2.4, np.clip((EYE_Y - yy_) / 3, 0, 1)) for xx_, yy_ in P[use][:, :2]]
    bones = [{'head': 1.0}] * len(use)
    mesh(name, hp, t, UVs, bones)
def jaw_mask(X, Y, Z):
    top = MOUTH_Y + 0.02 + 0.5 * np.clip(np.abs(X) / 0.95, 0, 1) ** 1.5
    m1 = np.clip((top - Y) / 0.12, 0, 1) * np.clip((Y - (CHIN_Y - 0.55)) / 0.2, 0, 1) * np.clip((Z - (HC[2] - 0.2)) / 0.3, 0, 1)
    lip = np.clip((np.sqrt((X / 0.36) ** 2 + ((Y - MOUTH_Y) / 0.11) ** 2) - 1) / 0.25, 0, 1) * 1.0
    return m1 * np.where(Z > FACE_Z - 0.7, lip, 1)
def chin_mask(X, Y, Z):
    return np.clip((MOUTH_Y - 0.12 - Y) / 0.1, 0, 1) * np.clip((Y - (CHIN_Y - 0.25)) / 0.15, 0, 1) * np.clip((0.33 - np.abs(X)) / 0.12, 0, 1) * (Z > FACE_Z - 0.75)
def mus_mask(X, Y, Z):
    yc = MOUTH_Y + 0.13 - 0.12 * (np.abs(X) / 0.45) ** 2
    return np.clip((0.07 - np.abs(Y - yc)) / 0.03, 0, 1) * np.clip((0.48 - np.abs(X)) / 0.1, 0, 1) * (Z > FACE_Z - 0.6)
if s in ('full', 'long', 'square'):
    beard_shell(jaw_mask, 0.09 if s == 'full' else 0.13, {'full': 0.25, 'long': 1.3, 'square': 1.1}[s] * bd.get('len', 1) / (1 if s == 'full' else 1.0), 'beard', square=(1 if s == 'square' else 0))
if s == 'goatee':
    beard_shell(chin_mask, 0.07, 0.9 * bd.get('len', 0.5), 'beard')
if s in ('goatee', 'mus', 'full', 'long', 'square'):
    beard_shell(mus_mask, 0.05, 0.0, 'mus')
if s == 'pharaoh':   # 가짜 수염: 턱 아래 가는 원통(줄무늬)
    key = stripes(bcol, [200, 170, 70] if bcol[2] > 120 else [30, 50, 130], 6)
    prof = [(CHIN_Y + 0.05, 0.1), (CHIN_Y - 0.15, 0.13), (CHIN_Y - 0.7, 0.15), (CHIN_Y - 0.8, 0.12)]
    rows, _ = lathe(prof[::-1], n=12, cz=FACE_Z - 0.55)
    rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False); T = fix_out(V, T, np.array([0, V[:, 1].mean(), FACE_Z - 0.55]))
    mesh('beard', V, T, uv_grid(*rows.shape[:2], key), 'head')

# ---- 관·모자
hat = K.get('hat') or {}
ht = hat.get('t')
BROW_Y = EYE_Y + 0.42
def add_lathe(name, prof, key, mat=None, top_mod=None, n=56, sx=1.0, sz=1.0, cz=None, double=True, vrep=False):
    rows, th = lathe(prof, n=n, top_mod=top_mod, sx=sx, sz=sz, cz=cz)
    rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False); T = fix_out(V, T, np.array([0, V[:, 1].mean(), HC[2] if cz is None else cz]))
    mesh(name, V, T, uv_grid(*rows.shape[:2], key, vflip=True), 'head', mat=mat, double=double)
def head_fit_prof(y_lo, y_hi, off, nrow=10, dome=True):
    """머리 모양에 맞춘 껍질 단면(아래→위). 반지름은 머리 단면의 반너비·앞뒤 평균"""
    prof = []
    for yy in np.linspace(y_lo, y_hi, nrow):
        rx, rz, cz = head_ring(min(yy, TOP_Y - 0.15), off)
        prof.append((yy, (rx, rz, cz)))
    return prof
def add_shell(name, y_lo, y_hi, off, key, mat=None, top_extra=0.25, n=56, back_lo=None, flare=0.0):
    """머리에 맞춘 둥근 모자 껍질. back_lo가 있으면 뒤·옆으로 아래 끝이 더 내려감"""
    R_ = 14; th = np.linspace(0, 2 * np.pi, n, endpoint=False); rows = []
    secs = [head_ring(yy, off) for yy in np.linspace(y_lo, TOP_Y - 0.2, R_)]
    for i in range(R_ + 4):
        if i < R_:
            t_ = i / (R_ - 1); rx, rz, cz = secs[i]; yy = y_lo + (TOP_Y - 0.2 - y_lo) * t_
            yy = np.full(n, yy)
            if back_lo is not None and i < 5:   # 뒤·옆 늘어짐
                bk = np.clip(-np.cos(th) * 1.4 + 0.3, 0, 1)
                yy = yy - bk * (y_lo - back_lo) * (1 - i / 5)
            fl = 1 + flare * (1 - t_) ** 2
            rows.append(np.stack([np.sin(th) * rx * fl, yy, cz + np.cos(th) * rz * fl], 1))
        else:   # 꼭대기 둥글게
            k = (i - R_ + 1) / 4.0; rx, rz, cz = secs[-1]; s_ = np.cos(k * np.pi / 2)
            rows.append(np.stack([np.sin(th) * rx * s_, np.full(n, TOP_Y - 0.2 + off + top_extra * np.sin(k * np.pi / 2)), cz + np.cos(th) * rz * s_], 1))
    rows = np.array(rows); rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False); T = fix_out(V, T, np.array([0, V[:, 1].mean() - 0.3, HC[2]]))
    mesh(name, V, T, uv_grid(*rows.shape[:2], key, vflip=True), 'head', mat=mat, double=True)
    return rows
def crown(y0, h, style, off=0.08, n=64):
    gk = solid(GOLD); rx, rz, cz = head_ring(y0, off)
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    if style == 'points': mod = lambda t: h * 0.9 * np.maximum(0, np.cos(t * 8 / 2) ** 2) ** 3
    elif style == 'crenel': mod = lambda t: h * 0.35 * ((np.sin(t * 9) > 0).astype(float))
    elif style == 'octa': mod = lambda t: h * 0.35 * (np.abs(np.cos(t * 4)) ** 0.3)
    else: mod = lambda t: 0 * t
    rows = []
    for k, yy in enumerate(np.linspace(y0, y0 + h, 6)):
        flare = 1 + 0.08 * k / 5 * (style == 'points')
        yy_ = np.full(n, yy) + (mod(th) * (k / 5) if k > 0 else 0)
        rows.append(np.stack([np.sin(th) * rx * flare, yy_, cz + np.cos(th) * rz * flare], 1))
    rows = np.array(rows); rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False); T = fix_out(V, T, np.array([0, y0, cz]))
    mesh('crown', V, T, uv_grid(*rows.shape[:2], gk), 'head', mat=GOLDM, double=True)
    # 보석
    GV, GT = [], []; cols_ = [[200, 30, 40], [40, 80, 200], [30, 160, 80]]
    jew = []
    for k_ in range(8):
        a = k_ * 2 * np.pi / 8
        c_ = [np.sin(a) * (rx + 0.04), y0 + h * 0.4, cz + np.cos(a) * (rz + 0.04)]
        gem(c_, 0.11, GV, GT); jew += [UVc(solid(cols_[k_ % 3]))] * 6
    mesh('jewels', GV, GT, jew, 'head', mat=dict(roughness=0.15, metalness=0.2))
    return rx, rz, cz
yhat = BROW_Y
if ht == 'crown':
    st = hat.get('style', 'points'); h = hat.get('h', 0.55)
    if st == 'byz': h = 0.5
    if hat.get('cap') or st in ('octa', 'byz', 'crenel'):
        add_shell('capin', yhat + 0.05, TOP_Y, 0.05, solid(hat.get('cap', [150, 26, 34])), top_extra=0.35)
    rx, rz, cz = crown(yhat, h, 'flat' if st == 'byz' else st)
    if st == 'byz':   # 진주 늘어뜨림(양옆)
        GV, GT, UVs = [], [], []
        for sg in (-1, 1):
            for j in range(3):
                for k_ in range(6):
                    gem([sg * (rx + 0.05), yhat - 0.15 - k_ * 0.17, cz + 0.35 - j * 0.28], 0.07, GV, GT); UVs += [UVc(solid([250, 248, 240]))] * 6
        mesh('pearls', GV, GT, UVs, 'head', mat=dict(roughness=0.2))
    if hat.get('arch'):
        GV, GT = [], []
        for a in np.linspace(-1, 1, 11):
            ang = a * np.pi / 2; box([0, yhat + h + 0.1 + np.cos(ang) * 0.55, cz + np.sin(ang) * rz * 0.95], 0.06, 0.06, 0.08, GV, GT)
        if hat.get('cross'):
            box([0, yhat + h + 0.95, cz], 0.05, 0.25, 0.05, GV, GT); box([0, yhat + h + 1.0, cz], 0.17, 0.05, 0.05, GV, GT)
        mesh('arch', GV, GT, [UVc(solid(GOLD))] * len(GV), 'head', mat=GOLDM)
elif ht == 'ikseon':   # 익선관: 검은 둥근 관 + 뒤로 높은 턱 + 위로 선 날개 둘
    blk = solid([22, 20, 24])
    add_shell('cap', BROW_Y - 0.05, TOP_Y, 0.06, blk, top_extra=0.1)
    rx, rz, cz = head_ring(TOP_Y - 0.4, 0.06)
    # 뒤 턱(높은 둥근 부분)
    prof = [(TOP_Y - 0.6, rx * 0.95), (TOP_Y + 0.25, rx * 0.92), (TOP_Y + 0.42, rx * 0.7), (TOP_Y + 0.5, 0.01)]
    add_lathe('cap2', prof, blk, sz=0.55, cz=cz - rz * 0.45, n=40)
    # 날개
    GV, GT, UVs = [], [], []
    for sg in (-1, 1):
        o = len(GV); cx_ = sg * rx * 0.55; cy_ = TOP_Y + 0.45; czz = cz - rz * 1.0
        ts = np.linspace(0, 2 * np.pi, 20, endpoint=False)
        GV.append([cx_, cy_ - 0.05, czz]); UVs.append(UVc(blk))
        for t_ in ts:
            px_ = 0.26 * np.cos(t_); py_ = 0.5 * np.sin(t_) * (1 + 0.25 * np.sin(t_))
            a_ = np.radians(28) * sg; qx = px_ * np.cos(a_) + py_ * np.sin(a_); qy = -px_ * np.sin(a_) + py_ * np.cos(a_)
            GV.append([cx_ + qx + sg * 0.1, cy_ + qy - 0.05, czz - 0.05]); UVs.append(UVc(blk))
        for k_ in range(20): GT.append((o, o + 1 + k_, o + 1 + (k_ + 1) % 20))
    mesh('wings', GV, GT, UVs, 'head', double=True)
elif ht == 'gat':   # 흑립: 넓은 챙 + 원통 꼭대기
    blk = solid([20, 18, 22])
    rx, rz, cz = head_ring(BROW_Y + 0.3, 0.06)
    add_shell('cap', BROW_Y + 0.25, TOP_Y, 0.05, blk, top_extra=0.05)
    add_lathe('brim', [(BROW_Y + 0.38, 2.3), (BROW_Y + 0.45, 1.6), (BROW_Y + 0.5, rx)], blk, cz=cz, n=64)
    add_lathe('crownhat', [(BROW_Y + 0.5, 0.72), (TOP_Y + 0.75, 0.62), (TOP_Y + 0.8, 0.01)], blk, cz=cz, n=40)
    if hat.get('feather'):
        GV, GT = [], []; box([0.75, TOP_Y + 0.9, cz - 0.1], 0.06, 0.7, 0.05, GV, GT)
        mesh('feather', GV, GT, [UVc(solid([230, 230, 220]))] * len(GV), 'head')
    # 갓끈(구슬)
    GV, GT = [], []
    for k_ in range(10):
        for sg in (-1, 1): gem([sg * (0.85 - k_ * 0.02), BROW_Y - 0.1 - k_ * 0.22, cz + 0.25 + k_ * 0.04], 0.06, GV, GT)
    mesh('beads', GV, GT, [UVc(solid([160, 40, 40]))] * len(GV), 'head')
elif ht == 'helmet':   # 철 투구 + 목 가리개 + 붉은 술
    mk_ = cell(('hl',), lambda u, v: np.array(hat['col']) * (0.75 + 0.35 * ((u * 30 % 1) < 0.85))[..., None])
    add_shell('helm', BROW_Y + 0.05, TOP_Y, 0.08, mk_, mat=dict(roughness=0.4, metalness=0.6), top_extra=0.35, back_lo=CHIN_Y - 0.2, flare=0.25)
    if hat.get('crest'):   # 앞뒤로 긴 볏(스파르타)
        GV, GT = [], []; rx, rz, cz = head_ring(TOP_Y - 0.3, 0.1)
        for a in np.linspace(-1.25, 1.35, 22):
            box([0, TOP_Y + 0.25 + np.cos(a) * 0.55, cz + np.sin(a) * (rz + 0.45)], 0.09, 0.32, 0.1, GV, GT)
        mesh('plume', GV, GT, [UVc(solid(hat['plume']))] * len(GV), 'head')
    elif hat.get('plume'):
        add_lathe('plume', [(TOP_Y + 0.3, 0.12), (TOP_Y + 0.7, 0.08), (TOP_Y + 1.0, 0.35), (TOP_Y + 1.4, 0.01)], solid(hat['plume']), n=20)
elif ht == 'scholar':   # 윤건: 위가 높고 뒤로 솟은 천 두건
    c0 = hat.get('col', [40, 40, 50]); key = cell(('sch',) + tuple(c0), lambda u, v: np.array(c0) * (0.85 + 0.15 * np.sin(u * 40))[..., None])
    add_shell('cap', BROW_Y + 0.05, TOP_Y, 0.07, key, top_extra=0.15)
    rx, rz, cz = head_ring(TOP_Y - 0.4, 0.07)
    add_lathe('cap2', [(TOP_Y - 0.5, rx * 0.95), (TOP_Y + 0.7, rx * 0.75), (TOP_Y + 0.78, 0.01)], key, sz=rz / rx * 0.8, cz=cz - 0.1, n=32)
elif ht == 'softcap':   # 천 두건(관우 녹색)
    c0 = hat.get('col', [40, 120, 70])
    add_shell('cap', BROW_Y + 0.0, TOP_Y, 0.08, solid(c0), top_extra=0.55, back_lo=NECK_Y + 0.3)
    GV, GT = [], []; rx, rz, cz = head_ring(BROW_Y + 0.2, 0.1)
    for sg in (-1, 1): box([sg * 0.35, NECK_Y + 0.1, cz - rz - 0.1], 0.12, 0.7, 0.03, GV, GT)
    mesh('ribbon', GV, GT, [UVc(solid(c0))] * len(GV), 'head')
elif ht == 'topknot':   # 상투(묶은 머리)
    rx, rz, cz = head_ring(TOP_Y - 0.2, 0.0)
    add_lathe('knot', [(TOP_Y - 0.15, 0.2), (TOP_Y + 0.1, 0.18), (TOP_Y + 0.15, 0.01)], solid(K.get('hairc', [20, 18, 16])), cz=cz - 0.15, n=16)
    GV, GT = [], []; box([0, TOP_Y + 0.08, cz + 0.15], 0.11, 0.09, 0.45, GV, GT)
    mesh('knot2', GV, GT, [UVc(solid(K.get('hairc', [20, 18, 16])))] * len(GV), 'head')
elif ht == 'widehat':   # 오딘의 넓은 챙 모자(챙이 처짐)
    c0 = hat.get('col', [70, 74, 84]); rx, rz, cz = head_ring(BROW_Y + 0.3, 0.07)
    key = cell(('wh',) + tuple(c0), lambda u, v: np.array(c0) * (0.85 + 0.15 * np.sin(u * 30))[..., None])
    add_shell('cap', BROW_Y + 0.15, TOP_Y, 0.07, key, top_extra=0.3)
    n = 64; th = np.linspace(0, 2 * np.pi, n, endpoint=False); rows = []
    for rr, dy in [(0.0, 0.0), (0.6, -0.05), (1.2, -0.3), (1.6, -0.55)]:
        droop = dy * (0.7 + 0.3 * np.cos(th))
        rows.append(np.stack([np.sin(th) * (rx + rr), BROW_Y + 0.28 + droop, cz + np.cos(th) * (rz + rr)], 1))
    rows = np.array(rows); rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False); T = fix_out(V, T, np.array([0, BROW_Y + 1.5, cz]))
    mesh('brim', V, T, uv_grid(*rows.shape[:2], key), 'head', double=True)
elif ht == 'lion':   # 사자 가죽 머리쓰개(헤라클레스)
    lc = [176, 130, 70]; key = cell(('lion',), lambda u, v: np.array(lc) * (0.75 + 0.35 * np.sin(u * 70 + np.sin(v * 9) * 4) ** 2)[..., None])
    add_shell('lionhood', BROW_Y + 0.1, TOP_Y, 0.16, key, top_extra=0.35, back_lo=SH_Y - 0.4, flare=0.5)
    rx, rz, cz = head_ring(BROW_Y + 0.4, 0.16); GV, GT = [], []
    box([0, BROW_Y + 0.35, cz + rz + 0.15], 0.45, 0.2, 0.25, GV, GT)   # 이마 위 코·주둥이
    for sg in (-1, 1): box([sg * rx * 0.7, TOP_Y + 0.2, cz + 0.2], 0.16, 0.18, 0.06, GV, GT)   # 귀
    mesh('lionface', GV, GT, [UVc(key)] * len(GV), 'head')
    GV, GT = [], []
    for sg in (-1, 1): box([sg * 0.5, NECK_Y - 0.4, body_sec(NECK_Y - 0.4)[1] + 0.12], 0.2, 0.35, 0.08, GV, GT)   # 앞발(가슴 앞 매듭)
    mesh('lionpaw', GV, GT, [UVc(key)] * len(GV), [{'spine_03': 1.0}] * len(GV))
elif ht == 'winged':   # 날개 달린 둥근 모자(헤르메스)
    c0 = hat.get('col', [200, 170, 90]); rx, rz, cz = head_ring(BROW_Y + 0.3, 0.07)
    add_shell('cap', BROW_Y + 0.15, TOP_Y, 0.07, solid(c0), top_extra=0.25, mat=GOLDM)
    add_lathe('brim', [(BROW_Y + 0.22, rx + 0.45), (BROW_Y + 0.3, rx)], solid(c0), sz=rz / rx, cz=cz, mat=GOLDM)
    GV, GT = [], []
    for sg in (-1, 1):
        o = len(GV); b0 = np.array([sg * rx, BROW_Y + 0.6, cz])
        GV += [b0, b0 + np.array([sg * 0.25, 0.9, -0.5]), b0 + np.array([sg * 0.15, 0.45, -0.75]), b0 + np.array([sg * 0.05, 0.1, -0.6])]
        GT += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    mesh('wings', GV, GT, [UVc(solid([250, 250, 246]))] * len(GV), 'head', double=True)
elif ht == 'darkcrown':   # 하데스: 검은 뾰족 관
    rx, rz, cz = crown(BROW_Y, 0.75, 'points')
    for mm in NEW:
        if mm['name'] == 'crown': mm['uv'] = [UVc(solid([40, 38, 46]))] * len(mm['pos'])
elif ht == 'fur':   # 몽골 모자: 흰 둥근 모자 + 털 챙
    add_shell('cap', BROW_Y, TOP_Y, 0.08, solid(hat['col']), top_extra=0.45)
    rx, rz, cz = head_ring(BROW_Y + 0.1, 0.1)
    add_lathe('furbrim', [(BROW_Y - 0.05, rx + 0.05), (BROW_Y + 0.25, rx + 0.3), (BROW_Y + 0.5, rx + 0.32), (BROW_Y + 0.55, rx)], fur(hat['fur']), sz=rz / rx, cz=cz)
elif ht == 'diadem':
    rx, rz, cz = head_ring(BROW_Y + 0.25, 0.08)
    add_lathe('diadem', [(BROW_Y + 0.2, rx), (BROW_Y + 0.36, rx)], solid(GOLD), mat=GOLDM, sz=rz / rx, cz=cz)
elif ht == 'laurel':   # 월계관: 금빛 초록 잎
    rx, rz, cz = head_ring(BROW_Y + 0.3, 0.08); GV, GT, UVs = [], [], []
    lk = solid([150, 160, 60])
    for row, yy in enumerate((BROW_Y + 0.25, BROW_Y + 0.42)):
        for k_ in range(26):
            a = (k_ + 0.5 * row) / 26 * 2 * np.pi
            if abs(np.cos(a) - 1) < 0.08: continue
            c_ = np.array([np.sin(a) * rx, yy, cz + np.cos(a) * rz]); tg = np.array([np.cos(a) * rx, 0, -np.sin(a) * rz]); tg /= np.linalg.norm(tg)
            up = np.array([0, 1, 0.]); o = len(GV)
            for pp in (c_ - tg * 0.18, c_ + up * 0.1, c_ + tg * 0.18, c_ - up * 0.06):
                GV.append(pp); UVs.append(UVc(lk))
            GT += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    mesh('laurel', GV, GT, UVs, 'head', double=True, mat=dict(roughness=0.4, metalness=0.4))
elif ht == 'nemes':   # 네메스 두건: 줄무늬 머리쓰개, 어깨 앞으로 늘어진 자락, 이마 코브라
    key = stripes(hat['c1'], hat['c2'], 10)
    add_shell('nemes', BROW_Y - 0.05, TOP_Y, 0.1, key, top_extra=0.15, back_lo=NECK_Y - 0.7, flare=0.6)
    rx, rz, cz = head_ring(EYE_Y, 0.1); GV, GT, UVs = [], [], []
    for sg in (-1, 1):   # 앞 자락
        o = len(GV)
        top_y, bot_y = EYE_Y - 0.3, SH_Y - 1.4
        for i, yy in enumerate(np.linspace(top_y, bot_y, 8)):
            bx, bf, bb = body_sec(yy) if yy < NECK_Y else (rx, cz + rz, 0)
            zz = max(bf, cz + 0.2) + 0.12 if yy < NECK_Y else cz + 0.2
            xin = sg * (rx * 0.9 + 0.25 * i / 7); xout = xin + sg * 0.75
            GV += [[xin, yy, zz], [xout, yy, zz - 0.1]]
            UVs += [UVc(key, 0, i / 7), UVc(key, 1, i / 7)]
        for i in range(7):
            a = o + 2 * i; GT += [(a, a + 2, a + 1), (a + 1, a + 2, a + 3)]
    mesh('lappets', GV, GT, UVs, [{'spine_03': 0.6, 'head': 0.4}] * len(GV), double=True)
    GV, GT = [], []; box([0, BROW_Y + 0.05, cz + rz + 0.08], 0.07, 0.2, 0.06, GV, GT); gem([0, BROW_Y + 0.28, cz + rz + 0.12], 0.1, GV, GT)
    mesh('uraeus', GV, GT, [UVc(solid(GOLD))] * len(GV), 'head', mat=GOLDM)
elif ht == 'bicorne':   # 이각모(옆으로 씀)
    blk = solid([18, 18, 20]); rx, rz, cz = head_ring(BROW_Y + 0.2, 0.06)
    th = np.linspace(0, np.pi, 30); R_ = 8; rows = []
    for i in range(R_):
        k = i / (R_ - 1); w_ = 2.0 * (1 - 0.12 * k); hgt = 1.05
        xs = -np.cos(th) * w_; ys = BROW_Y + 0.25 + np.sin(th) * hgt * (0.35 + 0.65 * np.sin(th) ** 0.5)
        zz = cz + (k - 0.5) * 2 * rz * (0.55 + 0.45 * np.sin(th))
        rows.append(np.stack([xs, ys, zz], 1))
    rows = np.array(rows); V, T = grid(rows, closed=False)
    T = fix_out(V, T, np.array([0, BROW_Y + 0.6, cz]))
    # 앞뒤 면(반달 판)을 채운다
    V = list(V); T = list(T)
    for r_ in (rows[0], rows[-1]):
        o = len(V)
        for pnt in r_: V.append(pnt); V.append([pnt[0] * 0.92, BROW_Y + 0.22, pnt[2]])
        for j in range(len(r_) - 1):
            a = o + 2 * j; T += [(a, a + 1, a + 2), (a + 1, a + 3, a + 2)]
    V = np.array(V); T = np.array(T)
    UVs = [UVc(blk)] * len(V)
    mesh('bicorne', V, T, UVs, 'head', double=True)
    GV, GT = [], []; box([1.0, BROW_Y + 1.0, cz + rz + 0.02], 0.18, 0.18, 0.03, GV, GT)
    box([1.0, BROW_Y + 1.0, cz + rz + 0.05], 0.1, 0.1, 0.03, GV, GT)
    mesh('cockade', GV, GT, [UVc(solid([40, 60, 160]))] * 8 + [UVc(solid([200, 30, 40]))] * 8, 'head')
elif ht == 'tricorne':
    blk = solid([18, 18, 20]); gtr = solid(GOLD)
    add_shell('cap', BROW_Y + 0.1, TOP_Y, 0.07, blk, top_extra=0.25)
    rx, rz, cz = head_ring(BROW_Y + 0.2, 0.07)
    n = 72; th = np.linspace(0, 2 * np.pi, n, endpoint=False); rows = []
    cor = np.abs(np.cos(1.5 * th)) ** 3
    for i, (yy, rr) in enumerate([(BROW_Y + 0.15, 0.0), (BROW_Y + 0.22, 0.55), (BROW_Y + 0.75, 0.75), (BROW_Y + 0.85, 0.72)]):
        r_ = rr * (0.55 + 0.75 * cor)
        rows.append(np.stack([np.sin(th) * (rx + r_), np.full(n, yy) + (0.15 * cor if i >= 2 else 0), cz + np.cos(th) * (rz + r_)], 1))
    rows = np.array(rows); rows = np.concatenate([rows, rows[:, :1]], 1)
    V, T = grid(rows, closed=False); T = fix_out(V, T, np.array([0, BROW_Y + 0.4, cz]))
    UVs = [UVc(gtr if i >= 3 else blk) for i in range(rows.shape[0]) for _ in range(rows.shape[1])]
    mesh('tricorne', V, T, UVs, 'head', double=True)
elif ht == 'flatcap':   # 넓적한 베레모(튜더)
    blk = solid([24, 22, 22]); rx, rz, cz = head_ring(BROW_Y + 0.5, 0.06)
    add_shell('cap', BROW_Y + 0.45, TOP_Y, 0.06, blk, top_extra=0.15)
    add_lathe('beret', [(TOP_Y - 0.25, rx), (TOP_Y - 0.1, rx + 0.55), (TOP_Y + 0.12, rx + 0.6), (TOP_Y + 0.25, rx + 0.2), (TOP_Y + 0.27, 0.01)], blk, sz=rz / rx, cz=cz)
    if hat.get('jewel'):
        GV, GT = [], []
        for k_ in range(14):
            a = k_ / 14 * 2 * np.pi; gem([np.sin(a) * (rx + 0.6), TOP_Y + 0.0, cz + np.cos(a) * (rz + 0.6) * 1.0], 0.07, GV, GT)
        mesh('capjewel', GV, GT, [UVc(solid(GOLD))] * len(GV), 'head', mat=GOLDM)
    if hat.get('feather'):
        GV, GT, UVs = [], [], []; o = 0
        pts = [[rx * 0.3, TOP_Y + 0.15, cz + rz * 0.6], [rx + 0.9, TOP_Y + 0.45, cz + 0.1], [rx + 0.6, TOP_Y - 0.05, cz - 0.3], [rx * 0.4, TOP_Y + 0.1, cz - 0.1]]
        GV = pts; GT = [(0, 1, 2), (0, 2, 3)]; mesh('feather', GV, GT, [UVc(solid([248, 248, 244]))] * 4, 'head', double=True)
elif ht == 'mian':   # 면류관: 검은 관 + 위 판 + 앞뒤 구슬줄
    blk = solid([20, 18, 22]); rx, rz, cz = head_ring(TOP_Y - 0.3, 0.06)
    add_shell('cap', BROW_Y + 0.1, TOP_Y, 0.06, blk, top_extra=0.3)
    GV, GT = [], []
    box([0, TOP_Y + 0.45, cz + 0.15], 0.75, 0.05, 1.45, GV, GT)
    mesh('board', GV, GT, [UVc(blk)] * len(GV), 'head')
    GV, GT, UVs = [], [], []; cs = [[200, 40, 40], [240, 230, 210], [60, 150, 110]]
    for sgz in (-1, 1):
        for j in range(9):
            xx_ = -0.68 + j * 0.17
            for k_ in range(7):
                gem([xx_, TOP_Y + 0.35 - k_ * 0.22, cz + 0.15 + sgz * 1.45], 0.065, GV, GT); UVs += [UVc(solid(cs[(k_ + j) % 3]))] * 6
    mesh('beads', GV, GT, UVs, 'head', mat=dict(roughness=0.2))
elif ht == 'qing':   # 청 겨울 관모: 위로 젖힌 털 챙 + 붉은 술 + 금 꼭지
    rx, rz, cz = head_ring(BROW_Y + 0.25, 0.08)
    add_shell('cap', BROW_Y + 0.2, TOP_Y, 0.07, solid([170, 30, 34]), top_extra=0.35)
    add_lathe('furbrim', [(BROW_Y + 0.05, rx + 0.05), (BROW_Y + 0.35, rx + 0.35), (BROW_Y + 0.6, rx + 0.42)], fur([50, 40, 34]), sz=rz / rx, cz=cz)
    add_lathe('tassel', [(BROW_Y + 0.6, rx + 0.1), (TOP_Y + 0.25, 0.4), (TOP_Y + 0.4, 0.01)], cell(('tas',), lambda u, v: np.array([200, 36, 40]) * (0.8 + 0.2 * np.sin(u * 200))[..., None]), sz=rz / rx, cz=cz)
    add_lathe('finial', [(TOP_Y + 0.35, 0.12), (TOP_Y + 0.55, 0.18), (TOP_Y + 0.75, 0.1), (TOP_Y + 0.95, 0.14), (TOP_Y + 1.15, 0.01)], solid(GOLD), mat=GOLDM, cz=cz, n=16)
elif ht in ('turbanbig', 'turban'):
    big = ht == 'turbanbig'; wc = [246, 244, 238] if big else hat.get('col', [240, 236, 226])
    rx, rz, cz = head_ring(BROW_Y + 0.2, 0.1)
    key = cell(('tb',) + tuple(wc), lambda u, v: np.array(wc) * (0.82 + 0.18 * np.sin((u * 14 + v * 5) * 2 * np.pi) ** 2)[..., None])
    if big:
        prof = [(BROW_Y - 0.05, rx), (BROW_Y + 0.6, rx + 0.55), (TOP_Y + 0.6, rx + 0.85), (TOP_Y + 1.4, rx + 0.4), (TOP_Y + 1.75, 0.01)]
    else:
        prof = [(BROW_Y - 0.05, rx), (BROW_Y + 0.4, rx + 0.3), (TOP_Y + 0.2, rx + 0.32), (TOP_Y + 0.5, rx * 0.6), (TOP_Y + 0.55, 0.01)]
    add_lathe('turban', prof, key, sz=rz / rx, cz=cz)
    GV, GT = [], []
    if big:
        add_lathe('tcap', [(TOP_Y + 1.6, 0.35), (TOP_Y + 1.95, 0.22), (TOP_Y + 2.05, 0.01)], solid([190, 40, 40]), cz=cz, n=20)
        gem([0, BROW_Y + 0.9, cz + rz + 0.6], 0.16, GV, GT)
    else:
        gem([0, BROW_Y + 0.45, cz + rz + 0.33], 0.14, GV, GT); box([0.08, TOP_Y + 0.55, cz + rz + 0.15], 0.04, 0.45, 0.03, GV, GT)
    mesh('tjewel', GV, GT, [UVc(solid([200, 30, 40]))] * 6 + [UVc(solid([250, 250, 246]))] * (len(GV) - 6), 'head', mat=dict(roughness=0.2))
elif ht == 'coifcrown':   # 사슬 두건 + 금관
    mail = cell(('mail',), lambda u, v: np.array([150, 150, 156]) * (0.7 + 0.4 * ((((u * 40) % 1 - .5) ** 2 + (((v * 30) % 1) - .5) ** 2) < 0.18))[..., None])
    rows = add_shell('coif', BROW_Y - 0.1, TOP_Y, 0.1, mail, mat=dict(roughness=0.4, metalness=0.6), top_extra=0.2, back_lo=NECK_Y - 0.6, flare=0.35)
    crown(BROW_Y + 0.15, 0.45, 'points', off=0.18)
elif ht == 'indian':   # 층층 금관
    rx, rz, cz = head_ring(BROW_Y + 0.2, 0.08)
    prof = [(BROW_Y, rx), (BROW_Y + 0.35, rx + 0.05), (BROW_Y + 0.4, rx * 0.95), (TOP_Y + 0.2, rx * 0.85), (TOP_Y + 0.25, rx * 0.7), (TOP_Y + 0.75, rx * 0.5), (TOP_Y + 0.8, rx * 0.35), (TOP_Y + 1.25, 0.06)]
    add_lathe('crown', prof, solid(GOLD), mat=GOLDM, sz=rz / rx, cz=cz)
    GV, GT = [], []
    for k_ in range(10):
        a = k_ / 10 * 2 * np.pi; gem([np.sin(a) * (rx + 0.08), BROW_Y + 0.2, cz + np.cos(a) * (rz + 0.08)], 0.1, GV, GT)
    mesh('jewels', GV, GT, [UVc(solid([200, 30, 50]))] * len(GV), 'head', mat=dict(roughness=0.15))

# ---- 안대(오딘): 왼눈 위 검은 판 + 끈
if K.get('eyepatch'):
    ex = EP[EP[:, 0] > 0]; c0 = ex.mean(0); GV = [[c0[0], c0[1], ex[:, 2].max() + 0.07]]; GT = []
    for k_ in range(18):
        a = k_ / 18 * 2 * np.pi; GV.append([c0[0] + 0.26 * np.cos(a), c0[1] + 0.2 * np.sin(a), ex[:, 2].max() + 0.03])
    for k_ in range(18): GT.append((0, 1 + k_, 1 + (k_ + 1) % 18))
    GT = fix_out(np.array(GV), np.array(GT), np.array([c0[0], c0[1], 0]))
    mesh('patch', GV, GT, [UVc(solid([18, 16, 16]))] * len(GV), 'head', double=True)
# ---- 망치(토르): 허리 오른쪽에 매단 묠니르
if K.get('hammer'):
    GV, GT = [], []; bx, bf, bb = body_sec(BELT_Y, legs=False)
    hx = -(bx + 0.2); hz = bf + 0.75; box([hx, BELT_Y - 1.35, hz], 0.62, 0.42, 0.36, GV, GT); nh = len(GV)
    box([hx, BELT_Y - 0.4, hz], 0.09, 0.6, 0.09, GV, GT)
    mesh('hammer', GV, GT, [UVc(solid([120, 124, 132]))] * nh + [UVc(solid([90, 60, 36]))] * (len(GV) - nh), 'pelvis', mat=dict(roughness=0.35, metalness=0.7))
# ---- 창(오딘 궁니르): 등에 비스듬히
if K.get('spear'):
    GV, GT, UVs = [], [], []
    top = np.array([2.4, SH_Y + 3.4, HC[2] - 1.5]); bot = np.array([-2.0, KNEE_Y - 0.8, HC[2] - 1.5]); dv = top - bot; L = np.linalg.norm(dv); dv /= L
    for i in range(70):
        box(bot + dv * (i + 0.5) / 70 * L, 0.09, 0.09, 0.09, GV, GT); UVs += [UVc(solid([100, 70, 44]))] * 8
    for i in range(6):
        w_ = 0.16 * (1 - i / 6) + 0.03; box(top + dv * (i * 0.12 + 0.06), w_, 0.07, 0.04, GV, GT); UVs += [UVc(solid([200, 204, 212]))] * 8
    mesh('spear', GV, GT, UVs, 'spine_03', mat=dict(roughness=0.4, metalness=0.5))
# ---- 손에 쥔 소품(오른손): 아래팔 방향과 나란히(서 있는 자세에서 아래팔이 곧게 내려오므로 소품도 곧게 섬)
pr = K.get('prop')
if pr:
    hb = BH['hand_r']; lb = BH['lowerarm_r']; mid = BH['middle_01_r']
    ax = hb - lb; ax /= np.linalg.norm(ax)          # 손 쪽(아래)으로 향함
    g0 = 0.5 * (hb + mid) + np.array([0, 0, 0.0])
    s1 = np.cross(ax, [0, 0, 1.0]); s1 /= np.linalg.norm(s1); s2 = np.cross(ax, s1)
    grip = g0 + s2 * 0.0 + np.array([0, 0, 0.28])
    GV, GT, UVs = [], [], []
    def seg(a, b, r, c, k=6):   # a→b 막대(육각 기둥)
        a = np.array(a); b = np.array(b); o = len(GV)
        for p_ in (a, b):
            for i in range(k):
                t = i / k * 2 * np.pi; GV.append(p_ + (s1 * np.cos(t) + s2 * np.sin(t)) * r); UVs.append(UVc(solid(c)))
        for i in range(k):
            j = (i + 1) % k; GT.extend([(o + i, o + k + i, o + j), (o + j, o + k + i, o + k + j)])
    up = -ax   # 위쪽
    ua = BH['upperarm_r']; arm_len = np.linalg.norm(lb - ua) + np.linalg.norm(grip - lb)
    gy = ua[1] - arm_len * 0.97   # 자세를 잡은 뒤 손 높이(어림)
    t = pr['t']; L_dn = (gy - FLOOR_Y) * 0.99; L_up = TOP_Y + pr.get('over', 1.2) - gy
    wood = pr.get('col', [110, 76, 46]); MET = [205, 208, 216]
    if t in ('spear', 'trident', 'bident', 'staff', 'caduceus'):
        seg(grip + ax * L_dn, grip + up * L_up, pr.get('r', 0.12), wood, k=8)
        tip = grip + up * L_up
        if t == 'spear':
            seg(tip, tip + up * 0.8, 0.26, MET, k=4); seg(tip + up * 0.8, tip + up * 1.4, 0.1, MET, k=4)
        if t in ('trident', 'bident'):
            pr_n = (-1, 0, 1) if t == 'trident' else (-1, 1)
            seg(tip - s1 * 0.55, tip + s1 * 0.55, 0.07, pr.get('metal', GOLD))
            for q in pr_n: seg(tip + s1 * 0.55 * q, tip + s1 * 0.55 * q + up * 1.1, 0.06, pr.get('metal', GOLD))
        if t == 'staff':   # 지팡이 머리 모양 st(2026-12-12 올드킹 "창말고 지팡이"): knob 옹이, curl 말린 끝, fork 갈라진 끝, gem 보석
            st = pr.get('st', 'knob'); W2 = [92, 62, 38]
            if st == 'knob':
                seg(tip - up * 0.15, tip + up * 0.15, 0.24, W2, k=8); seg(tip + up * 0.15, tip + up * 0.42, 0.17, W2, k=8)
            if st == 'curl':
                pts = [tip] + [tip + up * (0.55 * np.sin(a_)) + s1 * (0.42 * (1 - np.cos(a_))) * (1 - a_ / 9) for a_ in np.linspace(0.3, 5.2, 12)]
                for a, b in zip(pts[:-1], pts[1:]): seg(a, b, pr.get('r', 0.12) * 0.95, wood, k=8)
            if st == 'fork':
                for q, h in ((-1, 0.9), (1, 0.75), (0.2, 0.55)): seg(tip, tip + up * h + s1 * 0.38 * q, 0.08, wood, k=6)
            if st == 'gem':
                for q in (-1, 1): seg(tip, tip + up * 0.7 + s1 * 0.3 * q, 0.07, W2, k=6)
                seg(tip + up * 0.18, tip + up * 0.62, 0.2, [70, 170, 235], k=6)
        if t == 'caduceus':
            seg(tip, tip + up * 0.35, 0.2, GOLD)
            for q in (-1, 1): seg(tip + up * 0.1, tip + up * 0.45 + s1 * 0.7 * q, 0.06, [250, 250, 246])
    elif t == 'bolt':   # 번개: 지그재그 금빛
        pts = [grip + ax * 2.6, grip + ax * 1.6 + s1 * 0.6, grip + ax * 1.2 - s1 * 0.4, grip + up * 0.2, grip + up * 1.6 + s1 * 0.7, grip + up * 2.4 - s1 * 0.5, grip + up * 4.0 + s1 * 0.3]
        for a, b in zip(pts[:-1], pts[1:]): seg(a, b, 0.22, [255, 214, 60], k=8)
    elif t == 'club':   # 몽둥이: 아래로 굵어짐
        n_ = 8
        for i in range(n_):
            a = grip + up * 0.6 + ax * (i / n_) * (L_dn + 0.4); b = grip + up * 0.6 + ax * ((i + 1) / n_) * (L_dn + 0.4)
            seg(a, b, 0.16 + 0.4 * (i / n_), [100, 70, 44], k=8)
    mesh('prop', GV, GT, UVs, 'hand_r', mat=dict(roughness=0.4, metalness=0.3))
# ---- 소품: 허리에 찬 칼 두 자루(katana)
if K.get('katana'):
    GV, GT, UVs = [], [], []
    bx, bf, bb = body_sec(BELT_Y, legs=False)
    for ln, yo, xo in [(3.0, 0.05, 0.25), (2.1, -0.12, 0.38)]:
        h = np.array([bx + xo, BELT_Y + 0.3 + yo, bf + 0.35]); dv = np.array([0.05, -0.32, -1.0]); dv /= np.linalg.norm(dv)
        for i in range(16):
            t0 = i / 15 * ln - 0.7
            box(h + dv * t0, 0.06, 0.06, 0.08, GV, GT); UVs += [UVc(solid([200, 190, 170] if t0 < 0 else [24, 20, 22]))] * 8
    mesh('katana', GV, GT, UVs, 'pelvis')
d['meshes'] += NEW + ([NEWC] if NEWC else [])
Image.fromarray(ATL).save(OD + '/king_gear.png')
json.dump(d, open(OUT, 'w'), separators=(',', ':'))
print('dress', KID, 'meshes', [mm['name'] for mm in NEW], 'eyeY %.2f chin %.2f top %.2f mouth %.2f' % (EYE_Y, CHIN_Y, TOP_Y, MOUTH_Y))
