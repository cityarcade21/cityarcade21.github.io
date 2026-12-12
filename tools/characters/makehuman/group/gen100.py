import json,math,sys,random
exec(open(sys.argv[2]).read().split("def P(look")[0])   # gen_act.py 자세 정의만 가져옴(CROSS,KNEES,STAR,TUCK,SPLITJ,J,mx,TALKARM,PT,WAVE,CHEEK,UP,PUMP)
rnd=random.Random(int(sys.argv[3]) if len(sys.argv)>3 else 7)
HL={"upperarm_l":[0.62,-0.72,-0.2],"lowerarm_l":[-0.4,-0.8,0.22]}
HR={"upperarm_r":[-0.62,-0.72,-0.2],"lowerarm_r":[0.4,-0.8,0.22]}
CR={"upperarm_r":[-0.05,-0.6,0.8],"lowerarm_r":[0.22,0.96,0.0]}
GR={"upperarm_r":[-0.3,-0.88,0.3],"lowerarm_r":[-0.25,0.2,1],"hand_r":[-0.2,0.35,1]}
GR2={"upperarm_r":[-0.35,-0.92,0.12],"lowerarm_r":[-0.5,0.65,0.55],"hand_r":[-0.45,0.75,0.45]}
GL={"upperarm_l":[0.3,-0.92,0.2],"lowerarm_l":[0.35,0.45,0.82],"hand_l":[0.3,0.6,0.7]}
WIDE={"upperarm_l":[0.45,-0.85,0.25],"lowerarm_l":[0.5,0.6,0.62],"hand_l":[0.45,0.7,0.55],"upperarm_r":[-0.45,-0.85,0.25],"lowerarm_r":[-0.5,0.6,0.62],"hand_r":[-0.45,0.7,0.55]}
SHRUG={"upperarm_l":[0.22,-0.96,0.1],"lowerarm_l":[0.4,0.45,0.8],"hand_l":[0.45,0.6,0.65],"upperarm_r":[-0.22,-0.96,0.1],"lowerarm_r":[-0.4,0.45,0.8],"hand_r":[-0.45,0.6,0.65]}
POINT={"upperarm_r":[-0.2,-0.7,0.68],"lowerarm_r":[-0.08,0.12,1],"hand_r":[-0.05,0.12,1]}
COUNT={"upperarm_r":[-0.2,-0.95,0.2],"lowerarm_r":[0.15,0.55,0.82],"hand_r":[0.1,0.8,0.55]}
def mg(*d):
  r={}
  for x in d: r.update(x)
  return r
SPEAK=[(GR,"relax","open"),(mg(GR2,GL),"open","open"),(WIDE,"open","open"),(SHRUG,"open","open"),(POINT,"relax","point"),(mg(COUNT,GL),"open","v"),(CR,"relax","soft"),(GL,"open","relax")]
LISTEN=[(None,"relax","relax"),(HL,"relax","relax"),(HR,"relax","relax"),(mg(HL,HR),"relax","relax"),(CR,"relax","soft")]
WINK={"eye-left-closure":0.95,"eyebrows-left-down":0.35,"eye-right-slit":0.15}
def face():
  c=rnd.random()
  if c<0.3: return {"face":"neutral"}
  if c<0.5: return {"face":"focus"}
  if c<0.7: return {"fm":[["smug",round(rnd.uniform(0.25,0.6),2)]]}
  if c<0.9: return {"fm":[["surp2",round(rnd.uniform(0.4,0.9),2)]]}
  return {"face":WINK}
def stand(look,arm):
  w,hl,hr=arm; o={"look":look,"hl":hl,"hr":hr,"kneeL":rnd.choice([0,0,6]),"kneeR":rnd.choice([0,0,6]),"extra":[0,rnd.uniform(-3,3),rnd.uniform(-7,7)]}
  if w: o["w"]=w; o["arms"]={s:{} for s in 'lr' if any(n.endswith('_'+s) for n in w)}
  o.update(face()); return o
def dance(look,dd):
  o={"look":look}; o.update(dd); o.pop("face",None); o.update(face()); return o
def yog(look,y,hl="soft",hr="soft"):
  o={"look":look,"yoga":y,"hl":hl,"hr":hr}; o.update(face()); return o
