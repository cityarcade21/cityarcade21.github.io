import json,math,sys,random,re
_g=open(sys.argv[3]).read().split("# 서서 대화 25")[0]
_g=_g.replace("rnd=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 7)","rnd=random.Random(int(sys.argv[5]))")
exec(_g)
Y20=[]
for s in json.load(open(sys.argv[4])):
  m=re.match(r'yoga\((\{.*?\})\s*,o\)',s['o']['post']); Y20.append((json.loads(m.group(1)),s['o'].get('hl','soft'),s['o'].get('hr','soft')))
LYING=[8,10,14,15]; YOGA_ST=[3,4,5,6,7,9,11,12,13,16,19]
KNEEL={"thigh_l":[0.1,-1,0.05],"thigh_r":[-0.1,-1,0.05],"calf_l":[0.02,-0.08,-1],"calf_r":[-0.02,-0.08,-1],"foot_l":[0,-0.5,-0.85],"foot_r":[0,-0.5,-0.85]}
SEIZA={"thigh_l":[0.12,-0.25,0.96],"thigh_r":[-0.12,-0.25,0.96],"calf_l":[0.02,-0.1,-1],"calf_r":[-0.02,-0.1,-1],"foot_l":[0,-0.3,-0.95],"foot_r":[0,-0.3,-0.95],
  "upperarm_l":[0.2,-0.85,0.45],"upperarm_r":[-0.2,-0.85,0.45],"lowerarm_l":[-0.1,-0.4,0.9],"lowerarm_r":[0.1,-0.4,0.9],"hand_l":[0,-0.6,0.8],"hand_r":[0,-0.6,0.8]}
HUG={"thigh_l":[0.12,0.6,0.79],"thigh_r":[-0.12,0.6,0.79],"calf_l":[0.02,-0.95,0.3],"calf_r":[-0.02,-0.95,0.3],"foot_l":[0,-0.3,0.95],"foot_r":[0,-0.3,0.95],
  "upperarm_l":[0.25,-0.6,0.76],"upperarm_r":[-0.25,-0.6,0.76],"lowerarm_l":[-0.7,0.1,0.7],"lowerarm_r":[0.7,0.1,0.7],"hand_l":[-0.8,0,0.6],"hand_r":[0.8,0,0.6]}
STRETCH={"upperarm_l":[0.15,1,0.05],"upperarm_r":[-0.15,1,0.05],"lowerarm_l":[-0.15,1,0.05],"lowerarm_r":[0.15,1,0.05],"hand_l":[-0.2,1,0],"hand_r":[0.2,1,0]}
SIDEB={"spine_01":[0.12,1,0],"spine_02":[0.3,0.95,0],"spine_03":[0.45,0.9,0],"upperarm_r":[0.4,0.92,0],"lowerarm_r":[0.75,0.65,0],"hand_r":[0.8,0.6,0]}
BENDK={"spine_01":[0,0.9,0.42],"spine_02":[0,0.75,0.66],"spine_03":[0,0.7,0.72],"neck_01":[0,0.85,0.5],"head":[0,0.9,0.4],
  "thigh_l":[0.1,-0.95,0.25],"thigh_r":[-0.1,-0.95,0.25],"calf_l":[0.02,-0.95,-0.3],"calf_r":[-0.02,-0.95,-0.3],
  "upperarm_l":[0.15,-0.9,0.4],"upperarm_r":[-0.15,-0.9,0.4],"lowerarm_l":[0.05,-0.95,0.2],"lowerarm_r":[-0.05,-0.95,0.2]}
WALK=lambda sd:{"thigh_l":[0.08,-0.95,0.3*sd],"thigh_r":[-0.08,-0.95,-0.25*sd],"calf_l":[0.02,-1,0.05*sd if sd>0 else -0.35],"calf_r":[-0.02,-1,-0.35 if sd>0 else 0.05],
  "upperarm_l":[0.12,-0.97,-0.25*sd],"upperarm_r":[-0.12,-0.97,0.25*sd],"lowerarm_l":[0.08,-0.9,0.4],"lowerarm_r":[-0.08,-0.9,0.4]}
MOODS={'day':"",
 'sunset':"__S.sc.background.setHex(0xf2a46e);__S.sc.fog.color.setHex(0xf2a46e);__S.sideL.color.setHex(0xffc08a);__S.sideL.intensity=0.95;__S.sideL.position.set(-7,2.2,3);__S.floor.material.color.setHex(0x8a6e62);",
 'dusk':"__S.sc.background.setHex(0x3c4a78);__S.sc.fog.color.setHex(0x3c4a78);__S.sideL.color.setHex(0xb8c8ff);__S.sideL.intensity=0.6;__S.floor.material.color.setHex(0x4a4c5c);",
 'warm':"__S.sc.background.setHex(0xe9dcc8);__S.sc.fog.color.setHex(0xe9dcc8);__S.sideL.color.setHex(0xfff0dc);__S.floor.material.color.setHex(0xb8a48c);"}
RESET="__S.sc.background.setHex(0xbcd4ea);__S.sc.fog.color.setHex(0xbcd4ea);__S.sideL.color.setHex(0xffffff);__S.sideL.intensity=0.75;__S.sideL.position.set(-7,4,4);__S.floor.material.color.setHex(0x84868f);"
def mood(): return rnd.choice(['day','day','sunset','dusk','warm'])
def addm(lab,R,poses,c,t,f,an=None):
  md=mood(); S.append({"pre":PRE+RESET+MOODS[md],"R":R,"angs":an or angs,"poses":poses,"cam":c,"tgt":t,"fov":f}); LAB.append(lab+'-'+md)
