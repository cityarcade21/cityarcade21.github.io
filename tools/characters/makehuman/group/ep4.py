# 4화 "노크"(34초, 세로, 빠른 전개·대사 바로바로) 프레임 만들기 (2026-12-12 촬영6). 대본은 클로드가 3화에 이어 지음, 사용자 승인(README "4화 노크")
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
WHO={'kay':0,'bess':1,'se':2}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=[0.9,1.95,3.6,4.7,7.0,8.4,9.6,11.0,13.25,14.4,20.2,21.5,23.4,24.5,27.0,29.0,32.6]   # 대사 사이 0.2초 안팎
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 효과 시간표 ----------
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
DOORC=np.array([0,1.0,WALLZ]); HC=np.array([X1-0.12,1.0,WALLZ+0.03]); HR=0.065
INSIDE=np.array([X1-0.3,1.2,WALLZ-0.3]); OUT=np.array([0.1,1.75,-1.3])
KN=(0.3,0.75,1.25)
def seam(t): return 0 if t>=16.6 else 0.35+0.65*sum(math.exp(-((t-b)/0.1)**2) for b in KN)
FIRE0=4.8
def fire(t): return None if t<FIRE0 or t>FIRE0+2.2 else t-FIRE0
def doorcol(t):   # 0 흰빛 → 5.4 불을 먹어 붉게 타오름 → 6.8 식음 → 8.2 주황(원함)
  if t<5.4: return 0,0
  if t<6.0: return 1,sm((t-5.4)/0.3)
  if t<7.0: return 1,1-sm((t-6.0)/1.0)
  if t<16.6: return 2,sm((t-8.2)/0.6)
  return 2,1-sm((t-16.6)/0.8)
def dglow(t):
  if t<5.4: return 0.3
  if t<7.0: return 0.3+0.9*math.exp(-((t-5.9)/0.5)**2)
  if t<16.6: return 0.3+0.25*sm((t-8.2)/0.6)*(0.7+0.3*math.sin(t*5))
  return 0.3+0.9*math.exp(-((t-16.8)/0.4)**2)
def hglow(t): return 0 if t<8.2 else (sm((t-8.2)/0.6) if t<16.6 else 1)
def hbar(t): return -math.pi/2-math.pi*sm((t-16.2)/0.5)
def gapw(t): return 0 if t<16.6 else 0.9*sm((t-16.6)/1.0)
def glint(t): return 0 if t<14.4 else (sm((t-14.4)/0.5) if t<16.6 else max(0,1-(t-16.6)/0.6))
def beam(t): return (0,0) if t<15.2 or t>16.9 else (min(1,(t-15.2)/0.9),1 if t<16.4 else 1-(t-16.4)/0.5)
# 픽시: 17.3 틈에서 튀어나옴 → 빙글 → 케이·베스 사이 위에서 떠 있음
def pix(t):
  if t<17.3: return None
  P0=INSIDE; P1=np.array([0.2,1.3,WALLZ+0.2])
  if t<17.7: u=sm((t-17.3)/0.4); return P0*(1-u)+P1*u
  if t<18.8: u=sm((t-17.7)/1.1); a=u*2*math.pi; return P1*(1-u)+OUT*u+np.array([0.3*math.sin(a),0.2*math.sin(a*2),0.2*math.cos(a)-0.2])*math.sin(math.pi*u)
  return OUT+np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
