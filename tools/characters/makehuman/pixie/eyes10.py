# 작거나 가늘고 눈꼬리가 올라간 눈 10종 cfg(두 번째 묶음, 첫 묶음은 git 기록 f83fa12): python3 -I eyes10.py <바탕 cfg> <출력 폴더> → cfg_A~J.json, names.json (눈 사이는 바꾸지 않음)
import sys,json
src,out=sys.argv[1],sys.argv[2]
E={'A':('치켜 올라간 중간 눈',dict(sc=0.5,c2=3.0,c1=-1.2)),
 'B':('치켜 올라간 작은 눈',dict(sc=-0.4,c2=2.8,c1=-1.0)),
 'C':('가늘고 긴 중간 눈',dict(sc=0.6,h1=-0.9,h2=-0.7,c2=2.0)),
 'D':('가늘고 긴 작은 눈',dict(sc=-0.2,h1=-0.8,h2=-0.6,c2=1.8)),
 'E':('아주 가는 실눈',dict(sc=0.8,h1=-1.4,h2=-1.2,c2=2.2)),
 'F':('눈머리 내려간 날카로운 눈',dict(sc=0.4,c2=2.0,c1=-1.6)),
 'G':('작고 살짝 올라간 눈',dict(sc=-0.5,c2=1.0)),
 'H':('작고 가늘게 치켜 올라간 눈',dict(sc=-0.6,c2=2.4,h1=-0.5)),
 'I':('치켜 올라간 점 눈',dict(sc=-1.2,c2=2.2)),
 'J':('아주 작은 점 눈',dict(sc=-1.6,c2=1.0))}
PAIR={'sc':('scale-incr','scale-decr'),'h1':('height1-incr','height1-decr'),'h2':('height2-incr','height2-decr'),'h3':('height3-incr','height3-decr'),'c1':('corner1-up','corner1-down'),'c2':('corner2-up','corner2-down')}
base=json.load(open(src))
for k,(nm,v) in E.items():
    c=json.loads(json.dumps(base)); t=c['targets']
    for n in [n for n in t if n.startswith('eyes/')]: del t[n]
    for p,w in v.items():
        for s in 'lr': t[f'eyes/{s}-eye-{PAIR[p][0 if w>0 else 1]}']=abs(w)
    json.dump(c,open(f'{out}/cfg_{k}.json','w'))
json.dump({k:v[0] for k,v in E.items()},open(out+'/names.json','w'),ensure_ascii=False)
