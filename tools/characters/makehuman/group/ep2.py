# 2화 "문"(34초, 세로) 프레임 만들기 (2026-12-12 촬영4). 대본은 클로드가 1화에 이어 지음(README "2화")
# python3 ep2.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 팔 자세 도구는 anim6.py에서 가져온다
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=34.0
# 세우기: [x, z, 바라보는 각(도, 0이면 +z)]. 세리나는 벽(z -2.3)을 봄, 케이·베스는 서로 비스듬히
PL=[[-0.62,0.32,112],[0.62,0.32,-112],[0.0,-0.58,180]]   # 2화: 케이·베스가 벽 쪽으로 조금 더 돌아섬
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27; BULB=np.array([0,2.27,0])
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
# ---------- 픽시 길(빛 알갱이) ----------
DOORC=np.array([0,1.0,WALLZ]); HOVER=np.array([0.12,1.86,-1.45])
def pix(t):
  if t<0.8: return None
  if t<3.0: u=sm((t-0.8)/2.2); a=u*4.5; r=0.25*u; return np.array([r*math.sin(a),2.22-0.3*u,-0.25*u+r*math.cos(a)*0.5])
  if t<6.2: a=(t-3.0)*1.9; return np.array([0.55*math.sin(a),1.92+0.06*math.sin(a*2.3),-0.2+0.45*math.cos(a)])
  p6=np.array([0.55*math.sin(3.2*1.9),1.92+0.06*math.sin(3.2*1.9*2.3),-0.2+0.45*math.cos(3.2*1.9)])
  if t<8.0: u=sm((t-6.2)/1.8); return p6*(1-u)+HOVER*u+np.array([0,0.1*math.sin(u*math.pi),0])
  if t<14.0: return HOVER+np.array([0.03*math.sin(t*3.1),0.04*math.sin(t*2.3),0.02*math.sin(t*1.7)])
  st=np.array([X0,0.05,WALLZ+0.03])
  if t<15.2: u=sm((t-14.0)/1.2); h=HOVER+np.array([0.03*math.sin(14*3.1),0.04*math.sin(14*2.3),0]); return h*(1-u)+st*u+np.array([0.25*math.sin(u*math.pi),0.3*math.sin(u*math.pi),0])
  if t<16.4: return st+np.array([0,0.02*math.sin(t*6),0])
  if t<19.6: return door_pt((t-16.4)/3.2)
  top=np.array([0,Y1+0.1,WALLZ+0.05])
  if t<20.6: u=sm(t-19.6); return door_pt(1.0)*(1-u)+top*u
  return top+np.array([0.04*math.sin(t*1.3),0.03*math.sin(t*2.1),0])
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
def door_pt(f):
  L=[Y1-Y0,X1-X0,Y1-Y0]; d=f*sum(L)
  if d<=L[0]: return np.array([X0,Y0+d,WALLZ+0.03])
  d-=L[0]
  if d<=L[1]: return np.array([X0+d,Y1,WALLZ+0.03])
  d-=L[1]; return np.array([X1,Y1-d,WALLZ+0.03])
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
# 새 자세: 픽시 가리키기(케이 8초), 한 팔로 겨누기(세리나), 손바닥 들어 멈춤(베스, 세리나 쪽), 문 가리키기(케이)
d=aimset(0,'l',HOVER); P['POINTPX']={'l':side(list(d),[0.3,-1,0.1],list(d)),'r':P['D']['r']}   # 대상 쪽(왼)팔로 가리킴: 팔이 가슴을 가로지르지 않게
d=aimset(2,'r',HOVER,scale=0.9); up=np.array([0,1.0,0]); P['AIM']={'l':P['D']['l'],'r':side(list(d),[-1,-0.6,-0.2],list(up+0.15*d),list(0.15*up-d))}   # 불 A 손 모양을 한 손으로(손바닥이 목표, 손가락 위)
P['STOP']={'l':P['D']['l'],'r':side([-0.12,0.02,0.85],[-0.6,-1,0],[0,0.85,0.4],[0.2,0.35,-1])}   # 멈춤 A(사용자 선택)
d=aimset(0,'l',DOORC+np.array([0,0.3,0])); P['POINTD']={'l':side(list(d),[0.3,-1,0.1],list(d)),'r':P['HIP']['r']}
HANDS.update(POINTPX=('point','relax'),AIM=('relax','open'),STOP=('relax','open'),POINTD=('point','relax'))
# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=34.0
# 세우기: [x, z, 바라보는 각(도, 0이면 +z)]. 세리나는 벽(z -2.3)을 봄, 케이·베스는 서로 비스듬히
PL=[[-0.62,0.32,112],[0.62,0.32,-112],[0.0,-0.58,180]]   # 2화: 케이·베스가 벽 쪽으로 조금 더 돌아섬
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27; BULB=np.array([0,2.27,0])
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
# 새 자세: 불(두 팔 앞으로, 손바닥이 벽), 가리키기(베스 얼굴 쪽)
P['FIRE']=both(side([0.04,0.06,0.97],[1,-0.6,-0.2],[0,1,0.15],[0,0.15,-1]))   # 불 A(2026-12-12 손동작개선1 사용자 선택): hu는 손등 쪽이라 뒤(-z)를 넣어야 손바닥이 앞
d=local(0,pos(1)-pos(0,1.42)); d=d/np.linalg.norm(d)
P['POINTB']={'l':P['D']['l'],'r':side(list(d*0.93+np.array([0.04,0,0])),[-0.3,-1,0.1],list(d))}
HANDS.update(FIRE=('open','open'),POINTB=('relax','point'))
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=[7.0,10.6,13.5,20.6,24.8,28.6]
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
# 모두: 0초 전구를 올려다본 채(1화 끝) → 빛을 눈으로 쫓음(PX) → 15초부터 벽·문
for i in range(3): look(i,0,BULB,0.01); face(i,0,{'wide':1},0.01); look(i,1.2,'PX',0.6); face(i,7.0 if i else 6.0,{'neutral':1},0.8)
# 케이: 6.4 검지로 픽시 → 9.8 내림 / 15 문 쪽 / 20.4 허리 한 손 + 문 가리킴, 눈썹 올림 / 24.6 세리나 봄 / 31 문
face(0,6.3,{'focus':0.7},0.4); arm(0,6.5,'POINTPX',0.45); arm(0,9.9,'D',0.6)
look(0,14.3,'PX',0.3); face(0,16.4,{'brow':0.5},0.5); arm(0,20.3,'POINTD',0.5); face(0,20.4,{'brow':0.7,'focus':0.2},0.4); arm(0,23.6,'HIP',0.6)
look(0,24.6,'S',0.5); look(0,28.4,'B',0.5); look(0,31.0,'PX',0.6); face(0,31.0,{'wide':0.7},0.6)
# 세리나: 10.3 한 팔로 겨눔, 눈 가늘게 → 13.9 팔 내림 / 문 / 24.4 팔짱, 눈만 날카롭게 / 31 문
face(2,10.2,{'focus':1,'eyeslit':1},0.3); arm(2,10.3,'AIM',0.4); arm(2,14.0,'D',0.8); face(2,14.2,{'focus':0.4},0.5)
arm(2,24.3,'D',0.55); face(2,24.4,{'glare':1},0.4); look(2,25.8,'K',0.5); look(2,27.4,'PX',0.6); face(2,31.0,{'focus':0.5,'brow':0.4},0.6)
# 베스: 13.3 손바닥 들어 세리나를 멈춤(세리나를 봄) → 15.6 내림 / 문 / 28.4 한쪽 어깨 으쓱, 무심 / 31 문
look(1,13.1,'S',0.3); face(1,13.2,{'frown':0.6,'brow':0.3},0.3); arm(1,13.3,'STOP',0.35); arm(1,15.8,'D',0.7); look(1,15.2,'PX',0.4)
face(1,18.0,{'aloof':0.5},0.6); look(1,28.2,'K',0.4); face(1,28.3,{'aloof':1},0.4); EXTRA.append((28.9,30.3,1,'shrug1')); EXTRA.append((28.3,31.0,1,'chin')); look(1,31.0,'PX',0.6)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0): return pos(i)+np.array([0,dy,0])
def toward(i,tgt,deg):
  d=tgt-pos(i); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
