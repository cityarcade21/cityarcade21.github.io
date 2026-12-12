# 말할 때 입 세기 후보 A~D × 네 명 얼굴(2026-12-12 촬영3). python3 gen_mouth.py <makehuman> <spec.json> → group.js(VW=440 VH=500)
import json,sys,os
MH=sys.argv[1];G=MH+'/group'
H=open(MH+'/gallery/enh.js').read()+open(MH+'/gallery/yoga.js').read()+open(G+'/scene.js').read()
pre=open(G+'/room_concrete.js').read()+open(G+'/bounce.js').read()
# 말할 때 입 후보(가장 크게 벌린 순간 = 소리 세기 1). smile 뺌
C={'A':{'mouth-open':0.07,'mouth-pursing':0.10},
   'B':{'mouth-open':0.11,'mouth-pursing':0.15},
   'C':{'mouth-open':0.15,'mouth-pursing':0.20},
   'D':{'mouth-open':0.20,'mouth-pursing':0.10}}
angs=[0,90,180,270];R=0.62;shots=[]
for p in range(4):
  for c,f in C.items():
    face=dict({'mouth-corner-puller':0.12},**f)
    js="(()=>{"+pre+";FACES.tk=%s;CIRCLE(%s,%s);"%(json.dumps(face),R,json.dumps(angs))
    for rep in range(2):
      for i in range(4): js+="POSE(%d,%s);"%(i,json.dumps({"look":(i+2)%4,"face":"tk" if i==p else "neutral"}))
    js+=("const h=headPos(%d);const a=(%d+180+15)*Math.PI/180;const D=0.8;"
         "return SHOOT([h.x+D*Math.sin(a),h.y-0.06,h.z+D*Math.cos(a)],[h.x,h.y-0.11,h.z],22)})()")%(p,angs[p])
    shots.append(js)
json.dump({'helpers':H,'shots':shots},open(sys.argv[2],'w'))
