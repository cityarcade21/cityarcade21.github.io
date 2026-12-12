# 5화 "손"(34초, 세로) 프레임 만들기 (2026-12-12 촬영7). 대본은 클로드가 4화에 이어 지음, 사용자 승인(README "5화 손")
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
START=[0.5,1.77,3.46,4.83,8.2,9.32,11.06,12.24,14.45,15.93,17.2,18.55,20.07,21.83,23.16,25.32,28.0,29.7,31.0]   # 대사 사이 0.2초 안팎, 손 넣기·바닥 문 그리기만 쉼
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 자리 ----------
# 0~6.7: 4화 끝 자리(세리나는 케이 쪽으로 55° 돌아선 채) → 6.7 컷부터 셋이 문 앞(케이는 문 바로 앞, 베스·세리나는 양옆 뒤)
PLA=[[-0.62,0.32,112],[0.62,0.32,-112],[0.0,-0.58,235]]
KZ=-2.0; PLB=[[0.05,KZ,180],[0.74,-1.28,-128],[-0.72,-1.24,128]]
CUTB=6.7; TURN0,TURN1=20.35,21.25   # 손을 빼고 셋 쪽으로 돌아섬(180 → 360). 문 앞 얼굴은 문 안쪽(벽 뒤) 카메라로 찍음
def place(t):
  if t<CUTB: return [list(x) for x in PLA]
  p=[list(x) for x in PLB]; p[0][2]=180+180*sm((t-TURN0)/(TURN1-TURN0)); return p
PL=place(0)
# ---------- 효과 시간표 ----------
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
DOORC=np.array([0,1.0,WALLZ]); HC=np.array([X1-0.12,1.0,WALLZ+0.03]); INSIDE=np.array([0.0,1.3,WALLZ-0.4])
HTC=(0.0,-0.95); HTW,HTD=0.72,0.52; HT3=np.array([HTC[0],0.0,HTC[1]])
EYEP=[0.27,1.66]
def eyes(t):
  if t<29.35: return 0,0
  k=sm((t-29.35)/0.4); b=30.6; cl=math.exp(-((t-b)/0.07)**2) if abs(t-b)<0.25 else 0
  return k,cl
