# 극장판 "갇힌 방"(극장8, 34초 세로 1080×1920, 기본 의상) 프레임 만들기. 대본 A(탈출 시도 코미디, README "극장7 → 극장8")
# python3 th1.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 틀은 ep1.py(1화 불길)
# → HELPX="$(cat wrist.js gest_hands.js fx_th1.js)" python3 mk_ep1.py <makehuman> out.json spec.json
# → GNOSELF=1 GD=<makehuman>/gallery MHDIRS=<S>/m/kei,<S>/m/bess,<S>/m/ser MODELS=dressed.json×3 VW=1080 VH=1920 node group.js <저장소> <접두어> spec.json
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=34.0
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27; BULB=np.array([0,2.27,0]); CEIL=2.75
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=json.loads(os.environ.get('LS','[3,6,9,11,15,19,21,24,27,30]'))
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 자리 [x, z, 도(0이면 +z)] ----------
SP=(0.1,-1.72)   # 세리나: 뒤 벽(z -2.27) 앞
TURN=[(0,180),(8.9,200),(9.6,380),(16.55,380),(17.0,540),(19.2,540),(19.9,740)]   # 세리나 몸 방향(벽 180 ↔ 둘 쪽 20). 돌아서는 건 화면 밖일 때
def syaw(t):
  for (a,ya),(b,yb) in zip(TURN,TURN[1:]):
    if t<b: return ya+(yb-ya)*sm((t-a)/(b-a)) if t>a else ya
  return TURN[-1][1]
