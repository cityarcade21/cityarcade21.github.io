import json,math,sys,glob
import numpy as np, soundfile as sf
FPS=24; KK=sys.argv[2]
R=0.62; angs=[0,90,180,270]; HH=[1.53,1.54,1.63,1.55]; FACEH=[1.56,1.57,1.66,1.57]
WHO={'kay':0,'bess':1,'dd':2,'se':3}
def pos(i,h=None): a=math.radians(angs[i]); return np.array([R*math.sin(a),HH[i] if h is None else h,R*math.cos(a)])
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
DOWN={"upperarm_l":[0.12,-1,0.02],"lowerarm_l":[0.08,-1,0.1],"upperarm_r":[-0.12,-1,0.02],"lowerarm_r":[-0.08,-1,0.1]}
HL={"upperarm_l":[0.62,-0.72,-0.2],"lowerarm_l":[-0.4,-0.8,0.22]}
HR={"upperarm_r":[-0.62,-0.72,-0.2],"lowerarm_r":[0.4,-0.8,0.22]}
GR={"upperarm_r":[-0.3,-0.88,0.3],"lowerarm_r":[-0.25,0.2,1],"hand_r":[-0.2,0.35,1]}
GR2={"upperarm_r":[-0.35,-0.92,0.12],"lowerarm_r":[-0.5,0.65,0.55],"hand_r":[-0.45,0.75,0.45]}
GL={"upperarm_l":[0.3,-0.92,0.2],"lowerarm_l":[0.35,0.45,0.82],"hand_l":[0.3,0.6,0.7]}
CR={"upperarm_r":[-0.05,-0.6,0.8],"lowerarm_r":[0.22,0.96,0.0]}
MR={"upperarm_r":[-0.02,-0.55,0.84],"lowerarm_r":[0.28,0.95,0.12],"hand_r":[0.35,0.85,0.4]}
def A(*ds):
  r={k:list(v) for k,v in DOWN.items()}
  for d in ds: r.update(d)
  for s in 'lr': r.setdefault('hand_'+s,r['lowerarm_'+s])
  return {k:nv(v) for k,v in r.items()}
SHRUG={"upperarm_l":[0.3,-0.93,0.15],"lowerarm_l":[0.65,0.4,0.62],"hand_l":[0.7,0.5,0.5],"upperarm_r":[-0.3,-0.93,0.15],"lowerarm_r":[-0.65,0.4,0.62],"hand_r":[-0.7,0.5,0.5]}
WIDE={"upperarm_l":[0.45,-0.85,0.25],"lowerarm_l":[0.5,0.6,0.62],"hand_l":[0.45,0.7,0.55],"upperarm_r":[-0.45,-0.85,0.25],"lowerarm_r":[-0.5,0.6,0.62],"hand_r":[-0.45,0.7,0.55]}
POINT={"upperarm_r":[-0.2,-0.7,0.68],"lowerarm_r":[-0.08,0.12,1],"hand_r":[-0.05,0.12,1]}
COUNT={"upperarm_r":[-0.2,-0.95,0.2],"lowerarm_r":[0.15,0.55,0.82],"hand_r":[0.1,0.8,0.55]}
BEAT={"upperarm_l":[0.18,-0.95,0.25],"lowerarm_l":[0.1,0.35,1],"upperarm_r":[-0.18,-0.95,0.25],"lowerarm_r":[-0.1,0.35,1]}
P=dict(SHRUG=A(SHRUG),WIDE=A(WIDE),POINT=A(POINT),COUNT=A(COUNT),BEAT=A(BEAT),GLH=A(GL,HR),D=A(),HL=A(HL),HR=A(HR),HLR=A(HL,HR),GR=A(GR),GRL=A(GR2,GL),GR2=A(GR2),GL=A(GL),CR=A(CR),MR=A(MR),GRHL=A(GR,HL))
OPEN={'SHRUG':('open','open'),'WIDE':('open','open'),'POINT':('relax','point'),'COUNT':('relax','v'),'BEAT':('soft','soft'),'GLH':('open','relax'),'GR':('relax','open'),'GRL':('open','open'),'GR2':('relax','open'),'GL':('open','relax'),'GRHL':('relax','open'),'CR':('relax','soft'),'MR':('relax','soft')}
# 대사 순서와 각 줄의 자세(케이, 베스, 딥다크, 세리나) + 카메라
L=json.load(open(KK+'/lines.json'))
POSES=[('HL','D','GRL','CR'),('GRL','HR','D','D'),('D','HR','GR','CR'),('D','D','HL','GRL'),('GRL','D','HLR','HR'),
       ('D','GRL','HL','D'),('HL','D','D','GR2'),('D','GRL','D','HR'),('GRL','HR','HL','D'),('D','D','GRHL','D'),('D','HR','HL','D')]
