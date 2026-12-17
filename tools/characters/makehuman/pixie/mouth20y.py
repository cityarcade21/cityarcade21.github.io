# 어려 보이는 작은 입 20종 cfg: python3 -I mouth20y.py <바탕 cfg> <출력 폴더> → cfg_A~T.json, names.json, smile.json(후보별 웃음 세기 = 찍을 때 face의 mouth-corner-puller)
# 값 이름은 mouth20.py와 같고, tz(+앞으로 -뒤로, 기본 -0.6 = 바탕값)가 더 있다. 어려 보이게: 인중 짧게(ty+), 입술 가운데 살짝 도톰, 입꼬리 올림, 웃음은 약하게(세게 웃으면 팔자 주름이 생겨 나이 들어 보임)
import sys,json
src,out=sys.argv[1],sys.argv[2]
M={'A':('꼭 다문 작은 입',dict(w=1.0,v=.2,uv=.15,lv=.2,ty=.5),0),
 'B':('살짝 웃는 작은 입',dict(w=1.0,v=.2,uv=.15,lv=.2,ty=.5,ang=.6),.25),
 'C':('아랫입술 도톰한 아기 입',dict(w=1.2,lv=.55,ty=.5),.1),
 'D':('인중 짧은 입',dict(w=1.0,uv=.2,lv=.2,ty=1.3),.1),
 'E':('동그란 앵두 입',dict(w=1.7,v=-.2,uv=.4,lv=.4,ty=.4),.05),
 'F':('부드러운 활 모양 입',dict(w=1.0,cb=.7,uv=.25,lv=.25,ty=.4),.1),
 'G':('입꼬리만 살짝 올라간 입',dict(w=.9,ang=1.0,uv=.15,lv=.2,ty=.4),.1),
 'H':('아기 고양이 입',dict(w=1.0,ang=1.1,um=-.6,uv=.2,lv=.2,ty=.5),.15),
 'I':('뾰로통한 입',dict(w=1.3,uv=.3,lv=.5,lm=-.3,ang=-.4,ty=.5,tz=0),0),
 'J':('윗입술이 살짝 들린 입',dict(w=1.1,um=.6,uh=.3,lv=.3,ty=.6),.05),
 'K':('납작하게 웃는 입',dict(w=.7,v=.4,ang=.8,ty=.4),.3),
 'L':('아주 작게 다문 입',dict(w=1.9,v=.3,uv=.2,lv=.2,ty=.6),0),
 'M':('하트 윗입술 입',dict(w=1.2,cb=1.1,cbw=-.6,uv=.3,lv=.3,ty=.5),.1),
 'N':('아랫입술이 작은 입',dict(w=1.1,lw=-.9,uv=.25,lv=.3,ty=.5),.1),
 'O':('작지만 통통한 입',dict(w=1.4,uv=.55,lv=.6,ty=.5),.05),
 'P':('보조개 웃는 입',dict(w=1.0,dim=.9,ang=.6,uv=.15,lv=.2,ty=.4),.3),
 'Q':('얇고 높은 입',dict(w=1.1,v=.5,ang=.5,ty=.9),.1),
 'R':('일자로 다문 새침한 입',dict(w=1.0,v=.3,uv=.1,lv=.1,lm=.3,ty=.5),0),
 'S':('앞으로 살짝 내민 입',dict(w=1.2,uv=.25,lv=.3,ty=.5,tz=.3),.05),
 'T':('반달로 웃는 입',dict(w=.8,ang=1.4,lm=-.4,uv=.15,lv=.25,ty=.4),.35)}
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
