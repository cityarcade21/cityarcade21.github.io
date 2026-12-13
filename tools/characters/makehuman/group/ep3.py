# 3화 "틈"(34초, 세로, 빠른 전개) 프레임 만들기 (2026-12-12 촬영6). 대본은 클로드가 2화에 이어 지음, 사용자 승인(README "3화 틈")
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
# ---------- 픽시 길: 문 위 → 손잡이를 단숨에 그림 → 손잡이 옆 → 불씨 피해 위로 → 문틈 안으로 사라짐 ----------
X0,X1,Y0,Y1=-0.45,0.45,0.02,1.98
DOORC=np.array([0,1.0,WALLZ]); TOP=np.array([0,Y1+0.1,WALLZ+0.05]); HC=np.array([X1-0.12,1.0,WALLZ+0.03]); HR=0.065
GW=0.2; GAPC=np.array([X1-GW/2,1.25,WALLZ]); EYEP=np.array([X1-0.09,1.45,WALLZ]); INSIDE=np.array([X1-0.08,1.2,WALLZ-0.3])
def hring(f): a=2*math.pi*f; return HC+np.array([HR*math.cos(a),HR*math.sin(a),0])
HOV=HC+np.array([0.09,0.1,0.14]); HOV2=HC+np.array([0.16,0.34,0.18])
def wob(c,t): return c+np.array([0.02*math.sin(t*3.1),0.03*math.sin(t*2.3),0.02*math.sin(t*1.7)])
def pix(t):
  if t<0.4: return TOP+np.array([0.05*math.sin(t*1.3),0,0])
  if t<0.7: u=sm((t-0.4)/0.3); return TOP*(1-u)+hring(0)*u
  if t<1.6: return hring((t-0.7)/0.9)
  if t<2.0: u=sm((t-1.6)/0.4); return hring(1)*(1-u)+wob(HOV,2.0)*u
  if t<6.4: return wob(HOV,t)
  if t<6.8: u=sm((t-6.4)/0.4); return wob(HOV,6.4)*(1-u)+wob(HOV2,6.8)*u
  if t<25.0: return wob(HOV2,t)
  GF=np.array([X1-0.08,1.2,WALLZ+0.07])
  if t<25.9: u=sm((t-25.0)/0.9); a=wob(HOV2,25.0); return a*(1-u)+GF*u+np.array([0,0.12*math.sin(u*math.pi),0])
  if t<26.4: u=sm((t-25.9)/0.5); return GF*(1-u)+INSIDE*u   # 틈 앞에서 멈칫 → 안으로
  return None
def pixk(p): return 0.0 if p is None else float(np.clip((p[2]-WALLZ)/0.05,0,1))
def gapw(t):
  if t<8.3: return 0.0
  if t<9.3: return 0.035*sm((t-8.3)/1.0)
  if t<13.3: return 0.035
  if t<14.6: return 0.035+(GW-0.035)*sm((t-13.3)/1.3)
  if t<31.35: return GW
  return GW*max(0,1-(t-31.35)/0.18)
def gapb(t): return 0.55 if t<13.3 else 0.55+0.45*sm((t-13.3)/1.3)
def eyes(t):
  if t<19.5 or t>=31.4: return 0,0
  k=sm((t-19.5)/0.5); cl=0
  for b in (19.9,21.5,29.4):
    if b<=t<b+0.18: cl=math.sin(math.pi*(t-b)/0.18)
  return k,cl
