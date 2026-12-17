# 머리가 뒤로 길쭉한 것 줄이기: 뒤통수 뒤(z<ZB)로 나온 머리 부피를 머리 쪽으로 눌러 넣음(머리 높이~목까지, 등 아래로 내려오는 끝은 그대로)
# python3 hair_back.py <폴더> <출력> [누름 s=.5(1=그대로, 작을수록 납작)] [ZB=-.45 뒤통수 바로 뒤]
import sys, json, os, numpy as np
D, O = sys.argv[1:3]; S = float(sys.argv[3]) if len(sys.argv) > 3 else .5; ZB = float(sys.argv[4]) if len(sys.argv) > 4 else -.45
os.makedirs(O, exist_ok=True); M = json.load(open(D + '/base.json')); h = next(m for m in M['meshes'] if m['name'] == 'hair')
E = np.array(next(m for m in M['meshes'] if m['name'] == 'eyes')['pos'], float).reshape(-1, 3); ey = E[:, 1].mean()
H = np.array(h['pos'], float).reshape(-1, 3); z = H[:, 2]
w = np.clip((H[:, 1] - (ey - 1.7)) / 0.8, 0, 1)                      # 목 아래로 갈수록 덜 누름
H[:, 2] = np.where(z < ZB, z + ((ZB + (z - ZB) * S) - z) * w, z)
h['pos'] = np.round(H, 4).tolist() if isinstance(h['pos'][0], list) else np.round(H, 4).ravel().tolist()
json.dump(M, open(O + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(O + '/' + f): os.symlink(os.path.realpath(D + '/' + f), O + '/' + f)
