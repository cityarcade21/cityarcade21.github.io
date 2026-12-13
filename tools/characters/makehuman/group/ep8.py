# 8화 "아래"(약 35초, 세로) 프레임 만들기 (2026-12-13 촬영9, ep7.py를 늘림). 대본 README "8화 대본"(사용자 승인 1)
# python3 ep8.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 3.4초에 계단 아래 둥근 돌방으로 컷(걷기 없음)
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=35.0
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
START=[0.4,1.35,5.0,6.35,8.3,10.7,12.0,14.75,15.85,18.5,20.3,21.85,23.2,25.6,26.65,28.0,30.15,32.8]
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# 말 속도 늦추기(2026-12-13 사용자 "살짝 너무 빠름" → "0.3초로"): 대사 사이 0.3초, 사건이 있던 틈은 0.5초 더. 장면 시각표는 옛 시각(START) 그대로 두고 새 시각 → 옛 시각으로 바꿔 찍는다
OLDDUR=DUR; NS=[START[0]]
for n in range(1,len(L)):
  g=START[n]-(START[n-1]+dur(n-1)); NS.append(NS[-1]+dur(n-1)+(0.9 if n==15 else 0.3 if g<0.5 else g+0.5))
KO=[0.0]; KN=[0.0]
for n in range(len(L)): KO+=[START[n],START[n]+dur(n)]; KN+=[NS[n],NS[n]+dur(n)]
KO.append(OLDDUR); KN.append(KN[-1]+OLDDUR-KO[-2]); DUR=round(KN[-1],2)
def told(t): return float(np.interp(t,KN,KO))
def tnew(t): return float(np.interp(t,KO,KN))
# ---------- 자리 ----------
CUTD=3.4   # 이 시각부터 아래 돌방
KZ=-2.0; PLB=[[0.05,KZ,360],[0.74,-1.28,-128],[-0.72,-1.24,128]]   # 7화 끝(위층)
HX=np.array([0.0,0.0,-0.35])   # 화로
PLD=[[-0.82,0.12,140],[0.82,0.12,-128],[0.0,0.38,180]]
def place(t): return [list(x) for x in (PLB if t<CUTD else PLD)]
R8=1.85; DANG=[math.pi,math.pi-0.72,math.pi+0.72]
def door(i,h=1.0): r=R8-0.03; return np.array([math.sin(DANG[i])*r,h,math.cos(DANG[i])*r])
HTC=(0.0,-0.95); HTW,HTD=0.72,0.52; HT3=np.array([HTC[0],0.0,HTC[1]]); TXZ=(0.0,-0.05)
X0,X1=-0.45,0.45; HC=np.array([X1-0.12,1.0,WALLZ+0.03])
def vo_env(t):
  for (t0,t1,n) in lines:
    if L[n][0]=='vo' and t0-0.05<=t<t1+0.1: k=int((t-t0)*FPS); e=env[n]; return float(e[min(max(k,0),len(e)-1)])
  return 0.0
def white(t): return 0 if t<CUTD else 1-sm((t-CUTD)/2.2)
# 세리나 손바닥 불: 6.6~9.5(안 붙음, 끝에 꺼져 감) / 25.0~25.5 다시 켜졌다가 문으로 빨려 감
def flame(t):
  if 6.6<=t<9.6: k=sm((t-6.6)/0.3)*(1-sm((t-9.2)/0.4)); k*=1-0.35*(t>8.2)*(0.5+0.5*math.sin(t*31)); return k
  if 24.9<=t<25.6: return sm((t-24.9)/0.2)*(1-sm((t-25.35)/0.25))*1.1
  return 0
SUCK0,SUCK1=25.35,26.45
def ember(t): return None if t<SUCK0 or t>SUCK1 else (t-SUCK0)/(SUCK1-SUCK0)
FIRE0=10.45
def hearth(t):
  if t<FIRE0: return 0
  return min(1.35,1.35*sm((t-FIRE0)/0.3))-0.35*sm((t-FIRE0-0.4)/0.8)+0.18*vo_env(t)
def doors(t):
  g=0.65*sm((t-10.9)/0.9); d0=[g,0,0]; d1=[g,0,0]; d2=[g,0,0]
  o=sm((t-17.6)/0.8)*(1-sm((t-27.0)/0.8)); d0=[max(g,o),o*(1-0.35*(22.8<=t<23.5)),0]
  if 22.8<=t<23.5: d0[2]=math.sin(math.pi*(t-22.8)/0.7)
  if SUCK0<=t<27.0: d0[0]=g+0.8*sm((t-SUCK0-0.6)/0.5)
  if t>=27.0: d0[0]=g*(1-0.75*sm((t-27.0)/0.8))
  if t>=28.0: d1=[g+0.7*sm((t-28.0)/0.8)+0.25*vo_env(t)*(t>30),0,0]
  return [d0,d1,d2]
