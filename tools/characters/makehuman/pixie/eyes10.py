# 고양이 눈·점 눈 느낌 10종 cfg: python3 -I eyes10.py <바탕 cfg> <출력 폴더> → cfg_A~J.json, names.json (눈 사이는 바꾸지 않음)
import sys,json
src,out=sys.argv[1],sys.argv[2]
E={'A':('고양이 눈',dict(sc=1.2,c2=2.2,c1=-0.8)),
 'B':('더 큰 고양이 눈',dict(sc=1.8,c2=2.2,c1=-0.8)),
 'C':('왕 고양이 눈',dict(sc=2.2,c2=1.8,c1=-0.5,h2=0.4)),
 'D':('살짝 올라간 큰 눈',dict(sc=1.4,c2=1.0)),
 'E':('확 치켜 올라간 눈',dict(sc=1.0,c2=3.0,c1=-1.2)),
 'F':('가늘고 긴 고양이 눈',dict(sc=1.2,h1=-0.8,h2=-0.6,c2=2.0)),
 'G':('동그란 고양이 눈',dict(sc=1.3,h2=1.0,h3=0.6,c2=1.6)),
 'H':('중간 크기 고양이 눈',dict(sc=0.4,c2=2.0,c1=-0.6)),
 'I':('작은 고양이 눈',dict(sc=-0.5,c2=1.6)),
 'J':('점 눈',dict(sc=-1.0,c2=1.2))}
PAIR={'sc':('scale-incr','scale-decr'),'h1':('height1-incr','height1-decr'),'h2':('height2-incr','height2-decr'),'h3':('height3-incr','height3-decr'),'c1':('corner1-up','corner1-down'),'c2':('corner2-up','corner2-down')}
base=json.load(open(src))
for k,(nm,v) in E.items():
    c=json.loads(json.dumps(base)); t=c['targets']
    for n in [n for n in t if n.startswith('eyes/')]: del t[n]
    for p,w in v.items():
        for s in 'lr': t[f'eyes/{s}-eye-{PAIR[p][0 if w>0 else 1]}']=abs(w)
    json.dump(c,open(f'{out}/cfg_{k}.json','w'))
json.dump({k:v[0] for k,v in E.items()},open(out+'/names.json','w'),ensure_ascii=False)
