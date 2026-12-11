# 작고 두툼하지 않은 입 20종 cfg: python3 -I mouth20.py <바탕 cfg> <출력 폴더> → cfg_A~T.json, names.json
# 값 이름: w 가로 줄임, v 세로 줄임, uv·lv 윗·아랫입술 두께(+두툼 -얇게), cb 큐피드 활, ang 입꼬리(+올림 -내림),
# uh·lh 입술 높이, uw·lw 입술 폭, um·lm 입술 가운데(+위 -아래), ty 입 위치(+위 -아래), dim 보조개, ph 인중 깊이, cbw 큐피드 활 폭
import sys,json
src,out=sys.argv[1],sys.argv[2]
M={'A':('얇은 일자 입',dict(w=1.0,v=.5)),
 'B':('입꼬리 올라간 얇은 입',dict(w=1.0,v=.4,ang=1.2)),
 'C':('점처럼 아주 작은 입',dict(w=1.9,v=.6)),
 'D':('윗입술 얇은 입',dict(w=1.1,uv=-.8,lv=.15,uh=-.6)),
 'E':('아랫입술 얇은 입',dict(w=1.1,uv=.1,lv=-.8,lh=-.6)),
 'F':('활 모양 뚜렷한 입',dict(w=1.0,cb=1.4,cbw=-.8)),
 'G':('하트 모양 입',dict(w=1.4,cb=1.1,lw=-1.0,lm=-.6)),
 'H':('새침하게 내려간 입',dict(w=1.0,v=.3,ang=-1.0)),
 'I':('고양이 입',dict(w=.9,v=.3,ang=1.4,um=-.9,cb=.8)),
 'J':('코에 가까운 입',dict(w=1.1,v=.3,ty=.9)),
 'K':('턱에 가까운 입',dict(w=1.1,v=.3,ty=-.8)),
 'L':('가로로 긴 실선 입',dict(w=.5,v=1.0,uv=-.5,lv=-.5)),
 'M':('동그란 작은 입',dict(w=1.6,v=-.3,uh=.3,lh=.3)),
 'N':('윗입술이 거의 없는 입',dict(w=1.0,uh=-1.2,uv=-.5)),
 'O':('아랫입술이 납작한 입',dict(w=1.0,lh=-1.2,lv=-.5)),
 'P':('보조개 미소 입',dict(w=1.0,v=.3,dim=1.0,ang=.7)),
 'Q':('위가 좁은 세모 입',dict(w=.9,uw=-1.2,lw=.4)),
 'R':('아래가 좁은 역세모 입',dict(w=.9,lw=-1.2,uw=.3,um=.4)),
 'S':('가장 얇은 선 입',dict(w=1.0,v=1.1,uv=-1.0,lv=-1.0)),
 'T':('인중 깊은 뾰족 입',dict(w=1.3,v=.2,ph=1.0,um=.8,cb=.6))}
P={'w':('mouth-scale-horiz-decr','mouth-scale-horiz-incr'),'v':('mouth-scale-vert-decr','mouth-scale-vert-incr'),
 'uv':('mouth-upperlip-volume-incr','mouth-upperlip-volume-decr'),'lv':('mouth-lowerlip-volume-incr','mouth-lowerlip-volume-decr'),
 'cb':('mouth-cupidsbow-incr','mouth-cupidsbow-decr'),'ang':('mouth-angles-up','mouth-angles-down'),
 'uh':('mouth-upperlip-height-incr','mouth-upperlip-height-decr'),'lh':('mouth-lowerlip-height-incr','mouth-lowerlip-height-decr'),
 'uw':('mouth-upperlip-width-incr','mouth-upperlip-width-decr'),'lw':('mouth-lowerlip-width-incr','mouth-lowerlip-width-decr'),
 'um':('mouth-upperlip-middle-up','mouth-upperlip-middle-down'),'lm':('mouth-lowerlip-middle-up','mouth-lowerlip-middle-down'),
 'ty':('mouth-trans-up','mouth-trans-down'),'dim':('mouth-dimples-in','mouth-dimples-out'),
 'ph':('mouth-philtrum-volume-incr','mouth-philtrum-volume-decr'),'cbw':('mouth-cupidsbow-width-incr','mouth-cupidsbow-width-decr')}
b=json.load(open(src)); names={}
for k,(n,d) in M.items():
    c=json.loads(json.dumps(b)); t=c['targets']
    for a,(p,m) in P.items():           # 바탕의 입 크기·두께·모양 값은 지우고 0에서 시작(두툼하지 않게)
        t.pop('mouth/'+p,None); t.pop('mouth/'+m,None)
        x=d.get(a,0)
        if x: t['mouth/'+(p if x>0 else m)]=abs(x)
    json.dump(c,open(f'{out}/cfg_{k}.json','w')); names[k]=n
json.dump(names,open(f'{out}/names.json','w'),ensure_ascii=False); print(len(M))
