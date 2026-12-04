# 주먹 모양 확인용 정지 사진 (2026-12-04 사용자: 주먹부터 다시 잘 다듬기, 영상은 만들지 않음)
# python3 fist_test.py 출력폴더 '{"m":85,...}' ['{...}' ...]  → 출력폴더/r.json (안마다 앞·위·아래·엄지 쪽 4장)
# 찍기: VW=420 VH=420 EXTRA=yoga.js,fight.js MHDIR=고해상도폴더 MODEL=hero_game.json python3 run.py 출력폴더/r.json 출력폴더/f
import json, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
tmp = tempfile.mkdtemp(); subprocess.run([sys.executable, os.path.join(D, 'reel2_frames.py'), tmp, 'keys'], check=True, capture_output=True)
r = json.load(open(os.path.join(tmp, 'reel.json'))); g = r[1]   # 잽 자세(왼주먹, 손등 위)
F = json.loads(g['o']['post'][len('fight('):-len(',o)')])
VIEWS = [[1, 0.25, 0], [0.25, 1, 0], [0.3, -1, 0], [0.2, 0.2, -1], [0.2, 0.2, 1], [0.8, 0.7, -0.6]]   # 앞, 위, 아래, 엄지 쪽, 새끼 쪽, 비스듬히 (주먹 기준: 앞, 손등, 새끼 쪽)
shots = []
for arg in sys.argv[2:] or ['{}']:
    P = json.loads(arg)
    for v in VIEWS:
        f = json.loads(json.dumps(F)); f['L']['f'] = P
        o = dict(g['o']); o['yaw'] = 0; o['post'] = 'fight(' + json.dumps(f) + ',o);fview(o,' + json.dumps(v) + ')'
        shots.append({'P': g['P'], 'mood': 'day', 'o': o})
json.dump(shots, open(os.path.join(OUT, 'r.json'), 'w')); print(len(shots), 'shots')
# fview: fight.js에 있다 (주먹 가운데를 보고, 주먹 기준 방향 v에서 찍기). yaw를 0으로 둔다: 인물을 돌리면 뼈 위치와 화면 속 몸이 어긋나 카메라가 빗나간다
