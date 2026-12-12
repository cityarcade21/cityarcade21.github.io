import json,math,sys
CROSS={"thigh_l":[0.72,-0.08,0.69],"thigh_r":[-0.72,-0.08,0.69],"calf_l":[-0.92,-0.05,0.38],"calf_r":[0.92,0.02,0.2],"foot_l":[-0.3,-0.3,-0.9],"foot_r":[0.3,-0.3,-0.9],
  "upperarm_l":[0.35,-0.92,0.15],"upperarm_r":[-0.35,-0.92,0.15],"lowerarm_l":[0.35,-0.35,0.87],"lowerarm_r":[-0.35,-0.35,0.87],"hand_l":[0.3,-0.5,0.8],"hand_r":[-0.3,-0.5,0.8]}
KNEES={"thigh_l":[0.15,0.45,0.88],"thigh_r":[-0.15,0.45,0.88],"calf_l":[0.03,-0.85,0.5],"calf_r":[-0.03,-0.85,0.5],"foot_l":[0,-0.3,0.95],"foot_r":[0,-0.3,0.95],
  "upperarm_l":[0.3,-0.78,-0.55],"upperarm_r":[-0.3,-0.78,-0.55],"lowerarm_l":[0.2,-0.92,-0.35],"lowerarm_r":[-0.2,-0.92,-0.35],"hand_l":[0.15,-0.3,-0.95],"hand_r":[-0.15,-0.3,-0.95]}
STAR={"thigh_l":[0.45,-0.9,0.05],"thigh_r":[-0.45,-0.9,0.05],"calf_l":[0.3,-1,0],"calf_r":[-0.3,-1,0],"foot_l":[0.2,-0.3,1],"foot_r":[-0.2,-0.3,1],
  "upperarm_l":[0.7,0.75,0.05],"upperarm_r":[-0.7,0.75,0.05],"lowerarm_l":[0.8,0.6,0],"lowerarm_r":[-0.8,0.6,0],"hand_l":[0.8,0.6,0],"hand_r":[-0.8,0.6,0]}
TUCK={"thigh_l":[0.12,0.1,1],"thigh_r":[-0.12,0.1,1],"calf_l":[0.05,-1,0.1],"calf_r":[-0.05,-1,0.1],"foot_l":[0,-0.2,1],"foot_r":[0,-0.2,1],
  "upperarm_l":[0.2,0.97,0.15],"upperarm_r":[-0.2,0.97,0.15],"lowerarm_l":[0.1,1,0.1],"lowerarm_r":[-0.1,1,0.1],"hand_l":[0,1,0],"hand_r":[0,1,0]}
SPLITJ={"thigh_l":[0.05,-0.35,0.94],"calf_l":[0.03,-0.6,0.8],"foot_l":[0,-0.2,1],"thigh_r":[-0.05,-0.75,-0.65],"calf_r":[-0.05,-0.45,-0.9],"foot_r":[0,-0.6,-0.8],
  "upperarm_l":[0.75,0.6,0.2],"lowerarm_l":[0.7,0.7,0.1],"upperarm_r":[-0.2,0.95,0.2],"lowerarm_r":[-0.1,1,0.1],"hand_l":[0.6,0.8,0],"hand_r":[0,1,0]}
def J(d,pad): e=dict(d); e["pad"]=pad; return e
def mx(a,b): e=dict(a); e.update(b); return e
TALKARM={"upperarm_r":[-0.3,-0.88,0.3],"lowerarm_r":[-0.25,0.2,1],"hand_r":[-0.2,0.35,1]}
# 춤(setPose 값)
PT=lambda sd:{"arms":({"r":{"raise":140,"fwd":20,"elbow":12,"wrist":-10},"l":{"raise":30,"fwd":-30,"elbow":100,"twist":110}} if sd>0 else {"l":{"raise":140,"fwd":20,"elbow":12,"wrist":-10},"r":{"raise":30,"fwd":-30,"elbow":100,"twist":110}}),
  "dx":-0.3*sd,"kneeL":8 if sd>0 else 14,"kneeR":14 if sd>0 else 8,"lean":[2,16*sd,7*sd],"hip":-5*sd,"hl":"relax" if sd>0 else "point","hr":"point" if sd>0 else "relax"}
