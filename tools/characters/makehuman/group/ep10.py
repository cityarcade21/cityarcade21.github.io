# 10화 "둘째 문"(세로) 프레임 만들기 (2026-12-13 감독10, ep9.py를 늘림). 대본 ep10_lines.json(README "9·10화 대본")
# python3 ep10.py <out.json> <목소리 폴더> meta | all | t1,t2,..   0 케이 1 베스 2 세리나
# 앞: 아래 돌방(불 속 소녀가 주황 빛이 되어 세리나 어깨로, 열쇠로 둘째 문이 열림) → 흰빛 → 위층 콘크리트 방(티아라 없음, 문 노크, 케이 목소리)
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
FPS=24; KK=sys.argv[2]
FACEH=[1.56,1.57,1.57]; WALLZ=-2.27
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2,'vo':-1,'kw':-1}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
GAP={5:1.5,8:1.3,10:1.6,13:1.6,14:0.4}   # 5 앞: 소녀가 빛이 되어 날아옴, 8 앞: 문이 열림, 10 앞: 위층으로, 13 앞: 노크
START=[0.4]
for n in range(1,len(L)): START.append(START[-1]+dur(n-1)+GAP.get(n,0.3))
def S(n): return START[n]
def E(n): return START[n]+dur(n)
lines=[(S(n),E(n),n) for n in range(len(L))]
DUR=round(E(len(L)-1)+2.0,2)
AMB0=E(4)+0.15; AMB1=AMB0+1.1; KEY0=E(7)+0.15; UP0=E(9)+0.7; KN=E(12)+0.3
# ---------- 자리 ----------
PLD=[[-0.82,0.12,140],[0.82,0.12,-128],[0.0,0.38,180]]
PLU=[[0.0,-1.6,0],[0.78,-0.85,-95],[-0.78,-0.85,95]]   # 위층: 바닥 문(0,-0.95) 둘레, 케이는 문(벽) 앞
PLU2=[[0.0,-1.6,180],[0.78,-0.85,-125],[-0.78,-0.85,125]]   # 노크 뒤: 문 쪽으로 돌아섬
def place(t): return [list(x) for x in (PLD if t<UP0 else PLU if t<KN+0.6 else PLU2)]
PL=place(0)
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def left(i): a=math.radians(PL[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
def local(i,v): return np.array([np.dot(v,left(i)),v[1],np.dot(v,fwd(i))])
HX=np.array([0.0,0.0,-0.35]); R8=1.85; DANG=[math.pi,math.pi-0.72,math.pi+0.72]
def door(i,h=1.0): r=R8-0.03; return np.array([math.sin(DANG[i])*r,h,math.cos(DANG[i])*r])
HTC=(0.0,-0.95); HTW,HTD=0.72,0.52; X0,X1=-0.45,0.45; HC=np.array([X1-0.12,1.0,WALLZ+0.03]); WD=np.array([0.0,1.1,WALLZ])
def vo_env(t,who='vo'):
  for (t0,t1,n) in lines:
    if L[n][0]==who and t0-0.05<=t<t1+0.1: k=int((t-t0)*FPS); e=env[n]; return float(e[min(max(k,0),len(e)-1)])
  return 0.0
FGP=HX+np.array([0,0.75,0])
def fig(t):
  if t>=AMB0+0.5: return 0,0
  k=1.0*(1+0.12*vo_env(t)); h=0.9
  if t>=AMB0: u=sm((t-AMB0)/0.5); k*=1-u; h*=1-0.8*u
  return k,h
def amber(t):   # (자리, 어깨 붙임 0~1)
  if t<AMB0: return None,0
  a=FGP+np.array([0,0.1,0])
  if t<AMB1: u=sm((t-AMB0)/(AMB1-AMB0)); return a+np.array([0,0.25*math.sin(math.pi*u),0]),u
  return a,1.0
def hearth(t): return 0 if t>=UP0 else 1.0+0.18*vo_env(t)-0.4*sm((t-AMB0)/0.5)
def doors(t):
  d1=0.65+0.3*vo_env(t)*(t<AMB0)
  if t>=S(6): d1=0.65+0.5*sm((t-S(6))/0.5)
  op=sm((t-KEY0-0.4)/0.9)
  return [[0.16,0,0],[max(d1,op),op,0],[0.65,0,0]]
def white(t):   # 흰빛 컷(아래 → 위층)
  return sm((t-(UP0-0.6))/0.6) if t<UP0 else 1-sm((t-UP0)/1.0)
def knock(t):   # 문 두드림 번쩍
  k=0
  for j in range(3): x=t-(KN+0.28*j); k=max(k,math.exp(-x/0.12) if x>=0 else 0)
  return k+0.6*vo_env(t,'kw')
def pix(t):
  wob=np.array([0.03*math.sin(t*2.7),0.04*math.sin(t*1.9),0.03*math.sin(t*2.2)])
  if t<UP0:
    c=HX+np.array([0.0,1.55,-0.3]); d=door(1,1.55)+np.array([-0.2,0,0.2])
    u=sm((t-KEY0-0.6)/1.0); return c*(1-u)+d*u+wob
  return np.array([0.0,1.9,-1.9])+wob
def aimset(i,side_,tgt,h=1.42,scale=0.93):
  d=local(i,tgt-np.array([PL[i][0],h,PL[i][1]])-left(i)*(0.17 if side_=='l' else -0.17)); d=d/np.linalg.norm(d); return d*scale
P['EMBH']={'l':P['D']['l'],'r':side([0.02,-0.45,0.78],[-1,-0.6,-0.2],[0.05,-0.05,1],[0,-1,0.15])}   # 손바닥을 위로(부르는 손, 안어색 1회차)
d=aimset(0,'r',door(1,1.15)); P['KOFF']={'l':P['D']['l'],'r':side(list(d*0.9),[-0.6,-1,0.1],list(nv(d+np.array([0,0.1,0]))),[0,-1,0.1])}   # 열쇠를 둘째 문 쪽으로
HANDS.update(EMBH=('relax','open'),KOFF=('relax','soft'))
# ---------- 시간표 ----------
ARM=[[(0,'D',0.5)] for _ in range(3)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(3)]; LOOKK=[[] for _ in range(3)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
FLICK=[]
for i in range(3): look(i,0,'FG',0.01)
face(2,0,{'frown':0.5,'focus':0.3},0.01)   # 세리나 "Take you how?"
look(1,S(2)-0.2,'S',0.3); face(1,S(2),{'frown':0.6,'eyeslit':0.3},0.3)   # 베스 "It could be a trick."
look(0,S(3)-0.2,'B',0.3); face(0,S(3),{'aloof':0.6,'brow':0.4},0.3); EXTRA.append((S(3),E(3),0,'shakeslow'))   # 케이
look(2,S(4)-0.3,'FG',0.3); face(2,S(4),{'aloof':0.5,'smile':0.2},0.3); arm(2,S(4)+0.3,'EMBH',0.45); arm(2,AMB1-0.3,'D',0.6)   # "Fine. Come here."
for i in range(3): look(i,AMB0+0.1,'AM',0.3); face(i,AMB0+0.2,{'wide':0.7},0.2)
face(2,S(5)-0.2,{'smile':0.7},0.4)   # "Hey. It's you."
look(0,S(6)+0.3,'D1',0.4); look(1,S(6)+0.4,'D1',0.4); look(2,S(6)+0.6,'D1',0.4)
arm(0,S(7)-0.2,'KOFF',0.5); face(0,S(7),{'focus':0.7,'smug':0.3},0.3); arm(0,KEY0+0.9,'D',0.6)   # "Second door. Second try."
for i in range(3): face(i,KEY0+0.5,{'wide':0.8},0.2)
face(1,S(8)-0.1,{'wide':0.7,'smile':0.5},0.25)   # 베스 "It's opening!"
look(0,S(9)-0.2,'B',0.3); face(0,S(9),{'focus':0.8,'frown':0.2},0.3)   # 케이 "Up. Everyone. Now."
# 위층
for i in range(3): look(i,UP0,'HT',0.01); face(i,UP0,{'wide':0.4},0.01)
look(1,UP0+0.9,'RM',0.6); look(2,UP0+1.0,'RM',0.6); look(0,UP0+1.1,'RM',0.6)
look(1,S(10)-0.2,'S',0.3); face(1,S(10),{'frown':0.6,'wide':0.3},0.3)   # 베스 "We're back."
look(1,S(11)-0.3,A([0.0,0.6,-0.05]) if False else np.array([0.0,0.5,-0.05]),0.3); face(1,S(11),{'wide':0.8,'sad':0.3},0.25)   # "My tiara's gone."
look(0,S(12)-0.2,'B',0.3); face(0,S(12),{'frown':0.7},0.3)   # 케이 "Then someone took it."
for i in range(3): look(i,KN+0.15,'WD',0.3); face(i,KN+0.2,{'wide':0.9},0.15)
face(2,S(13),{'frown':0.5,'wide':0.5},0.3)   # 세리나 "Someone's behind the door."
face(0,S(14)+0.6,{'wide':1.0},0.2)   # 케이 목소리
face(0,S(15)-0.1,{'wide':0.8,'sad':0.4},0.3)   # "That's my voice."
look(2,S(16)-0.3,'AM',0.4); face(2,S(16)+0.4,{'frown':0.6,'wide':0.5},0.4)   # 주황 빛 "Now you know how I got here."
look(1,S(16)+0.2,'S',0.4); look(0,S(16)+0.3,'S',0.4)
# 카메라
def hd(i,dy=0,at=0): q=place(at); return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def fw(i,at): a=math.radians(place(at)[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def lf(i,at): a=math.radians(place(at)[i][2]); return np.array([math.cos(a),0,-math.sin(a)])
def tw(i,p,deg,at=0):
  d=np.array(p,float)-hd(i,0,at); d[1]=0; d=d/np.linalg.norm(d); a=math.radians(deg); return np.array([d[0]*math.cos(a)+d[2]*math.sin(a),0,-d[0]*math.sin(a)+d[2]*math.cos(a)])
def FC(t0,t1,i,p,deg=0,dist=0.95,dy=-0.04,ty=-0.05,f=38):
  c=hd(i,dy,t0)+tw(i,p,deg,t0)*dist; return (t0,t1,c,hd(i,dy,t0)+tw(i,p,deg,t0)*dist*0.94,hd(i,ty,t0),hd(i,ty+0.01,t0),f,f-1.5)
HE=HX+np.array([0,0.3,0]); A=np.array; RM=A([0.0,1.2,1.5])
CAMS=[
 FC(0,S(1),2,FGP,deg=0,dist=0.9,dy=-0.3),   # 세리나 "Take you how?"
 (S(1),S(2), A([-0.95,1.3,-0.3]), A([-0.9,1.28,-0.32]), FGP+A([0,0.1,0]), FGP+A([0,0.1,0]), 50,47),   # 불 속 소녀 "Carry me."
 FC(S(2),S(3),1,hd(2),deg=-25,dist=0.95,dy=-0.05),   # 베스
 FC(S(3),S(4),0,hd(1),deg=25,dist=0.95,dy=-0.05),   # 케이
 (S(4),AMB1+0.3, A([0.0,1.05,-1.3]), A([0.0,1.05,-1.2]), A([0.0,1.15,0.2]), A([0.0,1.2,0.25]), 62,58),   # 소녀가 빛이 되어 세리나 어깨로
 FC(AMB1+0.3,S(6),2,HE,deg=-25,dist=0.85,dy=-0.2),   # "Hey. It's you."
 (S(6),S(7), hd(2,-0.05)+tw(2,HE,-15)*0.8, hd(2,-0.05)+tw(2,HE,-15)*0.75, hd(2,-0.1)-lf(2,0)*0.14, hd(2,-0.1)-lf(2,0)*0.14, 40,38),   # 어깨 위 주황 빛 "Now, the key."
 (S(7),KEY0, A([-1.3,1.85,0.75]), A([-1.25,1.83,0.7]), A([0.3,1.0,-0.5]), A([0.3,1.0,-0.5]), 55,53),   # 케이 열쇠를 둘째 문으로
 (KEY0,S(8), A([-0.15,1.35,0.12]), A([-0.1,1.33,0.04]), door(1,1.0), door(1,1.0), 52,48),   # 둘째 문이 열림
 FC(S(8),S(9),1,door(1),deg=10,dist=0.9,dy=-0.1),   # 베스 "It's opening!"
 FC(S(9),UP0,0,door(1),deg=-15,dist=0.95,dy=-0.1),   # 케이 "Up. Everyone. Now."
 (UP0,S(11), A([0.0,2.05,1.35]), A([0.0,2.0,1.2]), A([0.0,0.85,-1.2]), A([0.0,0.85,-1.2]), 60,58),   # 위층 넓게: 바닥 문, 셋, 뒤에 문
 FC(S(11),S(12),1,hd(2,0,UP0),deg=-30,dist=0.85,at=0) if False else (S(11),S(12), hd(1,-0.4,UP0)+tw(1,hd(2,0,UP0),-30,UP0)*0.85, hd(1,-0.4,UP0)+tw(1,hd(2,0,UP0),-30,UP0)*0.8, hd(1,-0.07,UP0), hd(1,-0.06,UP0), 38,36.5),   # 베스 "My tiara's gone."
 (S(12),KN, hd(0,-0.05,UP0)+A([0.15,0,0.95]), hd(0,-0.05,UP0)+A([0.14,0,0.9]), hd(0,-0.07,UP0), hd(0,-0.06,UP0), 38,36.5),   # 케이 "Then someone took it."
 (KN,S(13), A([0.35,1.45,0.4]), A([0.3,1.43,0.25]), WD, WD, 52,48),   # 문 노크(케이 너머)
 FC(S(13),S(14),2,WD,deg=0,dist=0.9,dy=-0.1),   # 세리나 "Someone's behind the door."
 (S(14),S(15), A([0.0,1.55,-2.95]), A([0.0,1.55,-2.85]), hd(0,-0.05,KN+1), hd(0,-0.05,KN+1), 40,36),   # 문 안쪽에서: "Kay. Let me out."
 (S(15),S(16), hd(0,-0.05,KN+1)+A([0.2,0,-0.75]), hd(0,-0.05,KN+1)+A([0.18,0,-0.7]), hd(0,-0.07,KN+1), hd(0,-0.06,KN+1), 40,38),   # 케이 "That's my voice."(문 쪽에서)
 (S(16),DUR, hd(2,-0.05,KN+1)+tw(2,WD,-20,KN+1)*0.85, hd(2,-0.05,KN+1)+tw(2,WD,-20,KN+1)*0.78, hd(2,-0.1,KN+1)-lf(2,KN+1)*0.14, hd(2,-0.1,KN+1)-lf(2,KN+1)*0.14, 40,37),   # 어깨 위 주황 빛 "Now you know how I got here."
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
      elif v=='AM': a_,att=amber(t); tgt=(hd(2,-0.05,t)-lf(2,t)*0.25) if (a_ is None or att>0.9) else a_
      elif v=='HT': tgt=np.array([HTC[0],0.0,HTC[1]])
      elif v=='RM': tgt=RM
      elif v=='WD': tgt=WD
      elif v[0]=='D': tgt=door(int(v[1]),1.05)
      else: tgt=pos(NAMES[v])
    else: tgt=v
    cur=cur*(1-x)+np.array(tgt)*x
  h=pos(i); d=cur-h; hz=math.hypot(d[0],d[2]); mx=math.tan(math.radians(38))*max(hz,0.05)
  if d[1]>mx: cur=np.array([cur[0],h[1]+mx,cur[2]])
  return cur
J=lambda v: json.dumps([round(float(x),4) for x in v])
def frame(t):
  global PL; PL=place(t)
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
  p=pix(t); tr=[[round(float(x),4) for x in pix(t-0.035*(j+1))] for j in range(14) if (t-0.035*(j+1)<UP0)==(t<UP0)]
  px="PIXIE(%s,1,%s)"%(J(p),json.dumps(tr))
  ap,att=amber(t); ak2=float(np.clip(np.linalg.norm(cp-hd(2,-0.1,t))/1.6,0.45,1.6))
  am="window.AMBK=%.2f;AMBER(%s,%.3f,[],[2,\"upperarm_r\",%.3f]);AMBERL(%.3f)"%(ak2,J(ap),1.0+0.25*vo_env(t),att,0.35+0.4*vo_env(t)) if ap is not None else "AMBER(null,0,[]);AMBERL(0)"
  fk,fh=fig(t); key=1.0 if t<KEY0+0.6 else 0.0; kb=sm((t-KEY0)/0.4)*(1-sm((t-KEY0-0.7)/0.3))
  if t<UP0:
    post=("WALLZ=-2.27;CAMUP([0,1,0]);SHOWBULB(0);BULBGLOW(0,0);DARK(0.13,0.05);ROOM8(1,0);FIRE(2,null);GLINT(1,0);%s;%s;DOOR(0,0);DOORCOL(0xff7a20,0);HANDLE([0,0,0],0,0);HBAR([0,0,0],0,0);GAP(0,0);EYES(0,0,[0,0]);EMBER(2,null,[0,0,0]);FLAME(2,0);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,%.2f);KBEAM(%s,%.3f,%.3f);HATCH(%s,%.3f,%.3f,0,0);TIARA(1,1,[0,40],15,0,0);HOPEN(%s,%.3f,%.3f,0,0);HEARTH([0,-0.35],%.3f);DOORS8(%s);FIGURE([0,-0.35],%.3f,%.3f);EMBR(2,null,[0,0,0])")%(
      px,am,t,key,J(door(1,1.0)),min(1,kb*1.5),kb,json.dumps(list(HTC)),HTW,HTD,json.dumps(list(HTC)),HTW,HTD,hearth(t),json.dumps([[round(x,3) for x in d] for d in doors(t)]),fk,fh)
  else:
    kk=knock(t)
    post=("WALLZ=-2.27;CAMUP([0,1,0]);ROOM8(0,0);SHOWBULB(1);BULB(1);BULBGLOW(1,1);DARK(1,0.06);FIRE(2,null);GLINT(1,0);%s;%s;DOOR(1,%.3f);DOORCOL(0xffe6c0,%.3f);HANDLE(%s,1,1);HBAR(%s,%.4f,1);GAP(0,0);EYES(0,0,[0,0]);EMBER(2,null,[0,0,0]);FLAME(2,0);DOORBACK(0);window.__T=%.3f;SEAM(0);BEAM(1,[0,0,0],0,0);KEY(0,0);KBEAM([0,0,0],0,0);HATCH(%s,%.3f,%.3f,1,0.2);TIARA(1,1,[0,40],15,0,0);HOPEN(%s,%.3f,%.3f,1,%.3f);DIMFX(1);HEARTH([0,-0.35],0);DOORS8([]);FIGURE([0,0],0,0);EMBR(2,null,[0,0,0])")%(
      px,am,0.3+0.9*min(kk,1),min(kk,1),J(HC),J(HC),-math.pi*1.5,t,json.dumps(list(HTC)),HTW,HTD,json.dumps(list(HTC)),HTW,HTD,1.8-1.0*sm((t-UP0)/3))
  post+=os.environ.get("POSTX","")
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'flick':FLICK,'ev':{'AMB0':AMB0,'AMB1':AMB1,'KEY0':KEY0,'UP0':UP0,'KN':KN}},open(sys.argv[1],'w')); print('dur',DUR,'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
