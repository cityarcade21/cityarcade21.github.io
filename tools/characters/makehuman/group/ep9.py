# 9화 "불의 주인"(세로) 프레임 만들기 (2026-12-13 감독10, ep8.py를 늘림). 대본 ep9_lines.json(README "9·10화 대본")
# python3 ep9.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나. 처음부터 끝까지 계단 아래 둥근 돌방
# 대사 시각은 목소리 길이로 자동(사이 0.3초, 사건 앞은 GAP). 장면 시각은 대사 시작 S(n)·끝 E(n)에 맞춤
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27
PLD=[[-0.82,0.12,140],[0.82,0.12,-128],[0.0,0.38,180]]; PL=[list(x) for x in PLD]
def place(t): return [list(x) for x in PLD]
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2,'vo':-1,'kw':-1}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
GAP={5:1.5,13:0.6,15:0.6}   # 5 앞: 불 속 소녀가 솟음, 13 앞: 세리나가 손을 뻗음
START=[0.4]
for n in range(1,len(L)): START.append(START[-1]+dur(n-1)+GAP.get(n,0.3))
def S(n): return START[n]
def E(n): return START[n]+dur(n)
lines=[(S(n),E(n),n) for n in range(len(L))]
DUR=round(E(len(L)-1)+1.8,2)
FIG0=E(4)+0.2; EMB0=E(12)+0.3; EMB1=EMB0+1.1
# ---------- 자리 ----------
HX=np.array([0.0,0.0,-0.35]); R8=1.85; DANG=[math.pi,math.pi-0.72,math.pi+0.72]
def door(i,h=1.0): r=R8-0.03; return np.array([math.sin(DANG[i])*r,h,math.cos(DANG[i])*r])
HTC=(0.0,-0.95); HTW,HTD=0.72,0.52
def vo_env(t):
  for (t0,t1,n) in lines:
    if L[n][0]=='vo' and t0-0.05<=t<t1+0.1: k=int((t-t0)*FPS); e=env[n]; return float(e[min(max(k,0),len(e)-1)])
  return 0.0
def fig(t):   # (세기, 높이)
  if t<FIG0: return 0,0
  k=sm((t-FIG0)/0.9); h=0.25+0.8*sm((t-FIG0)/1.3)
  h+=0.18*sm((t-S(11))/0.4)*(1-sm((t-EMB0-0.3)/0.6))   # "your fire is mine" 커짐
  if t>EMB0+0.3: h-=0.15*sm((t-EMB0-0.3)/0.8); k*=1-0.25*sm((t-EMB0-0.3)/0.8)   # 불을 뺏기고 작아짐
  return k*(1+0.12*vo_env(t)),h
def flame(t):   # 세리나 손바닥 불(돌아온 불)
  if t<EMB1: return 0
  return 1.35*sm((t-EMB1)/0.25)-0.2*sm((t-EMB1-0.6)/0.6)
def embr(t): return None if t<EMB0 or t>EMB1+0.6 else (t-EMB0)/(EMB1-EMB0)
def hearth(t): return 1.0+0.4*sm((t-FIG0)/0.3)*(1-sm((t-FIG0-0.8)/0.8))+0.18*vo_env(t)
def doors(t):
  d1=1.35+0.25*vo_env(t)*(t<EMB0)
  if t>=EMB0: d1=0.65+0.7*(1-sm((t-EMB0)/0.5))
  if t>=S(17): d1=0.65+0.6*sm((t-S(17))/0.6)+0.3*vo_env(t)
  return [[0.16,0,0],[d1,0,0],[0.65,0,0]]