def hbar(t): return -math.pi/2*sm((t-7.7)/0.45)
def ember(t): return None if t<6.7 or t>8.0 else ((t-6.7)/0.7 if t<7.4 else 1+(t-7.4))
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
up=np.array([0,1.0,0])
d=aimset(2,'r',HC,scale=0.9); P['AIM']={'l':P['D']['l'],'r':side(list(d),[-1,-0.6,-0.2],list(0.55*up+float(os.environ.get('AIMK',0.6))*d),list(0.3*up-d))}
d=aimset(2,'r',GAPC,scale=0.9); P['AIMG']={'l':P['D']['l'],'r':side(list(d),[-1,-0.6,-0.2],list(0.55*up+float(os.environ.get('AIMK',0.6))*d),list(0.3*up-d))}
P['STOP']={'l':P['D']['l'],'r':side([-0.12,0.02,0.85],[-0.6,-1,0],[0,0.85,0.4],[0.2,0.35,-1])}
d=aimset(0,'l',GAPC+np.array([0,0.3,0])); P['POINTG']={'l':side(list(d),[0.3,-1,0.1],list(nv(d+np.array([0,0.12,0])))),'r':P['D']['r']}   # 틈보다 조금 높이, 손끝 살짝 위(처지지 않게)
HANDS.update(AIM=('relax','open'),AIMG=('relax','open'),STOP=('relax','open'),POINTG=('point','relax'))
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=[1.0,2.6,4.5,5.3,6.45,8.3,9.2,10.25,12.1,13.9,16.1,17.8,20.0,21.4,22.2,23.6,25.5,28.2,29.35,32.9]   # 대사 사이 0.2초 남짓(바로바로 받아치기, 사용자 요청)
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
for i in range(3): look(i,0,'PX',0.01); face(i,0,{'focus':0.3},0.01)
# 케이: 2.6 "Handle. Done." → 3.9 세리나를 보며 "Who's opening it?" → 5.6 손잡이 / 13.4 틈 눈 크게 / 16.2 틈 가리킴 / 20.6 놀람 / 25 픽시 / 28.4 틈 가리킴 "Then we follow." / 31.5 쾅
look(0,2.6,HC,0.3); face(0,2.6,{'focus':0.5},0.3); look(0,3.8,'S',0.3); face(0,3.9,{'brow':0.7},0.3); look(0,5.6,HC,0.35); face(0,6.0,{'focus':0.5},0.4)
look(0,13.3,GAPC,0.4); face(0,13.4,{'wide':0.6},0.3); arm(0,16.1,'POINTG',0.4); face(0,16.3,{'brow':0.6,'focus':0.4},0.3); arm(0,18.9,'D',0.6)
face(0,19.9,{'wide':0.9},0.15); face(0,22.0,{'focus':0.5},0.5); look(0,25.0,'PX',0.3); look(0,26.4,GAPC,0.3)
look(0,28.2,GAPC,0.3); face(0,28.3,{'focus':0.9,'frown':0.3},0.3); arm(0,28.4,'POINTG',0.4); arm(0,30.6,'D',0.6); face(0,31.5,{'wide':1},0.1)
# 세리나: 5.1 "Me." 눈 가늘게 → 5.3 손잡이 겨눔, 6.0 불씨 → 7.9 내림 / 22.2 틈 겨눔 "Something blinked." → 24.9 내림 / 28.6 케이를 봄 / 31.5 쾅
look(2,4.9,HC,0.3); face(2,5.0,{'focus':1,'eyeslit':1},0.3); arm(2,5.25,'AIM',0.4); arm(2,8.2,'D',0.7); face(2,8.3,{'focus':0.5},0.5); face(2,9.2,{'aloof':0.7},0.3); face(2,12.1,{'aloof':0.8,'frown':0.2},0.3)
look(2,13.3,GAPC,0.4); face(2,19.9,{'wide':0.7},0.15); face(2,21.0,{'glare':1},0.3); arm(2,22.1,'AIMG',0.4); arm(2,24.9,'D',0.7)
look(2,25.0,'PX',0.3); look(2,26.4,GAPC,0.3); look(2,28.7,'K',0.35); face(2,28.8,{'frown':0.5},0.4); look(2,31.3,GAPC,0.2); face(2,31.5,{'wide':1},0.1)
# 베스: 10.0 세리나를 봄 → 10.2 멈춤 손 "Doucement, Serina!" → 12.4 내림 / 13.3 틈 / 25 픽시를 쫓음 → 26.1 "Elle y va. Sans nous." 눈썹 / 28.7 케이 / 31.5 쾅
look(1,9.9,'S',0.3); face(1,10.0,{'frown':0.6,'brow':0.4},0.3); arm(1,10.15,'STOP',0.35); arm(1,12.4,'D',0.7); face(1,12.6,{'focus':0.4},0.5)
look(1,13.3,GAPC,0.4); face(1,19.9,{'wide':0.7},0.15); face(1,21.2,{'focus':0.5},0.4); look(1,25.0,'PX',0.3); look(1,26.4,GAPC,0.3); face(1,26.1,{'brow':0.8,'frown':0.3},0.3)
look(1,28.7,'K',0.35); face(1,28.8,{'aloof':0.6},0.4); look(1,31.3,GAPC,0.2); face(1,31.5,{'wide':1},0.1)
# 카메라: (시작, 끝, 카메라 시작, 끝, 목표 시작, 끝, 화각 시작, 끝)
def hd(i,dy=0): return pos(i)+np.array([0,dy,0])
def toward(i,tgt,deg):
  d=tgt-pos(i); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
