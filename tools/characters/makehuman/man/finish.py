# 남자 모델 마무리(2026-12-05): ① 옷에 가려진 몸통·다리 살을 지움(동작 중 살이 옷을 뚫고 나오는 것 방지) ② 바지 허벅지 바깥쪽에 건빵 주머니를 그림에 칠함(옷 점의 실제 위치로 자리를 찾음)
# python3 man/finish.py 모델.json 옷그림.png
import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
M = json.load(open(sys.argv[1])); B = {b['name']: b for b in M['bones']}; names = [b['name'] for b in M['bones']]
g = lambda n: next(m for m in M['meshes'] if m['name'] == n)
body = g('body'); si = np.array(body['skinIndex']).reshape(-1, 4); sw = np.array(body['skinWeight']).reshape(-1, 4)
dom = np.array(names)[si[np.arange(len(si)), sw.argmax(1)]]
cov = np.isin(dom, ['pelvis', 'spine_01', 'spine_02', 'thigh_l', 'thigh_r', 'calf_l', 'calf_r'])
idx = np.array(body['idx']).reshape(-1, 3); keep = ~cov[idx].all(1); body['idx'] = idx[keep].reshape(-1).tolist(); print('body tris', len(idx), '->', int(keep.sum()))
suit = g('tee'); P = np.array(suit['pos']); UV = np.array(suit['uv']); T = np.array(suit['idx']).reshape(-1, 3)
im = Image.open(sys.argv[2]).convert('RGB'); W, H = im.size; mask = Image.new('L', (W, H), 0); flap = Image.new('L', (W, H), 0); dm, df = ImageDraw.Draw(mask), ImageDraw.Draw(flap)
for s, sg in (('l', 1), ('r', -1)):
    hip, knee = np.array(B['thigh_' + s]['head']), np.array(B['calf_' + s]['head']); L = hip[1] - knee[1]; y0, y1 = knee[1] + 0.12 * L, knee[1] + 0.58 * L
    def inside(p, ya, yb):
        t = (p[:, 1] - knee[1]) / L; c = knee[None, :] + (hip - knee)[None, :] * t[:, None]   # 그 높이의 다리 중심
        ang = np.degrees(np.arctan2(p[:, 2] - c[:, 2], sg * (p[:, 0] - c[:, 0])))
        return (p[:, 1] > ya) & (p[:, 1] < yb) & (np.abs(ang) < 48) & (sg * p[:, 0] > 0)
    for m_, d_, ya, yb in ((mask, dm, y0, y1), (flap, df, y1 - 0.13 * L, y1)):
        ok = inside(P, ya, yb)
        for t in T[ok[T].all(1)]: d_.polygon([(UV[i][0] * W, (1 - UV[i][1]) * H) for i in t], fill=255)
mk = np.asarray(mask.filter(ImageFilter.MaxFilter(3))) > 0; er = np.asarray(mask.filter(ImageFilter.MinFilter(max(3, (W // 300) | 1)))) > 0; fl = np.asarray(flap) > 0
a = np.asarray(im).astype(float); a[mk] *= 0.86; a[fl & mk] *= 0.9; a[mk & ~er] *= 0.45
fe = np.asarray(flap.filter(ImageFilter.MinFilter(max(3, (W // 300) | 1)))) > 0; a[fl & ~fe] *= 0.55
Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(sys.argv[2]); json.dump(M, open(sys.argv[1], 'w'), separators=(',', ':')); print('pocket px', int(mk.sum()))
