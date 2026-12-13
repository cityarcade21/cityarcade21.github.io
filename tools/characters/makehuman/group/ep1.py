# 1화 "불길"(약 27초, 세로) 프레임 만들기 (2026-12-12 촬영4). 대본은 사용자가 준 1화 상세 대본(README "1화")
# python3 ep1.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 팔 자세 도구는 anim6.py에서 가져온다
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]; DUR=27.0
# 세우기: [x, z, 바라보는 각(도, 0이면 +z)]. 세리나는 벽(z -2.3)을 봄, 케이·베스는 서로 비스듬히
PL=[[-0.62,0.32,62],[0.62,0.32,-62],[0.0,-0.58,180]]
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27; BULB=np.array([0,2.27,0])
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
# 새 자세: 불(두 팔 앞으로, 손바닥이 벽), 가리키기(베스 얼굴 쪽)
P['FIRE']=both(side([0.04,0.06,0.97],[1,-0.6,-0.2],[0,1,0.15],[0,0.15,-1]))   # 불 A(2026-12-12 손동작개선1 사용자 선택): hu는 손등 쪽이라 뒤(-z)를 넣어야 손바닥이 앞
d=local(0,pos(1)-pos(0,1.42)); d=d/np.linalg.norm(d)
P['POINTB']={'l':P['D']['l'],'r':side(list(d*0.93+np.array([0.04,0,0])),[-0.3,-1,0.1],list(d))}
P['FIRELO']=both(side([0.18,-0.55,0.62],[0.6,-1,0],[0.05,-0.45,1],[0.25,1,0.1]))
HANDS.update(FIRE=('open','open'),FIRELO=('soft','soft'),POINTB=('relax','point'))
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=[0.2,6.35,11.35,14.35,16.45,18.9]
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
WALLPT=np.array([0,1.5,WALLZ])
# 세리나: 불(0~2.3초 내뿜음) → 팔 뻗은 채 → 18.3부터 천천히 내림 → 25.1 전구
ARM[2]=[(0,'FIRE',0.01)]; arm(2,16.4,'FIRELO',0.7); arm(2,17.1,'D',0.8)   # 팔 내림(베스 컷 동안 끝냄, 아래에서 올려 찍는 18초 컷에서 팔이 만세처럼 보여서): 앞아래로 한 번 거쳐서(바로 섞으면 팔꿈치가 벌어지고 손이 처짐)
face(2,0,{'focus':1,'eyeslit':1},0.01); face(2,4.3,{'focus':0.25,'brow':0.35},0.5); face(2,18.0,{'glare':1},0.6); face(2,25.15,{'wide':1},0.25)
look(2,0,WALLPT,0.01); look(2,25.0,np.array([0,3.2,-0.75]),0.45)
# 케이: 처음엔 불을 봄 → 6초 허리에 손·고개 한 번 젓기, 짜증 → 14.2 베스를 가리킴, 찌푸림 → 25.1 전구
look(0,0,WALLPT,0.01); look(0,6.0,pos(0)+fwd(0)*2+np.array([0,0.02,0]),0.5); look(0,11.0,'B',0.5); look(0,25.0,BULB,0.45)
arm(0,5.9,'HIP',0.6); EXTRA.append((8.6,9.6,0,'shake1')); face(0,6.0,{'annoy':1},0.6)
face(0,13.9,{'frown':1},0.3); arm(0,14.15,'POINTB',0.35); arm(0,16.6,'HIP',0.7); face(0,16.6,{'annoy':0.6},0.6); face(0,25.15,{'wide':1},0.25)
# 베스: 벽 → 케이 → 11초 턱 들고 무심, 한쪽 어깨 으쓱 → 15.6 팔짱 → 16.5 눈 감았다 뜨며 고개 천천히 젓기 → 25.1 전구
look(1,0,WALLPT,0.01); look(1,6.0,'K',0.6); look(1,11.0,pos(1)+fwd(1)*2+np.array([0,0.35,0]),0.6); look(1,14.1,'K',0.4); look(1,16.4,pos(1)+fwd(1)*2+np.array([0,0.15,0]),0.5); look(1,18.6,'S',0.6); look(1,25.0,BULB,0.45)
face(1,11.0,{'aloof':1},0.5); EXTRA.append((11.0,14.3,1,'chin')); EXTRA.append((12.4,13.7,1,'shrug1'))
arm(1,15.4,'D',0.55); face(1,16.3,{'aloof':0.8},0.3); EXTRA.append((16.5,18.1,1,'shakeslow')); face(1,16.55,{'blink':1},0.18); face(1,17.15,{'aloof':0.9,'focus':0.2},0.25); face(1,25.15,{'wide':1},0.25)
# 케이는 세리나 말할 때 세리나를 봄
look(0,18.7,'S',0.5)
# 전구: 4~6초 두 번, 23~25초 빠르게 세 번
FLICK=[(4.75,4.92),(5.3,5.5),(23.35,23.45),(23.7,23.8),(24.05,24.15)]
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝, up)
def hd(i,dy=0): return pos(i)+np.array([0,dy,0])
sr_=-left(2)   # 세리나 오른쪽
kr=-left(0)
CAMS=[
 (0,2,   hd(2,-0.08)-fwd(2)*0.85+sr_*0.62, hd(2,-0.08)-fwd(2)*0.78+sr_*0.58, np.array([0,1.28,WALLZ]), np.array([0,1.36,WALLZ]), 52,48),
 (2,4,   np.array([0.95,1.45,-1.05]), np.array([0.9,1.46,-1.12]), np.array([0.0,1.5,WALLZ]), np.array([0.0,1.5,WALLZ]), 50,48),
 (4,6,   np.array([0.16,1.55,-1.95]), np.array([0.15,1.55,-1.9]), hd(2,0.07), hd(2,0.07), 33,32),
 (6,11,  hd(0,-0.2)+fwd(0)*2.3+left(0)*0.12, hd(0,-0.05)+fwd(0)*1.25+left(0)*0.06, hd(0,-0.12), hd(0,0.07), 34,20),
 (11,14, hd(1,0.0)+(fwd(1)*math.cos(math.radians(45))+left(1)*math.sin(math.radians(45)))*1.1, hd(1,0.01)+(fwd(1)*math.cos(math.radians(45))+left(1)*math.sin(math.radians(45)))*1.05, hd(1,0.06), hd(1,0.07), 26,25),
 (14,16, hd(0,-0.12)+np.array([-0.4,0,0.78]), hd(0,-0.12)+np.array([-0.39,0,0.76]), hd(1,-0.1)+np.array([-0.3,0,0.1]), hd(1,-0.08)+np.array([-0.3,0,0.1]), 40,39),
 (16,18, hd(1,0.0)+fwd(1)*1.05, hd(1,0.0)+fwd(1)*1.03, hd(1,0.06), hd(1,0.06), 24,24),
 (18,23, hd(2,-0.75)+fwd(2)*1.35+left(2)*0.25, hd(2,-0.7)+fwd(2)*1.22+left(2)*0.22, hd(2,-0.12), hd(2,-0.08), 46,42),   # 허리 높이에서 올려 찍기(2026-12-12 촬영5 사용자 선택 B, 예전 무릎 높이는 가슴이 각져 보임)
 (23,25, np.array([0.32,2.02,0.42]), np.array([0.3,2.04,0.4]), BULB, BULB, 24,22),
 (25,27, np.array([0.0,2.58,-0.08]), np.array([0.0,2.58,-0.08]), np.array([0.0,0.6,-0.08]), np.array([0.0,0.6,-0.08]), 80,78),
]
UPS={9:[1,0,0]}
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
  k=cut(t); c=CAMS[k]; u=min(1,(t-c[0])/(c[1]-c[0])); x=sm(u) if k==3 else u
  cp=c[2]*(1-x)+c[3]*x; tg=c[4]*(1-x)+c[5]*x; fov=c[6]+(c[7]-c[6])*x
  sh=lambda s,amp: amp*np.array([math.sin(s*1.3+0.4)+0.5*math.sin(s*2.9),0.6*math.sin(s*1.7+1.1),math.sin(s*1.1+2.0)])
  a=0.004 if k in (6,9) else 0.008
  return cp+sh(t,a),tg+sh(t+5,a*0.3),fov,UPS.get(k,[0,1,0])
