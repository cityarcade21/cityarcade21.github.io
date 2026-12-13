# 7화 "남는 것"(34초, 세로) 프레임 만들기 (2026-12-12 촬영8, ep6.py를 늘림). 대본 README "5~7화 대본"(사용자 승인)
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
START=[0.4,2.5,3.35,4.4,6.4,8.35,9.35,10.85,12.15,14.2,16.6,18.1,20.5,22.4,23.5,25.4,27.25,29.1,31.2]   # 대사 사이 0.2초 안팎, 전구 켜짐·바닥 문 열림만 쉼
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 자리: 6화 끝 그대로 ----------
KZ=-2.0; PLB=[[0.05,KZ,360],[0.74,-1.28,-128],[-0.72,-1.24,128]]
def place(t): return [list(x) for x in PLB]
PL=place(0)
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
DOORC=np.array([0,1.0,WALLZ]); HC=np.array([X1-0.12,1.0,WALLZ+0.03]); INSIDE=np.array([0.0,1.3,WALLZ-0.4])
HTC=(0.0,-0.95); HTW,HTD=0.72,0.52; HT3=np.array([HTC[0],0.0,HTC[1]])
EYEP=[0.27,1.66]
ON=15.75   # 전구 다시 켜짐
def dark(t):
  if t<ON: return 0.0
  if t<16.3: return [0.2,0.0,0.6,0.1,1.0,0.4][min(5,int((t-ON)/0.0917))]
  return 1.0
def vo_env(t):
  for (t0,t1,n) in lines:
    if L[n][0]=='vo' and t0-0.05<=t<t1+0.1: k=int((t-t0)*FPS); e=env[n]; return float(e[min(max(k,0),len(e)-1)])
  return 0.0
FL0,FL1=2.1,16.35   # 세리나 손바닥 불
def flame(t): return 0 if t<FL0 or t>FL1+0.3 else 1.25*sm((t-FL0)/0.3)*(1-sm((t-FL1)/0.3))
# 티아라: 7.0~8.2 머리에서 떠오름 → 9.5~11.3 날아 방 바닥 가운데(전구 아래)에 섬
TXZ=(0.0,-0.05); TR0,TR1,TF0,TF1=7.0,8.2,9.5,11.3
def tiara(t):   # (k, 띄움, 빛)
  if t<TR0: return (-1,0,0)
  lift=0.28*sm((t-TR0)/(TR1-TR0)); k=sm((t-TF0)/(TF1-TF0))
  g=0.6
  if t>=TF1: g=(0.35+0.9*vo_env(t)*(t<16) + (0.5 if 14.2<=t<15.75 else 0))*(1 if t<ON else 0.4)
  return (k, lift*(1-k)+0.25*math.sin(math.pi*k), g)
def tiara_pos(t):
  k,lf,g=tiara(t); h=np.array([PLB[1][0],FACEH[1]+0.17,PLB[1][1]])
  if k<0: return h
  return h*(1-k)+np.array([TXZ[0],0.06,TXZ[1]])*k+np.array([0,lf,0])
def kbeam(t): return (0,0) if t<19.0 else (min(1,(t-19.0)/0.45),1 if t<19.9 else max(0,1-(t-19.9)/0.5))
OP0,OP1=19.4,20.4
def hopen(t):
  k=sm((t-OP0)/(OP1-OP0)); g=(0.3+0.7*sm((t-19.5)/1.0))*k
  g+=0.6*vo_env(t)*(t>28) + 2.5*sm((t-32.2)/1.6)
  return k,g
def hatch(t):
  if t<OP0: return (1,(0.85+0.15*math.sin(t*4))*(0.6 if t<ON else 0.45))
  return (1,max(0.2,0.45-sm((t-OP0)/0.8)))
def pix(t):
  wob=np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
  a=np.array([HTC[0],0.35,HTC[1]])
  if t<24.4: return a+wob
  if t<25.2: u=sm((t-24.4)/0.8); return a*(1-u)+np.array([HTC[0],-0.95,HTC[1]])*u+np.array([0.08*math.sin(u*9),0,0])
  return None
def pixk(p): return 0.0 if p is None else float(np.clip((p[2]-WALLZ)/0.05,0,1))
def amber(t):
  a=math.radians(PLB[2][2]); r=np.array([-math.cos(a),0,math.sin(a)]); return np.array([PLB[2][0],1.56,PLB[2][1]])+r*0.2,1.0