def side45(i,deg,r): a=math.radians(deg); return fwd(i)*math.cos(a)+left(i)*math.sin(a)
KP2=hd(0,0.05); KD2=HOVER-KP2; KD2[1]=0; KD2=KD2/np.linalg.norm(KD2); KP2P=np.array([-KD2[2],0,KD2[0]])
CAMS=[
 (0,3,   np.array([0.3,1.95,0.55]), np.array([0.32,1.9,0.6]), BULB+np.array([0,-0.08,0]), np.array([0.05,2.0,-0.12]), 26,34),
 (3,6,   np.array([0.12,1.42,-1.95]), np.array([0.1,1.43,-1.9]), np.array([0,1.75,0.0]), np.array([0,1.72,0.0]), 58,56),
 (6,10,  KP2+KD2*1.3+KP2P*1.5+np.array([0,0.1,0]), KP2+KD2*1.25+KP2P*1.43+np.array([0,0.1,0]), KP2+KD2*0.3+np.array([0,-0.28,0]), KP2+KD2*0.3+np.array([0,-0.28,0]), 43,41),   # 케이 왼쪽 옆에서: 얼굴·가리키는 팔(2026-12-12 촬영5 사용자 선택 B)
 (10,13, np.array([1.45,1.6,-0.85]), np.array([1.4,1.6,-0.87]), np.array([0.08,1.66,-0.98]), np.array([0.08,1.66,-0.98]), 56,54),
 (13,16, hd(1,-0.05)+toward(1,pos(2),-28)*1.45, hd(1,-0.05)+toward(1,pos(2),-28)*1.4, hd(1,-0.16)+fwd(1)*0.2, hd(1,-0.14)+fwd(1)*0.2, 44,44),
 (16,20, np.array([0.5,1.1,-0.55]), np.array([0.46,1.08,-0.65]), DOORC+np.array([0,0.08,0]), DOORC+np.array([0,0.08,0]), 66,64),
 (20,24, hd(0,0.0)+toward(0,DOORC,40)*1.6, hd(0,0.0)+toward(0,DOORC,40)*1.45, hd(0,-0.12)+toward(0,DOORC,0)*0.3, hd(0,-0.06)+toward(0,DOORC,0)*0.3, 50,46),
 (24,28, np.array([-0.62,1.52,-1.62]), np.array([-0.58,1.53,-1.58]), hd(2,-0.3), hd(2,-0.27), 42,40),
 (28,31, hd(1,0.0)+side45(1,45,0)*1.1, hd(1,0.01)+side45(1,45,0)*1.05, hd(1,0.06), hd(1,0.07), 26,25),
 (31,34, np.array([0.32,1.95,2.15]), np.array([0.3,1.9,1.95]), np.array([0,1.05,-1.2]), np.array([0,1.02,-1.2]), 60,58),
]
UPS={}
exec(os.environ.get("CAMX",""))   # 시안용 카메라 바꿔 보기(예: CAMS[3]=(...))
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
  k=cut(t); c=CAMS[k]; u=min(1,(t-c[0])/(c[1]-c[0])); x=sm(u) if k in (0,6) else u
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
    tgt=(pix(max(t,0.81)) if v=='PX' else pos(NAMES[v])) if isinstance(v,str) else v
    cur=cur*(1-x)+np.array(tgt)*x
  h=pos(i); d=cur-h; hz=math.hypot(d[0],d[2]); mx=math.tan(math.radians(38))*max(hz,0.05)
  if d[1]>mx: cur=np.array([cur[0],h[1]+mx,cur[2]])
  return cur
