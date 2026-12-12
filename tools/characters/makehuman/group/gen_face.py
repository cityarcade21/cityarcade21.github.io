import json,math,sys
R=0.62; angs=[0,90,180,270]; EYE=[1.55,1.56,1.645,1.56]
CR={"upperarm_r":[-0.05,-0.6,0.8],"lowerarm_r":[0.22,0.96,0.0]}
CHEEK={"r":{"raise":72,"fwd":68,"elbow":158,"twist":-40,"wrist":30}}
def at(i,d,h,side=0):
  a=math.radians(angs[i]); ex,ez=math.sin(a),math.cos(a)   # 사람 자리(바깥) 방향
  tx,tz=-ez,ex  # 옆 방향
  f=[R*ex,EYE[i],R*ez]; c=[f[0]-ex*d+tx*side,h,f[2]-ez*d+tz*side]
  return c,f
S=[]
PRE="FACES.surp2=Object.assign({},FACES.surprise);delete FACES.surp2['mouth-open'];delete FACES.surp2['mouth-pursing'];"
def add(i,poses,d,h,fov,side=0,dy=0):
  c,f=at(i,d,h,side); f[1]+=dy
  for k,p in enumerate(poses):
    if k==i: p["look"]=c
  S.append({"pre":PRE,"R":R,"angs":angs,"poses":poses,"cam":c,"tgt":f,"fov":fov})
def P(look,**k): o={"look":look}; o.update(k); return o
# 케이: 활짝 웃음, 살짝 고개 기울임
add(0,[P(None,face="focus",extra=[0,0,8]),P(0),P(0),P(0)],1.0,1.57,15,0.06,-0.01)
# 베스: 티아라 아래 부드러운 미소, 살짝 아래에서
add(1,[P(1),P(None,fm=[["smug",0.45]],extra=[0,-3,-5]),P(1),P(1)],1.0,1.5,15.5,-0.08,0.01)
# 딥다크: 뺨 옆 V + 윙크
add(2,[P(2),P(2),P(None,face={"eye-left-closure":0.95,"eyebrows-left-down":0.35,"eye-right-slit":0.15},extra=[0,-4,12]),P(2)],1.0,1.66,15,0.05,-0.01)
# 세리나: 턱 괴고 의미심장한 미소
add(3,[P(3),P(3),P(3),P(None,fm=[["surp2",0.8]],arms={"r":{}},w=CR,hr="soft",extra=[0,4,-6])],1.0,1.6,17,-0.06,-0.04)
json.dump(S,open(sys.argv[1],'w'))
