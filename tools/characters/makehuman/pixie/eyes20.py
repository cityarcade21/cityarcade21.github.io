# 눈 후보 20개 cfg 만들기: python3 -I eyes20.py <바탕 cfg> <출력 폴더>  → cfg_A.json ~ cfg_T.json, names.json
# 바탕 cfg의 눈 조절값을 모두 지우고 후보마다 크기(sc)·눈 사이(tr, +멀리)·높이(up)·눈꺼풀(h1,h2,h3)·눈머리(c1)·눈꼬리(c2, +올라감)를 새로 넣는다
import sys,json
src,out=sys.argv[1],sys.argv[2]
E={ 'A':('아주 작고 가까운 눈',dict(sc=-1.0,tr=-1.0)),
 'B':('작고 먼 눈',dict(sc=-0.8,tr=1.2)),
 'C':('보통 크기, 아주 가까움',dict(sc=0.3,tr=-1.5)),
 'D':('보통 크기, 아주 멂',dict(sc=0.3,tr=1.5)),
 'E':('크고 가까운 눈',dict(sc=1.5,tr=-0.8)),
 'F':('크고 먼 눈',dict(sc=1.5,tr=1.0)),
 'G':('왕눈',dict(sc=2.2,h2=0.5)),
 'H':('고양이 눈',dict(sc=1.2,c2=2.2,c1=-0.8,tr=0.3)),
 'I':('여우 눈',dict(sc=0.6,h1=-1.0,h2=-1.0,c2=1.8)),
 'J':('강아지 눈',dict(sc=1.3,c2=-2.0,h2=0.6)),
 'K':('졸린 눈',dict(sc=0.8,h2=-1.2,fold=1.0)),
 'L':('구슬 눈',dict(sc=1.0,h1=1.0,h2=1.2,h3=1.2)),
 'M':('가로로 긴 눈',dict(sc=1.3,h1=-0.8,h2=-0.6,h3=-0.6)),
 'N':('세로로 큰 인형 눈',dict(sc=1.6,h2=1.5,h3=1.0,tr=-0.3)),
 'O':('점 눈',dict(sc=-1.2,tr=1.5,c2=1.2)),
 'P':('날카로운 눈',dict(sc=0.9,c1=-1.5,c2=1.0,epi=1.0)),
 'Q':('크고 멀고 처진 눈',dict(sc=1.6,tr=1.2,c2=-1.2)),
 'R':('크고 가깝고 올라간 눈',dict(sc=1.6,tr=-1.0,c2=1.5)),
 'S':('위로 올라붙은 큰 눈',dict(sc=1.3,up=1.2)),
 'T':('아래로 내려온 큰 눈',dict(sc=1.5,up=-1.2,tr=0.5))}
PAIR={'sc':('scale-incr','scale-decr'),'tr':('trans-out','trans-in'),'up':('trans-up','trans-down'),'h1':('height1-incr','height1-decr'),'h2':('height2-incr','height2-decr'),
 'h3':('height3-incr','height3-decr'),'c1':('corner1-up','corner1-down'),'c2':('corner2-up','corner2-down'),'epi':('epicanthus-in','epicanthus-out'),'fold':('eyefold-down','eyefold-up')}
base=json.load(open(src))
for k,(nm,v) in E.items():
    c=json.loads(json.dumps(base)); t=c['targets']
    for n in [n for n in t if n.startswith('eyes/')]: del t[n]
    for p,w in v.items():
        for s in 'lr': t[f'eyes/{s}-eye-{PAIR[p][0 if w>0 else 1]}']=abs(w)
    json.dump(c,open(f'{out}/cfg_{k}.json','w'))
json.dump({k:v[0] for k,v in E.items()},open(out+'/names.json','w'),ensure_ascii=False)
