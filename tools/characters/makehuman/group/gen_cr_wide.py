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
pre=open(sys.argv[2]).read()+open(sys.argv[3]).read()
S=[]
def add(poses,c,t,fov,post=""): S.append({"R":R,"angs":angs,"pre":pre,"post":post,"poses":poses,"cam":c,"tgt":t,"fov":fov})
# 0 케이 1 베스 2 딥다크 3 세리나
# A 케이가 회의 시작(손가락 셈)
add([P(2,COUNT,hr="v",face="focus"),P(0,CROSS,face="neutral"),P(0,m(HIP_L,HIP_R),fm=[["smug",.4]]),P(0,GL,hl="relax",fm=[["sad",.3]])],cam(202,3.2,2.3),[0,1.2,0.25],34)
# B 케이 점프(올라가는 중, 가슴은 뒤처져 아래로)
add([P([0,2.75,0],UP,hl="open",hr="open",face="focus",kneeL=28,kneeR=22,lean=[-6,0,0]),P(0,None,face="surprise"),P(0,m(HIP_L,HIP_R),face="neutral"),P(0,CROSS,fm=[["smile",.5]])],cam(195,3.0,1.6),pos(0,1.45),30,"JUMP(0,0.34);BOUNCE(0,-0.5)")
# C 세리나 착지(무릎 굽힘, 가슴 크게 아래로)
add([P(3,None,fm=[["smile",.6]]),P(3,GL,hl="open",face="grin"),P(3,m(HIP_L,HIP_R),fm=[["smug",.5]]),P([0,2.7,0],LAND,hl="open",hr="open",fm=[["surprise",.6],["grin",.3]],kneeL=34,kneeR=30,lean=[14,0,0])],cam(114,3.0,1.45),pos(3,1.15),30,"BOUNCE(3,-0.55)")
# D 다 같이 점프하며 손뼉(정점, 가슴 위로)
add([P(1,CLAPUP,hl="open",hr="open",face="cheer",kneeL=26,kneeR=26),P(3,CLAPUP,hl="open",hr="open",face="cheer",kneeL=30,kneeR=24),P(0,CLAPLO,hl="open",hr="open",fm=[["smile",.4]],kneeL=10,kneeR=10),P(1,UP,hl="open",hr="open",face="grin",kneeL=24,kneeR=28)],cam(150,3.6,0.4),[0,1.25,0],50,
    "JUMP(0,0.3);JUMP(1,0.36);JUMP(2,0.08);JUMP(3,0.32);BOUNCE(0,0.3);BOUNCE(1,0.32);BOUNCE(2,0.15);BOUNCE(3,0.35)")
json.dump(S,open(sys.argv[1],'w'))
