# 6화 "이름"(34초, 세로) 프레임 만들기 (2026-12-12 촬영8, ep5.py를 늘림). 대본 README "5~7화 대본"(사용자 승인)
# python3 ep3.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 팔 자세 도구는 anim6.py에서 가져온다
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=34.0
# 세우기: [x, z, 바라보는 각(도, 0이면 +z)]. 세리나는 벽(z -2.3)을 봄, 케이·베스는 서로 비스듬히
PL=[[-0.62,0.32,112],[0.62,0.32,-112],[0.0,-0.58,180]]   # 2화와 같은 자리
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27; BULB=np.array([0,2.27,0])
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2,'vo':-1}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=[0.6,2.25,3.95,5.9,7.1,9.6,10.7,13.33,14.85,16.6,17.6,19.1,21.3,22.9,24.0,25.7,29.2,30.3]   # 대사 사이 0.2초 안팎, 전구 꺼짐(27.9)만 쉼
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 자리: 5화 끝 그대로(케이는 문을 등지고 방 쪽, 베스·세리나는 양옆 뒤) ----------
KZ=-2.0; PLB=[[0.05,KZ,360],[0.74,-1.28,-128],[-0.72,-1.24,128]]
def place(t): return [list(x) for x in PLB]
PL=place(0)
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
DOORC=np.array([0,1.0,WALLZ]); HC=np.array([X1-0.12,1.0,WALLZ+0.03]); INSIDE=np.array([0.0,1.3,WALLZ-0.4])
HTC=(0.0,-0.95); HTW,HTD=0.72,0.52; HT3=np.array([HTC[0],0.0,HTC[1]])
EYEP=[0.27,1.66]
OFF=27.9   # 전구 꺼짐
def dark(t):   # 방 조명 세기: 27.9~28.6 깜빡이다 꺼짐
  if t<OFF: return 1.0
  if t<28.6: return [1,0.15,0.9,0.05,0.7,0.0,0.3,0.0][min(7,int((t-OFF)/0.0875))]
  return 0.0
def eyes(t): return (max(0,1-t/0.8),0)   # 5화 끝 문 속 두 눈이 사라짐(주인은 어깨 위 주황 빛)
def hatch(t): return (1, (0.85+0.15*math.sin(t*4))*(1 if t<OFF else 0.6))
def pix(t):
  wob=np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
  return np.array([HTC[0],0.35,HTC[1]])+wob
def pixk(p): return 0.0 if p is None else float(np.clip((p[2]-WALLZ)/0.05,0,1))
def vo_env(t):
  for (t0,t1,n) in lines:
    if L[n][0]=='vo' and t0-0.05<=t<t1+0.1: k=int((t-t0)*FPS); e=env[n]; return float(e[min(max(k,0),len(e)-1)])
  return 0.0
def amber(t):   # 세리나 오른쪽 어깨 위(그림은 AMBER가 뼈에 붙임, 이 자리는 시선용)
  a=math.radians(PLB[2][2]); r=np.array([-math.cos(a),0,math.sin(a)]); return np.array([PLB[2][0],1.56,PLB[2][1]])+r*0.2,1.0