def pix(t):
  wob=np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
  c=door(1,1.7)+np.array([-0.25,0,0.25]); f=HX+np.array([0.0,1.55,-0.3])
  u=sm((t-FIG0-0.5)/1.2)*(1-sm((t-EMB0)/0.8)); return c*(1-u)+f*u+wob
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
P['EMBH']={'l':P['D']['l'],'r':side([0.02,-0.5,0.8],[-1,-0.6,-0.2],[0.05,0.15,1],[0,-1,0.15])}   # 손바닥 위 불(가슴 앞)
d=aimset(2,'r',door(1,1.15)); P['REACH']={'l':P['D']['l'],'r':side(list(d*0.95),[-0.5,-1,0.1],list(nv(d+np.array([0,0.15,0]))),[0,-1,0.1])}   # 둘째 문 쪽으로 손바닥 내밂
d=aimset(2,'r',door(1,1.3)); P['SPT']={'l':P['D']['l'],'r':side(list(d*0.93),[-0.3,-1,0.1],list(nv(d+np.array([0,0.1,0]))))}   # 둘째 문 가리킴
HANDS.update(EMBH=('relax','open'),REACH=('relax','open'),SPT=('relax','point'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
look(0,0,'D1',0.01); look(1,0,'D1',0.01); look(2,0,'D1',0.01)
arm(2,S(0)-0.3,'SPT',0.4); face(2,S(0)-0.1,{'annoy':0.7,'frown':0.4},0.25); arm(2,E(0)+0.6,'D',0.5)   # "Give it back."
for i in range(3): look(i,S(1),'HE',0.5)
look(1,S(2)-0.2,'HE',0.3); face(1,S(2),{'frown':0.5,'focus':0.4},0.3)   # 베스 "Who are you?"
look(0,S(3)-0.2,'HE',0.3); face(0,S(3),{'frown':0.6,'brow':0.3},0.3)   # 케이 "You knew my name"
for i in range(3): look(i,FIG0,'FG',0.4); face(i,FIG0+0.1,{'wide':0.9},0.2)   # 불 속 소녀
face(1,S(6),{'wide':0.6,'sad':0.3},0.3)   # 베스 "A girl. In the fire."
face(0,S(8),{'frown':0.5,'sad':0.3},0.3); EXTRA.append((S(8),E(8)+0.3,0,'chin'))   # 케이 "And one stayed."
face(2,S(10)-0.2,{'sad':0.4,'frown':0.4},0.3); look(2,S(10),'FG',0.3)   # 세리나 "So that's what happens..."
face(2,S(11)+0.3,{'wide':0.6},0.2); face(2,S(12)-0.1,{'annoy':0.7,'focus':0.4},0.25); look(2,S(12)+0.3,'D1',0.3)   # "No. It's still mine."
arm(2,E(12)-0.2,'REACH',0.45); look(2,EMB0,'D1',0.2); look(2,EMB1-0.4,'RH',0.3); arm(2,EMB1-0.15,'EMBH',0.35); face(2,EMB1,{'wide':0.5,'smile':0.3},0.3)   # 불이 돌아옴
for i in (0,1): look(i,EMB0+0.2,'D1',0.3); look(i,EMB1-0.3,'RH',0.3)
face(1,S(14)-0.1,{'wide':0.8,'smile':0.3},0.25)   # 베스 "It's coming back to her!"
for i in range(3): look(i,S(15)-0.2,'FG',0.4)
face(2,S(15)+0.5,{'smug':0.5,'eyeslit':0.3},0.4)
look(0,S(16)-0.2,'FG',0.3); face(0,S(16),{'focus':0.7,'brow':0.3},0.3)   # 케이 "Which door?"
for i,k in ((0,0.2),(1,0.35),(2,0.5)): look(i,S(17)+k,'D1',0.4); face(i,S(17)+k+0.1,{'wide':0.5,'focus':0.3},0.3)
# 카메라
def hd(i,dy=0,at=None): return np.array([PLD[i][0],FACEH[i]+dy,PLD[i][1]])
def fw(i,at): a=math.radians(PLD[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def lf(i,at): a=math.radians(PLD[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def tw(i,p,deg,at=0):
  d=np.array(p,float)-hd(i); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
def FC(t0,t1,i,p,deg=0,dist=0.95,dy=-0.04,ty=-0.05,f=38): c=hd(i,dy)+tw(i,p,deg)*dist; return (t0,t1,c,hd(i,dy)+tw(i,p,deg)*dist*0.94,hd(i,ty),hd(i,ty+0.01),f,f-1.5)
HE=HX+np.array([0,0.3,0]); FGP=HX+np.array([0,0.75,0])
A=np.array
CAMS=[
 FC(0,S(1),2,door(1),deg=0,dist=0.95,dy=-0.2,f=40),   # 세리나 "Give it back."(둘째 문 쪽에서)
 (S(1),S(2), A([-0.4,1.3,0.0]), A([-0.35,1.28,-0.08]), door(1,1.0), door(1,1.0), 50,47),   # 세리나 불이 담긴 둘째 문
 FC(S(2),S(3),1,HE,deg=0,dist=0.95,dy=-0.3),   # 베스
 FC(S(3),S(4),0,HE,deg=12,dist=0.95,dy=-0.3),   # 케이
 (S(4),FIG0+1.4, A([0.0,0.6,-1.25]), A([0.0,0.62,-1.15]), A([0.0,1.1,0.2]), A([0.0,1.1,0.2]), 62,58),   # 화로 너머 아래에서 셋을, 불 속 소녀가 솟음
 (FIG0+1.4,S(6), A([0.6,1.0,0.75]), A([0.58,1.0,0.68]), FGP, FGP, 50,47),   # 소녀 모양 불(세리나 어깨 너머)
 FC(S(6),S(7),1,FGP,deg=0,dist=0.95,dy=-0.25),   # 베스 "A girl."
 (S(7),S(8), A([0.95,1.3,-0.3]), A([0.9,1.28,-0.32]), FGP+A([0,0.1,0]), FGP+A([0,0.1,0]), 48,45),   # 소녀 "Three came down"
 FC(S(8),S(9),0,FGP,deg=12,dist=0.95,dy=-0.25),   # 케이 "And one stayed."
 (S(9),S(10), A([1.0,2.0,0.9]), A([0.95,1.95,0.82]), A([0.0,0.75,-0.55]), A([0.0,0.75,-0.55]), 58,56),   # 넓게: 소녀와 문 셋
 FC(S(10),S(11),2,FGP,deg=0,dist=0.9,dy=-0.3),   # 세리나 "So that's what happens..."
 (S(11),S(12), A([-0.95,1.3,-0.3]), A([-0.9,1.28,-0.32]), FGP+A([0,0.15,0]), FGP+A([0,0.15,0]), 50,47),   # 소녀가 커짐
 FC(S(12),EMB0,2,door(1),deg=-10,dist=0.95,dy=-0.2),   # "No. It's still mine."
 (EMB0,S(14), A([-0.95,1.45,0.95]), A([-0.9,1.42,0.88]), A([0.45,1.05,-0.55]), A([0.3,1.05,-0.3]), 56,54),   # 불이 문에서 손바닥으로(옆 넓게)
 FC(S(14),S(15),1,hd(2),deg=-30,dist=0.95,dy=-0.35),   # 베스 "It's coming back to her!"
 FC(S(15),S(16),2,HE,deg=0,dist=0.85,dy=-0.32),   # 세리나 손바닥 불(얼굴 밝힘)
 FC(S(16),S(17),0,FGP,deg=12,dist=0.95,dy=-0.25),   # 케이 "Which door?"
 (S(17),DUR, A([-0.5,1.35,0.3]), A([-0.42,1.32,0.18]), door(1,1.0), door(1,1.0), 52,48),   # 둘째 문이 다시 빛남
]
UPS={}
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
      if v=='HE': tgt=HE
      elif v=='FG': tgt=FGP+np.array([0,0.45,0])
      elif v=='RH': tgt=hd(2,-0.55)+fw(2,t)*0.45-lf(2,t)*0.2
      elif v[0]=='D': tgt=door(int(v[1]),1.05)
      else: tgt=pos(NAMES[v])
    else: tgt=v
    cur=cur*(1-x)+np.array(tgt)*x
  h=pos(i); d=cur-h; hz=math.hypot(d[0],d[2]); mx=math.tan(math.radians(38))*max(hz,0.05)
  if d[1]>mx: cur=np.array([cur[0],h[1]+mx,cur[2]])
  return cur
J=lambda v: json.dumps([round(float(x),4) for x in v])
def frame(t):
  cp,tg,fov,up=camera_at(t); poses=[]
  for i in range(3):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    lean=[0,0,0]; yaw=0; pit=1.2*math.sin(t*2*math.pi*0.35+i*2); tilt=0
    for (t0,t1,who,kind) in EXTRA:
      if who!=i or not (t0<=t<t1): continue
      u=(t-t0)/(t1-t0); e=sm(u/0.2)*(1-sm((u-0.8)/0.2))
      if kind=='shakeslow': yaw+=10*math.sin(2*math.pi*u)*math.sin(math.pi*u)
      if kind=='chin': pit-=7*e
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[k,round(v,3)] for k,v in f.items() if v>0.01 and k in ('neutral','smile','smug','surprise','angry','sad','focus','surp2','brow','annoy','aloof','frown','blink','glare','wide','eyeslit')]+[['talk',round(min(mo,1),3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":6 if i==2 else 0,"kneeR":6 if i==0 else 0})
  p=pix(t); tr=[[round(float(x),4) for x in pix(t-0.035*(j+1))] for j in range(14)]
  px="PIXIE(%s,1,%s)"%(J(p),json.dumps(tr))
  fk,fh=fig(t); em=embr(t)
  post=("WALLZ=-2.27;CAMUP([0,1,0]);SHOWBULB(0);BULBGLOW(0,0);DARK(0.13,0.05);ROOM8(1,0);FIRE(2,null);GLINT(1,0);%s;AMBER(null,0,[]);AMBERL(0);DOOR(0,0);DOORCOL(0xff7a20,0);HANDLE([0,0,0],0,0);HBAR([0,0,0],0,0);GAP(0,0);EYES(0,0,[0,0]);EMBER(2,null,[0,0,0]);FLAME(2,%.3f);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,1);KBEAM([0,0,0],0,0);HATCH(%s,%.3f,%.3f,0,0);TIARA(1,1,[0,40],15,0,0);HOPEN(%s,%.3f,%.3f,0,0);HEARTH(%s,%.3f);DOORS8(%s);FIGURE(%s,%.3f,%.3f);EMBR(2,%s,%s)")%(
      px,flame(t),t,json.dumps(list(HTC)),HTW,HTD,json.dumps(list(HTC)),HTW,HTD,json.dumps([float(HX[0]),float(HX[2])]),hearth(t),json.dumps([[round(x,3) for x in d] for d in doors(t)]),
      json.dumps([float(HX[0]),float(HX[2])]),fk,fh,'null' if em is None else '%.3f'%em,J(door(1,1.05)))
  post+=os.environ.get("POSTX","")
  return {"place":place(t),"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK,'ev':{'FIG0':FIG0,'EMB0':EMB0,'EMB1':EMB1,'S17':S(17)}},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