def frame(t):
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
      if kind=='shrug1':
        k=math.sin(math.pi*min(1,u*1.25))**2
        arms['r']=dict(arms['r']); arms['r']['cl']=arms['r']['cl']+16*k; arms['r']['t']=arms['r']['t']+np.array([0,0.06*k,0]); tilt-=3*k; lean=[0,0,-2*k]
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[k,round(v,3)] for k,v in f.items() if v>0.01 and k in ('neutral','smile','smug','surprise','angry','sad','focus','surp2','brow','annoy','aloof','frown','blink','glare','wide','eyeslit')]+[['talk',round(min(mo,1),3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":6 if i==2 else 0,"kneeR":6 if i==0 else 0})
  p=pix(t); k=cut(t)
  if p is None: px="PIXIE(null,0,[])"
  else:
    tr=[[round(float(x),4) for x in pix(max(0.8,t-0.035*(j+1)))] for j in range(14) if t-0.035*(j+1)>0.8]
    pk=min(1,(t-0.8)/0.4); px="PIXIE(%s,%.3f,%s)"%(json.dumps([round(float(x),4) for x in p]),pk,json.dumps(tr))
  dp=0 if t<16.4 else min(1,(t-16.4)/3.2); dg=0.0 if t<19.6 else (0.3+0.1*math.sin(t*2.2) if t<31 else 0.3+0.7*sm((t-31)/2.2))
  post="CAMUP([0,1,0]);SHOWBULB(1);BULB(1.0);BULBGLOW(1,1);FIRE(2,null);GLINT(1,0);%s;DOOR(%.4f,%.3f)"%(px,dp,dg)
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