def amberk(t): return 1.0+0.35*vo_env(t)+0.04*math.sin(t*5)   # 말할 때 커지며 맥박
def amberl(t): return (0.28+0.5*vo_env(t))*(1 if t<OFF else 1.5)   # 점광(말할 때 밝아짐)
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
up=np.array([0,1.0,0])
P['SHOWK']={'l':P['D']['l'],'r':side([-0.02,-0.3,0.72],[-0.7,-1,0],[0,0.25,1],[0,-1,0.1])}      # 열쇠를 손바닥에 올려 보여 줌
P['STOP']={'l':P['D']['l'],'r':side([-0.12,0.02,0.85],[-0.6,-1,0],[0,0.85,0.4],[0.2,0.35,-1])}
P['CHEST']={'l':P['D']['l'],'r':side([0.28,-0.05,0.21],[-0.8,-1,0.1],[0.5,0.8,-0.2],[0,0,1])}   # 오른손을 가슴 윗부분에(나요). 손동작 스킬 HEART(빗장뼈 아래)
HANDS.update(SHOWK=('relax','soft'),STOP=('relax','open'),CHEST=('relax','flat'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]; UPB=BULB+np.array([0,-0.3,0])
look(0,0,'S',0.01); look(1,0,'K',0.01); look(2,0,'K',0.01)
# 0.6 목소리 "Three of you." → 모두 주황 빛을 봄
look(0,0.5,'AM',0.35); look(1,0.6,'AM',0.35); look(2,0.9,'AM',0.45); face(0,0.6,{'wide':0.7},0.25); face(1,0.7,{'wide':0.6},0.25); face(2,0.9,{'wide':0.8,'brow':0.3},0.25)
# 세리나 2.25 "Did my shoulder just talk?" / 16.6 "I'll stay." 가슴에 손 / 24.0 "With what?" 으쓱 / 30.3 "Who turned off the light?"
face(2,2.2,{'frown':0.5,'brow':0.5},0.3); look(2,3.9,'B',0.3); face(2,4.0,{'aloof':0.5},0.3); look(2,7.0,'AM',0.35); face(2,10.8,{'focus':0.6},0.3)
look(2,16.3,'K',0.3); arm(2,16.35,'CHEST',0.4); face(2,16.5,{'focus':0.9,'brow':0.2},0.3); arm(2,18.3,'D',0.6); look(2,19.0,'AM',0.35); face(2,19.2,{'frown':0.4},0.3)
look(2,23.8,'B',0.3); face(2,24.0,{'annoy':0.6,'brow':0.3},0.3); EXTRA.append((24.05,25.3,2,'shrug1')); look(2,25.6,'B',0.3); face(2,25.9,{'aloof':0.5,'eyeslit':0.3},0.3)
look(2,28.15,UPB,0.35); face(2,28.2,{'wide':1.0},0.15); face(2,30.2,{'frown':0.5,'wide':0.6},0.3)
# 베스 3.95 "It came out of the door." / 13.33 "Stays where?" / 21.3 "It's bargaining." / 25.7 "Speak for yourself." 티아라 반짝
look(1,3.9,'S',0.3); face(1,3.95,{'aloof':0.6},0.3); look(1,6.0,'K',0.3); look(1,7.2,'AM',0.4); face(1,10.8,{'brow':0.5},0.3)
look(1,13.2,'AM',0.3); face(1,13.3,{'brow':0.8,'frown':0.3},0.25); face(1,15.0,{'frown':0.6},0.3)
look(1,21.2,'K',0.3); face(1,21.3,{'aloof':0.8},0.3); look(1,24.1,'S',0.3); face(1,25.6,{'aloof':0.9,'eyeslit':0.3},0.3); EXTRA.append((25.7,27.4,1,'chin'))
look(1,28.1,UPB,0.35); face(1,28.2,{'wide':1.0},0.15); look(1,29.9,'S',0.4)
# 케이 5.9 "What do you want?" / 9.6 "We guessed that." 열쇠 보임 / 17.6 "No one stays alone." / 22.9 "So are we." / 29.2 "...Hey."
look(0,5.8,'AM',0.3); face(0,5.85,{'frown':0.5,'focus':0.4},0.3); arm(0,9.3,'SHOWK',0.55); face(0,9.6,{'aloof':0.6},0.3); arm(0,12.2,'D',0.6)
look(0,13.3,'B',0.3); look(0,14.8,'AM',0.3); look(0,16.6,'S',0.25); face(0,16.7,{'wide':0.6,'brow':0.4},0.2); face(0,17.6,{'frown':0.8},0.25); EXTRA.append((17.65,18.7,0,'shake1'))
look(0,19.1,'AM',0.35); look(0,21.4,'B',0.3); look(0,22.8,'AM',0.3); face(0,22.9,{'focus':0.9,'eyeslit':0.3},0.3); EXTRA.append((22.9,23.9,0,'chin'))
look(0,24.1,'S',0.3); face(0,24.2,{'neutral':1},0.3); look(0,25.8,'B',0.3); face(0,25.9,{'brow':0.6},0.3)
look(0,28.1,UPB,0.35); face(0,28.2,{'wide':1.0},0.15); look(0,29.1,'S',0.35); face(0,29.2,{'frown':0.4,'brow':0.5},0.3); look(0,30.4,'B',0.4)
def glint(t): return 0 if not (26.2<=t<27.2) else math.sin(math.pi*(t-26.2))
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0,at=None): q=place(at) if at is not None else PL; return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def fw(i,at): a=math.radians(place(at)[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def lf(i,at): a=math.radians(place(at)[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def toward2(i,j,deg,at):
  d=hd(j,0,at)-hd(i,0,at); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
SH=hd(2,-0.1,0)-lf(2,0)*0.17   # 세리나 오른쪽 어깨 근처
def shcam(k,d0,d1,f0,f1): c=SH+fw(2,0)*0.75-lf(2,0)*0.45+np.array([0,0.08,0]); g=SH*0.55+hd(2,-0.02,0)*0.45; return (c+(g-c)*d0, c+(g-c)*d1, g, g, f0, f1)
_u=UPB-hd(2,0,0); _u[1]=0; _u=_u/np.linalg.norm(_u); _a=math.radians(-25); UPD=np.array([_u[0]*math.cos(_a)+_u[2]*math.sin(_a),0,-_u[0]*math.sin(_a)+_u[2]*math.cos(_a)])
WIDE=(np.array([0.05,2.05,0.95]),np.array([0.05,2.0,0.75]),np.array([0.0,0.95,-1.45]),np.array([0.0,0.95,-1.45]),56,54)
CAMS=[
 (0,2.25)+shcam(0,0,0.08,40,37),   # 주황 빛 "Three of you."
 (2.25,3.95)+shcam(0,-0.35,-0.3,46,44),   # 세리나 어깨를 봄
 (3.95,5.9, hd(1,-0.05,0)+toward2(1,2,28,0)*1.2, hd(1,-0.05,0)+toward2(1,2,28,0)*1.15, hd(1,-0.05,0), hd(1,-0.04,0), 34,33),   # 베스(세리나 쪽을 봄)
 (5.9,7.1, hd(0,-0.05,0)+toward2(0,2,24,0)*1.0, hd(0,-0.05,0)+toward2(0,2,24,0)*0.95, hd(0,-0.06,0), hd(0,-0.06,0), 36,35),   # 케이(주황 빛을 봄)
 (7.1,9.6)+WIDE,   # 넓게: 바닥 문
 (9.6,10.7, hd(0,-0.2,0)+toward2(0,2,30,0)*1.25, hd(0,-0.2,0)+toward2(0,2,30,0)*1.2, hd(0,-0.3,0), hd(0,-0.3,0), 48,47),   # 케이 열쇠
 (10.7,13.33)+shcam(0,0,0.25,42,36),   # 주황 빛 "Two go down. One stays."
 (13.33,14.85, hd(1,-0.05,0)+toward2(1,2,28,0)*1.2, hd(1,-0.05,0)+toward2(1,2,28,0)*1.15, hd(1,-0.05,0), hd(1,-0.04,0), 34,33),
 (14.85,16.6, np.array([-0.05,1.75,0.35]), np.array([-0.08,1.72,0.25]), np.array([-0.35,1.25,-1.45]), np.array([-0.35,1.25,-1.45]), 46,44),   # 셋 + 주황 빛
 (16.6,17.6, hd(2,-0.1,0)+toward2(2,0,26,0)*1.15, hd(2,-0.1,0)+toward2(2,0,26,0)*1.1, hd(2,-0.14,0), hd(2,-0.13,0), 42,41),   # 세리나 "I'll stay."
 (17.6,19.1, hd(0,-0.05,0)+toward2(0,2,24,0)*1.0, hd(0,-0.05,0)+toward2(0,2,24,0)*0.95, hd(0,-0.06,0), hd(0,-0.06,0), 36,35),   # 케이
 (19.1,21.3)+shcam(0,0.05,0.3,40,34),
 (21.3,22.9, hd(1,-0.05,0)+toward2(1,0,-28,0)*1.2, hd(1,-0.05,0)+toward2(1,0,-28,0)*1.15, hd(1,-0.05,0), hd(1,-0.04,0), 34,33),
 (22.9,24.0, hd(0,-0.05,0)+toward2(0,2,24,0)*0.85, hd(0,-0.05,0)+toward2(0,2,24,0)*0.8, hd(0,-0.05,0), hd(0,-0.05,0), 32,31),
 (24.0,25.7, hd(2,-0.1,0)+toward2(2,1,-28,0)*1.3, hd(2,-0.1,0)+toward2(2,1,-28,0)*1.25, hd(2,-0.18,0), hd(2,-0.17,0), 44,43),   # 세리나(베스를 봄)
 (25.7,27.6, hd(1,0.0,0)+toward2(1,2,28,0)*1.1, hd(1,0.0,0)+toward2(1,2,28,0)*1.05, hd(1,0.02,0), hd(1,0.02,0), 34,32),   # 베스 티아라
 (27.6,30.3)+WIDE,   # 전구 꺼짐
 (30.3,34, hd(2,-0.2,0)+UPD*1.15, hd(2,-0.2,0)+UPD*1.0, hd(2,0.0,0), hd(2,0.0,0), 42,38),   # 어둠 속 세리나(전구 쪽을 올려다봄, 앞에서)
]
UPS={}
exec(os.environ.get("CAMX",""))   # 시안용 카메라 바꿔 보기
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
  k=cut(t); c=CAMS[k]; u=min(1,(t-c[0])/(c[1]-c[0])); x=u
  cp=c[2]*(1-x)+c[3]*x; tg=c[4]*(1-x)+c[5]*x; fov=c[6]+(c[7]-c[6])*x
  sh=lambda s,amp: amp*np.array([math.sin(s*1.3+0.4)+0.5*math.sin(s*2.9),0.6*math.sin(s*1.7+1.1),math.sin(s*1.1+2.0)])
  a=0.006
  return cp+sh(t,a),tg+sh(t+5,a*0.3),fov,UPS.get(k,[0,1,0])
NAMES={'K':0,'B':1,'S':2}
def look_at(i,t):
  cur=pos(0 if i!=0 else 1)
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    tgt=((pix(t) if pix(t) is not None else INSIDE) if v=='PX' else (amber(t)[0] if amber(t)[0] is not None else INSIDE) if v=='AM' else HT3 if v=='HT' else pos(NAMES[v])) if isinstance(v,str) else v
    cur=cur*(1-x)+np.array(tgt)*x
  h=pos(i); d=cur-h; hz=math.hypot(d[0],d[2]); mx=math.tan(math.radians(38))*max(hz,0.05)
  if d[1]>mx: cur=np.array([cur[0],h[1]+mx,cur[2]])
  return cur
def frame(t):
  global PL; PL=place(t)
  cp,tg,fov,up=camera_at(t); poses=[]; post=[]
  for i in range(3):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    lean=[0,0,0]; yaw=0; pit=1.2*math.sin(t*2*math.pi*0.35+i*2); tilt=0
    for (t0,t1,who,kind) in EXTRA:
      if who!=i or not (t0<=t<t1): continue
      u=(t-t0)/(t1-t0); e=sm(u/0.2)*(1-sm((u-0.8)/0.2)); s=t-t0
      if kind=='shake1': yaw+=13*math.sin(2*math.pi*u)*math.sin(math.pi*u)
      if kind=='shakeslow': yaw+=10*math.sin(2*math.pi*u)*math.sin(math.pi*u)
      if kind=='chin': pit-=7*e
      if kind=='jolt': arms['r']=dict(arms['r']); arms['r']['t']=arms['r']['t']+np.array([0,0,-0.12*math.sin(math.pi*u)]); lean=[-3*math.sin(math.pi*u),0,0]
      if kind=='tug':
        k=0.5+0.5*math.sin(2*math.pi*s*2.2); arms['r']=dict(arms['r']); arms['r']['t']=arms['r']['t']+np.array([0,0,-0.1*k*e]); lean=[-4*k*e,0,0]; arms['r']['cl']=arms['r']['cl']+6*k*e
      if kind=='shrug1':
        k=math.sin(math.pi*min(1,u*1.25))**2
        arms['r']=dict(arms['r']); arms['r']['cl']=arms['r']['cl']+16*k; arms['r']['t']=arms['r']['t']+np.array([0,0.06*k,0]); tilt-=3*k; lean=[0,0,-2*k]
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[k,round(v,3)] for k,v in f.items() if v>0.01 and k in ('neutral','smile','smug','surprise','angry','sad','focus','surp2','brow','annoy','aloof','frown','blink','glare','wide','eyeslit')]+[['talk',round(min(mo,1),3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":6 if i==2 else 0,"kneeR":6 if i==0 else 0})
  p=pix(t); pk=pixk(p)
  if p is None or pk<=0.01: px="PIXIE(null,0,[])"
  else:
    tr=[[round(float(x),4) for x in q] for q in (pix(max(0.0,t-0.035*(j+1))) for j in range(14)) if q is not None]
    px="PIXIE(%s,%.3f,%s)"%(json.dumps([round(float(x),4) for x in p]),pk,json.dumps(tr))
  ap,att=amber(t); ak=amberk(t); dk=dark(t)
  am="AMBER(%s,%.3f,[],[2,\"upperarm_r\",1])"%(json.dumps([round(float(x),4) for x in ap]),ak)
  ek,ec=eyes(t); hp,hg=hatch(t)
  post="WALLZ=-2.27;CAMUP([0,1,0]);SHOWBULB(1);BULB(%.3f);BULBGLOW(1,%d);DARK(%.3f,0.06);FIRE(2,null);GLINT(1,%.3f);%s;window.AMBK=%.2f;%s;AMBERL(%.3f);DOOR(1,0.3);DOORCOL(0xff7a20,0);HANDLE(%s,1,1);HBAR(%s,%.4f,1);GAP(0.9,%.2f);EYES(%.3f,%.3f,%s);EMBER(2,null,[0,0,0]);FLAME(2,0);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,1);KBEAM([0,0,0],0,0);HATCH(%s,%.3f,%.3f,%.4f,%.3f);DIMFX(%.3f)"%(
    dk,1 if dk>0.5 else 0,dk,glint(t),px,float(np.clip(np.linalg.norm(cp-ap)/1.6,0.45,1.6)),am,amberl(t),json.dumps([round(float(x),4) for x in HC]),json.dumps([round(float(x),4) for x in HC]),-math.pi*1.5,0.55*(0.3+0.7*dk),ek,ec,json.dumps(EYEP),t,json.dumps(list(HTC)),HTW,HTD,hp,hg,0.12+0.88*dk)
  PLX=place(t)
  post+=os.environ.get("POSTX","")   # 시안 점검용(CHECK·손 클로즈업)
  return {"place":PLX,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
