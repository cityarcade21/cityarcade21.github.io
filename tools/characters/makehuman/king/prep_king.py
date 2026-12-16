# 왕 한 명의 체형 설정(cfg.json)과 기본 그림(피부·머리·눈·신발)을 만든다: python3 prep_king.py <sys 재료> <출력폴더> <왕 id>
import sys, json, os, glob, numpy as np
from PIL import Image
S, O, KID = sys.argv[1], sys.argv[2], sys.argv[3]
K = json.load(open(os.environ.get('LOOKS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kings.json')))[KID]
SX = K.get('sex', 'male')
os.makedirs(O, exist_ok=True)
# ---- 체형 목표값: 나이(young↔old)·근육·체중을 곱으로 섞는다
age, mus, wt = K['age'], K['mus'], K['wt']
A = {'young': 1 - age, 'old': age}
Mu = {'averagemuscle': 1 - mus, 'maxmuscle': mus}
Wt = {'averageweight': 1 - abs(wt), ('maxweight' if wt >= 0 else 'minweight'): abs(wt)}
T = {}
for a, wa in A.items():
    for m, wm in Mu.items():
        for w, ww in Wt.items():
            v = wa * wm * ww
            if v > 1e-4:
                T[f'macrodetails/universal-{SX}-{a}-{m}-{w}'] = round(v, 4)
                T[f'macrodetails/height/{SX}-{a}-{m}-{w}-maxheight'] = round(v * 0.3, 4)
    for e, we in K['eth'].items():
        if wa * we > 1e-4: T[f'macrodetails/{e}-{SX}-{a}'] = round(wa * we, 4)
T[f'macrodetails/proportions/{SX}-young-averagemuscle-averageweight-idealproportions'] = 1.0
T['neck/neck-scale-horiz-incr'] = 0.15
T.update(K.get('targets', {}))   # 몸매 세부 조절(2026-12-16 메이파커 날씬하게)
if K.get('chin'): T['chin/chin-prominent-incr'] = K['chin']; T['chin/chin-height-incr'] = K['chin'] * 0.5
parts = [dict(name='eyes', dir='eyes/high-poly', tex='eye.png', alpha=True, order=1),
         dict(name='brows', dir='eyebrows/eyebrow001', tex='brow.png', alpha=True, order=2),
         dict(name='lashes', dir='eyelashes/eyelashes01', tex='lash.png', alpha=True, order=2),
         dict(name='teeth', dir='teeth/teeth_base', tex='teeth.jpg', order=0),
         dict(name='tongue', dir='tongue/tongue01', tex='tongue.jpg', order=0)]
if K.get('shoes'): parts.append(dict(name='shoes', dir='clothes/' + K['shoes'][0], tex='shoes.jpg'))
if K.get('hair'): parts.append(dict(name='hair', dir='hair/' + K['hair'], tex='hair.png', alpha=True, order=3))
json.dump(dict(targets=T, parts=parts), open(O + '/cfg.json', 'w'), indent=1)
# ---- 피부: 나이대·인종 피부 그림을 섞는다
grp = 'young' if age < 0.35 else ('middleage' if age < 0.7 else 'old')
grp = K.get('skingrp', grp)   # 피부만 다른 나이대로(동안, 2026-12-16 메이파커)
sk = 0
for e, we in K['eth'].items():
    f = [x for x in glob.glob(f'{S}/skins/{grp}_{e}_{SX}/*.png') if 'normal' not in x][0]
    sk = sk + we * np.asarray(Image.open(f).convert('RGB').resize((1024, 1024))).astype(float)
sk = sk * np.array(K.get('skintint', [1, 1, 1]))
Image.fromarray(np.clip(sk, 0, 255).astype(np.uint8)).save(O + '/skin_base.png')
def tint(src, col, dst, mode='RGBA'):
    b = np.asarray(Image.open(src).convert('RGBA')).astype(float); l = b[..., :3].mean(2) / 255.; m = b[..., 3] > 40
    lo, hi = np.percentile(l[m], 5), np.percentile(l[m], 95); l = np.clip((l - lo) / (hi - lo + 1e-6), 0, 1)
    b[..., :3] = (0.6 + 0.55 * l)[..., None] * np.array(col)
    im = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8), 'RGBA'); im.thumbnail((1024, 1024)); im.save(O + '/' + dst)
hc = K.get('hairc', [30, 26, 24])
if K.get('hair'): tint([x for x in glob.glob(f'{S}/hair/{K["hair"]}/*diffuse*.png')][0], hc, 'hair.png')
tint(f'{S}/eyebrows/eyebrow001/eyebrow001.png', [min(c, 120) * 0.8 if sum(hc) > 450 else c for c in hc] if sum(hc) < 450 else hc, 'brow.png')
Image.open(f'{S}/eyes/materials/brown_eye.png').save(O + '/eye.png')
Image.open(f'{S}/eyelashes/eyelashes01/eyelashes01.png').save(O + '/lash.png')
for src, dst in [('teeth/teeth_base', 'teeth.jpg'), ('tongue/tongue01', 'tongue.jpg')]:
    f = [x for x in glob.glob(S + '/' + src + '/*') if x.endswith(('png', 'jpg')) and 'normal' not in x and 'spec' not in x][0]
    im = Image.open(f).convert('RGB'); im.thumbnail((256, 256)); im.save(O + '/' + dst)
if K.get('shoes'):
    s = np.asarray(Image.open(f'{S}/clothes/{K["shoes"][0]}/{K["shoes"][0]}_diffuse.png').convert('RGB')).astype(float); l = s.mean(2); l = l / max(np.median(l[l > 12]), 1)
    Image.fromarray(np.clip(np.clip(l, .5, 2)[..., None] * np.array(K['shoes'][1]), 0, 255).astype(np.uint8)).resize((512, 512)).save(O + '/shoes.jpg')
print('prep', KID, grp, len(T))