def yy(i,look,d,hl='soft',hr='soft'): return yog(look,d,hl,hr)
# 1 요가 모임 20
for n in range(20):
  poses=[]
  for i in range(4):
    d,hl,hr=Y20[rnd.choice(YOGA_ST)]; poses.append(yy(i,(i+2)%4,d,hl,hr))
  k,c,t,f=camkind(1.1,rnd.randrange(4)); t=[t[0],min(t[1],0.85),t[2]]; addm('yoga-'+k,1.1,poses,c,t,f)
# 2 눕기·쉬기 12 (누운 사람 1~2, 나머지 앉기)
for n in range(12):
  ly=rnd.sample(range(4),rnd.choice([1,2])); poses=[]
  for i in range(4):
    if i in ly: d,hl,hr=Y20[rnd.choice(LYING)]; poses.append(yy(i,None,d,hl,hr))
    else: poses.append(yog(ly[0],rnd.choice([CROSS,KNEES,HUG,SEIZA])))
  k,c,t,f=camkind(1.3,ly[0],seated=True); addm('rest-'+k,1.3,poses,c,t,f)
# 3 무릎 꿇기·정좌·무릎 안기 12
for n in range(12):
  sp=rnd.randrange(4); poses=[]
  for i in range(4):
    d=rnd.choice([mx(KNEEL,{}),SEIZA,HUG,mx(KNEEL,TALKARM) if i==sp else SEIZA])
    poses.append(yog(sp if i!=sp else (i+2)%4,d,"soft","open" if d.get("hand_r")==TALKARM.get("hand_r") else "soft"))
  k,c,t,f=camkind(0.95,sp,seated=True); addm('kneel-'+k,0.95,poses,c,t,f)
# 4 스트레칭·허리 숙이기 12
for n in range(12):
  poses=[]
  for i in range(4):
    c_=rnd.random()
    if c_<0.3: o=stand(None,(STRETCH,"open","open")); o["lean"]=[-3,0,0]
    elif c_<0.55: o={"look":None,"yoga":SIDEB,"hl":"open","hr":"open"}; o.update(face())
    elif c_<0.75: o={"look":None,"yoga":BENDK,"hl":"relax","hr":"relax"}; o.update(face())
    else: o=stand((i+2)%4,rnd.choice(LISTEN))
    poses.append(o)
  k,c,t,f=camkind(0.8,rnd.randrange(4)); addm('stretch-'+k,0.8,poses,c,t,f)
# 5 걸으며 이야기(한 줄로 나란히, 같은 방향) 10
for n in range(10):
  an=[90,90,90,90]; R=[0,0,0,0]; poses=[]
  xs=[-1.05,-0.35,0.35,1.05]
  for i in range(4): o={"look":[xs[(i+1)%4]*0+0.0,1.5,3.0] if rnd.random()<0.5 else None,"yoga":WALK(rnd.choice([1,-1])),"hl":"relax","hr":"relax"}; o.update(face()); poses.append(o)
  pre="__S.MS.forEach((m,i)=>{m.g2.position.x=%s[i];m.g2.position.z=0;m.g2.rotation.y=%f;});" % (json.dumps(xs),0.0)
  th=rnd.uniform(-40,40); c=cam(th,rnd.uniform(4.2,5.0),rnd.uniform(1.0,1.8)); 
  md=mood(); S.append({"pre":PRE+RESET+MOODS[md],"R":0,"angs":an,"poses":poses,"post0":pre,"cam":c,"tgt":[0,0.95,0],"fov":rnd.uniform(26,32)}); LAB.append('walk-'+md)
# 6 대화·춤·점프를 다른 빛으로 24
for n in range(24):
  kind=rnd.choice(['talk','dance','jump']); sp=rnd.randrange(4); poses=[]
  for i in range(4):
    if kind=='talk': poses.append(stand(sp if i!=sp else (i+2)%4, rnd.choice(SPEAK) if i==sp else rnd.choice(LISTEN)))
    elif kind=='dance': poses.append(dance(sp if i!=sp else (i+2)%4,rnd.choice([PT(1),PT(-1),WAVE,UP,PUMP,CHEEK])))
    else: poses.append(yog(sp,J(rnd.choice([STAR,TUCK,SPLITJ]),round(rnd.uniform(0.28,0.42),2)),"open","open") if rnd.random()<0.5 else stand(sp,rnd.choice(LISTEN)))
  k,c,t,f=camkind(0.7,sp,low=(kind=='jump'))
  if kind=='jump' and k=='med': t[1]+=0.45; f*=1.45
  addm(kind+'-'+k,0.7,poses,c,t,f)
# 7 얼굴: 옆모습·3/4·올려다봄 10
for n in range(10):
  i=rnd.randrange(4); a=math.radians(angs[i]); ex,ez=math.sin(a),math.cos(a); side=rnd.choice([0.35,-0.35,0.6,-0.6,0.15]); d=1.0
  fpt=[0.62*ex,EYE[i]-0.02,0.62*ez]; c=[fpt[0]-ex*d-ez*side,round(EYE[i]+rnd.uniform(-0.25,0.1),3),fpt[2]-ez*d+ex*side]
  poses=[stand(i,rnd.choice(LISTEN)) for j in range(4)]
  lk=(i+rnd.choice([1,2,3]))%4; me=stand(lk,rnd.choice([(None,"relax","relax"),(CR,"relax","soft")])); poses[i]=me
  addm('face',0.62,poses,c,fpt,rnd.uniform(14,17))
json.dump(S,open(sys.argv[1],'w')); json.dump(LAB,open(sys.argv[1]+'.lab','w')); print(len(S))
