# 3화 "손잡이"(32초, 세로) 프레임 만들기 (2026-12-12 촬영5). 대본은 클로드가 2화에 이어 지음(README "3화")
# python3 ep3.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 팔 자세 도구는 anim6.py에서 가져온다
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=32.0
# 세우기: [x, z, 바라보는 각(도, 0이면 +z)]. 세리나는 벽(z -2.3)을 봄, 케이·베스는 서로 비스듬히
PL=[[-0.62,0.32,112],[0.62,0.32,-112],[0.0,-0.58,180]]   # 2화와 같은 자리
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27; BULB=np.array([0,2.27,0])
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
# ---------- 픽시 길(빛 알갱이): 문 위 → 손잡이 그리기 → 손잡이 앞 → 서 있는 생수병 둘레 → 병뚜껑에 앉음 ----------
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
DOORC=np.array([0,1.0,WALLZ]); TOP=np.array([0,Y1+0.1,WALLZ+0.05]); HC=np.array([X1-0.12,1.0,WALLZ+0.03]); HR=0.065
BOT=np.array([1.6,0.0,-1.2]); CAP=BOT+np.array([0,0.285,0])   # room_concrete.js의 서 있는 병
def hring(f): a=2*math.pi*f; return HC+np.array([HR*math.cos(a),HR*math.sin(a),0])
HOV=HC+np.array([0.09,0.1,0.14])
def bcirc(t): a=(t-18.6)*2.6+1.2; return BOT+np.array([0.2*math.cos(a),0.34+0.05*math.sin(t*3.1),0.2*math.sin(a)])
def pix(t):
  if t<7.0: return TOP+np.array([0.05*math.sin(t*1.3),0.03*math.sin(t*2.1),0])
  if t<7.6: u=sm((t-7.0)/0.6); a=TOP+np.array([0.05*math.sin(7*1.3),0.03*math.sin(7*2.1),0]); return a*(1-u)+hring(0)*u+np.array([0.12*math.sin(u*math.pi),0,0.1*math.sin(u*math.pi)])
  if t<9.4: return hring((t-7.6)/1.8)
  if t<10.0: u=sm((t-9.4)/0.6); return hring(1)*(1-u)+HOV*u
  if t<17.0: return HOV+np.array([0.02*math.sin(t*3.1),0.03*math.sin(t*2.3),0.02*math.sin(t*1.7)])
  h=HOV+np.array([0.02*math.sin(17*3.1),0.03*math.sin(17*2.3),0.02*math.sin(17*1.7)])
  if t<18.6: u=sm((t-17.0)/1.6); return h*(1-u)+bcirc(18.6)*u+np.array([0,0.35*math.sin(u*math.pi),0])
  if t<28.5: return bcirc(t)
  if t<29.3: u=sm((t-28.5)/0.8); return bcirc(28.5)*(1-u)+CAP*u
  return CAP+np.array([0,0.008*math.sin(t*2.5),0])
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
# 자세: 손잡이 겨누기(세리나, 2화 AIM과 같은 손 모양), 멈춤 A(베스), 병 가리키기(케이, 대상 쪽 왼팔)
d=aimset(2,'r',HC,scale=0.9); up=np.array([0,1.0,0]); P['AIM']={'l':P['D']['l'],'r':side(list(d),[-1,-0.6,-0.2],list(0.55*up+float(os.environ.get('AIMK',0.6))*d),list(0.3*up-d))}   # 손잡이가 낮아 손끝을 목표 쪽으로 눕힘(손목 88°→작게)
P['STOP']={'l':P['D']['l'],'r':side([-0.12,0.02,0.85],[-0.6,-1,0],[0,0.85,0.4],[0.2,0.35,-1])}
d=aimset(0,'l',BOT+np.array([0,0.3,0])); P['POINTBOT']={'l':side(list(d),[0.3,-1,0.1],list(d)),'r':P['D']['r']}
HANDS.update(AIM=('relax','open'),STOP=('relax','open'),POINTBOT=('point','relax'))
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=[3.7,10.5,13.6,21.5,24.9,29.1]
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
# 모두: 0초 문 위 픽시(2화 끝) → 픽시를 눈으로 쫓음
for i in range(3): look(i,0,'PX',0.01); face(i,0,{'focus':0.3},0.01)
# 케이: 3.4 문(손잡이 자리) 보며 말함, 눈썹 → 7 픽시 / 21.2 병 가리킴(왼팔), 눈썹 올림 → 24.2 내림 / 24.8 베스 봄 / 29.2 픽시
look(0,3.3,DOORC+np.array([0.3,0.1,0]),0.4); face(0,3.4,{'brow':0.5,'focus':0.3},0.4); look(0,7.0,'PX',0.4); face(0,8.0,{'neutral':1},0.6)
arm(0,21.1,'POINTBOT',0.45); face(0,21.3,{'brow':0.9,'wide':0.3},0.3); arm(0,24.2,'D',0.6); face(0,24.4,{'neutral':1},0.5); look(0,24.8,'B',0.4); look(0,29.4,'PX',0.5)
# 세리나: 10.3 손잡이 겨눔, 눈 가늘게 → 13.9 팔 내림 / 픽시 / 25.6 베스를 봄 → 28.7 시선 피함, 짧게 "Fine." / 30.2 픽시
face(2,10.2,{'focus':1,'eyeslit':1},0.3); arm(2,10.3,'AIM',0.4); arm(2,14.0,'D',0.8); face(2,14.2,{'focus':0.4},0.5)
look(2,25.6,'B',0.4); face(2,25.8,{'frown':0.5},0.4); look(2,28.15,pos(2)+left(2)*1.4+fwd(2)*0.6+np.array([0,-0.35,0]),0.35); face(2,28.3,{'aloof':0.7,'frown':0.3},0.35); look(2,30.2,'PX',0.6)
# 베스: 13.3 손바닥 들어 세리나를 멈춤 → 15.4 픽시 → 16 내림 / 24.5 세리나를 흘끗, 무심 / 29.4 픽시
look(1,13.1,'S',0.3); face(1,13.2,{'frown':0.5,'brow':0.3},0.3); arm(1,13.3,'STOP',0.35); look(1,15.4,'PX',0.4); arm(1,16.0,'D',0.7); face(1,16.2,{'neutral':1},0.5)
look(1,24.5,'S',0.35); face(1,24.6,{'aloof':1},0.4); EXTRA.append((24.6,26.6,1,'chin')); look(1,29.4,'PX',0.5); face(1,29.4,{'aloof':0.4},0.5)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0): return pos(i)+np.array([0,dy,0])
def toward(i,tgt,deg):
  d=tgt-pos(i); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
