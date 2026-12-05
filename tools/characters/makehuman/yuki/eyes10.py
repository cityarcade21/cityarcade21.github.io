# 눈 시안 10종의 값(2026-12-05): python3 eyes10.py <번호 1~10> → face14.env의 FACE_EXTRA에 눈 값을 더한 JSON(make_yuki.sh에 FACE_EXTRA로 넘긴다). yuki 폴더에서 실행
import json,re,sys
env=open('face14.env').read();base=json.loads(re.search(r"FACE_EXTRA='(.*)'",env).group(1))
V={1:{},2:{"scale-incr":0.9},3:{"scale-incr":0.8,"height2-incr":0.6},4:{"height2-incr":0.8,"height1-incr":0.3,"height3-incr":0.3},
5:{"corner2-down":0,"scale-incr":0.7},6:{"corner2-down":0,"corner2-up":0.5,"corner1-down":0.2,"scale-incr":0.6},
7:{"corner2-down":0.8,"scale-incr":0.8,"height2-incr":0.4},8:{"eyefold-up":0.6,"eyefold-concave":0.5,"scale-incr":0.7},
9:{"eyefold-down":0.5,"epicanthus-in":0.6,"scale-incr":0.6},10:{"trans-in":0.4,"scale-incr":0.8,"bag-incr":0.5},
# 11: 사용자가 보낸 눈 사진 쪽(가로로 길고 세로는 덜 큼, 얇은 속쌍꺼풀, 애교살, 눈꼬리 살짝 내림). 눈동자는 eyetex_y.py로 크고 짙게
11:{"scale-incr":0.75,"height2-incr":0,"height2-decr":0.35,"corner2-down":0.25,"epicanthus-in":0.3,"eyefold-down":0.3,"bag-incr":0.6}}
i=int(sys.argv[1]);d=dict(base)
for k,v in V[i].items():
    for s in 'lr': d[f'eyes/{s}-eye-{k}']=v
print(json.dumps(d))