def pix(t):
  if t<CUTD: return None
  wob=np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
  a=HX+np.array([0,0.24,0])
  if t<10.3: return a+np.array([0,0.02*math.sin(t*3),0])
  b=door(0,1.75)+np.array([0,0,0.3]); c=door(1,1.7)+np.array([-0.25,0,0.25])
  if t<11.6: u=sm((t-10.3)/1.3); return a*(1-u)+b*u+np.array([0.3*math.sin(u*math.pi),0.25*math.sin(u*math.pi),0])
  if t<28.2: return b+wob
  u=sm((t-28.2)/1.2); return b*(1-u)+c*u+wob
def amber(t):   # (자리, 어깨 붙임 0~1, 크기)
  if t<9.6: return HX+np.array([0,0.35,0]),1.0,1.0
  if t<10.5: u=(t-9.6)/0.9; return HX+np.array([0,0.35+0.5*math.sin(math.pi*u),0]),1-sm(u),1.0
  return None,0,0
def amberk(t): return 1.0+0.04*math.sin(t*5)
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
PL=place(10)
P['EMBH']={'l':P['D']['l'],'r':side([0.02,-0.5,0.8],[-1,-0.6,-0.2],[0.05,0.15,1],[0,-1,0.15])}   # 손바닥 불을 화로 위로 내밂
P['EMB']={'l':P['D']['l'],'r':side([0.02,-0.4,0.78],[-1,-0.6,-0.2],[0.05,0.25,1],[0,-1,0.15])}
d=aimset(0,'r',door(0,1.2)); P['KOFF']={'l':P['D']['l'],'r':side(list(d*0.9),[-0.6,-1,0.1],list(nv(d+np.array([0,0.1,0]))),[0,-1,0.1])}   # 열쇠를 문 쪽으로 내밂(손바닥 위)
d=aimset(1,'r',door(0,1.3)); P['BPT']={'l':P['D']['l'],'r':side(list(d*0.93+np.array([0.04,0,0])),[-0.3,-1,0.1],list(nv(d+np.array([0,0.1,0]))))}
HANDS.update(EMBH=('relax','open'),EMB=('relax','open'),KOFF=('relax','soft'),BPT=('relax','point'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
# 위층(0~3.4): 세리나 "Why me?" 베스 "Fire girl. Go."
look(0,0,'S',0.01); look(1,0,'S',0.01); look(2,0,HT3,0.01); face(2,0,{'frown':0.6,'wide':0.3},0.01); look(2,0.3,'B',0.25); face(2,0.35,{'annoy':0.6,'brow':0.4},0.25)
face(1,1.3,{'aloof':0.8,'eyeslit':0.3},0.3); EXTRA.append((1.4,2.6,1,'chin')); face(0,0.4,{'brow':0.4},0.3)
# 아래(3.4~): 처음엔 화로·픽시를 봄
for i in range(3): look(i,CUTD,'HE',0.01); face(i,CUTD,{'wide':0.5,'focus':0.3},0.01)
for i in range(3): look(i,5.0,'D0' if i!=2 else 'HE',0.6); face(i,5.05,{'wide':0.6},0.3)   # 목소리 "Light it."
look(2,6.0,'HE',0.3); arm(2,6.3,'EMBH',0.45); face(2,6.35,{'aloof':0.6,'frown':0.3},0.3)   # "Fine."
look(0,6.6,'HE',0.4); look(1,6.6,'HE',0.4); face(2,8.25,{'frown':0.7,'focus':0.3},0.3)   # "It won't take."
look(2,9.0,'B',0.3); look(0,9.4,'AM',0.25); look(1,9.4,'AM',0.25); look(2,9.45,'AM',0.25); face(2,9.6,{'wide':0.9},0.2); arm(2,9.6,'D',0.5)
for i in range(3): look(i,10.5,'HE',0.25); face(i,10.55,{'wide':0.9},0.15)
look(2,10.65,'HE',0.2); face(2,10.75,{'annoy':0.6,'wide':0.4},0.25)   # "Hey! Come back!"
for i,k in ((0,0),(1,0.15),(2,0.3)): look(i,11.0+k,'D2' if i==0 else 'D1' if i==1 else 'D0',0.5); face(i,11.1+k,{'wide':0.7},0.3)
look(0,12.6,'D0',0.6); look(1,12.8,'D0',0.6); look(2,13.0,'D1',0.6); look(0,13.6,'D1',0.6); look(1,13.9,'D2',0.6)
look(0,14.6,'HE',0.3); face(0,14.7,{'frown':0.6,'brow':0.3},0.3)   # 케이 "Costs what?"
look(1,15.0,'HE',0.4); look(2,15.0,'HE',0.4); face(2,15.9,{'frown':0.5},0.3); face(1,16.0,{'frown':0.4},0.3)
for i in range(3): look(i,17.5,'D0',0.4); face(i,17.6,{'wide':0.7},0.25)   # 문이 열림
arm(1,18.3,'BPT',0.45); face(1,18.5,{'focus':0.7,'brow':0.3},0.3); arm(1,20.2,'D',0.55)   # 베스 "That's the way out."
face(1,20.4,{'frown':0.5},0.3); look(0,20.3,'D0',0.3)
arm(0,21.5,'KOFF',0.5); face(0,21.85,{'focus':0.7},0.3); face(0,22.85,{'wide':0.7},0.15); arm(0,23.4,'D',0.55)   # 케이 열쇠, 거절
look(0,23.4,'S',0.4); look(1,23.5,'S',0.4); look(2,23.3,'D0',0.3); face(2,23.6,{'wide':0.7},0.2)   # "Not yours. Hers."
arm(2,24.6,'EMB',0.35); look(2,24.8,'D0',0.2); face(2,25.4,{'wide':0.9,'frown':0.2},0.15); face(2,25.6,{'annoy':0.4,'wide':0.7},0.2)   # 불이 빨려 감 "My fire!"
look(2,26.4,'RH',0.3); arm(2,26.8,'EMB',0.3); face(1,26.6,{'wide':0.8},0.2); look(1,26.5,'S',0.2)   # 베스 "Serina!"
look(0,27.9,'D0',0.3); face(0,28.0,{'frown':0.6},0.3); look(1,28.6,'D1',0.4); look(0,29.0,'D1',0.4)   # 케이 "It took her fire..."
arm(2,28.6,'D',0.6); look(2,30.1,'D1',0.4); face(2,30.2,{'frown':0.6},0.3)
look(2,32.4,'RH',0.4); face(2,32.7,{'annoy':0.7,'eyeslit':0.4},0.3); EXTRA.append((32.8,34.0,2,'shakeslow'))   # "...Then I want a refund."
look(0,32.6,'S',0.4); look(1,32.6,'S',0.4); face(1,33.2,{'aloof':0.5,'brow':0.4},0.3)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0,at=None): q=place(at) if at is not None else PL; return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def fw(i,at): a=math.radians(place(at)[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def lf(i,at): a=math.radians(place(at)[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def toward2(i,j,deg,at):
  d=hd(j,0,at)-hd(i,0,at); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
def tw(i,p,deg,at=10):   # 인물 i에서 점 p 쪽으로(deg 돌림)
  d=np.array(p,float)-hd(i,0,at); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
_h=HT3-hd(2,0,0); _h[1]=0; HD2=_h/np.linalg.norm(_h)
def FC(t0,t1,i,p,deg=0,dist=0.95,dy=-0.04,ty=-0.05,f=38): c=hd(i,dy,10)+tw(i,p,deg)*dist; return (t0,t1,c,hd(i,dy,10)+tw(i,p,deg)*dist*0.94,hd(i,ty,10),hd(i,ty+0.01,10),f,f-1.5)
HE=HX+np.array([0,0.3,0])
CAMS=[
 (0,1.35, hd(2,-0.62,0)+HD2*0.8, hd(2,-0.6,0)+HD2*0.72, hd(2,-0.02,0), hd(2,-0.02,0), 44,42),   # 위층: 세리나 "Why me?"(바닥 문 쪽 아래에서)
 (1.35,CUTD, hd(1,-0.05,0)+toward2(1,2,28,0)*1.1, hd(1,-0.05,0)+toward2(1,2,28,0)*1.05, hd(1,-0.05,0), hd(1,-0.04,0), 36,35),   # 베스 "Fire girl. Go."
 (CUTD,5.0, np.array([0.1,1.95,-1.45]), np.array([0.1,1.9,-1.35]), np.array([0.0,0.9,0.35]), np.array([0.0,0.9,0.35]), 60,57),   # 아래 돌방: 문 쪽 위에서 셋과 계단(흰빛이 잦아듦)
 FC(5.0,6.35,2,HE,deg=0,dist=1.0,dy=-0.35,f=40),   # "Light it." 세리나 얼굴(화로 쪽에서)
 (6.35,8.3, np.array([1.15,1.35,-0.55]), np.array([1.1,1.32,-0.55]), np.array([0.0,0.95,0.05]), np.array([0.0,0.95,0.05]), 54,52),   # 손바닥 불을 화로 위로(옆에서)
 FC(8.3,9.6,2,HE,deg=-15,dist=0.9,dy=-0.35,f=38),
 (9.6,10.7, np.array([-0.7,1.2,-1.05]), np.array([-0.66,1.18,-1.0]), np.array([0.0,0.95,0.0]), np.array([0.0,0.85,-0.1]), 56,54),   # 주황 빛이 어깨에서 화로로(세리나 뒤 왼쪽 위)
 (10.7,12.0, np.array([0.0,2.1,1.55]), np.array([0.0,2.05,1.4]), np.array([0.0,0.95,-1.0]), np.array([0.0,0.95,-1.0]), 64,62),   # 불이 확 붙고 문 셋
 (12.0,14.75, np.array([0.35,2.2,0.55]), np.array([-0.35,2.2,0.5]), door(2,0.95), door(1,0.95), 56,54),   # 문 셋을 훑음
 FC(14.75,15.85,0,HE,deg=12,dist=0.95,dy=-0.3,f=38),   # 케이 "Costs what?"
 (15.85,17.6, np.array([0.0,0.6,-1.25]), np.array([0.0,0.62,-1.15]), np.array([0.0,1.2,0.3]), np.array([0.0,1.2,0.3]), 62,58),   # 화로 너머 아래에서 셋을(불빛)
 (17.6,18.5, np.array([0.45,1.95,1.35]), np.array([0.42,1.9,1.25]), door(0,1.0)*0.7, door(0,1.0)*0.7, 54,51),   # 가운데 문이 열림
 (18.5,20.3, hd(1,-0.1,10)+tw(1,door(0),-35)*1.25, hd(1,-0.1,10)+tw(1,door(0),-35)*1.2, hd(1,-0.2,10)+np.array([-0.15,0,-0.15]), hd(1,-0.2,10)+np.array([-0.15,0,-0.15]), 44,43),   # 베스가 문을 가리킴
 (20.3,21.85, np.array([0.05,1.3,-0.35]), np.array([0.05,1.28,-0.5]), door(0,1.0), door(0,1.0), 52,50),   # "Pay first."
 (21.85,23.2, np.array([-0.85,1.6,0.9]), np.array([-0.82,1.58,0.82]), np.array([-0.3,1.1,-0.9]), np.array([-0.3,1.1,-0.9]), 52,50),   # 케이 열쇠를 내밂, 문이 붉게 거절
 FC(23.2,25.0,2,door(0),deg=0,dist=0.95,dy=-0.2,f=38),   # "Not yours. Hers."
 (25.0,26.65, np.array([0.3,2.25,1.15]), np.array([0.28,2.2,1.08]), np.array([0.0,1.0,-0.75]), np.array([0.0,1.0,-0.8]), 56,54),   # 불이 문으로 빨려 감(옆 넓게)
 FC(26.65,28.0,1,hd(2,0,10),deg=-40,dist=0.8,f=38),   # 베스 "Serina!"
 (28.0,30.15, np.array([0.1,1.75,1.3]), np.array([0.1,1.65,1.1]), np.array([0.35,1.0,-1.4]), np.array([0.5,1.0,-1.4]), 58,54),   # 가운데 문 닫힘, 오른쪽 문 빛
 (30.15,32.8, np.array([0.45,1.3,-0.25]), np.array([0.5,1.28,-0.35]), door(1,1.0), door(1,1.0), 46,44),   # "That was the first door's price."
 FC(32.8,35.0,2,HE,deg=0,dist=0.85,dy=-0.4,f=38),   # 세리나 "...Then I want a refund."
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
    if isinstance(v,str):
      if v=='PX': tgt=pix(t) if pix(t) is not None else HE
      elif v=='AM': a_=amber(t)[0]; tgt=(hd(2,-0.1)-lf(2,t)*0.2) if (a_ is None or amber(t)[1]>0.9) else a_
      elif v=='HE': tgt=HE
      elif v=='RH': tgt=hd(2,-0.55)+fw(2,t)*0.45-lf(2,t)*0.2
      elif v[0]=='D': tgt=door(int(v[1]),1.05)
      else: tgt=pos(NAMES[v])
    else: tgt=v
    cur=cur*(1-x)+np.array(tgt)*x
  h=pos(i); d=cur-h; hz=math.hypot(d[0],d[2]); mx=math.tan(math.radians(38))*max(hz,0.05)
  if d[1]>mx: cur=np.array([cur[0],h[1]+mx,cur[2]])
  return cur
def frame(t):
  t=told(t)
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
  p=pix(t)
  if p is None: px="PIXIE(null,0,[])"
  else:
    tr=[[round(float(x),4) for x in q] for q in (pix(max(CUTD,t-0.035*(j+1))) for j in range(14)) if q is not None]
    px="PIXIE(%s,1,%s)"%(json.dumps([round(float(x),4) for x in p]),json.dumps(tr))
  ap,att,ak=amber(t)
  am="AMBER(%s,%.3f,[],[2,\"upperarm_r\",%.3f])"%(json.dumps([round(float(x),4) for x in ap]),ak,att) if ap is not None else "AMBER(null,0,[])"
  ak2=float(np.clip(np.linalg.norm(cp-(hd(2,-0.1)))/1.6,0.45,1.6))
  em=ember(t)
  if t<CUTD:
    post="WALLZ=-2.27;CAMUP([0,1,0]);ROOM8(0,0);SHOWBULB(1);BULBGLOW(1,1);DARK(1,0.06);FIRE(2,null);GLINT(1,0);%s;window.AMBK=%.2f;%s;AMBERL(0.28);DOOR(1,0.3);DOORCOL(0xff7a20,0);HANDLE(%s,1,1);HBAR(%s,%.4f,1);GAP(0.9,0.55);EYES(0,0,[0.27,1.66]);EMBER(2,null,[0,0,0]);FLAME(2,0);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,1);KBEAM([0,0,0],0,0);HATCH(%s,%.3f,%.3f,1,0.2);TIARA(1,1,%s,15,0,0.35);HOPEN(%s,%.3f,%.3f,1,1.8);DIMFX(1);HEARTH([0,-0.35],0);DOORS8([])"%(
      px,ak2,am,json.dumps([round(float(x),4) for x in HC]),json.dumps([round(float(x),4) for x in HC]),-math.pi*1.5,t,json.dumps(list(HTC)),HTW,HTD,json.dumps(list(TXZ)),json.dumps(list(HTC)),HTW,HTD)
  else:
    dk=0.07+0.06*sm((t-FIRE0)/0.6)
    post="WALLZ=-2.27;CAMUP([0,1,0]);SHOWBULB(0);BULBGLOW(0,0);DARK(%.3f,0.05);ROOM8(1,%.3f);FIRE(2,null);GLINT(1,0);%s;window.AMBK=%.2f;%s;AMBERL(%.3f);DOOR(0,0);DOORCOL(0xff7a20,0);HANDLE([0,0,0],0,0);HBAR([0,0,0],0,0);GAP(0,0);EYES(0,0,[0,0]);EMBER(2,%s,%s);FLAME(2,%.3f);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,1);KBEAM([0,0,0],0,0);HATCH(%s,%.3f,%.3f,0,0);TIARA(1,1,[0,40],15,0,0);HOPEN(%s,%.3f,%.3f,0,0);HEARTH(%s,%.3f);DOORS8(%s)"%(
      dk,white(t),px,ak2,am,0.35 if ap is not None else 0,'null' if em is None else '%.3f'%em,json.dumps([round(float(x),4) for x in door(0,1.0)]),flame(t),t,json.dumps(list(HTC)),HTW,HTD,json.dumps(list(HTC)),HTW,HTD,json.dumps([float(HX[0]),float(HX[2])]),hearth(t),json.dumps([[round(x,3) for x in d] for d in doors(t)]))
  PLX=place(t)
  post+=os.environ.get("POSTX","")   # 시안 점검용(CHECK·손 클로즈업)
  return {"place":PLX,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[tnew(c[0]) for c in CAMS],'lines':[(NS[n],NS[n]+dur(n),n) for n in range(len(L))],'dur':DUR,'flick':FLICK,'KO':KO,'KN':KN},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
