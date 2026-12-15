# 극장판 2회 "연락이 안 돼"(극장8, 34초 세로 1080×1920). 대본 README "극장판 2·3회 대본". 0 케이 1 베스 2 세리나 3 잭 4 픽시(고해상도 pixie_hi/pixie.json, 표정 있음)
# python3 th2.py <out.json> <목소리 폴더> meta | all | t1,t2,..
# → HELPX="$(cat wrist.js gest_hands.js fx_th1.js garage.js)" python3 mk_ep1.py <makehuman> out.json spec.json
# → GNOSELF=1 GD=<makehuman>/gallery MHDIRS=<S>/m/kei,<S>/m/bess,<S>/m/ser,<S>/m/jack,<S>/m/pixie_hi MODELS=dressed.json,dressed.json,dressed.json,jack.json,pixie.json VW=1080 VH=1920 node group.js ..
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
GS=dict(globals()); exec(open(G+'/gestures.py').read(),GS); GG=GS['G']   # 손동작 스킬 모음
FPS=24; KK=sys.argv[2]; DUR=34.0; NP=5
FACEH=[1.56,1.57,1.57,1.68,1.42]; A=np.array
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2,'jack':3,'pix':4}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=json.loads(os.environ.get('LS','[0.6,4.6,8.6,12.2,15.4,18.0,22.0,26.2,29.4]')); S_=START
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
ROOM0,ROOM1=29.0,32.0   # 콘크리트 방 컷
# ---------- 자리 [x, z, 도] (안 나오는 사람은 멀리) ----------
FAR=[50,50,0]
def place(t):
  if ROOM0<=t<ROOM1: return [[-0.35,-1.85,15],[0.25,-1.45,-120],[0.75,-0.75,-150],FAR,FAR]
  if t<8.0: return [FAR,FAR,FAR,[0.9,-1.7,15],FAR]
  if t<12.0: return [FAR,FAR,FAR,[0.0,0.4,10],[1.9,2.55,-90+ (60 if t>10.2 else 0)]]
  if t<ROOM0: return [FAR,FAR,FAR,[0.55,0.75,0],[0.6,1.95,180]]
  return [FAR,FAR,FAR,[0.2,1.3,10],[0.75,0.6,170]]   # 32~ 잭이 뛰어나감, 픽시 혼자
PL=place(0)
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
# ---------- 자세 ----------
def gp(n): g=GG[n]; return {'l':g['l'],'r':g['r']},g['h']
for n in ['PHONE','CALL','FACEPALM','HIPS','RUN','PALMSUP']:
  P[n],HANDS[n]=gp(n)