def keyk(t): return 0 if t<20.3 else sm((t-20.3)/0.25)
def kbeam(t): return (0,0) if t<25.9 else (min(1,(t-25.9)/0.5),1 if t<28.2 else max(0,1-(t-28.2)/0.6))
def hatch(t): return (0,0) if t<26.3 else (sm((t-26.3)/1.6), 0.4+0.6*sm((t-27.9)/0.5)*(0.85+0.15*math.sin(t*4)))
def ember(t): return None if t<17.35 or t>19.7 else 0.0   # 있으면 FLAME 켬
# 픽시: 4화 끝처럼 위에 떠 있다가 → 6.7 뒤 케이 머리 위 → 26.3~27.9 바닥 문 윤곽을 따라 그림 → 바닥 문 위에 떠 있음
OUTA=np.array([0.1,1.75,-1.3]); OUTB=np.array([0.3,1.95,-1.6])
def hpt(u):   # 바닥 문 윤곽 위 점(HATCH와 같은 순서)
  x0,x1=HTC[0]-HTW/2,HTC[0]+HTW/2; z0,z1=HTC[1]-HTD/2,HTC[1]+HTD/2; C=[(x0,z1),(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
  L=[math.hypot(C[j+1][0]-C[j][0],C[j+1][1]-C[j][1]) for j in range(4)]; s=u*sum(L); j=0
  while j<3 and s>L[j]: s-=L[j]; j+=1
  v=min(1,s/L[j]); return np.array([C[j][0]+(C[j+1][0]-C[j][0])*v,0.06,C[j][1]+(C[j+1][1]-C[j][1])*v])
def pix(t):
  wob=np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
  if t<CUTB: return OUTA+wob
  if t<25.9: return OUTB+wob
  if t<26.3: u=sm((t-25.9)/0.4); return OUTB*(1-u)+hpt(0)*u
  if t<27.9: return hpt(sm((t-26.3)/1.6))
  if t<28.6: u=sm((t-27.9)/0.7); return hpt(1)*(1-u)+np.array([HTC[0],0.35,HTC[1]])*u
  return np.array([HTC[0],0.35,HTC[1]])+wob
def pixk(p): return 0.0 if p is None else float(np.clip((p[2]-WALLZ)/0.05,0,1))
def amber(t): return np.array([0.0,1.5,-0.6]),1.0   # 세리나 오른쪽 어깨에 붙어 있음
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
up=np.array([0,1.0,0])
# 자세(손 자리: 어깨 기준, 팔 길이 단위, x 인물 왼쪽 y 위 z 앞)
P['REACH']={'l':P['D']['l'],'r':side([-0.06,0.02,0.98],[-0.4,-1,0],[0,-0.05,1],[0.1,1,0.05])}   # 문 안으로 손을 쭉
P['SHOWK']={'l':P['D']['l'],'r':side([-0.02,-0.3,0.72],[-0.7,-1,0],[0,0.25,1],[0,-1,0.1])}      # 열쇠를 손바닥에 올려 보여 줌
P['EMB']={'l':P['D']['l'],'r':side([0.02,-0.4,0.78],[-1,-0.6,-0.2],[0.05,0.25,1],[0,-1,0.15])}      # 세리나 손바닥 위 불씨
P['STOP']={'l':P['D']['l'],'r':side([-0.12,0.02,0.85],[-0.6,-1,0],[0,0.85,0.4],[0.2,0.35,-1])}
PL=place(25.0); d=aimset(0,'r',HT3,scale=0.93)
P['KDOWN']={'l':P['D']['l'],'r':side(list(d),[-0.6,-1,0.1],list(nv(d+np.array([0,0.15,0]))),[0.2,-0.2,-1])}   # 열쇠로 바닥을 가리킴
PL=place(0)
HANDS.update(REACH=('relax','open'),SHOWK=('relax','soft'),EMB=('relax','open'),STOP=('relax','open'),KDOWN=('relax','grip'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
look(0,0,'B',0.01); look(1,0,'K',0.01); look(2,0,'K',0.01)
# 케이: 0.5 "Me? Why me?" / 4.83 "Fine. Just my hand." / 6.7~ 문 안으로 손 / 9.32 "Cold." / 12.24 "Wait." 놀람 / 15.93 "It won't let go." 당김 / 20.07 손 뺌·돌아섬 / 25.32 "Not that door." 바닥 / 31.0 "...It knows my name."
face(0,0.4,{'wide':0.6,'brow':0.4},0.2); look(0,1.6,'S',0.3); face(0,1.7,{'annoy':0.6},0.3); look(0,3.4,'B',0.3); face(0,4.8,{'aloof':0.5,'frown':0.3},0.3); look(0,6.25,DOORC+np.array([0,0.5,0]),0.3)
look(0,CUTB,INSIDE,0.01); face(0,CUTB,{'focus':0.8},0.01); arm(0,6.85,'REACH',0.9); face(0,9.3,{'frown':0.5,'eyeslit':0.4},0.3); 
face(0,12.2,{'wide':1.0},0.15); EXTRA.append((12.25,12.7,0,'jolt')); look(0,14.5,'B',0.3); look(0,15.8,INSIDE,0.3); EXTRA.append((15.9,17.3,0,'tug')); face(0,15.9,{'frown':0.8,'eyeslit':0.5},0.3)
look(0,17.6,'S',0.25); look(0,18.9,'B',0.25); face(0,19.9,{'brow':0.6},0.3); arm(0,20.2,'SHOWK',0.7); look(0,20.6,'B',0.3); look(0,21.0,np.array([0.05,0.9,-1.4]),0.3)
look(0,23.1,'S',0.3); face(0,23.2,{'focus':0.6},0.3); look(0,25.2,HT3,0.35); arm(0,25.3,'KDOWN',0.55); face(0,25.4,{'focus':0.9,'eyeslit':0.3},0.3)
look(0,28.6,'B',0.3); arm(0,29.0,'SHOWK',0.7); face(0,29.7,{'wide':1.0},0.15); look(0,30.0,'S',0.4); face(0,31.0,{'wide':0.7,'brow':0.5},0.3)
# 베스: 1.77 "You found the door." / 8.2 "Well?" / 14.45 "Pull it out!" / 18.55 "No fire!" 멈춤 / 21.83 "A key?" / 28.0 "...The floor."
look(1,1.7,'K',0.3); face(1,1.8,{'aloof':0.7},0.3); look(1,3.4,'S',0.3); look(1,4.8,'K',0.3); face(1,5.0,{'brow':0.5},0.3)
look(1,CUTB,np.array([0.05,1.3,-2.2]),0.01); face(1,8.1,{'brow':0.7},0.3); look(1,12.3,'K',0.3); face(1,12.4,{'wide':0.8},0.2); face(1,14.4,{'frown':0.7,'brow':0.4},0.2)
look(1,17.3,'S',0.25); arm(1,18.45,'STOP',0.35); face(1,18.5,{'frown':0.9},0.2); arm(1,20.0,'D',0.7); look(1,20.6,np.array([0.05,1.15,-1.6]),0.3); face(1,21.0,{'wide':0.7,'brow':0.5},0.3)
look(1,25.6,HT3,0.4); face(1,26.4,{'wide':0.9},0.2); look(1,29.4,np.array([EYEP[0],EYEP[1],WALLZ]),0.3); face(1,29.6,{'wide':1.0,'frown':0.2},0.2)
# 세리나: 3.46 "You pointed first." / 11.06 "Anything bite?" / 17.2 "Want me to burn it?" 불씨 / 23.16 "To what?" / 29.4 눈
face(2,3.4,{'aloof':0.8},0.3); look(2,4.8,DOORC,0.4); look(2,CUTB,'K',0.01); face(2,CUTB,{'focus':0.5},0.01); face(2,11.0,{'aloof':0.6,'eyeslit':0.4},0.3)
face(2,12.3,{'wide':0.7},0.2); look(2,14.5,'K',0.3); arm(2,17.0,'EMB',0.45); face(2,17.2,{'focus':0.9,'eyeslit':0.6},0.3); look(2,18.6,'B',0.25); face(2,18.7,{'annoy':0.7},0.3); arm(2,19.6,'D',0.6)
look(2,20.6,np.array([0.05,1.15,-1.6]),0.3); look(2,23.0,'K',0.3); face(2,23.1,{'aloof':0.7,'brow':0.3},0.3); look(2,25.6,HT3,0.4); face(2,26.5,{'focus':0.8},0.3)
look(2,29.4,np.array([EYEP[0],EYEP[1],WALLZ]),0.3); face(2,29.6,{'glare':0.8},0.2)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0,at=None): q=place(at) if at is not None else PL; return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def fw(i,at): a=math.radians(place(at)[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def lf(i,at): a=math.radians(place(at)[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def toward2(i,j,deg,at):
  d=hd(j,0,at)-hd(i,0,at); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
CAMS=[
 (0,1.77,   hd(0,-0.05,0)+fw(0,0)*1.0+lf(0,0)*0.45, hd(0,-0.05,0)+fw(0,0)*0.95+lf(0,0)*0.43, hd(0,-0.05,0)-lf(0,0)*0.08, hd(0,-0.04,0)-lf(0,0)*0.08, 40,38),   # 케이 "Me?"
 (1.77,3.46, hd(1,-0.05,0)+toward2(1,0,-28,0)*1.2, hd(1,-0.05,0)+toward2(1,0,-28,0)*1.15, hd(1,-0.05,0), hd(1,-0.04,0), 34,33),   # 베스
 (3.46,4.83, hd(2,-0.05,0)+toward2(2,0,-26,0)*1.15, hd(2,-0.05,0)+toward2(2,0,-26,0)*1.1, hd(2,-0.06,0), hd(2,-0.05,0), 36,35),   # 세리나
 (4.83,6.7, hd(0,-0.05,0)+toward2(0,1,24,0)*1.0, hd(0,-0.05,0)+toward2(0,1,24,0)*0.95, hd(0,-0.08,0), hd(0,-0.08,0), 38,36),   # 케이 "Fine."
 (6.7,9.3,  np.array([-1.3,1.6,-2.08]), np.array([-1.25,1.58,-2.08]), np.array([0.15,1.2,-2.0]), np.array([0.15,1.2,-2.0]), 58,56),   # 넓게: 케이가 문 안으로 손
 (9.3,12.2, np.array([0.35,1.45,-2.9]), np.array([0.33,1.45,-2.85]), hd(0,-0.12,8), hd(0,-0.12,8), 40,38),   # 문 안쪽(어둠 속)에서 케이 얼굴   # 문 왼쪽 벽 앞에서 케이 얼굴·팔
 (12.2,14.4, np.array([0.3,1.5,-2.75]), np.array([0.29,1.5,-2.72]), hd(0,-0.03,8), hd(0,-0.03,8), 30,28),   # 문 안쪽에서 더 가까이   # 문 오른쪽에서 케이 "Wait."
 (14.4,15.9, hd(1,-0.05,8)+toward2(1,0,-30,8)*1.15, hd(1,-0.05,8)+toward2(1,0,-30,8)*1.1, hd(1,-0.06,8), hd(1,-0.05,8), 36,35),   # 베스 "Pull it out!"
 (15.9,17.2, np.array([0.3,1.35,-3.1]), np.array([0.29,1.35,-3.05]), np.array([0.12,1.3,-2.1]), np.array([0.12,1.3,-2.1]), 50,48),   # 문 안쪽에서 당기는 케이   # 케이 당김
 (17.2,18.5, hd(2,-0.15,8)+fw(2,8)*1.15, hd(2,-0.15,8)+fw(2,8)*1.1, hd(2,-0.3,8), hd(2,-0.3,8), 50,48),   # 세리나 불씨
 (18.5,20.0, hd(1,-0.1,8)+toward2(1,2,-26,8)*1.5, hd(1,-0.1,8)+toward2(1,2,-26,8)*1.45, hd(1,-0.2,8), hd(1,-0.2,8), 48,46),   # 베스 멈춤
 (20.0,21.8, np.array([0.05,1.55,0.15]), np.array([0.05,1.53,0.05]), np.array([0.05,1.3,-1.9]), np.array([0.05,1.28,-1.9]), 40,38),   # 케이 손 빼고 돌아섬
 (21.8,23.1, np.array([-0.06,1.38,-0.98]), np.array([-0.06,1.37,-1.02]), np.array([-0.07,1.4,-1.75]), np.array([-0.07,1.4,-1.75]), 42,40),   # 열쇠와 케이 얼굴   # 열쇠 가까이
 (23.1,25.3, hd(2,-0.05,24)+toward2(2,0,26,24)*1.15, hd(2,-0.05,24)+toward2(2,0,26,24)*1.1, hd(2,-0.06,24), hd(2,-0.05,24), 36,35),   # 세리나 "To what?"
 (25.3,28.0, np.array([0.3,2.25,0.6]), np.array([0.28,2.23,0.55]), np.array([0.05,0.55,-1.35]), np.array([0.05,0.55,-1.35]), 58,56),   # 위에서: 열쇠 빛 → 바닥 문
 (28.0,29.5, hd(1,-0.45,28)+toward2(1,0,40,28)*1.0, hd(1,-0.45,28)+toward2(1,0,40,28)*0.95, hd(1,-0.1,28), hd(1,-0.1,28), 42,41),   # 베스 "...The floor."
 (29.5,34,  np.array([0.2,1.5,-0.35]), np.array([0.18,1.5,-0.6]), np.array([0.1,1.45,-2.0]), np.array([0.1,1.45,-2.0]), 40,36),   # 케이와 뒤 문 속 두 눈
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
  ap,att=amber(t)
  if ap is None: am="AMBER([0,0,0],0,[])"
  else:
    tr=[[round(float(x),4) for x in q] for q in (amber(max(0.0,t-0.035*(j+1)))[0] for j in range(10)) if q is not None]
    am="AMBER(%s,%.3f,%s,%s)"%(json.dumps([round(float(x),4) for x in ap]),pixk(ap),json.dumps(tr),'null' if att<=0 else '[2,"upperarm_r",%.3f]'%att)
  ek,ec=eyes(t); f=ember(t); bu,bk=kbeam(t); hp,hg=hatch(t)
  post="WALLZ=-2.27;CAMUP([0,1,0]);SHOWBULB(1);BULB(1.0);BULBGLOW(1,1);FIRE(2,null);GLINT(1,0);%s;window.AMBK=1.6;%s;DOOR(1,0.3);DOORCOL(0xff7a20,0);HANDLE(%s,%d,1);HBAR(%s,%.4f,%d);GAP(0.9,%.2f);EYES(%.3f,%.3f,%s);EMBER(2,null,[0,0,0]);FLAME(2,%s);DOORBACK(%d);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,%.3f);KBEAM(%s,%.3f,%.3f);HATCH(%s,%.3f,%.3f,%.4f,%.3f)"%(
    px,am,json.dumps([round(float(x),4) for x in HC]),0 if (9.3<=t<14.4 or 15.9<=t<17.2) else 1,json.dumps([round(float(x),4) for x in HC]),-math.pi*1.5,0 if (9.3<=t<14.4 or 15.9<=t<17.2) else 1,0.25 if (9.3<=t<14.4 or 15.9<=t<17.2) else 0.55,ek,ec,json.dumps(EYEP),0 if f is None else 1,1 if 9.3<=t<14.4 or 15.9<=t<17.2 else 0,t,keyk(t),json.dumps([HTC[0],0.0,HTC[1]]),bu,bk,json.dumps(list(HTC)),HTW,HTD,hp,hg)
  PLX=place(t)
  post+=os.environ.get("POSTX","")   # 시안 점검용(CHECK·손 클로즈업)
  return {"place":PLX,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