def amberk(t): return 1.0+0.35*vo_env(t)*(t<20)+0.04*math.sin(t*5)
def amberl(t): return (0.28+0.5*vo_env(t)*(t<20))*(1.5 if t<ON else 1.0)
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
up=np.array([0,1.0,0])
P['EMB']={'l':P['D']['l'],'r':side([0.02,-0.4,0.78],[-1,-0.6,-0.2],[0.05,0.25,1],[0,-1,0.15])}      # 세리나 손바닥 위 불(5화)
d=aimset(0,'r',HT3+np.array([0,0.75,0])-left(0)*0.3,scale=0.93)   # 열쇠를 앞·옆 낮게 내밀어(몸 가운데 아래로 내리면 사타구니 앞이 됨)
P['KDOWN']={'l':P['D']['l'],'r':side(list(d),[-0.6,-1,0.1],list(nv(d+np.array([0,0.15,0]))),[0.2,-0.2,-1])}   # 열쇠로 바닥 문을 가리킴(5화)
HANDS.update(EMB=('relax','open'),KDOWN=('relax','grip'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]; UPB=BULB+np.array([0,-0.3,0])
look(0,0,'B',0.01); look(1,0,UPB,0.01); look(2,0,UPB,0.01); face(0,0,{'wide':0.5,'frown':0.3},0.01); face(1,0,{'wide':0.6},0.01); face(2,0,{'frown':0.5,'wide':0.4},0.01)
# 베스 0.4 "Nobody panic." / 6.4 "Then something will." 티아라 / 9.35 "This stays." / 12.15 "I have three more." / 20.5 "Stairs. Of course." / 25.4 "Well, she's brave."
look(1,0.3,'K',0.3); face(1,0.4,{'aloof':0.8},0.3); look(1,2.2,'S',0.3); face(1,2.6,{'brow':0.4},0.3); look(1,4.4,'AM',0.4); face(1,4.6,{'focus':0.6},0.3)
look(1,6.3,'K',0.3); face(1,6.4,{'aloof':0.7,'eyeslit':0.3},0.3); look(1,7.3,'TI',0.4); face(1,7.4,{'focus':0.6},0.3); look(1,9.3,'K',0.3); face(1,9.35,{'aloof':0.9},0.3)
look(1,10.3,'TI',0.4); look(1,12.05,'S',0.3); face(1,12.1,{'aloof':0.8,'eyeslit':0.4},0.3); EXTRA.append((12.15,13.8,1,'chin'))
look(1,14.2,'TI',0.4); face(1,14.3,{'brow':0.5},0.3); look(1,15.8,UPB,0.3); face(1,15.85,{'wide':0.7},0.2); look(1,16.6,'K',0.4); face(1,16.7,{'neutral':1},0.4)
look(1,19.2,HT3,0.4); face(1,19.6,{'wide':0.8},0.2); face(1,20.5,{'aloof':0.6,'brow':0.4},0.3); look(1,21.6,'K',0.3); look(1,22.3,'K',0.3); look(1,24.3,'PX',0.25); face(1,24.4,{'wide':0.7},0.2)
look(1,25.3,HT3,0.3); face(1,25.5,{'aloof':0.6,'brow':0.5},0.3); look(1,26.3,'K',0.3); look(1,29.0,HT3,0.3); face(1,29.2,{'wide':0.8,'frown':0.2},0.2); look(1,31.1,'S',0.3)
# 세리나 2.5 "Better?" 손바닥 불 / 10.85 "You love that thing." / 18.1 "Try the middle." / 23.5 "Not me." / 31.2 "...Fire girl?"
arm(2,1.75,'EMB',0.4); look(2,1.9,'K',0.3); face(2,2.2,{'focus':0.6},0.3); look(2,4.4,'AM',0.4); face(2,4.5,{'frown':0.4},0.3); look(2,6.5,'B',0.3); look(2,7.3,'TI',0.4)
look(2,10.75,'B',0.3); face(2,10.85,{'aloof':0.6,'brow':0.4},0.3); look(2,12.4,'TI',0.4); face(2,14.3,{'focus':0.6},0.3); look(2,15.8,UPB,0.3); face(2,15.85,{'wide':0.6},0.2)
arm(2,16.25,'D',0.6); look(2,16.7,'K',0.4); face(2,16.8,{'neutral':1},0.4); look(2,18.0,HT3,0.3); face(2,18.1,{'focus':0.7},0.3); face(2,19.6,{'wide':0.7},0.2)
look(2,21.0,'B',0.3); look(2,22.4,'K',0.3); look(2,23.4,'B',0.25); face(2,23.5,{'annoy':0.6,'eyeslit':0.3},0.25); EXTRA.append((23.5,24.4,2,'shakeslow'))
look(2,24.35,'PX',0.25); face(2,24.4,{'wide':0.6},0.2); look(2,26.0,'K',0.3); look(2,29.0,HT3,0.3); face(2,29.2,{'wide':0.9},0.2); face(2,31.1,{'frown':0.6,'wide':0.5,'brow':0.3},0.3)
# 케이 3.35 "Much better." / 8.35 "Your tiara?" / 16.6 "Okay. The key." 열쇠로 바닥 / 22.4 "Who goes first?" / 27.25 "Fine. After her."
look(0,2.2,'S',0.3); face(0,2.4,{'neutral':1},0.3); face(0,3.3,{'aloof':0.4},0.3); look(0,4.4,'AM',0.4); face(0,4.5,{'frown':0.5},0.3); look(0,6.5,'B',0.3); look(0,7.4,'TI',0.4)
face(0,8.3,{'wide':0.7,'brow':0.5},0.25); look(0,9.6,'TI',0.4); look(0,12.2,'B',0.3); face(0,12.3,{'brow':0.6},0.3); look(0,14.3,'TI',0.4); face(0,14.4,{'focus':0.5},0.3)
look(0,15.8,UPB,0.3); face(0,15.85,{'wide':0.6},0.2); look(0,16.5,HT3,0.35); face(0,16.6,{'focus':0.8},0.3); arm(0,17.0,'KDOWN',0.55); face(0,19.5,{'wide':0.7},0.2); arm(0,20.6,'D',0.6)
look(0,21.0,HT3,0.3); look(0,22.3,'S',0.3); face(0,22.4,{'brow':0.5},0.3); look(0,23.4,'S',0.3); look(0,24.35,'PX',0.25); face(0,24.4,{'wide':0.6},0.2)
look(0,25.5,'B',0.3); look(0,27.15,'S',0.3); face(0,27.25,{'aloof':0.5,'frown':0.2},0.3); EXTRA.append((27.3,28.4,0,'chin')); look(0,29.0,HT3,0.3); face(0,29.2,{'wide':0.8},0.2); look(0,31.2,'S',0.4)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0,at=None): q=place(at) if at is not None else PL; return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def fw(i,at): a=math.radians(place(at)[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def lf(i,at): a=math.radians(place(at)[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def toward2(i,j,deg,at):
  d=hd(j,0,at)-hd(i,0,at); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
SH=hd(2,-0.1,0)-lf(2,0)*0.17   # 세리나 오른쪽 어깨 근처

SH=hd(2,-0.1,0)-lf(2,0)*0.17
def shcam(k,d0,d1,f0,f1): c=SH+fw(2,0)*0.75-lf(2,0)*0.45+np.array([0,0.08,0]); g=SH*0.55+hd(2,-0.02,0)*0.45; return (c+(g-c)*d0, c+(g-c)*d1, g, g, f0, f1)
WIDE=(np.array([0.05,2.05,0.95]),np.array([0.05,2.0,0.75]),np.array([0.0,0.95,-1.45]),np.array([0.0,0.95,-1.45]),56,54)
_h=HT3-hd(2,0,0); _h[1]=0; HD2=_h/np.linalg.norm(_h)
def KC(t0,t1,j=2,deg=24,dist=1.0,dy=-0.05,ty=-0.06,f=36): return (t0,t1, hd(0,dy,0)+toward2(0,j,deg,0)*dist, hd(0,dy,0)+toward2(0,j,deg,0)*dist*0.95, hd(0,ty,0), hd(0,ty,0), f,f-1)
def BC(t0,t1,dist=1.2,dy=-0.05,ty=-0.05,f=34): return (t0,t1, hd(1,dy,0)+toward2(1,2,28,0)*dist, hd(1,dy,0)+toward2(1,2,28,0)*dist*0.96, hd(1,ty,0), hd(1,ty+0.01,0), f,f-1)
CAMS=[
 (0,2.5)+WIDE,   # 어둠
 (2.5,3.35, np.array([0.3,1.95,-1.05]), np.array([0.27,1.92,-1.07]), np.array([-0.5,1.35,-1.42]), np.array([-0.5,1.35,-1.42]), 46,44),   # 세리나 손바닥 불(오른앞 위에서)
 KC(3.35,4.4),
 (4.4,6.4)+shcam(0,0,0.2,42,37),   # 주황 빛 "Something must stay."
 BC(6.4,8.35,dist=1.6,dy=0.0,ty=0.1,f=44),   # 베스 + 떠오르는 티아라
 KC(8.35,9.35,j=1,deg=-24),
 (9.35,12.15, np.array([0.6,2.1,1.3]), np.array([0.55,2.05,1.2]), np.array([0.0,0.55,-0.55]), np.array([0.0,0.5,-0.5]), 60,58),   # 높이 넓게: 티아라가 날아 바닥에
 BC(12.15,14.2),
 (14.2,16.6, np.array([0.3,0.32,0.75]), np.array([0.27,0.3,0.62]), np.array([0.0,0.13,-0.05]), np.array([0.0,0.14,-0.05]), 42,40),   # 바닥의 티아라, 전구 켜짐
 (16.6,18.1, np.array([0.35,2.15,-0.3]), np.array([0.33,2.12,-0.38]), np.array([0.0,0.8,-1.7]), np.array([0.0,0.8,-1.7]), 44,42),   # 케이 열쇠: 옆에서(앞에서 찍으면 팔이 줄어 사타구니 앞에 내린 것처럼 보임)
 (18.1,20.5, np.array([0.3,2.25,0.6]), np.array([0.28,2.2,0.5]), np.array([0.0,0.3,-1.2]), np.array([0.0,0.3,-1.2]), 56,54),   # 위에서: 열쇠 빛 → 바닥 문 열림
 BC(20.5,22.4,dist=1.0,dy=-0.45,ty=-0.05,f=38),   # 아래를 보는 얼굴은 낮은 데서
 KC(22.4,23.5),
 (23.5,24.4, hd(2,-0.05,0)+toward2(2,1,-28,0)*1.2, hd(2,-0.05,0)+toward2(2,1,-28,0)*1.15, hd(2,-0.06,0), hd(2,-0.05,0), 38,37),
 (24.4,25.4, np.array([0.25,1.35,-0.25]), np.array([0.24,1.3,-0.3]), np.array([0.0,-0.6,-0.95]), np.array([0.0,-0.6,-0.95]), 50,48),   # 픽시가 아래로
 BC(25.4,27.25,dist=1.0,dy=-0.45,ty=-0.05,f=38),
 KC(27.25,29.1),
 (29.1,31.2, np.array([0.35,1.1,-0.3]), np.array([0.3,1.0,-0.42]), np.array([0.0,-0.8,-0.95]), np.array([0.0,-0.8,-0.95]), 50,48),   # 아래에서 목소리
 (31.2,34, hd(2,-0.62,0)+HD2*0.8, hd(2,-0.6,0)+HD2*0.68, hd(2,-0.02,0), hd(2,-0.02,0), 44,40),   # 바닥 문 쪽 아래에서 올려다봄   # 세리나 "...Fire girl?"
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
    tgt=((pix(t) if pix(t) is not None else INSIDE) if v=='PX' else (amber(t)[0] if amber(t)[0] is not None else INSIDE) if v=='AM' else tiara_pos(t) if v=='TI' else HT3 if v=='HT' else pos(NAMES[v])) if isinstance(v,str) else v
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
  ap,att=amber(t); ak=amberk(t); dk=dark(t); tk,tlift,tgw=tiara(t); hk,hgl=hopen(t); bu,bk=kbeam(t)
  am="AMBER(%s,%.3f,[],[2,\"upperarm_r\",1])"%(json.dumps([round(float(x),4) for x in ap]),ak)
  hp,hg=hatch(t)
  post="WALLZ=-2.27;CAMUP([0,1,0]);SHOWBULB(1);BULB(%.3f);BULBGLOW(1,%d);DARK(%.3f,0.06);FIRE(2,null);GLINT(1,0);%s;window.AMBK=%.2f;%s;AMBERL(%.3f);DOOR(1,0.3);DOORCOL(0xff7a20,0);HANDLE(%s,1,1);HBAR(%s,%.4f,1);GAP(0.9,%.2f);EYES(0,0,%s);EMBER(2,null,[0,0,0]);FLAME(2,%.3f);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,1);KBEAM(%s,%.3f,%.3f);HATCH(%s,%.3f,%.3f,%.4f,%.3f);TIARA(1,%.4f,%s,15,%.4f,%.3f);HOPEN(%s,%.3f,%.3f,%.4f,%.3f);DIMFX(%.3f)"%(
    dk,1 if dk>0.5 else 0,dk,px,float(np.clip(np.linalg.norm(cp-ap)/1.6,0.45,1.6)),am,amberl(t),json.dumps([round(float(x),4) for x in HC]),json.dumps([round(float(x),4) for x in HC]),-math.pi*1.5,0.55*(0.3+0.7*dk),json.dumps(EYEP),flame(t),t,
    json.dumps([HTC[0],0.0,HTC[1]]),bu,bk,json.dumps(list(HTC)),HTW,HTD,hp,hg,tk,json.dumps(list(TXZ)),tlift,tgw,json.dumps(list(HTC)),HTW,HTD,hk,hgl,0.12+0.88*dk)
  PLX=place(t)
  post+=os.environ.get("POSTX","")   # 시안 점검용(CHECK·손 클로즈업)
  return {"place":PLX,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
