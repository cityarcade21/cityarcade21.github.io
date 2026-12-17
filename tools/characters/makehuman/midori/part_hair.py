# 앞머리를 가운데 가르마로 갈라 얼굴 양옆으로 내린다(얼굴을 가리지 않게)
# python3 part_hair.py <폴더(base.json)> <출력폴더> [여유=0.06]
import json, os, sys
import numpy as np
D, OUT = sys.argv[1:3]; MG = float(sys.argv[3]) if len(sys.argv) > 3 else 0.06
os.makedirs(OUT, exist_ok=True); M = json.load(open(D + '/base.json'))
mesh = {m['name']: m for m in M['meshes']}
B = np.array(mesh['body']['pos'], float).reshape(-1, 3); E = np.array(mesh['eyes']['pos'], float).reshape(-1, 3)
ey = E[:, 1].mean(); ez = E[:, 2].max()
sm = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
# 얼굴 앞면: 높이마다 얼굴 반폭(앞쪽 살 기준)과 그 자리 앞면 깊이
face = B[(B[:, 2] > ez - 0.55) & (B[:, 1] > ey - 1.3) & (B[:, 1] < ey + 1.1)]
ys = np.linspace(ey - 1.3, ey + 1.1, 49); hw = [];
for yy in ys:
    s = face[np.abs(face[:, 1] - yy) < 0.04]; hw.append(np.abs(s[:, 0]).max() if len(s) else np.nan)
hw = np.array(hw); ok = ~np.isnan(hw); hw = np.interp(ys, ys[ok], hw[ok])
chin = face[np.abs(face[:, 0]) < 0.05, 1].min()
H = np.array(mesh['hair']['pos'], float); shp = H.shape; H = H.reshape(-1, 3)
x, y, z = H[:, 0], H[:, 1], H[:, 2]
w_y = sm((y - (chin - 0.25)) / 0.3) * (1 - sm((y - (ey + 1.05)) / 0.35))       # 턱 아래 ~ 이마 위까지
w_z = sm((z - (ez - 0.75)) / 0.35)                                               # 얼굴 앞쪽에 있는 가닥만
tgt = np.interp(y, ys, hw) + MG
tgt = np.where(y > ey + 0.55, tgt * (1 - 0.55 * sm((y - (ey + 0.55)) / 0.5)), tgt)   # 이마 위에서는 가르마 쪽으로 좁게 이어짐
sg = np.where(x >= 0, 1.0, -1.0); ax = np.abs(x)
w = w_y * w_z
nx = np.where(ax < tgt, ax + (tgt - ax) * w, ax)
moved = (nx - ax) > 1e-4
nz = np.where(moved, z - 0.25 * w * sm((ax - 0) / tgt.clip(1e-3)) * 0 - 0.18 * w * (1 - ax / tgt.clip(1e-3)).clip(0, 1), z)   # 옆으로 옮긴 가닥은 조금 뒤로(얼굴 옆을 따라)
H[:, 0] = sg * nx; H[:, 2] = nz
mesh['hair']['pos'] = np.round(H.reshape(shp), 4).tolist(); mesh['hair'].pop('n', None)
# 그래도 얼굴 앞을 지나는 앞머리 삼각형은 지운다(이마선 아래, 얼굴 폭 안, 얼굴 앞)
I = np.array(mesh['hair']['idx']).reshape(-1, 3); C = H[I].mean(1); V = H[I]
inface = (np.abs(V[..., 0]) < np.interp(V[..., 1], ys, hw) - 0.02) & (V[..., 1] < ey + float(os.environ.get('TOP', 0.75))) & (V[..., 2] > ez - 0.5) & (V[..., 1] > chin - 0.2)
keep = ~inface.any(1); mesh['hair']['idx'] = I[keep].ravel().tolist(); print('removed tris', int((~keep).sum()))
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f): os.symlink(os.path.realpath(D + '/' + f), OUT + '/' + f)
print('part moved', int(moved.sum()), 'of', len(H))