angs=[0,90,180,270]; EYE=[1.55,1.56,1.645,1.56]
def cam(th,D_,h): t=math.radians(th); return [round(D_*math.sin(t),4),h,round(D_*math.cos(t),4)]
def pos(R,i,h): a=math.radians(angs[i]); return [R*math.sin(a),h,R*math.cos(a)]
PRE="FACES.surp2=Object.assign({},FACES.surprise);delete FACES.surp2['mouth-open'];delete FACES.surp2['mouth-pursing'];"
S=[];LAB=[]
def add(lab,R,poses,c,t,f): S.append({"pre":PRE,"R":R,"angs":angs,"poses":poses,"cam":c,"tgt":t,"fov":f}); LAB.append(lab)
def camkind(R,spk,low=False,seated=False):
  k=rnd.choice(['wide','wide','med','med','two','low','high'] if not low else ['low','wide','med'])
  ty=0.55 if seated else 1.0
  if k=='wide': th=rnd.choice([14,20,25,40,66,75,105,112,135,158,195,202,225,248,255,285,292,315,338]); return k,cam(th,rnd.uniform(3.8,4.6),rnd.uniform(1.6,2.8)),[0,ty,0],rnd.uniform(26,31)
  if k=='high': th=rnd.uniform(0,360); return k,cam(th,rnd.uniform(1.8,2.6),rnd.uniform(4.6,5.4)),[0,0.3,0],rnd.uniform(30,36)
  if k=='low': th=rnd.choice([20,70,110,160,200,250,290,340]); return k,cam(th,rnd.uniform(3.2,3.8),rnd.uniform(0.4,0.7)),[0,1.15 if not seated else 0.7,0],rnd.uniform(32,38)
  base=angs[spk]+180+rnd.choice([-22,22])
  if k=='med': return k,cam(base,3.7,rnd.uniform(1.5,1.8) if not seated else 1.2),pos(R if not isinstance(R,list) else R[spk],spk,1.35 if not seated else 0.75),rnd.uniform(15,20)
  j=(spk+rnd.choice([1,3]))%4; Rv=R if not isinstance(R,list) else R[spk]; a,b=pos(Rv,spk,1.4 if not seated else 0.8),pos(Rv,j,1.4 if not seated else 0.8)
  mid=[(x+y)/2 for x,y in zip(a,b)]; ma=math.degrees(math.atan2(mid[0],mid[2]))+180
  return 'two',cam(ma,4.0,rnd.uniform(1.6,2.2) if not seated else 1.6),mid,rnd.uniform(18,22)
# 서서 대화 25
for n in range(25):
  sp=rnd.randrange(4); poses=[stand(sp if i!=sp else rnd.choice([j for j in range(4) if j!=i]), rnd.choice(SPEAK) if i==sp else rnd.choice(LISTEN)) for i in range(4)]
  k,c,t,f=camkind(0.62,sp); add('talk-'+k,0.62,poses,c,t,f)
# 앉기 20
for n in range(20):
  sp=rnd.randrange(4); poses=[]
  for i in range(4):
    y=rnd.choice([CROSS,KNEES])
    if i==sp and y is CROSS: y=mx(CROSS,TALKARM); poses.append(yog(rnd.choice([j for j in range(4) if j!=i]),y,"soft","open"))
    else: poses.append(yog(sp if i!=sp else (i+2)%4,y))
  k,c,t,f=camkind(0.95,sp,seated=True); add('sit-'+k,0.95,poses,c,t,f)
# 점프 15
for n in range(15):
  sp=rnd.randrange(4); nj=rnd.choice([1,1,2,4]); js=rnd.sample(range(4),nj); poses=[]
  for i in range(4):
    if i in js: poses.append(yog(sp if i!=sp else (i+2)%4,J(rnd.choice([STAR,TUCK,SPLITJ]),round(rnd.uniform(0.28,0.45),2)),"open","open"))
    else: poses.append(stand(js[0],rnd.choice(LISTEN+[(WIDE,"open","open")])))
  k,c,t,f=camkind(0.72,js[0],low=True); add('jump-'+k,0.72,poses,c,t,f)
# 춤 20
for n in range(20):
  sp=rnd.randrange(4); poses=[]
  for i in range(4):
    d=rnd.choice([PT(1),PT(-1),WAVE,UP,PUMP,CHEEK]) if rnd.random()<0.8 or i==sp else None
    poses.append(dance(sp if i!=sp else (i+2)%4,d) if d else stand(sp,rnd.choice(LISTEN)))
  k,c,t,f=camkind(0.72,sp); add('dance-'+k,0.72,poses,c,t,f)
# 섞기 10 (앉은 사람 + 서거나 춤)
for n in range(10):
  sit=rnd.sample(range(4),2); R=[0.95 if i in sit else 0.7 for i in range(4)]; sp=[i for i in range(4) if i not in sit][0]; poses=[]
  for i in range(4):
    if i in sit: poses.append(yog(sp,rnd.choice([CROSS,KNEES])))
    elif rnd.random()<0.5: poses.append(dance(sit[0],rnd.choice([WAVE,PUMP,PT(1),UP])))
    else: poses.append(stand(sit[0],rnd.choice(SPEAK)))
  k,c,t,f=camkind(R,sp); add('mix-'+k,R,poses,c,t,[x if j!=1 else min(x,1.0) for j,x in enumerate(t)] if True else t,f) if False else add('mix-'+k,R,poses,c,t,f)
# 얼굴 클로즈업 10
for n in range(10):
  i=n%4; a=math.radians(angs[i]); ex,ez=math.sin(a),math.cos(a); side=rnd.uniform(-0.12,0.12); d=1.0
  fpt=[0.62*ex,EYE[i]+rnd.uniform(-0.04,0.0),0.62*ez]; c=[fpt[0]-ex*d-ez*side,round(EYE[i]+rnd.uniform(-0.1,0.08),3),fpt[2]-ez*d+ex*side]
  poses=[stand(i,rnd.choice(LISTEN)) if j!=i else None for j in range(4)]
  arm=rnd.choice([(None,"relax","relax"),(CR,"relax","soft"),(COUNT,"relax","v")]); me=stand(c,arm); me["extra"]=[0,rnd.uniform(-4,4),rnd.uniform(-12,12)]; poses[i]=me
  add('face',0.62,poses,c,fpt,rnd.uniform(14,18))
json.dump(S,open(sys.argv[1],'w')); json.dump(LAB,open(sys.argv[1]+'.lab','w')); print(len(S))