NAMES={'K':0,'B':1,'S':2}
def look_at(i,t):
  cur=pos(0 if i!=0 else 1)
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    tgt=pos(NAMES[v]) if isinstance(v,str) else v
    cur=cur*(1-x)+np.array(tgt)*x
  return cur
def frame(t):
  cp,tg,fov,up=camera_at(t); poses=[]; post=[]
  for i in range(3):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    lean=[0,0,0]; yaw=0; pit=1.2*math.sin(t*2*math.pi*0.35+i*2); tilt=0
    if t>=25.15: pit=0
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
  fl=1.0
  for a,b in FLICK:
    if a<=t<b: fl=0.18
  fire=t if t<4.0 else None
  gl=0.0
  if 11.6<=t<14: s=t-11.6; gl=max(0,math.sin(math.pi*min(1,s/0.7)))*(1 if s<0.7 else 0)+max(0,math.sin(math.pi*min(1,max(0,s-1.5)/0.5)))*0.6*(1 if 1.5<s<2.0 else 0)
  k=cut(t)
  post="WALLZ=-2.27;FIREEND=2.6;SMOKEEND=3.6;BULBGLOW(%.2f,%d);CAMUP(%s);SHOWBULB(%d);BULB(%.2f);FIRE(2,%s);GLINT(1,%.3f)"%(fl,0 if k==9 else 1,json.dumps(up),0 if k==9 else 1,fl,'null' if fire is None else '%.4f'%fire,gl)
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