def pixk(p): return 0.0 if p is None else float(np.clip((p[2]-WALLZ)/0.05,0,1))
SEC=np.array([0.0,1.35,-0.58])   # 세리나 둘레
def amber(t):   # (위치, 붙기 섞기)
  if t<18.2: return None,0
  A1=np.array([0.3,1.15,WALLZ+0.25])
  if t<18.6: u=sm((t-18.2)/0.4); return INSIDE*(1-u)+A1*u,0
  if t<19.8: u=sm((t-18.6)/1.2); return A1*(1-u)+np.array([0.35,1.5,-1.4])*u+np.array([0,0.15*math.sin(u*math.pi),0]),0
  if t<23.0: return np.array([0.35,1.5,-1.4])+np.array([0.04*math.sin(t*3),0.04*math.sin(t*2.3),0.03*math.sin(t*1.7)]),0
  ORB=lambda t: SEC+np.array([0.38*math.cos((t-23.4)*3.2+0.3),0.12*math.sin((t-23.0)*4.1),0.38*math.sin((t-23.4)*3.2+0.3)])
  if t<23.4: u=sm((t-23.0)/0.4); a=np.array([0.35,1.5,-1.4]); return a*(1-u)+ORB(23.4)*u,0
  if t<26.0: return ORB(t),0
  return ORB(26.0),sm((t-26.0)/0.8)
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
P['FIRE']=both(side([0.04,0.06,0.97],[1,-0.6,-0.2],[0,1,0.15],[0,0.15,-1]))   # 1화 불 A
d=aimset(1,'r',pos(0)); P['POINTK']={'l':P['D']['l'],'r':side(list(d*0.93+np.array([0.04,0,0])),[-0.3,-1,0.1],list(nv(d+np.array([0,0.1,0]))))}
SEA=235.0; PL[2][2]=SEA; d=aimset(2,'r',pos(0)); P['SPOINTK']={'l':P['D']['l'],'r':side(list(d*0.93+np.array([0.04,0,0])),[-0.3,-1,0.1],list(nv(d+np.array([0,0.1,0]))))}; PL[2][2]=180
HANDS.update(FIRE=('open','open'),POINTK=('relax','point'),SPOINTK=('relax','point'))
def place(t): p=[list(x) for x in PL]; p[2][2]=180+(SEA-180)*sm((t-30.6)/0.6); return p
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
for i in range(3): look(i,0,HC,0.01); face(i,0,{'focus':0.4},0.01)
# 케이: 0.9 "She's knocking." / 8.4 "It wants more." 문 / 13.2 베스 "Like what?" / 17.3 픽시 / 20.2 "She brought a friend." 주황 빛 / 29 "So. Who's going in?" 둘을 봄 / 32 가리킴 받고 "Oh, come on."
look(0,1.9,'B',0.3); look(0,3.5,'S',0.3); look(0,5.2,DOORC,0.3); face(0,5.5,{'wide':0.7},0.2); face(0,7.0,{'focus':0.4},0.4); look(0,7.0,'S',0.3)
look(0,8.3,HC,0.3); face(0,8.4,{'brow':0.7},0.3); look(0,11.0,'B',0.3); face(0,13.2,{'brow':0.9},0.3); look(0,15.2,HC,0.3); face(0,16.7,{'wide':0.9},0.2)
look(0,17.3,'PX',0.3); look(0,19.9,'AM',0.3); face(0,20.2,{'brow':0.6},0.3); look(0,23.2,'S',0.3); face(0,23.4,{'focus':0.4},0.4)
look(0,29.0,'S',0.3); look(0,30.0,'B',0.3); face(0,29.0,{'brow':0.5},0.3); look(0,31.9,'S',0.25); face(0,32.0,{'wide':0.8},0.2); look(0,32.5,'B',0.3); face(0,32.6,{'annoy':0.8},0.3)
# 베스: 1.95 "So knock back." 케이 / 4.7 "Not again!" 세리나 / 11.0 "Then give it something else." / 14.4 "Something pretty." 티아라 반짝 → 빛줄기 / 24.5 "It likes you." / 32 케이를 가리킴
look(1,1.9,'K',0.3); face(1,2.0,{'aloof':0.6},0.3); look(1,4.6,'S',0.3); face(1,4.7,{'frown':0.7,'brow':0.3},0.2); look(1,5.4,DOORC,0.3); face(1,7.0,{'aloof':0.5},0.4)
look(1,10.9,'S',0.3); face(1,11.0,{'focus':0.5},0.3); look(1,13.3,'K',0.3); face(1,14.3,{'aloof':0.8},0.3); look(1,14.6,HC,0.4)
look(1,17.3,'PX',0.3); look(1,19.9,'AM',0.3); look(1,24.4,'S',0.3); face(1,24.5,{'aloof':0.8},0.3); EXTRA.append((24.6,26.4,1,'chin'))
look(1,29.3,'K',0.3); look(1,30.4,'S',0.3); look(1,31.7,'K',0.25); arm(1,31.85,'POINTK',0.35); face(1,32.0,{'aloof':0.6},0.3)
# 세리나: 3.6 "Stand back." 두 손바닥 → 4.8 불 → 6.6 내림 / 7.0 "It ate my fire." / 9.6 "Of course it does." / 21.5 "Great. Two of them." / 23.4 "Get it off me." 굳음 / 27 "Fine. One minute." / 30.6 돌아섬 / 31.85 케이를 가리킴
look(2,3.4,DOORC,0.3); face(2,3.5,{'focus':1,'eyeslit':1},0.3); arm(2,3.7,'FIRE',0.45); arm(2,6.7,'D',0.7); face(2,6.9,{'frown':0.6,'eyeslit':0.4},0.3)
face(2,9.6,{'aloof':0.8},0.3); look(2,9.5,'K',0.3); look(2,11.0,'B',0.3); look(2,13.4,HC,0.3)
look(2,17.3,'PX',0.3); look(2,19.9,'AM',0.3); face(2,21.5,{'aloof':0.7,'frown':0.3},0.3); face(2,23.3,{'wide':0.8,'frown':0.3},0.2); look(2,23.4,'AM',0.15)
look(2,26.4,pos(2)+np.array([0.3,-0.15,0.05]),0.4); face(2,26.9,{'aloof':0.6,'frown':0.2},0.4); look(2,29.0,'K',0.3); look(2,30.2,'B',0.3); look(2,31.4,'K',0.3)
arm(2,31.85,'SPOINTK',0.35); face(2,32.0,{'aloof':0.8},0.3)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0): return pos(i)+np.array([0,dy,0])
def toward(i,tgt,deg):
  d=tgt-pos(i); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