WAVE={"arms":{"l":{"raise":70,"fwd":5,"elbow":60,"twist":-10,"wrist":-25},"r":{"raise":45,"fwd":5,"elbow":80,"twist":-10,"wrist":25}},"dx":0.25,"kneeL":10,"kneeR":4,"lean":[0,6,6],"hip":7,"hl":"open","hr":"open"}
CHEEK={"arms":{"r":{"raise":72,"fwd":68,"elbow":158,"twist":-40,"wrist":30},"l":{"raise":30,"fwd":-30,"elbow":100,"twist":110}},"dx":-0.2,"kneeR":12,"lean":[3,-12,-6],"hip":6,"extra":[-8,-5,14],"hr":"v","face":"wink"}
UP={"arms":{"l":{"raise":160,"fwd":10,"elbow":25},"r":{"raise":160,"fwd":10,"elbow":25}},"kneeL":8,"kneeR":8,"lean":[-4,0,0],"hl":"open","hr":"open","face":"cheer"}
PUMP={"arms":{"l":{"raise":5,"fwd":55,"elbow":110,"twist":-30,"wrist":10},"r":{"raise":5,"fwd":30,"elbow":95,"twist":-30,"wrist":10}},"dx":0.4,"kneeL":16,"kneeR":4,"lean":[4,10,-5],"hip":7,"hl":"fist","hr":"fist","face":"smile"}
def P(look,**k): o={"look":look}; o.update(k); return o
def D(look,dance,**k): o={"look":look}; o.update(dance); o.update(k); return o
angs=[0,90,180,270]
def cam(th,D_,h): t=math.radians(th); return [D_*math.sin(t),h,D_*math.cos(t)]
def pos(R,i,h): a=math.radians(angs[i]); return [R*math.sin(a),h,R*math.cos(a)]
S=[]
def add(R,poses,c,t,f,an=None): S.append({"R":R,"angs":an or angs,"poses":poses,"cam":c,"tgt":t,"fov":f})
Rs=0.95
# 1 넷이 바닥에 둘러앉아 수다 — 위에서 넓게
add(Rs,[P(2,yoga=CROSS,face="smile",hl="soft",hr="soft"),P(2,yoga=KNEES,face="smile"),P(0,yoga=mx(CROSS,TALKARM),hr="open",face="smile"),P(2,yoga=CROSS,face="smile",hl="soft",hr="soft")],cam(40,3.6,2.6),[0,0.45,0],30)
# 2 케이·세리나는 앉고, 딥다크·베스는 서서 내려다보며 말함
add([0.9,0.7,0.7,0.9],[P(2,yoga=KNEES,face="smile"),P(0,face="smile",arms={"r":{}},w=TALKARM,hr="open"),P(0,face="smile"),P(1,yoga=CROSS,face="grin",hl="soft",hr="soft")],cam(225,3.8,1.5),[0,0.85,0],28)
# 3 앉은 베스 얼굴 줌(말하는 중)
add(Rs,[P(1,yoga=CROSS,hl="soft",hr="soft",face="smile"),P(3,yoga=mx(CROSS,TALKARM),hr="open",face="smile",extra=[0,-3,6]),P(1,yoga=KNEES),P(1,yoga=CROSS,hl="soft",hr="soft")],cam(250,3.2,1.25),pos(Rs,1,0.85),16)
# 4 케이 점프(몸 웅크려 두 팔 위로), 나머지 서서 봄 — 낮은 각도
add(0.7,[P(2,yoga=J(TUCK,0.45),face="cheer"),P(0,face="grin"),P(0,face="smile",kneeL=6),P(0,face="grin")],cam(200,3.6,0.5),[0,1.25,0],34)
# 5 세리나 별 점프, 딥다크 두 팔 위로 환호
add(0.7,[P(3,face="smile"),P(3,face="grin"),D(3,UP),P(1,yoga=J(STAR,0.35),hl="open",hr="open",face="cheer")],cam(70,3.8,1.0),[-0.2,1.2,0],32)
# 6 넷이 함께 점프 — 넓게 낮은 각도
add(0.75,[P(2,yoga=J(STAR,0.3),hl="open",hr="open",face="cheer"),P(3,yoga=J(TUCK,0.4),hl="open",hr="open",face="cheer"),P(0,yoga=J(SPLITJ,0.32),hl="open",hr="open",face="grin"),P(1,yoga=J(STAR,0.38),hl="open",hr="open",face="cheer")],cam(25,4.4,0.6),[0,1.3,0],36)
# 7 케이·베스 마주 보며 같은 춤(대각선 찌르기), 둘을 당겨서
add(0.7,[D(1,PT(1),face="grin"),D(0,PT(-1),face="grin"),P(0,face="smile"),P(1,face="smile",kneeL=6)],cam(225,4.2,1.7),[0.33,1.15,0.33],20,[25,65,195,255])
# 8 넷 다 춤 — 넓게
add(0.75,[D(1,WAVE,face="smile"),D(3,PUMP),D(0,UP),D(2,PT(1),face="grin")],cam(30,4.6,1.7),[0,1.05,0],30)
# 9 딥다크 춤 마무리 자세(뺨 옆 V, 윙크) 줌
add(0.7,[P(2,face="smile"),P(2,face="smile"),D(0,CHEEK),P(2,face="grin")],cam(22,3.6,1.6),pos(0.7,2,1.4),15)
# 10 앉아서 손뼉 치는 둘, 춤추는 둘 — 위에서
add([0.95,0.7,0.95,0.7],[P(3,yoga=CROSS,face="grin",hl="soft",hr="soft"),D(0,WAVE,face="grin"),P(1,yoga=KNEES,face="smile"),D(1,PUMP)],cam(135,4.0,2.5),[0,0.75,0],30)
json.dump(S,open(sys.argv[1],'w'))
