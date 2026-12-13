import json,math,sys
HIP_L={"upperarm_l":[0.62,-0.72,-0.2],"lowerarm_l":[-0.4,-0.8,0.22]}
HIP_R={"upperarm_r":[-0.62,-0.72,-0.2],"lowerarm_r":[0.4,-0.8,0.22]}
BEH={"upperarm_l":[0.2,-0.9,-0.35],"lowerarm_l":[-0.5,-0.4,-0.6],"upperarm_r":[-0.2,-0.9,-0.35],"lowerarm_r":[0.5,-0.4,-0.6]}
GR={"upperarm_r":[-0.3,-0.85,0.35],"lowerarm_r":[-0.2,0.15,1],"hand_r":[-0.15,0.3,1]}
GR2={"upperarm_r":[-0.35,-0.92,0.12],"lowerarm_r":[-0.5,0.65,0.55],"hand_r":[-0.45,0.75,0.45]}
GL={"upperarm_l":[0.3,-0.92,0.2],"lowerarm_l":[0.35,0.45,0.82],"hand_l":[0.3,0.6,0.7]}
CHIN_R={"upperarm_r":[-0.05,-0.6,0.8],"lowerarm_r":[0.22,0.96,0.0]}
HAIR_L={"upperarm_l":[0.7,0.1,0.1],"lowerarm_l":[-0.3,0.9,-0.2]}
def P(look,w=None,**k):
  o={"look":look}
  if w: o["w"]=w; o["arms"]={s:{} for s in 'lr' if any(n.endswith('_'+s) for n in w)}
  o.update(k); return o
def m(*ds):
  r={}
  for d in ds: r.update(d)
  return r
R=0.62; angs=[0,90,180,270]
def pos(i,h): a=math.radians(angs[i]); return [R*math.sin(a),h,R*math.cos(a)]
def cam(th,D,h): t=math.radians(th); return [D*math.sin(t),h,D*math.cos(t)]
def mid(a,b): return [(x+y)/2 for x,y in zip(a,b)]
# 0 케이 1 베스 2 딥다크 3 세리나
S=[]
def add(poses,c,t,fov): S.append({"R":R,"angs":angs,"poses":poses,"cam":c,"tgt":t,"fov":fov})
# 1 위에서 비스듬히 전체: 딥다크가 말함
add([P(2,HIP_L,hip=4),P(2,BEH),P(0,GR,hr="open",face="smile"),P(2,CHIN_R,hr="soft")],cam(45,4.4,3.1),[0,0.75,0],31)
# 2 눈높이: 세리나가 두 손 손짓하며 웃음
add([P(3,None,face="smile",kneeL=8),P(3,HIP_R,face="smile"),P(3,BEH,face="smile"),P(1,m(GR2,GL),hr="open",hl="open",face="grin")],cam(135,3.7,1.5),[0,0.95,0],32)
# 3 줌: 케이 웃는 상반신(다른 사람 어깨 너머)
add([P(2,m(GR2),hr="open",face="grin",extra=[0,-5,8]),P(0,None,face="smile"),P(0,HIP_L,face="grin"),P(0,BEH,face="smile")],cam(205,2.4,1.65),pos(0,1.5),17)
# 4 거의 바로 위에서
add([P(1,HIP_L),P(3,m(GR,GL),hr="open",hl="open",face="smile"),P(1,None,face="smile"),P(1,CHIN_R,hr="soft")],cam(10,1.6,5.6),[0,0.4,0],34)
# 5 줌: 베스와 딥다크 얼굴(세리나·케이 사이로)
add([P(1,None),P(2,None,face="smile",extra=[0,0,6]),P(1,m(GR),hr="open",face="grin"),P(2,BEH)],cam(315,3.4,1.55),mid(pos(1,1.58),pos(2,1.62)),19)
# 6 낮은 각도에서 올려다봄: 케이가 말함
add([P(1,BEH,face="smile"),P(0,m(GR2,GL),hr="open",hl="open",face="grin"),P(1,HIP_R,face="smile"),P(1,None,face="smile",kneeR=8)],cam(300,3.0,0.45),[0,1.1,0],40)
# 7 줌: 세리나와 케이(베스·딥다크 사이로)
add([P(3,HIP_L,face="grin"),P(3,None),P(0,BEH),P(0,m(GR2),hr="open",face="smile")],cam(135,3.6,2.35),mid(pos(0,1.4),pos(3,1.4)),17)
# 8 옆 눈높이 넓게: 베스가 두 손 허리
add([P(1,None,face="smile"),P(2,m(HIP_L,HIP_R),face="smile"),P(1,m(GR),hr="open",face="smile"),P(1,CHIN_R,hr="soft")],cam(300,4.4,1.3),[0,0.9,0],32)
# 9 줌: 딥다크 말하는 얼굴과 손
add([P(2,None,face="smile"),P(2,BEH),P(3,m(GR,GL),hr="open",hl="open",face="smile",extra=[0,-4,0]),P(2,HIP_R,face="smile")],cam(40,3.0,1.6),pos(2,1.5),18)
# 10 모두 웃는 순간, 반대쪽 위에서
add([P(1,None,face="grin",lean=[6,0,0]),P(0,m(GR2),hr="open",face="cheer"),P(1,None,face="grin",extra=[0,-6,-8]),P(1,BEH,face="grin")],cam(230,4.4,2.6),[0,0.85,0],30)
json.dump(S,open(sys.argv[1],'w'))