WIDE0=(np.array([0.32,1.9,1.95]),np.array([0.0,1.1,-1.3]))
CAMS=[
 (0,1.9,    np.array([1.1,1.45,-0.1]), np.array([1.05,1.45,-0.25]), np.array([0.1,1.0,-2.2]), np.array([0.1,1.0,-2.2]), 54,52),   # 닫힌 문, 안에서 톡톡(틈새 빛)
 (1.9,3.5,  hd(1,-0.05)+toward(1,pos(0),-28)*1.2, hd(1,-0.05)+toward(1,pos(0),-28)*1.15, hd(1,-0.05), hd(1,-0.04), 34,33),   # 베스
 (3.5,6.8,  np.array([1.0,1.55,0.15]), np.array([0.95,1.55,0.05]), np.array([0.05,1.25,-1.4]), np.array([0.08,1.2,-1.5]), 60,58),   # 세리나 불길 → 문
 (6.8,8.3,  np.array([-0.62,1.52,-1.62]), np.array([-0.58,1.53,-1.58]), hd(2,-0.05), hd(2,-0.04), 32,31),   # 세리나 "It ate my fire."
 (8.3,11.0, np.array([-1.3,1.7,1.0]), np.array([-1.25,1.68,0.9]), np.array([0.0,1.2,-1.6]), np.array([0.0,1.2,-1.65]), 56,54),   # 케이 왼쪽 뒤에서: 케이와 주황 문
 (11.0,14.2, hd(1,-0.05)+toward(1,pos(2),-28)*1.3, hd(1,-0.05)+toward(1,pos(2),-28)*1.25, hd(1,-0.08), hd(1,-0.07), 38,37),   # 베스
 (14.2,16.6, np.array([1.2,1.7,0.95]), np.array([1.15,1.7,0.85]), np.array([0.3,1.35,-1.8]), np.array([0.32,1.3,-1.95]), 58,56),   # 베스 티아라 → 손잡이 빛줄기
 (16.6,19.6, WIDE0[0], WIDE0[0]+np.array([0,-0.05,-0.2]), WIDE0[1], WIDE0[1]+np.array([0,0.15,0]), 58,56),   # 문 활짝, 픽시·주황 빛
 (19.6,23.0, hd(0,-0.05)+fwd(0)*1.0+left(0)*0.45, hd(0,-0.05)+fwd(0)*0.95+left(0)*0.43, hd(0,-0.05)+left(0)*0.15, hd(0,-0.04)+left(0)*0.15, 40,38),   # 케이
 (23.0,26.8, np.array([-0.75,1.55,-1.75]), np.array([-0.7,1.55,-1.7]), hd(2,-0.15), hd(2,-0.15), 48,46),   # 세리나 둘레를 도는 주황 빛
 (26.8,29.0, np.array([0.75,1.55,-1.35]), np.array([0.72,1.55,-1.32]), np.array([0.08,1.45,-0.6]), np.array([0.08,1.45,-0.6]), 38,37),   # 세리나 오른쪽 앞: 얼굴과 오른쪽 어깨 위 주황 빛   # 어깨 위 주황 빛, "Fine. One minute."
 (29.0,31.8, np.array([-0.9,1.7,-1.9]), np.array([-0.88,1.7,-1.85]), np.array([0.0,1.3,-0.2]), np.array([0.0,1.3,-0.2]), 60,58),   # 문 쪽에서 셋
 (31.8,34,  np.array([1.1,1.85,0.9]), np.array([1.05,1.83,0.85]), np.array([-0.4,1.2,-0.1]), np.array([-0.4,1.2,-0.12]), 58,56),   # 케이 앞: 두 사람이 가리킴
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
  a=0.006+(0.03*math.exp(-(t-31.45)*6) if t>=31.45 else 0)   # 문이 쾅: 화면 흔들림
  return cp+sh(t,a),tg+sh(t+5,a*0.3),fov,UPS.get(k,[0,1,0])
NAMES={'K':0,'B':1,'S':2}
def look_at(i,t):
  cur=pos(0 if i!=0 else 1)
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    tgt=((pix(t) if pix(t) is not None else INSIDE) if v=='PX' else (amber(t)[0] if amber(t)[0] is not None else INSIDE) if v=='AM' else pos(NAMES[v])) if isinstance(v,str) else v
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
  ci,cm=doorcol(t); col='0xff4a10' if ci==1 else '0xff7a20'; hc=json.dumps([round(float(x),4) for x in HC]); f=fire(t); bu,bk=beam(t)
  post="WALLZ=-2.27;FIREEND=1.6;SMOKEEND=1.85;CAMUP([0,1,0]);SHOWBULB(1);BULB(1.0);BULBGLOW(1,1);FIRE(2,%s);GLINT(1,%.3f);%s;%s;DOOR(1,%.3f);DOORCOL(%s,%.3f);HANDLE(%s,1,%.3f);HBAR(%s,%.4f,1);GAP(%.4f,1);EYES(0,0,[0,0,0]);EMBER(2,null,[0,0,0]);SEAM(%.3f);BEAM(1,%s,%.3f,%.3f)"%(
    'null' if f is None else '%.4f'%f,glint(t),px,am,dglow(t),col,cm,hc,0.3+0.7*hglow(t),hc,hbar(t),gapw(t),seam(t),hc,bu,bk)
  PLX=place(t)
  post+=os.environ.get("POSTX","")   # 시안 점검용(CHECK·손 클로즈업)
  return {"place":PLX,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
