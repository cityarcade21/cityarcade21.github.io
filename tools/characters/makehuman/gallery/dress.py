# 영상용 케이 몸에 Room1009 옷(웹용 옷 json)을 입힌다 (2026-12-05, 사용자: 6번 옷 후드티로 환복).
# python3 dress.py 영상용모델폴더 옷json 옷그림 출력폴더 [KEEPSHORTS=1]  → 출력폴더에 모델·그림이 복사됨(옷 그림 이름은 옷 json의 tex)
import json, os, shutil, sys
src, outfit, tex, dst = sys.argv[1:5]
os.makedirs(dst, exist_ok=True)
for f in os.listdir(src):
    if f != 'hero_game.json' and not os.path.exists(os.path.join(dst, f)): os.symlink(os.path.join(os.path.abspath(src), f), os.path.join(dst, f))
M = json.load(open(os.path.join(src, 'hero_game.json')))
O = json.load(open(outfit))
web_bones = json.load(open(os.path.join(os.path.dirname(outfit), 'base.json')))['bones']
reel_idx = {b['name']: i for i, b in enumerate(M['bones'])}
mp = [reel_idx[b['name']] for b in web_bones]   # 웹 뼈 번호 → 영상용 뼈 번호
keep = os.environ.get('KEEPSHORTS') == '1'
M['meshes'] = [m for m in M['meshes'] if m['name'] != 'tee' and (keep or m['name'] != 'shorts')]
for m in O['meshes']:
    m = dict(m)
    off = float(os.environ.get('HOOD_OFF', '0'))   # 옷 점을 법선 방향으로 부풀림(모델 단위, 0.1 = 1cm): 속 반바지가 뚫고 나오는 것을 막음
    if off and m.get('n'):
        pos, nn = m['pos'], m['n']; flat = isinstance(pos[0], (int, float))
        P = [pos[i:i + 3] for i in range(0, len(pos), 3)] if flat else pos
        N = [nn[i:i + 3] for i in range(0, len(nn), 3)] if isinstance(nn[0], (int, float)) else nn
        P2 = [[p[k] + off * n[k] for k in range(3)] for p, n in zip(P, N)]
        m['pos'] = [c for p in P2 for c in p] if flat else P2
    m['skinIndex'] = [mp[i] if w > 0 else 0 for i, w in zip(m['skinIndex'], m['skinWeight'])]; M['meshes'].append(m)
    shutil.copy(tex, os.path.join(dst, m['tex']))
st = os.environ.get('SHORTS_RGB')
if keep and st:   # 반바지 그림을 한 가지 색으로 바꾼다(r,g,b)
    from PIL import Image
    for m in M['meshes']:
        if m['name'] == 'shorts':
            p = os.path.join(dst, m['tex']); os.path.exists(p) and os.remove(p); Image.new('RGB', (64, 64), tuple(int(v) for v in st.split(','))).save(p)
json.dump(M, open(os.path.join(dst, 'hero_game.json'), 'w'))
print('meshes', [m['name'] for m in M['meshes']])
