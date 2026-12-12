# 작지 않은(보통 크기) 어려 보이는 입 20종 cfg: python3 -I mouth20n.py <바탕 cfg> <출력 폴더> → cfg_A~T.json, names.json, smile.json
# mouth20y.py와 같은 방식. w(가로 줄임)를 0~0.4로 두어 입 크기를 보통으로 하고 모양·두께·입꼬리·웃음 세기를 다르게 했다
import sys,json
src,out=sys.argv[1],sys.argv[2]
M={'A':('자연스럽게 다문 입',dict(w=.2,uv=.15,lv=.2,ty=.5),.1),
 'B':('살짝 미소 짓는 입',dict(w=.1,ang=.7,uv=.1,lv=.15,ty=.5),.25),
 'C':('아랫입술 도톰한 입',dict(w=.3,uv=.1,lv=.6,ty=.5),.1),
 'D':('인중 짧은 입',dict(w=.2,uv=.2,lv=.2,ty=1.3),.1),
 'E':('활 모양 윗입술 입',dict(w=.2,cb=1.0,uv=.3,lv=.25,ty=.5),.1),
 'F':('입꼬리만 올라간 입',dict(w=.1,ang=1.2,uv=.1,lv=.15,ty=.4),.05),
 'G':('아기 고양이 입',dict(w=.2,ang=1.1,um=-.7,uv=.2,lv=.2,ty=.5),.15),
 'H':('뾰로통한 입',dict(w=.4,uv=.3,lv=.5,lm=-.3,ang=-.4,ty=.5,tz=0),0),
 'I':('윗입술이 살짝 들린 입',dict(w=.3,um=.7,uh=.4,lv=.3,ty=.6),.05),
 'J':('넓게 활짝 웃는 입',dict(w=0,v=.3,ang=.8,ty=.4),.35),
 'K':('얇은 일자 새침한 입',dict(w=.2,v=.4,uv=-.3,lv=-.2,lm=.3,ty=.5),0),
 'L':('하트 윗입술 입',dict(w=.3,cb=1.2,cbw=-.7,uv=.35,lv=.3,ty=.5),.1),
 'M':('아랫입술이 좁은 입',dict(w=.2,lw=-1.0,uv=.25,lv=.3,ty=.5),.1),
 'N':('통통한 입',dict(w=.4,uv=.5,lv=.55,ty=.5),.05),
 'O':('보조개 웃는 입',dict(w=.1,dim=1.0,ang=.6,uv=.15,lv=.2,ty=.4),.3),
 'P':('얇고 높은 입',dict(w=.2,v=.5,ang=.5,ty=1.0),.1),
 'Q':('앞으로 살짝 내민 입',dict(w=.3,uv=.25,lv=.3,ty=.5,tz=.4),.05),
 'R':('반달로 웃는 입',dict(w=0,ang=1.5,lm=-.4,uv=.15,lv=.25,ty=.4),.35),
 'S':('윗입술이 넓은 입',dict(w=.2,uw=1.0,lw=-.6,uv=.2,lv=.2,ty=.5),.1),
 'T':('세로로 도톰한 인형 입',dict(w=.4,v=-.4,uv=.35,lv=.4,ty=.5),.05)}
P={'w':('mouth-scale-horiz-decr','mouth-scale-horiz-incr'),'v':('mouth-scale-vert-decr','mouth-scale-vert-incr'),
 'uv':('mouth-upperlip-volume-incr','mouth-upperlip-volume-decr'),'lv':('mouth-lowerlip-volume-incr','mouth-lowerlip-volume-decr'),
 'cb':('mouth-cupidsbow-incr','mouth-cupidsbow-decr'),'ang':('mouth-angles-up','mouth-angles-down'),
 'uh':('mouth-upperlip-height-incr','mouth-upperlip-height-decr'),'lh':('mouth-lowerlip-height-incr','mouth-lowerlip-height-decr'),
 'uw':('mouth-upperlip-width-incr','mouth-upperlip-width-decr'),'lw':('mouth-lowerlip-width-incr','mouth-lowerlip-width-decr'),
 'um':('mouth-upperlip-middle-up','mouth-upperlip-middle-down'),'lm':('mouth-lowerlip-middle-up','mouth-lowerlip-middle-down'),
 'ty':('mouth-trans-up','mouth-trans-down'),'dim':('mouth-dimples-in','mouth-dimples-out'),
 'ph':('mouth-philtrum-volume-incr','mouth-philtrum-volume-decr'),'cbw':('mouth-cupidsbow-width-incr','mouth-cupidsbow-width-decr'),
 'tz':('mouth-trans-forward','mouth-trans-backward')}
b=json.load(open(src)); names={}; smile={}
for k,(n,d,sm) in M.items():
    c=json.loads(json.dumps(b)); t=c['targets']; d=dict({'tz':-.6},**d)
    for a,(p,m) in P.items():
        t.pop('mouth/'+p,None); t.pop('mouth/'+m,None)
        x=d.get(a,0)
        if x: t['mouth/'+(p if x>0 else m)]=abs(x)
    json.dump(c,open(f'{out}/cfg_{k}.json','w')); names[k]=n; smile[k]=sm
json.dump(names,open(f'{out}/names.json','w'),ensure_ascii=False); json.dump(smile,open(f'{out}/smile.json','w')); print(len(M))