# 카메라: (각도0,각도1, 거리, 높이0,높이1, 목표0,목표1, 화각0,화각1)  목표: ('c')=가운데, (i,'f')=얼굴, (i,'m')=가슴위
CAM=[(14,22,3.9,2.5,1.75,'g',(2,'f'),26,11.5),
     (202,204,3.7,1.65,1.65,(0,'m'),(0,'m'),18,15),
     (338,336,3.7,1.75,1.75,(2,'f'),(2,'f'),11.5,10),
     (112,110,3.7,1.65,1.65,(3,'m'),(3,'f'),17,13),
     (158,162,4.0,2.0,1.75,'g',(0,'f'),24,14),
     (248,250,3.7,1.7,1.7,(1,'f'),(1,'f'),12.5,11.5),
     (68,72,3.8,1.75,1.75,(3,'m'),(3,'f'),16,13),
     (292,290,3.7,1.7,1.7,(1,'m'),(1,'f'),17,12),
     (202,200,3.7,1.65,1.75,(0,'f'),(0,'m'),12,17),
     (22,26,3.8,1.75,1.85,(2,'f'),(2,'m'),14,20),
     (12,17,4.0,1.9,1.9,'g','g',21,19)]
GAP=0.5; t=1.0; seg=[]
aud={}
for n,(who,lang,txt) in enumerate(L):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
lines=[]
for n in range(10):
  a,sr=aud[n]; d=len(a)/sr; lines.append((t,t+d,n)); t+=d+GAP
LAUGH=t+0.1
laughs=[]  # 케이 베스 딥다크 세리나 순서의 소리
DUR=LAUGH+2.4
# 구간 경계(다음 줄 시작 0.35초 전)
BND=[lines[i][0]-0.35 for i in range(1,10)]+[LAUGH-0.2]
CUTS=[0]+[lines[i][0]-0.25 for i in range(1,10)]+[LAUGH-0.1]   # 장면 바뀜(10번째 뒤 웃음은 이어 찍음)
TR=0.6
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
def weights(t):
  e=[sm((t-b+TR/2)/TR) for b in BND]; w=[]
  for s in range(11):
    a=1 if s==0 else e[s-1]; b=e[s] if s<10 else 0; w.append(a*(1-b))
  return w
# 입 모양: 소리 크기
env={}
for n,(a,sr) in aud.items():
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.3)
spk_of=lambda n: WHO[L[n][0].split('_')[-1]]
GSEQ=[['BEAT','GR','WIDE','GR2'],['SHRUG','POINT'],['CR','GLH'],['WIDE','SHRUG'],['POINT','GRL','BEAT'],
      ['GRL','WIDE','SHRUG'],['POINT','SHRUG'],['GR2','WIDE'],['GRL','WIDE','COUNT'],['GLH','BEAT']]
def gest(s,t):   # 말하는 사람의 그 순간 팔(섞음)과 손 모양
  t0,t1,_=lines[s]; q=GSEQ[s]; k=len(q); u=(t-t0)/(t1-t0)*k
  arms={kk:np.zeros(3) for kk in P['D']}; best=(0,q[0])
  for j,g in enumerate(q):
    a=sm((u-j+0.25)/0.5) if j>0 else 1.0; b=sm((u-(j+1)+0.25)/0.5) if j<k-1 else 0.0; wj=a*(1-b)
    for kk in arms: arms[kk]+=wj*P[g][kk]
    if wj>best[0]: best=(wj,g)
  return arms,best[1]
def mouth(i,t):
  m=0
  for (t0,t1,n) in lines:
    if spk_of(n)==i and t0<=t<t1:
      k=int((t-t0)*FPS); e=env[n]; m=max(m,e[min(k,len(e)-1)])
  for (t0,n) in laughs:
    if spk_of(n)==i and t>=t0:
      a,sr=aud[n]; d=len(a)/sr
      if t<t0+d: k=int((t-t0)*FPS); e=env[n]; m=max(m,e[min(k,len(e)-1)])
  return m
def tgtpt(T):
  if T=='c': return np.array([0,0.95,0.0])
  if T=='g': return np.array([0,1.2,0.0])
  i,k=T; return pos(i,FACEH[i] if k=='f' else 1.38)