def side45(i,deg,r): a=math.radians(deg); return fwd(i)*math.cos(a)+left(i)*math.sin(a)
KB=hd(0,0.05); KBD=BOT-KB; KBD[1]=0; KBD=KBD/np.linalg.norm(KBD); KBP=np.array([-KBD[2],0,KBD[0]])
CAMS=[
 (0,3,   np.array([0.32,1.9,1.95]), np.array([0.3,1.88,1.75]), np.array([0,1.1,-1.2]), np.array([0,1.12,-1.25]), 58,56),
 (3,7,   hd(0,0.0)+toward(0,DOORC,40)*1.6, hd(0,0.0)+toward(0,DOORC,40)*1.45, hd(0,-0.12)+toward(0,DOORC,0)*0.3, hd(0,-0.06)+toward(0,DOORC,0)*0.3, 50,46),
 (7,10,  np.array([1.1,1.35,-0.4]), np.array([1.06,1.33,-0.5]), HC+np.array([-0.3,0.0,0]), HC+np.array([-0.28,0.0,0]), 44,42),   # 세리나 오른쪽 뒤에서 문 오른쪽 반·손잡이·픽시
 (10,13, np.array([1.45,1.6,-0.85]), np.array([1.4,1.6,-0.87]), np.array([0.12,1.5,-1.05]), np.array([0.12,1.5,-1.05]), 56,54),
 (13,17, hd(1,-0.05)+toward(1,pos(2),-28)*1.45, hd(1,-0.05)+toward(1,pos(2),-28)*1.4, hd(1,-0.16)+fwd(1)*0.2, hd(1,-0.14)+fwd(1)*0.2, 44,44),
 (17,21, BOT+np.array([-0.9,0.75,0.9]), BOT+np.array([-0.8,0.65,0.8]), BOT+np.array([0,0.3,0]), BOT+np.array([0,0.28,0]), 48,46),
 (21,24.5, KB+KBD*0.4-KBP*1.3+np.array([0,0.02,0]), KB+KBD*0.38-KBP*1.24+np.array([0,0.02,0]), KB+KBD*0.22+np.array([0,-0.25,0]), KB+KBD*0.22+np.array([0,-0.25,0]), 46,44),   # 케이 왼쪽(벽 쪽) 옆: 얼굴과 병 가리키는 팔(세리나는 화면 밖)
 (24.5,28.5, hd(1,0.0)+toward(1,pos(2),-30)*1.15, hd(1,0.0)+toward(1,pos(2),-30)*1.1, hd(1,0.03), hd(1,0.04), 28,27),   # 베스: 세리나 쪽에서(흘끗 보는 얼굴)
 (28.5,30.3, np.array([-0.62,1.52,-1.62]), np.array([-0.58,1.53,-1.58]), hd(2,-0.1), hd(2,-0.08), 30,28),
 (30.3,32, np.array([0.0,2.1,2.4]), np.array([0.02,2.05,2.3]), np.array([0.5,0.6,-1.3]), np.array([0.5,0.6,-1.3]), 62,60),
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
    tgt=(pix(t) if v=='PX' else pos(NAMES[v])) if isinstance(v,str) else v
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
    tr=[[round(float(x),4) for x in pix(max(0.0,t-0.035*(j+1)))] for j in range(14) if t-0.035*(j+1)>0]
    pk=1.0; px="PIXIE(%s,%.3f,%s)"%(json.dumps([round(float(x),4) for x in p]),pk,json.dumps(tr))
  dg=0.3+0.1*math.sin(t*2.2) if t<29.3 else 0.3+0.7*sm((t-29.3)/1.6); hp=0 if t<7.6 else min(1,(t-7.6)/1.8)
  post="CAMUP([0,1,0]);SHOWBULB(1);BULB(1.0);BULBGLOW(1,1);FIRE(2,null);GLINT(1,0);%s;DOOR(1,%.3f);HANDLE(%s,%.4f,%.3f)"%(px,dg,json.dumps([round(float(x),4) for x in HC]),hp,dg)
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