P['CALL']={'l':P['D']['l'],'r':GS['arm'](json.loads(os.environ.get('CLT','[0.0,0.05,-0.2]')),json.loads(os.environ.get('CLE','[-0.3,-1,0.5]')),json.loads(os.environ.get('CLD','[0.05,1,-0.15]')),json.loads(os.environ.get('CLP','[1,0,0.2]')))}   # 잭은 귀가 더 뒤라 손목을 뒤로(gestures CALL은 턱 앞). 팔꿈치는 앞아래로
P['PHONE']={'l':P['D']['l'],'r':GS['arm'](json.loads(os.environ.get('PHT','[0.12,-0.38,0.7]')),json.loads(os.environ.get('PHE','[-0.5,-1,0]')),json.loads(os.environ.get('PHD','[0.2,0.75,0.6]')),json.loads(os.environ.get('PHP','[0.15,0.5,-0.85]')))}; HANDS['PHONE']=('relax',os.environ.get('PHH','phone'))   # 어려운 일 22: 손바닥이 얼굴 쪽(손등이 카메라 쪽), 휴대폰은 손바닥 쪽·손가락 쪽으로 올려(PHA 1.1) 손바닥에서 띄움(PHO 0.3), 손 모양 phone(garage.js). 예전 값은 손바닥이 앞·아래를 보고 휴대폰이 손등 뒤에 붙어 갈고리처럼 보였음
_m=json.loads(os.environ.get('MID','[[-0.3,0.0,0.25],[-0.5,-1,0.2],[0.1,0.95,0.2],[0.9,0.1,-0.3]]'))
if _m: P['PHMID']={'l':P['D']['l'],'r':GS['arm'](*_m)}; HANDS['PHMID']=('relax','grip')   # 귀로 올리는 중간 자리(얼굴 앞을 지나가지 않게 바깥으로 돌아감)
P['CAKE']={'l':P['D']['l'],'r':GS['arm']([-0.08,-0.42,0.62],[-0.4,-1,0],[0.1,0.3,1],[0,1,0.2])}; HANDS['CAKE']=('relax','grip')   # 컵케이크 든 손(명치 아래 앞)
P['CAKE2']=GS['B2'](GS['arm']([0.14,-0.45,0.6],[-0.5,-1,0],[0.15,0.4,1],[0,1,0.1]),'soft'); P['CAKE2']={'l':P['CAKE2']['l'],'r':P['CAKE2']['r']}; HANDS['CAKE2']=('soft','grip')   # 두 손으로 만지작
P['BHAND']={'l':P['D']['l'],'r':GS['arm']([-0.1,-0.55,0.75],[-0.4,-1,0.2],[0,-0.5,1],[-0.2,0,1])}; HANDS['BHAND']=('relax','open')   # 베스: 아래로 손 내밀어 케이 손 잡기
P['BAG']={'l':P['D']['l'],'r':GS['arm']([-0.12,-0.95,0.12],[-0.3,-1,-0.3],[0,-1,0.1],[1,0,0])}; HANDS['BAG']=('relax','grip')
P['KNEEH']=GS['B2'](GS['arm']([-0.05,-0.62,0.55],[-0.5,-1,0],[0.1,-0.4,1],[0.3,0,-1]),'relax'); P['KNEEH']={'l':P['KNEEH']['l'],'r':P['KNEEH']['r']}; HANDS['KNEEH']=('relax','relax')
ARM=[[(0,'D',0.5)] for _ in range(NP)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(NP)]; LOOKK=[[] for _ in range(NP)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
J_,X_=3,4
# 0~8 잭 휴대폰
arm(J_,0,'PHONE',0.01); look(J_,0,A([1.0,0.25,-0.95]),0.01); face(J_,0,{'frown':0.4,'focus':0.4},0.01)
MT=json.loads(os.environ.get('MIDT','[0.9,0.3,0.62,0.4]'))
if 'PHMID' in P: arm(J_,S_[1]-MT[0],'PHMID',MT[1]); arm(J_,S_[1]-MT[2],'CALL',MT[3])
else: arm(J_,S_[1]-0.9,'CALL',0.5)
face(J_,S_[1]-0.4,{'frown':0.7,'sad':0.3},0.4); look(J_,S_[1]-0.6,A([0.4,1.4,1.0]),0.5)
arm(J_,6.6,'D',0.5); EXTRA.append((6.3,7.6,J_,'shakeslow'))
# 8~12 픽시 지나감 → 잭이 부름
arm(J_,8.0,'D',0.01); look(J_,8.0,'X',0.01); face(J_,8.0,{'brow':0.5,'wide':0.3},0.01)
arm(X_,8.0,'CAKE',0.01); look(X_,8.0,A([-2.0,1.4,2.6]),0.01); look(X_,10.3,'J',0.3); face(X_,10.3,{'wide':0.6},0.2)
# 12~15 픽시 머뭇
arm(X_,12.0,'CAKE2',0.01); look(X_,12.0,A([0.9,0.9,1.0]),0.01); face(X_,12.0,{'sad':0.4},0.01); look(J_,12.0,'X',0.01); face(J_,12.0,{'frown':0.5},0.01)
EXTRA.append((S_[3]+0.2,S_[3]+1.4,X_,'shakeslow'))
# 15~18 잭 쪼그려 눈 맞춤
KNEEL0=S_[4]-0.6; KNEEL1=25.6
arm(J_,KNEEL0,'KNEEH',0.4); face(J_,S_[4],{'sad':0.4,'focus':0.4},0.3); look(X_,S_[4]+0.3,'J',0.4)
# 18~26 픽시 털어놓음
look(X_,S_[5]-0.3,A([0.55,0.9,1.0]),0.4); face(X_,S_[5],{'sad':0.45,'blink':0.25},0.4); look(X_,S_[6]-0.2,'J',0.4); face(X_,S_[6],{'sad':0.6,'frown':0.2},0.4)
face(J_,S_[5]+0.5,{'wide':0.6},0.3)
# 26~29 잭 얼굴 굳음
face(J_,S_[7]-0.4,{'frown':0.6,'wide':0.4,'sad':0.3},0.3); look(J_,S_[7]-0.3,A([0.3,1.5,3.0]),0.4)
# 29~32 방 안: 케이 웅크림, 베스 손 내밂, 세리나 걱정
look(0,0,A([0.0,0.6,-0.6]),0.01); face(0,0,{'sad':0.9,'blink':0.5},0.01)
arm(1,0,'BHAND',0.01); look(1,0,'K',0.01); face(1,0,{'sad':0.6,'wide':0.3},0.01)
look(2,0,'K',0.01); face(2,0,{'sad':0.4,'frown':0.4},0.01)
# 32~34 잭 가방 들고 뛰어나감, 픽시 혼자 컵케이크
arm(J_,32.0,'BAG',0.01); look(J_,32.0,A([0.2,1.5,5]),0.01); face(J_,32.0,{'frown':0.6},0.01)
arm(X_,32.0,'CAKE2',0.01); look(X_,32.0,A([0.8,0.7,0.95]),0.01); face(X_,32.0,{'sad':0.8},0.01)
# 몸(yoga): 케이 무릎 끌어안고 웅크림, 잭 한 무릎, 잭 달리기
KHUG={'spine_01':[0,1,0.15],'spine_02':[0,1,0.3],'spine_03':[0,1,0.35],'neck_01':[0,0.9,0.45],'head':[0,0.75,0.65],
 'thigh_l':[0.08,0.75,0.65],'calf_l':[0.02,-0.95,0.3],'foot_l':[0,-0.4,0.9],'thigh_r':[-0.08,0.75,0.65],'calf_r':[-0.02,-0.95,0.3],'foot_r':[0,-0.4,0.9],
 'upperarm_l':[0.25,-0.6,0.75],'lowerarm_l':[-0.55,-0.1,0.83],'hand_l':[-0.8,0,0.5],'upperarm_r':[-0.25,-0.6,0.75],'lowerarm_r':[0.55,-0.1,0.83],'hand_r':[0.8,0,0.5]}
JKNEEL={'spine_01':[0,1,0.05],'spine_02':[0,1,0.1],'spine_03':[0,1,0.1],'thigh_r':[-0.08,-0.15,0.99],'calf_r':[0,-1,-0.02],'foot_r':[0,-0.2,1],'thigh_l':[0.1,-1,0.1],'calf_l':[0,-0.1,-1],'foot_l':[0,-0.6,-0.8]}
JRUN={'spine_01':[0,1,0.25],'spine_02':[0,1,0.25],'spine_03':[0,1,0.2],'thigh_l':[0.04,-0.75,0.66],'calf_l':[0,-0.95,-0.3],'foot_l':[0,-0.3,0.95],'thigh_r':[-0.04,-0.92,-0.38],'calf_r':[0,-0.55,-0.83],'foot_r':[0,-0.85,-0.5]}
# ---------- 카메라 ----------
def hd(i,dy=0,at=0): q=place(at); return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def ring(i,deg,dist,dy,at=0): q=place(at); a=math.radians(q[i][2]+deg); return hd(i,dy,at)+np.array([math.sin(a),0,math.cos(a)])*dist
CAMS=[
 (0,S_[1], ring(J_,-20,1.7,-0.45,0), ring(J_,-20,1.5,-0.4,0), hd(J_,-0.42,0), hd(J_,-0.38,0), 56,52),   # A 잭 휴대폰(정비소, 허리 위·뒤에 작업대)
 (S_[1],8.0, ring(J_,25,1.1,-0.1,5), ring(J_,25,1.0,-0.1,5), hd(J_,-0.1,5), hd(J_,-0.1,5), 40,38),   # B 잭 전화 귀에(얼굴)
 (8.0,12.0, A([-0.3,1.7,-2.2]), A([-0.28,1.67,-2.05]), A([1.5,1.05,2.4]), A([1.5,1.05,2.4]), 52,50),   # C 정비소 안에서 문 쪽: 잭 뒷모습, 보도의 픽시
 (12.0,15.0, ring(X_,-25,1.0,-0.15,13), ring(X_,-25,0.92,-0.15,13), hd(X_,-0.2,13), hd(X_,-0.18,13), 44,42),   # D 픽시 머뭇(컵케이크)
 (15.0,18.0, A([2.65,1.2,1.3]), A([2.6,1.2,1.3]), A([0.58,1.0,1.35]), A([0.58,1.02,1.35]), 50,48),   # E 옆에서: 잭 한 무릎, 픽시와 눈높이
 (18.0,22.0, ring(X_,20,0.8,-0.05,19), ring(X_,20,0.75,-0.05,19), hd(X_,-0.07,19), hd(X_,-0.06,19), 36,35),   # F 픽시 털어놓음(얼굴)
 (22.0,26.0, A([-1.9,1.3,1.3]), A([-1.85,1.3,1.3]), A([0.58,0.95,1.35]), A([0.6,0.97,1.35]), 52,50),   # G 둘(옆 반대편, 전신에 가깝게)
 (26.0,ROOM0, ring(J_,0,0.85,-0.05,27), ring(J_,0,0.75,-0.05,27), hd(J_,-0.05,27), hd(J_,-0.05,27), 34,32),   # H 잭 얼굴 굳음(가까이)
 (ROOM0,ROOM1, A([-1.0,1.55,-0.1]), A([-0.97,1.52,-0.15]), A([-0.05,0.8,-1.6]), A([-0.05,0.8,-1.6]), 60,57),   # I 방: 웅크린 케이, 손 내민 베스, 세리나
 (ROOM1,DUR, A([1.7,1.85,-3.0]), A([1.65,1.8,-2.9]), A([0.4,0.9,1.0]), A([0.4,0.9,1.1]), 56,54),   # J 뒤에서: 잭 뛰어나감, 픽시 혼자
]
# 컷마다 카메라 움직임(극장9 사용자: "모든 장면이 서서히 줌되는 게 부자연스러움"): in 다가감 · still 가만히 · out 물러남. 환경변수 CAMMODE로 바꿀 수 있음
CAMMODE=json.loads(os.environ.get("CAMMODE",json.dumps(['still','in','still','still','out','in','still','in','still','out'])))
def _vary(c,m):
  if m=="still": return (c[0],c[1],c[2],c[2],c[4],c[4],c[6],c[6])
  if m=="out": return (c[0],c[1],c[3],c[2],c[5],c[4],c[7],c[6])
  return c
CAMS=[_vary(c,CAMMODE[k] if k<len(CAMMODE) else "in") for k,c in enumerate(CAMS)]
exec(os.environ.get("CAMX",""))
for KS in ARM+FACE+LOOKK: KS.sort(key=lambda k:k[0])
def hand_at(i,t):
  h=HANDS['D']
  for (k0,nm,tr) in ARM[i]:
    if t>=k0+tr*0.5: h=HANDS[nm]
  return h
def mouth(i,t):
  m=0
  for (t0,t1,n) in lines:
    if spk_of(n)==i and t0<=t<t1: k=int((t-t0)*FPS); e=env[n]; m=max(m,e[min(k,len(e)-1)])
  return m
def cut(t): return max(k for k,c in enumerate(CAMS) if t>=c[0] or k==0)
def camera_at(t):
  k=cut(t); c=CAMS[k]; u=min(1,(t-c[0])/(c[1]-c[0])); x=sm(u)
  cp=c[2]*(1-x)+c[3]*x; tg=c[4]*(1-x)+c[5]*x; fov=c[6]+(c[7]-c[6])*x
  sh=lambda s,amp: amp*np.array([math.sin(s*1.3+0.4)+0.5*math.sin(s*2.9),0.6*math.sin(s*1.7+1.1),math.sin(s*1.1+2.0)])
  return cp+sh(t,0.005),tg+sh(t+5,0.0015),fov
NAMES={'K':0,'B':1,'S':2,'J':3,'X':4}
def look_at(i,t):
  cur=pos(i)+fwd(i)*2
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    if isinstance(v,str) and v=='PHONE': tgt=pos(i,0.5)+fwd(i)*0.9   # 가까운 아래 목표는 고개가 뒤로 젖혀져서 멀리
    elif isinstance(v,str): tgt=pos(NAMES[v])
    else: tgt=v
    cur=cur*(1-x)+np.array(tgt)*x
  return cur
def frame(t):
  global PL; PL=place(t)
  cp,tg,fov=camera_at(t); poses=[]
  for i in range(NP):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    lean=[0,0,0]; yaw=0; pit=1.2*math.sin(t*2*math.pi*0.35+i*2); tilt=0
    for (t0,t1,who,kind) in EXTRA:
      if who!=i or not (t0<=t<t1): continue
      u=(t-t0)/(t1-t0)
      if kind=='shakeslow': yaw+=10*math.sin(2*math.pi*u)*math.sin(math.pi*u)
    if i==1 and ROOM0<=t<ROOM1: lean=[28,0,0]   # 베스 몸을 숙여 케이에게
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[k,round(v,3)] for k,v in f.items() if v>0.01 and k in ('neutral','smug','sad','focus','surp2','brow','annoy','aloof','frown','blink','glare','wide','eyeslit')]+[['talk',round(min(mo,1),3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":0,"kneeR":0})
  room=ROOM0<=t<ROOM1
  post="WALLZ=-2.27;MSCALE(3,1);for(let i=0;i<5;i++)SITY(i);GARAGE(%d);BULBGLOW(%d,%d);CAMUP([0,1,0]);SHOWBULB(%d);FIRE(2,null);GLINT(1,0);SPARK(2,null)"%(0 if room else 1,1,1 if room else 0,1 if room else 0)
  post+=''.join(';AVOID(%d,%s)'%(i,json.dumps(poses[i]['ik'])) for i in range(NP) if PL[i] is not FAR)
  yog=lambda i,Y: ";use(%d);yoga(%s,{});__S.g2.updateWorldMatrix(true,true)"%(i,json.dumps(Y))
  if room: post+=yog(0,KHUG)
  if KNEEL0+0.3<=t<KNEEL1 and not room: post+=yog(J_,JKNEEL)
  if t>=ROOM1: post+=yog(J_,JRUN)
  ph=None
  if t<S_[1]-float(os.environ.get('FLT','0.5')): ph="PROP(3,'phone','r',%s,%s,%s)"%(os.environ.get('FLIP0','1'),os.environ.get('PHA','1.1'),os.environ.get('PHO','0.3'))
  elif t<8.0: ph="PROP(3,'phone','r',1,%s,%s)"%(os.environ.get('PHA','1.1'),os.environ.get('PHO','0.3'))   # 귀에 댄 손·내린 손은 손바닥 쪽이 반대(머리·허벅지 쪽)
  elif t>=ROOM1: ph="PROP(3,'bag','r')"
  post+=";"+(ph or "PROP(3,null)")
  post+=";PROP(4,'cupcake','r')" if (8.0<=t<ROOM0 or t>=ROOM1) else ";PROP(4,null)"
  post+=os.environ.get("POSTX","")
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR},open(sys.argv[1],'w')); print('dur',DUR)
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