def lerp(a,b,x): return a+(b-a)*x
def shake(t,amp): return amp*np.array([math.sin(t*1.3+0.4)+0.5*math.sin(t*2.9),0.6*math.sin(t*1.7+1.1)+0.3*math.sin(t*3.7),math.sin(t*1.1+2.0)])
def camera(t):
  s=max(i for i,c in enumerate(CUTS) if t>=c); t0=CUTS[s]; t1=CUTS[s+1] if s+1<len(CUTS) else DUR
  c=CAM[s]; u=(t-t0)/(t1-t0)
  if s==0: x=sm((t-0.3)/4.0)
  elif s==10: x=sm(u*1.5)
  else: x=sm(u)
  # 9번(딥다크 마지막)은 끝에서 웃음 장면으로 이어 빠짐
  ang=lerp(c[0],c[1],u); a=math.radians(ang); h=lerp(c[3],c[4],x)
  cp=np.array([c[2]*math.sin(a),h,c[2]*math.cos(a)])
  tg=lerp(tgtpt(c[5]),tgtpt(c[6]),x); fov=lerp(c[7],c[8],x)
  return cp+shake(t,0.012),tg+shake(t+5,0.004*(30/fov)),fov,ang
def frame(t):
  w=weights(t); lg=sm((t-LAUGH)/0.4)
  cp,tg,fov,cang=camera(t)
  poses=[]
  cur=int(np.argmax(w))
  for i in range(4):
    spk=[spk_of(s) if s<10 else None for s in range(11)]
    arms={k:np.zeros(3) for k in P['D']}; gname=None; gw=0
    for s in range(11):
      if w[s]<=0: continue
      if spk[s]==i:
        ga,gn=gest(s,t)
        for k in arms: arms[k]+=w[s]*ga[k]
        if w[s]>gw: gw=w[s]; gname=gn
      else:
        for k in arms: arms[k]+=w[s]*P[POSES[s][i]][k]
    talking=sum(w[s] for s in range(10) if spk[s]==i)
    if talking>0:
      for side in 'lr':
        if arms['lowerarm_'+side][1]>-0.35:
          ph=t*2*math.pi*0.7+(0 if side=='r' else 1.9)+i
          arms['lowerarm_'+side]=arms['lowerarm_'+side]+talking*np.array([0.1*math.sin(ph),0.14*math.sin(ph*1.37),0])
          arms['hand_'+side]=arms['hand_'+side]+talking*np.array([0.08*math.sin(ph+0.9),0.16*math.sin(ph*1.21),0])
    hl,hr=OPEN.get(gname if gname and gw>0.5 else POSES[cur][i],('relax','relax'))
    tgt=np.zeros(3)
    for s in range(11):
      sp=spk[s]
      if sp is None:   # 끝: 서로 마주 보며 미소
        tt=pos([2,3,0,1][i])
      elif sp==i:      # 말하는 사람: 카메라 쪽에 가까운 듣는 사람을 봄
        ca=CAM[s][0]; others=[j for j in range(4) if j!=i]
        j=min(others,key=lambda j:abs(((angs[j]-ca)+180)%360-180)); tt=pos(j)
      else: tt=pos(sp)
      tgt+=w[s]*tt
    on=1e9; lt=t-on
    if lt>0:
      burst=sm(lt/0.25)*math.exp(-max(0,lt-1.2)/2.2)
      back=-9*sm(lt/0.3)*(1-sm((lt-0.9)/1.2)); fwd=6*sm((lt-0.9)/1.2)*math.exp(-max(0,lt-2.5)/2)
      shk=burst*(1.4*math.sin(2*math.pi*4.2*lt)+0.6*math.sin(2*math.pi*2.3*lt+1))
      lean=[shk+3*sm((lt-0.9)/1.2)*math.exp(-max(0,lt-2.5)/2.5),[6,-5,-4,5][i]*sm(lt/0.6),[2.5,-2,2,-3][i]*sm(lt/0.6)]
      pit=back+fwd+0.8*shk; tilt=[6,-5,4,-7][i]*sm(lt/0.5); lsm=sm(lt/0.3)*math.exp(-max(0,lt-3.5)/3)
    else: lean=[0,0,0]; pit=0; tilt=0; lsm=0
    mo=mouth(i,t)
    endsm=sm((t-LAUGH)/0.8)
    fm=[['smile',(0.4+0.2*talking)*(1-endsm)+1.0*endsm],['talk',mo*(1-lsm)+0.6*mo*lsm],['grin',lsm*0.95]]
    nod=2.0*math.sin(t*2*math.pi*0.4+i*2)*(1-lsm)+1.5*talking*math.sin(t*2*math.pi*1.1+i)
    poses.append({"look":[round(x,4) for x in tgt],"w":{k:[round(x,4) for x in v] for k,v in arms.items()},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
       "lean":lean,"extra":[0,nod+pit,tilt],"kneeL":6 if i==3 else 0,"kneeR":6 if i==0 else 0})
  return {"R":R,"angs":angs,"poses":poses,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':CUTS,'lines':lines,'laughs':laughs,'dur':DUR,'text':[(l[0].split('_')[-1],l[2]) for l in L]},open(sys.argv[1],'w')); print('dur',DUR)
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
