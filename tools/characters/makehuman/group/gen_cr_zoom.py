import json,math,sys
def P(look,w=None,**k):
  o={"look":look}
  if w: o["w"]=w; o["arms"]={s:{} for s in 'lr' if any(n.endswith('_'+s) for n in w)}
  o.update(k); return o
def m(*ds):
  r={}
  for d in ds: r.update(d)
  return r
GR={"upperarm_r":[-0.3,-0.85,0.35],"lowerarm_r":[-0.2,0.15,1],"hand_r":[-0.15,0.3,1]}
GL={"upperarm_l":[0.3,-0.92,0.2],"lowerarm_l":[0.35,0.45,0.82],"hand_l":[0.3,0.6,0.7]}
COUNT={"upperarm_r":[-0.2,-0.95,0.2],"lowerarm_r":[0.15,0.55,0.82],"hand_r":[0.1,0.8,0.55]}
HIP_L={"upperarm_l":[0.62,-0.72,-0.2],"lowerarm_l":[-0.4,-0.8,0.22]}
HIP_R={"upperarm_r":[-0.62,-0.72,-0.2],"lowerarm_r":[0.4,-0.8,0.22]}
CROSS={"upperarm_l":[0.3,-0.85,0.45],"lowerarm_l":[-0.9,0.1,0.3],"upperarm_r":[-0.3,-0.85,0.45],"lowerarm_r":[0.9,0.15,0.3]}
UP={"upperarm_l":[0.3,0.94,0.15],"lowerarm_l":[0.12,1,0.12],"hand_l":[0.1,1,0.1],"upperarm_r":[-0.3,0.94,0.15],"lowerarm_r":[-0.12,1,0.12],"hand_r":[-0.1,1,0.1]}
UPR={"upperarm_r":[-0.2,0.96,0.2],"lowerarm_r":[-0.05,1,0.1],"hand_r":[0,1,0.05]}
CLAPUP={"upperarm_l":[0.25,0.88,0.4],"lowerarm_l":[-0.55,0.7,0.45],"hand_l":[-0.6,0.7,0.3],"upperarm_r":[-0.25,0.88,0.4],"lowerarm_r":[0.55,0.7,0.45],"hand_r":[0.6,0.7,0.3]}
CLAPLO={"upperarm_l":[0.3,-0.8,0.5],"lowerarm_l":[-0.7,0.2,0.68],"upperarm_r":[-0.3,-0.8,0.5],"lowerarm_r":[0.7,0.2,0.68]}
CLAP={"upperarm_l":[0.3,-0.55,0.78],"lowerarm_l":[-0.7,0.45,0.55],"hand_l":[-0.6,0.6,0.5],"upperarm_r":[-0.3,-0.55,0.78],"lowerarm_r":[0.7,0.45,0.55],"hand_r":[0.6,0.6,0.5]}
LAND={"upperarm_l":[0.65,-0.55,0.3],"lowerarm_l":[0.6,0.2,0.7],"upperarm_r":[-0.65,-0.55,0.3],"lowerarm_r":[-0.6,0.2,0.7]}
R=0.62;angs=[0,90,180,270]
def cam(th,D,h): t=math.radians(th); return [D*math.sin(t),h,D*math.cos(t)]
def pos(i,h): a=math.radians(angs[i]); return [R*math.sin(a),h,R*math.cos(a)]
pre=open(sys.argv[2]).read()+open(sys.argv[3]).read()+";FACES.surp2=Object.assign({},FACES.surprise);delete FACES.surp2['mouth-open'];delete FACES.surp2['mouth-pursing'];"
S=[]
def add(poses,c,t,fov,post=""): S.append({"R":R,"angs":angs,"pre":pre,"post":post,"poses":poses,"cam":c,"tgt":t,"fov":fov})
# 0 케이 1 베스 2 딥다크 3 세리나

def posR(i,h,r): a=math.radians(angs[i]); return [r*math.sin(a),h,r*math.cos(a)]
KAYA=[P(2,COUNT,hr="v",face="focus"),P(0,CROSS,face="neutral"),P(0,m(HIP_L,HIP_R),fm=[["smug",.4]]),P(0,GL,hl="relax",fm=[["sad",.3]])]
KAYJ=[P([0,2.75,0],UP,hl="open",hr="open",face="focus",kneeL=28,kneeR=22,lean=[-6,0,0]),P(0,None,face="surp2"),P(0,m(HIP_L,HIP_R),face="neutral"),P(0,CROSS,fm=[["smug",.3]])]
SEL=[P(3,None,face="focus"),P(3,GL,hl="open",face="surp2"),P(3,m(HIP_L,HIP_R),fm=[["smug",.5]]),P([0,2.7,0],LAND,hl="open",hr="open",fm=[["surp2",.8],["focus",.3]],kneeL=34,kneeR=30,lean=[14,0,0])]
ALL=[P(1,CLAPUP,hl="open",hr="open",fm=[["surp2",.5],["focus",.4]],kneeL=26,kneeR=26),P(3,CLAPUP,hl="open",hr="open",face="surp2",kneeL=30,kneeR=24),P(0,CLAPLO,hl="open",hr="open",fm=[["smug",.4]],kneeL=10,kneeR=10),P(1,UP,hl="open",hr="open",face="focus",kneeL=24,kneeR=28)]
JALL="JUMP(0,0.3);JUMP(1,0.36);JUMP(2,0.08);JUMP(3,0.32);BOUNCE(0,0.3);BOUNCE(1,0.32);BOUNCE(2,0.15);BOUNCE(3,0.35)"
DDUP=[P(2,None,face="surp2"),P(2,CROSS,face="surp2"),P([0,2.27,0],m(HIP_L,HIP_R),face="neutral"),P(2,GL,hl="open",face="surp2")]
# E 케이 얼굴·상반신(회의 시작)
add(KAYA,cam(200,3.0,1.6),pos(0,1.38),17)
# F 케이 점프 가슴·얼굴 가까이
add(KAYJ,cam(196,2.9,1.75),pos(0,1.62),15,"JUMP(0,0.34);BOUNCE(0,-0.5)")
# G 세리나 착지 상반신
add(SEL,cam(110,2.8,1.35),pos(3,1.22),16,"BOUNCE(3,-0.38)")
# H 다 같이 점프: 베스 상반신(정점, 가슴 위로)
S.append({"R":1.0,"angs":angs,"pre":pre,"post":JALL,"poses":ALL,"cam":cam(250,3.4,1.95),"tgt":posR(1,1.72,1.0),"fov":17})
# I 다 같이 점프: 케이·세리나 둘(올려다봄)
S.append({"R":1.0,"angs":angs,"pre":pre,"post":JALL,"poses":ALL,"cam":cam(135,3.3,0.9),"tgt":[-0.5,1.62,0.5],"fov":24})
# J 딥다크 전구 올려다봄 얼굴
add(DDUP,cam(18,3.0,1.45),pos(2,1.55),13)
json.dump(S,open(sys.argv[1],'w'))
