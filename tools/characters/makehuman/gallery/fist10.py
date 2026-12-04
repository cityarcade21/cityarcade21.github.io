# 주먹 기준 사진 10장 (2026-12-04): 잽·크로스·훅·가드의 주먹을 늘 같은 구도로 찍어 다듬기 전후를 비교한다. 영상은 만들지 않는다.
# python3 fist10.py 출력폴더  → 출력폴더/r.json
# 찍기: VW=400 VH=400 EXTRA=yoga.js,fight.js MHDIR=고해상도폴더 MODEL=hero_game.json python3 run.py 출력폴더/r.json 출력폴더/f  → f_0001~f_0010.png (f_0000은 준비용)
# 한 장으로 모으기: python3 fist10.py 출력폴더 sheet  → 출력폴더/01~10.jpg, fist10_sheet.jpg
import json, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
# (이름, 열쇠 자세 번호[0 가드 1 잽 2 크로스 4 훅], 손, 주먹 기준 방향[앞, 손등, 새끼 쪽], 거리 m) 또는 (이름, 자세, 카메라). 일곱째 값 = 카메라 자리 보조 조명 세기(6번: 손바닥 쪽은 위 조명이 안 닿아 어두움). 여섯째 값 1 = 방향이 인물 기준[왼쪽, 위, 앞](7번: 주먹이 뺨 옆이라 주먹 기준으로는 카메라가 머리카락에 걸린다)
SHOTS = [('1. 잽 정면', 1, 'l', [1, 0.25, 0], 0.32), ('2. 잽 손등 위', 1, 'l', [0.25, 1, 0], 0.26), ('3. 크로스 비스듬히', 2, 'r', [0.8, 0.7, 0.6], 0.32), ('4. 크로스 엄지 쪽', 2, 'r', [0.2, 0.2, -1], 0.32),
         ('5. 훅 옆', 4, 'l', [0.3, 0.3, 1], 0.32), ('6. 훅 아래(손바닥 쪽)', 4, 'l', [0.3, -1, 0], 0.3, 0, 0.9), ('7. 가드 오른손', 0, 'r', [-0.5, -0.1, 1], 0.36, 1), ('8. 가드 왼손', 0, 'l', [0.15, 1, -0.1], 0.36),
         ('9. 가드 상반신', 0, dict(ty=1.32, cy=1.3, d=1.9, bx=0)), ('10. 크로스 상반신', 2, dict(ty=1.3, cy=1.25, d=2.3, bx=0))]
if len(sys.argv) > 2 and sys.argv[2] == 'sheet':
    from PIL import Image, ImageDraw, ImageFont
    ims = [Image.open(os.path.join(OUT, 'f_%04d.png' % (i + 1))).convert('RGB') for i in range(10)]; w, h = ims[0].size
    for i, im in enumerate(ims): im.save(os.path.join(OUT, '%02d.jpg' % (i + 1)), quality=90)
    fp = next((p for p in ('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', '/usr/share/fonts/truetype/nanum/NanumGothic.ttf', '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc', '/usr/share/fonts/truetype/unfonts-core/UnDotum.ttf') if os.path.exists(p)), None)
    ft = ImageFont.truetype(fp, 20) if fp else None; S = Image.new('RGB', (w * 5, (h + 38) * 2), 'white'); dr = ImageDraw.Draw(S)
    for i, im in enumerate(ims):
        x, y = (i % 5) * w, (i // 5) * (h + 38); S.paste(im, (x, y + 38)); dr.text((x + 8, y + 8), SHOTS[i][0] if ft else SHOTS[i][0].split('.')[0], fill='black', font=ft)
    S.save(os.path.join(OUT, 'fist10_sheet.jpg'), quality=88); sys.exit()
tmp = tempfile.mkdtemp(); subprocess.run([sys.executable, os.path.join(D, 'reel2_frames.py'), tmp, 'keys'], check=True, capture_output=True)
r = json.load(open(os.path.join(tmp, 'reel.json'))); shots = []
for sh in SHOTS:
    g = r[sh[1]]; o = dict(g['o']); F = json.loads(o['post'][len('fight('):-len(',o)')])
    if isinstance(sh[2], dict): F['cam'] = sh[2]; o['post'] = 'fight(' + json.dumps(F) + ',o)'
    else: o['yaw'] = 0; o['post'] = 'fight(' + json.dumps(F) + ',o);fview(o,' + json.dumps(sh[3]) + ',' + str(sh[4]) + ',' + json.dumps(sh[2]) + (',' + json.dumps(sh[5]) + ((',' + str(sh[6])) if len(sh) > 6 else '') if len(sh) > 5 else '') + ')'   # fview는 인물을 돌리지 않은 상태(yaw 0)에서만 맞는다
    shots.append({'P': g['P'], 'mood': g['mood'], 'o': o})
json.dump(shots, open(os.path.join(OUT, 'r.json'), 'w')); print(len(shots), 'shots')