def place(t): u=sm((t-6.0)/0.8); return [[-0.6,0.3,70+55*u],[0.6,0.3,-70-55*u],[SP[0],SP[1],syaw(t)%360]]   # 케이·베스는 처음엔 방(앞)을 둘러보다 세리나 컷 동안 세리나 쪽으로
PL=place(0)
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
# ---------- 새 자세 ----------
P['WALL']={'l':P['D']['l'],'r':side([-0.12,0.12,0.97],[-1,-0.6,-0.1],[0,1,0.05],[0,0,-1])}   # 오른 손바닥을 벽에(hu는 손등 쪽 → 뒤)
P['STOPL']={'l':side([0.12,-0.02,0.88],[1,-0.8,-0.1],[0.05,1,0.2],[0,0.1,-1]),'r':P['D']['r']}   # 왼 손바닥을 앞으로 "물러서"
P['SNAPUP']={'l':P['D']['l'],'r':side([-0.1,0.25,0.75],[-1,-0.7,0],[0,1,0.25],[0,0.2,-1])}   # 오른손 검지를 세워 앞으로(불꽃)
P['CUPM']=both(side(json.loads(os.environ.get('CUPT','[-0.08,0.17,0.5]')),[1,-1,0.15],json.loads(os.environ.get('CUPD','[-0.25,0.9,0.35]')),[1,0,0.1],2))   # 두 손을 입가 양옆에 모아 위로 외침
P['FISTS']=both(side([0.2,-0.58,0.42],[1,-1,-0.2],[0.05,-0.4,1],None))   # 주먹 쥐고 내림
HANDS.update(WALL=('relax','open'),STOPL=('open','relax'),SNAPUP=('relax','point'),CUPM=('soft','soft'),FISTS=('grip','grip'))
def arm(t,p,hd,palm=None,cl=0.0): return side(t,p,hd,None if palm is None else list(-np.array(palm,float)),cl)   # gestures.py와 같음
DL=lambda: P['D']['l']; DR=lambda: P['D']['r']
def R1(r,h='relax',l=None,hl='relax'): return {'l':l or DL(),'r':r,'h':(hl,h)}
def B2(r,h='open'): return {'l':mir(r),'r':r,'h':(h,h)}
_gl=open(G+'/gestures.py').read().split('\n'); GS={}
exec("G={}\n"+"\n".join(l for l in _gl if l.startswith(("HIPA=","G['HIPS']","G['PALMSUP']","G['STOP']"))),globals(),GS); GG=GS['G']
P['HIP']={'l':GG['HIPS']['l'],'r':GG['HIPS']['r']}   # 허리에 손: 손목을 허리 옆면에(예전 anim6 HIP은 주먹이 허리를 파고듦)
P['APART']={'l':GG['PALMSUP']['l'],'r':GG['PALMSUP']['r']}   # 두 손바닥 위로 펴서 설명(예전은 손목이 뒤로 꺾이고 손바닥이 바깥)
P['STOPL']={'l':mir(arm([-0.32,-0.08,0.85],[-0.6,-1,0],[-0.1,0.85,0.4],[-0.3,-0.3,1])),'r':P['D']['r']}   # 왼손 멈춰: 가슴 높이 옆으로(gestures STOP은 얼굴을 가림)
HANDS.update(HIP=('relax','relax'),APART=('open','open'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
A=np.array; S_=START
# 0~3 셋이 방을 둘러봄
look(0,0,A([-2.0,2.0,-1.5]),0.01); look(0,1.4,A([-1.5,2.6,0.8]),0.7)
look(1,0,A([2.0,1.4,1.5]),0.01); look(1,1.2,A([1.8,2.4,-1.2]),0.7)
look(2,0,A([-1.2,1.8,-2.27]),0.01); look(2,1.6,A([1.4,1.2,-2.27]),0.8)
for i in range(3): face(i,0,{'wide':0.6,'frown':0.2},0.01)
# 3 베스 "Where are we?"
look(1,S_[0]-0.4,A([0.2,2.2,-0.8]),0.4); face(1,S_[0]-0.2,{'wide':0.8,'sad':0.3},0.3); EXTRA.append((S_[0]-0.2,S_[0]+1.6,1,'shakeslow'))
look(0,S_[0]+0.2,'B',0.5)
# 6 세리나(벽을 만지며) "Concrete. No door."
arm(2,S_[1]-0.6,'WALL',0.5); look(2,S_[1]-0.5,A([0.0,1.45,WALLZ]),0.4); face(2,S_[1]-0.4,{'focus':0.8,'frown':0.3},0.3)
arm(2,S_[1]+2.2,'D',0.6)
look(0,S_[1]-0.3,'S',0.5); look(1,S_[1]-0.2,'S',0.5); face(1,S_[1],{'frown':0.4},0.4)
# 9 케이 "Pixie."
look(0,S_[2]-0.3,A([-0.3,2.7,-0.6]),0.35); face(0,S_[2]-0.2,{'annoy':0.8,'frown':0.3},0.3); arm(0,S_[2]-0.6,'HIP',0.6)
look(2,9.7,'K',0.4); look(1,S_[2]+0.3,'K',0.4)
# 11 베스 "Because we laughed? She knelt! It was funny!"
look(1,S_[3]-0.3,'K',0.3); arm(1,S_[3]+0.1,'APART',0.4); face(1,S_[3],{'brow':0.6,'aloof':0.4},0.3); EXTRA.append((S_[3]+1.3,S_[3]+2.4,1,'shrug1'))
face(1,S_[3]+1.6,{'aloof':0.8,'brow':0.3},0.3); arm(1,S_[3]+3.1,'D',0.6)
look(0,S_[3]-0.1,'B',0.4); face(0,S_[3]+0.3,{'frown':0.5,'eyeslit':0.4},0.4)
# 15 세리나 "Stand back. I've got this." → 벽으로 돌아 검지 끝 불꽃 → 피식
look(2,S_[4]-0.3,'B',0.3); face(2,S_[4]-0.2,{'smug':0.6,'focus':0.4},0.3); arm(2,S_[4]+0.1,'STOPL',0.4); arm(2,S_[4]+1.4,'D',0.4)
SPK=17.35
look(2,16.6,A([0.1,1.6,WALLZ]),0.4); arm(2,16.75,'SNAPUP',0.45); face(2,16.9,{'neutral':1},0.3)   # 극장9 사용자: 불꽃 쓸 때 무표정
look(2,SPK+0.05,'TIP',0.3); 
look(0,S_[4]+0.2,'S',0.4); look(1,S_[4]+0.2,'S',0.4); face(0,SPK,{'wide':0.5},0.3); face(1,SPK,{'wide':0.5},0.3)
# 19 베스 "...That's it?"
face(1,S_[5]-0.2,{'aloof':0.9,'eyeslit':0.4},0.3); EXTRA.append((S_[5]-0.1,S_[5]+1.3,1,'chin'))
arm(2,19.0,'D',0.6)
# 21 세리나 "It worked yesterday."
look(2,20.0,'B',0.4); face(2,S_[6]-0.2,{'frown':0.6,'annoy':0.3},0.3); EXTRA.append((S_[6]+0.2,S_[6]+1.2,2,'shake1'))
# 24 케이(위를 보며) "Pixie! We're sorry!"
look(0,S_[7]-0.5,A([-0.4,CEIL,-0.4]),0.4); arm(0,S_[7]-0.45,'CUPM',0.4); face(0,S_[7]-0.3,{'wide':0.5,'sad':0.5},0.3); arm(0,S_[7]+1.7,'D',0.6)
look(1,S_[7]+0.1,'K',0.4); face(1,S_[7]+0.2,{'brow':0.5,'frown':0.4},0.4); look(2,S_[7]+0.2,A([0.0,CEIL,-0.5]),0.5)
# 27 베스(위로 외침) "I'm not sorry!"
look(1,S_[8]-0.4,A([0.5,CEIL,-0.3]),0.35); arm(1,S_[8]-0.4,'FISTS',0.35); face(1,S_[8]-0.3,{'glare':1},0.25); arm(1,S_[8]+2.0,'D',0.6)
look(0,S_[8]+0.1,'B',0.4); face(0,S_[8]+0.2,{'wide':0.6},0.3); look(2,S_[8]+0.2,'B',0.4); face(2,S_[8]+0.3,{'aloof':0.6},0.4)
# 30 케이(바닥에 앉으며) "Jack will find us."
SIT0=29.6
look(0,SIT0+0.4,A([0.3,0.9,1.6]),0.6); face(0,SIT0+0.4,{'neutral':1},0.5)   # 극장9 사용자: 마지막 케이 무표정
look(1,S_[9]+0.2,A([-0.6,0.5,0.4]),0.5); look(2,S_[9]+0.3,A([-0.6,0.5,0.4]),0.5); face(1,S_[9]+1.0,{'sad':0.3},0.6); face(2,S_[9]+1.2,{'focus':0.4},0.6)
# 케이 앉은 몸(yoga): 무릎 세우고 팔뚝을 무릎 위에
KSIT={'spine_01':[0,1,0.0],'spine_02':[0,1,0.05],'spine_03':[0,1,0.1],'neck_01':[0,1,-0.1],'head':[0,1,-0.35],
 'thigh_l':[0.16,0.45,0.88],'calf_l':[0.05,-0.88,0.45],'foot_l':[0.05,-0.4,0.9],'thigh_r':[-0.16,0.45,0.88],'calf_r':[-0.05,-0.88,0.45],'foot_r':[-0.05,-0.4,0.9],
 'upperarm_l':[0.3,-0.55,0.78],'lowerarm_l':[-0.15,0.05,1],'hand_l':[-0.3,-0.3,0.9],'upperarm_r':[-0.3,-0.55,0.78],'lowerarm_r':[0.15,0.05,1],'hand_r':[0.3,-0.3,0.9]}
# 극장10 사용자 선택: 무릎 모으고 두 손 깍지 껴 무릎 위(예전 자세는 다리가 벌어지고 손이 가랑이 쪽으로 늘어져 어색)
KSIT.update({"thigh_l":[0.03,0.58,0.81],"calf_l":[0.0,-0.9,0.42],"thigh_r":[-0.03,0.58,0.81],"calf_r":[0.0,-0.9,0.42],"upperarm_l":[0.1,-0.4,0.91],"lowerarm_l":[-0.45,0.2,0.87],"hand_l":[-0.7,0.0,0.7],"upperarm_r":[-0.1,-0.4,0.91],"lowerarm_r":[0.45,0.2,0.87],"hand_r":[0.7,0.0,0.7]})
KSIT.update(json.loads(os.environ.get('KSITX','{}'))); KH=json.loads(os.environ.get('KHANDS','["soft","soft"]'))
# ---------- 카메라 (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝) ----------
def hd(i,dy=0,at=0): q=place(at); return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def ring(i,deg,dist,dy,at=0):   # 사람 i 앞 방향에서 deg만큼 돈 자리
  q=place(at); a=math.radians(q[i][2]+deg); return hd(i,dy,at)+np.array([math.sin(a),0,math.cos(a)])*dist
CAMS=[
 (0,S_[0], A([0.1,2.45,2.2]), A([0.1,2.38,2.05]), A([0.05,0.75,-0.6]), A([0.05,0.8,-0.65]), 66,63),   # 0 넓게 위에서: 셋이 방을 둘러봄(전신)
 (S_[0],S_[1], ring(1,-15,0.95,-0.12,S_[0]), ring(1,-15,0.88,-0.12,S_[0]), hd(1,-0.12,S_[0]), hd(1,-0.1,S_[0]), 40,38),   # 1 베스 "Where are we?"(가슴 위)
 (S_[1],S_[2], A([1.15,1.4,-2.2]), A([1.1,1.4,-2.2]), A([0.1,1.0,-1.85]), A([0.1,1.02,-1.85]), 72,68),   # 2 세리나 벽 짚음(옆에서 전신)
 (S_[2],S_[3], ring(0,-10,0.95,-0.12,S_[2]), ring(0,-10,0.9,-0.12,S_[2]), hd(0,-0.1,S_[2]), hd(0,-0.1,S_[2]), 38,37),   # 3 케이 "Pixie."(얼굴)
 (S_[3],S_[4], A([-0.9,1.6,-2.1]), A([-0.85,1.58,-2.0]), A([0.0,0.95,0.3]), A([0.02,0.97,0.3]), 64,61),   # 4 베스·케이 둘 전신(세리나 자리에서)
 (S_[4],16.7, ring(2,25,1.5,-0.3,S_[4]+0.5), ring(2,25,1.4,-0.3,S_[4]+0.5), hd(2,-0.3,S_[4]+0.5)+left(2)*0.0, hd(2,-0.3,S_[4]+0.5), 58,55),   # 5 세리나 "Stand back"(허리 위)
 (16.7,S_[5], A([1.28,1.55,-2.2]), A([1.22,1.55,-2.19]), A([0.17,1.5,-1.95]), A([0.17,1.52,-1.95]), 50,47),   # 6 벽 쪽에서 세리나 얼굴·손끝 불꽃
 (S_[5],S_[6], ring(1,-25,0.8,-0.05,S_[5]), ring(1,-25,0.75,-0.05,S_[5]), hd(1,-0.02,S_[5]), hd(1,-0.02,S_[5]), 34,33),   # 7 베스 "...That's it?"(얼굴)
 (S_[6],S_[7], A([-1.3,1.35,0.2]), A([-1.25,1.35,0.1]), A([0.1,1.0,-1.72]), A([0.1,1.05,-1.72]), 42,40),   # 8 세리나 "It worked yesterday."(케이 어깨 너머, 전신에 가깝게)
 (S_[7],S_[8], ring(0,-12,1.25,-0.35,S_[7]), ring(0,-12,1.15,-0.33,S_[7]), hd(0,-0.12,S_[7]), hd(0,-0.1,S_[7]), 48,46),   # 9 케이 위로 외침(앞에서 조금 낮게: 두 손 입가가 보이게)
 (S_[8],SIT0+0.4, A([0.75,2.62,-0.35]), A([0.72,2.62,-0.3]), A([0.58,0.7,0.3]), A([0.58,0.7,0.3]), 60,58),   # 10 베스 위로 외침(천장에서 내려다봄)
 (SIT0+0.4,DUR, A([0.35,2.15,2.17]), A([0.32,2.05,2.0]), A([-0.05,0.55,-0.6]), A([-0.08,0.55,-0.55]), 66,62),   # 11 셋 넓게: 케이 바닥에 앉음
]
# 극장9 사용자: 18초 불꽃은 세리나 정면, 마지막 단체 컷은 케이 얼굴이 보이게(앉으며 카메라 쪽으로 돌아앉음)
CAMS[6]=(16.7,S_[5], ring(2,0,1.5,-0.2,17.5), ring(2,0,1.5,-0.2,17.5), hd(2,-0.28,17.5)-left(2)*0.1, hd(2,-0.28,17.5)-left(2)*0.1, 60,60)
# 극장10 사용자 선택 B: 마지막 단체 컷은 왼쪽 앞 조금 위에서(케이 앞에 크게, 뒤 세리나, 오른쪽 베스), 케이는 카메라 쪽으로 돌아앉아(-20도) 카메라를 봄
KYAW=-20; KCAM=A([-1.4,1.5,1.5]); KTGT=A([-0.04,0.75,-0.06])
CAMS[11]=(SIT0+0.4,DUR, KCAM, KCAM+(KTGT-KCAM)*0.06, KTGT, KTGT, 68,66)
_pl0=place
def place(t):
  r=_pl0(t); u=sm((t-SIT0)/0.8); r[0]=[r[0][0],r[0][1],r[0][2]+(KYAW-r[0][2])*u]; return r
LOOKK[0]=[k for k in LOOKK[0] if k[0]<SIT0]+[(SIT0+0.4,KCAM,0.6)]
# 컷마다 카메라 움직임(극장9 사용자: "모든 장면이 서서히 줌되는 게 부자연스러움"): in 다가감 · still 가만히 · out 물러남. 환경변수 CAMMODE로 바꿀 수 있음
CAMMODE=json.loads(os.environ.get("CAMMODE",json.dumps(['still','in','still','still','out','in','still','in','still','out','still','out'])))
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
  a=0.005
  return cp+sh(t,a),tg+sh(t+5,a*0.3),fov
NAMES={'K':0,'B':1,'S':2}; LOOKUP=float(os.environ.get('LOOKUP',34))
def look_at(i,t):
  cur=pos(0 if i!=0 else 1)
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    if isinstance(v,str) and v=='TIP': tgt=pos(2,1.62)+fwd(2)*0.5
    elif isinstance(v,str): tgt=pos(NAMES[v])
    else: tgt=v
    cur=cur*(1-x)+np.array(tgt)*x
  h=pos(i); d=cur-h; hz=math.hypot(d[0],d[2]); mx=math.tan(math.radians(LOOKUP))*max(hz,0.05)
  if d[1]>mx: cur=np.array([cur[0],h[1]+mx,cur[2]])   # 고개를 너무 젖히지 않게
  return cur
def frame(t):
  global PL; PL=place(t)
  cp,tg,fov=camera_at(t); poses=[]
  for i in range(3):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    lean=[0,0,0]; yaw=0; pit=1.2*math.sin(t*2*math.pi*0.35+i*2); tilt=0
    for (t0,t1,who,kind) in EXTRA:
      if who!=i or not (t0<=t<t1): continue
      u=(t-t0)/(t1-t0); e=sm(u/0.2)*(1-sm((u-0.8)/0.2))
      if kind=='shake1': yaw+=13*math.sin(2*math.pi*u)*math.sin(math.pi*u)
      if kind=='shakeslow': yaw+=10*math.sin(2*math.pi*u)*math.sin(math.pi*u)
      if kind=='chin': pit-=7*e
      if kind=='shrug1':
        k=math.sin(math.pi*min(1,u*1.25))**2
        for sd in 'lr': arms[sd]=dict(arms[sd]); arms[sd]['cl']=arms[sd]['cl']+12*k
        tilt-=3*k
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[k,round(v,3)] for k,v in f.items() if v>0.01 and k in ('neutral','smile','smug','sad','focus','surp2','brow','annoy','aloof','frown','blink','glare','wide','eyeslit')]+[['talk',round(min(mo,1),3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":6 if i==2 else 0,"kneeR":6 if i==0 else 0})
  post="FACEFILL(0,%.2f);"%(float(os.environ.get("FILL","0"))*sm((t-SIT0)/0.6)) + "WALLZ=-2.27;SITY(0);BULBGLOW(1,1);CAMUP([0,1,0]);SHOWBULB(1);BULB(1);FIRE(2,null);GLINT(1,0);SPARK(2,%s)"%('null' if t<SPK else '%.4f'%(t-SPK))
  if t>=SIT0+0.4: post+=";use(0);yoga(%s,{});hand('l','%s');hand('r','%s');__S.g2.updateWorldMatrix(true,true)"%(json.dumps(KSIT),KH[0],KH[1])
  post+=''.join(';AVOID(%d,%s)'%(i,json.dumps(poses[i]['ik'])) for i in range(3) if not (i==0 and t>=SIT0+0.4))   # 손·팔이 몸에 묻히면 밀어냄(손동작 스킬)
  post+=os.environ.get("POSTX","")
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