KB=hd(0,0.05); KBD=GAPC-KB; KBD[1]=0; KBD=KBD/np.linalg.norm(KBD); KBP=np.array([-KBD[2],0,KBD[0]])
WIDE0=(np.array([0.32,1.9,1.95]),np.array([0.0,1.1,-1.3]))
CAMS=[
 (0,2.5,   WIDE0[0], WIDE0[0]+np.array([0,-0.05,-0.25]), WIDE0[1], WIDE0[1]+np.array([0.1,0,0]), 56,52),
 (2.5,5,   hd(0,0.0)+toward(0,DOORC,40)*1.6, hd(0,0.0)+toward(0,DOORC,40)*1.5, hd(0,-0.12)+toward(0,DOORC,0)*0.3, hd(0,-0.08)+toward(0,DOORC,0)*0.3, 50,47),
 (5,7.5,   np.array([1.0,1.55,0.15]), np.array([0.95,1.55,0.05]), np.array([0.1,1.25,-1.4]), np.array([0.15,1.2,-1.5]), 58,56),   # 세리나 오른쪽 뒤: 겨눈 팔·불씨·손잡이
 (7.5,10,  HC+np.array([0.45,0.25,1.3]), HC+np.array([0.42,0.22,1.2]), HC+np.array([-0.25,0.05,0]), HC+np.array([-0.22,0.05,0]), 42,40),
 (10,13,   hd(1,-0.05)+toward(1,pos(2),-28)*1.45, hd(1,-0.05)+toward(1,pos(2),-28)*1.4, hd(1,-0.16)+fwd(1)*0.2, hd(1,-0.14)+fwd(1)*0.2, 44,44),
 (13,16,   np.array([-1.5,0.8,-0.9]), np.array([-1.45,0.82,-1.0]), np.array([0.15,0.55,-1.4]), np.array([0.15,0.58,-1.45]), 62,60),   # 왼쪽 낮게: 틈·바닥 빛·발
 (16,19,   hd(0,0.0)+fwd(0)*1.25-left(0)*0.3, hd(0,0.0)+fwd(0)*1.2-left(0)*0.28, hd(0,-0.2)+left(0)*0.4, hd(0,-0.2)+left(0)*0.4, 54,52),   # 케이 앞(베스 쪽)에서: 얼굴과 틈 쪽으로 뻗은 팔
 (19,22,   GAPC+np.array([0.3,0.2,1.0]), GAPC+np.array([0.26,0.2,0.85]), EYEP+np.array([-0.05,-0.1,0]), EYEP+np.array([-0.04,-0.08,0]), 40,36),
 (22,25,   np.array([-0.62,1.52,-1.62]), np.array([-0.58,1.53,-1.58]), hd(2,-0.15)+np.array([-0.15,0,-0.3]), hd(2,-0.12)+np.array([-0.15,0,-0.3]), 50,48),
 (25,28,   np.array([1.2,1.7,0.95]), np.array([1.15,1.68,0.85]), np.array([0.35,1.25,-2.1]), np.array([0.37,1.25,-2.15]), 58,56),   # 베스 어깨 너머: 틈으로 들어가는 픽시
 (28,31,   hd(0,-0.05)+fwd(0)*1.0+left(0)*0.45, hd(0,-0.05)+fwd(0)*0.95+left(0)*0.43, hd(0,-0.1)+left(0)*0.15, hd(0,-0.08)+left(0)*0.15, 36,34),   # 케이 앞에서: 얼굴과 틈 쪽 팔
 (31,32.8, np.array([1.1,1.45,-0.1]), np.array([1.05,1.45,-0.25]), np.array([0.1,1.0,-2.2]), np.array([0.1,1.0,-2.2]), 54,52),   # 문 가까이: 틈이 쾅 닫힘
 (32.8,34, np.array([0.75,1.8,1.9]), np.array([0.73,1.78,1.8]), np.array([0.25,1.0,-1.6]), np.array([0.25,1.0,-1.6]), 54,52),   # 뒤 오른쪽: 세리나에 안 가리고 새는 빛이 보이게   # 뒤에서 넓게: 갇힌 픽시 빛이 틈새로 깜빡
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
    tgt=((pix(t) if pix(t) is not None else INSIDE) if v=='PX' else pos(NAMES[v])) if isinstance(v,str) else v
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
    tr=[[round(float(x),4) for x in q] for q in (pix(max(0.0,t-0.035*(j+1))) for j in range(14)) if q is not None and t>0.04]
    px="PIXIE(%s,%.3f,%s)"%(json.dumps([round(float(x),4) for x in p]),pk,json.dumps(tr))
  seam=0
  if t<31.45: dg=0.3+0.1*math.sin(t*2.2)
  else: s=t-31.45; dg=max(0.12,1.0*math.exp(-s*3))
  KN=(32.1,32.55,33.3); seam=0 if t<31.55 else 0.35+0.65*sum(math.exp(-((t-b)/0.1)**2) for b in KN)
  hp=0 if t<0.7 else min(1,(t-0.7)/0.9); hc=json.dumps([round(float(x),4) for x in HC])
  ek,ecl=eyes(t); e=ember(t)
  post="CAMUP([0,1,0]);SHOWBULB(1);BULB(1.0);BULBGLOW(1,1);FIRE(2,null);GLINT(1,0);%s;DOOR(1,%.3f);HANDLE(%s,%.4f,%.3f);HBAR(%s,%.4f,%.3f);GAP(%.4f,%.3f);EYES(%.3f,%.3f,%s);EMBER(2,%s,%s);SEAM(%.3f)"%(
    px,dg,hc,hp,dg,hc,hbar(t),hp,gapw(t),gapb(t),ek,ecl,json.dumps([round(float(x),4) for x in EYEP]),'null' if e is None else '%.3f'%e,hc,seam)
  post+=os.environ.get("POSTX","")   # 시안 점검용(CHECK·손 클로즈업)
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
