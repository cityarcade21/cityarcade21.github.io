import json,sys,os
# mkset.py <leg 후보 a~d> <키 값> <출력 이름>  (환경값으로 살 값 바꿈)
k,h,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; E=lambda n,v: float(os.environ.get(n,v))
d=json.load(open(f'settings/leg_{k}.json'));t=d['targets']
t['macrodetails/universal-female-young-averagemuscle-maxweight']=E('MAXW',.25); t['macrodetails/universal-female-young-averagemuscle-minweight']=0
t['macrodetails/height/female-young-averagemuscle-averageweight-maxheight']=h
t['torso/measure-waist-circ-decr']=E('WAIST',.6)
for s in 'lr':
  t[f'arms/{s}-upperarm-fat-decr']=E('AF',.4); t[f'arms/{s}-lowerarm-fat-decr']=E('AF',.4)*.75
  t[f'legs/{s}-upperleg-fat-decr']=E('LF',.3); t[f'legs/{s}-lowerleg-fat-decr']=E('LF',.3)
t['arms/measure-upperarm-circ-decr']=E('ARMC',.15)
t['buttocks/buttocks-volume-incr']=E('BUTT',.25); t['legs/measure-thigh-circ-incr']=E('THIGH',.3); t['legs/measure-calf-circ-incr']=E('CALF',.2)
d['_']=f'안어색 개선: 다리 후보 {k.upper()} + 살 조금 붙임 + 키 163 맞춤(height {h})'
json.dump(d,open(f'settings/{out}.json','w'),ensure_ascii=False,indent=1)
