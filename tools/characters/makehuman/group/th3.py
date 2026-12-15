# 극장판 3회 "흑마법"(극장8, 34초 세로 1080×1920). 대본 README "극장판 2·3회 대본". 0 케이 1 베스 2 세리나 3 잭 4 픽시(고해상도)
# python3 th3.py <out.json> <목소리 폴더> meta | all | t1,t2,..
# → HELPX="$(cat wrist.js gest_hands.js fx_th1.js garage.js fx_th3.js)" python3 mk_ep1.py <makehuman> out.json spec.json
# → GNOSELF=1 GD=<makehuman>/gallery MHDIRS=<S>/m/kei,<S>/m/bess,<S>/m/ser,<S>/m/jack,<S>/m/pixie_hi MODELS=dressed.json,dressed.json,dressed.json,jack.json,pixie.json VW=1080 VH=1920 node group.js ..
# 바깥: 방 앞벽 바깥면(z 2.32)과 지하 복도(fx_th3.js OUTSIDE). 방 안 컷은 콘크리트 방 그대로
import json,math,sys,glob,os
import numpy as np, soundfile as sf
G=os.path.dirname(os.path.abspath(__file__))
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
src=open(G+'/anim6.py').read(); exec(src[src.index('# ---------- 팔 자세'):src.index('# ---------- 목소리')])
exec(src[src.index('def track('):src.index('def hand_at(')])
GS=dict(globals()); exec(open(G+'/gestures.py').read(),GS); GG=GS['G']
FPS=24; KK=sys.argv[2]; DUR=34.0; NP=5; A=np.array
FACEH=[1.56,1.57,1.57,1.68,1.42]
L=json.load(open(KK+'/lines.json')); aud={}; env={}
WHO={'kay':0,'bess':1,'se':2,'jack':3,'pix':4}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
START=json.loads(os.environ.get('LS','[0.8,4.6,8.4,11.2,14.3,18.2,22.0,25.6,29.3]')); S_=START
lines=[(START[n],START[n]+dur(n),n) for n in range(len(L))]
IN0,IN1=8.0,14.0   # 방 안
MAG0,COL=20.6,25.2   # 흑마법 시작, 벽 무너짐
FAR=[50,50,0]; J_,X_=3,4
def place(t):
  if IN0<=t<IN1: return [[-0.55,1.85,180],[0.95,1.15,-30],[0.3,2.08,90],FAR,FAR]
  if t<IN0: return [FAR,FAR,FAR,[0.0,3.05,180],FAR]
  if t<MAG0: return [FAR,FAR,FAR,[0.0,2.85,180],[0.85,3.65,200]]
  if t<COL: return [FAR,FAR,FAR,[-0.85,3.0,150],[0.0,2.72,180]]
  if t<28.6: return [FAR,FAR,FAR,[-0.55,3.1,150],[0.45,3.85,0]]
  if t<32.0: return [[0.0,1.7,25],FAR,FAR,[0.5,1.68,-108],[0.45,3.85,0]]
  return [FAR,FAR,FAR,FAR,[0.45,3.85,0]]
PL=place(0)
def fwd(i): a=math.radians(PL[i][2]); return np.array([math.sin(a),0,math.cos(a)])
def pos(i,h=None): return np.array([PL[i][0],FACEH[i] if h is None else h,PL[i][1]])
arm_=GS['arm']; B2=GS['B2']
def R(t,p,hd,palm,cl=0): return {'l':P['D']['l'],'r':arm_(t,p,hd,palm,cl)}
def BB2(t,p,hd,palm,cl=0): b=B2(arm_(t,p,hd,palm,cl)); return {'l':b['l'],'r':b['r']}
P['HAMUP']=R([-0.12,0.88,0.15],[-1,0.2,-0.3],[0,1,0.2],[1,0,0],10); HANDS['HAMUP']=('relax','grip')   # 망치 치켜듦
P['HAMHIT']=R([-0.1,0.25,0.72],[-0.6,-1,0],[0,0.6,0.8],[1,0,0]); HANDS['HAMHIT']=('relax','grip')   # 벽에 내리침
P['DRILL']={'l':P['D']['l'],'r':arm_([-0.1,-0.05,0.55],[-0.6,-1,0],[0,0.15,1],[1,0,0])}; HANDS['DRILL']=('relax','fist')   # 한 손 권총 손잡이(드릴 몸통이 주먹 위)
P['WALLP']=R([-0.12,0.15,0.95],[-1,-0.6,-0.1],[0,1,0.05],[0,0,1]); HANDS['WALLP']=('relax','open')   # 손바닥을 벽에
P['EAR']=R([-0.42,0.3,0.25],[-1,-0.5,-0.2],[0,1,0.1],[-1,0,0.2]); HANDS['EAR']=('relax','open')   # 세리나: 옆 벽에 손바닥(오른쪽이 벽)
P['FISTS']=BB2([0.18,-0.6,0.35],[1,-1,-0.2],[0.05,-0.4,1],[0,0,-1]); HANDS['FISTS']=('fist','fist')
P['MAGIC']=BB2([0.1,0.18,0.95],[1,-0.6,-0.1],[0,1,0.05],[0,0,1]); HANDS['MAGIC']=('open','open')   # 두 손바닥을 벽에
P['REACH']=BB2([0.25,0.05,0.85],[1,-1,0],[0,0.2,1],[0,0,1]); HANDS['REACH']=('open','open')
P['HOLDK']={'l':GS['L'](arm_([0.32,-0.45,0.35],[0.6,-1,0.2],[-0.8,0,0.5],[-1,0,0])),'r':arm_([-0.25,-0.45,0.45],[-1,-0.4,0],[0.7,0,0.7],[1,0,0])}; HANDS['HOLDK']=('soft','soft')   # 케이를 안음(극장9 후보 A)
ARM=[[(0,'D',0.5)] for _ in range(NP)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(NP)]; LOOKK=[[] for _ in range(NP)]; EXTRA=[]
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
WALLC=A([0.0,1.2,2.32])
# 0~4 망치, 4~8 드릴
for k in range(4): arm(J_,0.0+k*0.9,'HAMUP',0.3); arm(J_,0.45+k*0.9,'HAMHIT',0.15)
look(J_,0,WALLC,0.01); face(J_,0,{'frown':0.8,'glare':0.3},0.01)
arm(J_,3.9,'DRILL',0.4); face(J_,S_[1]-0.2,{'wide':0.4,'frown':0.6},0.3); look(J_,S_[1]-0.2,A([0.0,0.6,2.32]),0.3)
# 8~14 방 안
look(2,IN0,A([0.0,1.0,1.4]),0.01); face(2,IN0,{'focus':0.8,'wide':0.3},0.01); arm(2,IN0,'EAR',0.01)
look(0,IN0,A([-0.4,0.4,0.9]),0.01); face(0,IN0,{'sad':0.9,'blink':0.6},0.01)
look(1,IN0,'K',0.01); face(1,IN0,{'sad':0.6,'wide':0.3},0.01)
look(0,S_[3]-0.3,A([0.2,1.3,0.5]),0.5); face(0,S_[3]-0.2,{'sad':0.7,'wide':0.3},0.4)
# 14~20 잭 손바닥 벽, 픽시 뒤에서
arm(J_,IN1,'WALLP',0.01); look(J_,IN1,A([0.0,1.4,2.32]),0.01); face(J_,IN1,{'sad':0.6,'frown':0.4},0.01); EXTRA.append((IN1,IN1+3,J_,'droop'))
look(X_,IN1,'J',0.01); face(X_,IN1,{'sad':0.6},0.01); arm(X_,S_[5]-0.8,'FISTS',0.4); face(X_,S_[5]-0.3,{'sad':0.5,'frown':0.5},0.3); look(X_,S_[5]-0.4,A([0.6,0.8,3.0]),0.4)
# 20.6~25 흑마법
arm(X_,MAG0,'MAGIC',0.01); look(X_,MAG0,A([0.0,1.3,2.32]),0.01); face(X_,MAG0,{'glare':0.8,'frown':0.5},0.01)
look(J_,MAG0,'X',0.01); face(J_,MAG0,{'wide':0.9},0.01); arm(J_,S_[6]-0.3,'REACH',0.3)
# 25~ 무너짐, 픽시 기절
face(X_,COL,{'blink':1,'sad':0.3},0.01); face(J_,COL,{'wide':1},0.01); look(J_,COL,'X',0.01); arm(J_,COL,'REACH',0.01)
look(J_,27.3,A([0.0,0.6,1.6]),0.3); face(J_,27.3,{'wide':0.8,'sad':0.4},0.3)
# 28.6~ 케이 안아 일으킴
arm(J_,28.6,'HOLDK',0.01); look(J_,28.6,A([0.05,0.7,1.75]),0.01); face(J_,28.6,{'sad':0.6,'focus':0.4},0.01)
face(0,28.6,{'blink':0.8,'sad':0.5},0.01); look(0,28.6,A([0.4,1.05,2.2]),0.01)
# 몸
KHUG={'spine_01':[0,1,0.15],'spine_02':[0,1,0.3],'spine_03':[0,1,0.35],'neck_01':[0,0.9,0.45],'head':[0,0.75,0.65],
 'thigh_l':[0.08,0.75,0.65],'calf_l':[0.02,-0.95,0.3],'foot_l':[0,-0.4,0.9],'thigh_r':[-0.08,0.75,0.65],'calf_r':[-0.02,-0.95,0.3],'foot_r':[0,-0.4,0.9],
 'upperarm_l':[0.25,-0.6,0.75],'lowerarm_l':[-0.55,-0.1,0.83],'hand_l':[-0.8,0,0.5],'upperarm_r':[-0.25,-0.6,0.75],'lowerarm_r':[0.55,-0.1,0.83],'hand_r':[0.8,0,0.5]}
KHUG2=dict(KHUG,neck_01=[0,0.98,0.2],head=[0,0.95,0.3])   # 고개 듦
KHUG3=dict(KHUG,spine_02=[0.18,1,0.25],spine_03=[0.3,1,0.2],neck_01=[0.3,0.9,0.2],head=[0.3,0.85,0.25])   # 잭 쪽으로 기댐(극장9 후보 A)
KPROP={'spine_01':[0,0.75,-0.65],'spine_02':[0,0.8,-0.6],'spine_03':[0,0.85,-0.5],'neck_01':[0.15,0.9,-0.2],'head':[0.3,0.85,0.1],
 'thigh_l':[0.05,0.1,1],'calf_l':[0.02,-0.2,1],'foot_l':[0.15,0.95,0.25],'thigh_r':[-0.1,0.25,0.96],'calf_r':[0,-0.6,0.8],'foot_r':[-0.15,0.6,0.8],
 'upperarm_l':[0.35,-0.85,-0.2],'lowerarm_l':[0.2,-0.6,0.75],'hand_l':[0.1,-0.4,0.9],'upperarm_r':[-0.4,-0.8,0.3],'lowerarm_r':[-0.2,-0.5,0.85],'hand_r':[-0.1,-0.3,0.95]}   # 반쯤 누워 기댐(잭이 받침)
PSUP={'pelvis':[1,0,0,-90],'spine_01':[0,0,-1],'spine_02':[0,0,-1],'spine_03':[0,0,-1],'neck_01':[0,0.05,-1],'head':[0.35,0.1,-1],
 'thigh_l':[0.07,0,1],'calf_l':[0.04,0,1],'foot_l':[0.45,0.8,0.35],'thigh_r':[-0.07,0,1],'calf_r':[-0.04,0,1],'foot_r':[-0.45,0.8,0.35],
 'upperarm_l':[0.75,-0.02,-0.2],'lowerarm_l':[0.5,0,-0.85],'hand_l':[0.3,0,-1],'upperarm_r':[-0.4,-0.02,0.9],'lowerarm_r':[-0.3,0,0.95],'hand_r':[-0.1,0,1]}   # 쓰러져 누움(ep1b SUP)
JKNEEL={'spine_01':[0,1,0.3],'spine_02':[0,1,0.3],'spine_03':[0,1,0.25],'neck_01':[0,0.9,0.4],'head':[0,0.6,0.8],'thigh_l':[0.08,-0.45,0.9],'calf_l':[0,-0.15,-1],'foot_l':[0,-0.7,-0.7],'thigh_r':[-0.08,-0.45,0.9],'calf_r':[0,-0.15,-1],'foot_r':[0,-0.7,-0.7]}   # 꿇어앉아 케이 쪽으로 숙임(극장9 후보 A)
# ---------- 카메라 ----------
def hd(i,dy=0,at=0): q=place(at); return np.array([q[i][0],FACEH[i]+dy,q[i][1]])
def ring(i,deg,dist,dy,at=0): q=place(at); a=math.radians(q[i][2]+deg); return hd(i,dy,at)+np.array([math.sin(a),0,math.cos(a)])*dist
CAMS=[
 (0,S_[1], A([1.7,1.4,3.6]), A([1.65,1.4,3.55]), A([0.0,1.25,2.75]), A([0.0,1.25,2.75]), 56,54),   # A 옆에서: 잭 망치로 벽
 (S_[1],IN0, A([-1.45,1.45,3.0]), A([-1.4,1.45,3.0]), A([-0.05,1.25,2.65]), A([-0.05,1.27,2.65]), 54,52),   # B 벽 쪽 비스듬히: 드릴·잭 얼굴
 (IN0,S_[3]-0.2, A([-1.4,1.45,0.2]), A([-1.35,1.43,0.28]), A([0.2,0.9,1.75]), A([0.2,0.9,1.75]), 58,56),   # C 방 안: 벽에 귀 대는 세리나, 웅크린 케이, 베스
 (S_[3]-0.2,IN1, ring(0,0,0.85,-0.75,IN0), ring(0,0,0.8,-0.75,IN0), hd(0,-0.78,IN0), hd(0,-0.76,IN0), 40,38),   # D 케이 고개 듦(가까이)
 (IN1,S_[5]-0.4, A([1.9,1.5,4.3]), A([1.85,1.5,4.2]), A([0.35,1.3,3.1]), A([0.35,1.3,3.1]), 50,48),   # E 잭 손바닥 벽, 뒤에 픽시
 (S_[5]-0.4,MAG0, ring(X_,-10,0.9,-0.12,S_[5]), ring(X_,-10,0.85,-0.12,S_[5]), hd(X_,-0.15,S_[5]), hd(X_,-0.15,S_[5]), 40,38),   # F 픽시 주먹, "쓰면 안 되는데"
 (MAG0,COL, A([1.3,1.3,2.55]), A([1.25,1.3,2.6]), A([-0.2,1.2,2.6]), A([-0.2,1.2,2.6]), 58,56),   # G 흑마법: 벽 금·빛, 잭 놀람
 (COL,28.6, A([-0.2,1.75,5.9]), A([-0.18,1.7,5.8]), A([0.4,0.7,3.1]), A([0.4,0.7,3.1]), 60,58),   # H 무너진 벽·먼지, 쓰러진 픽시, 잭
 (28.6,32.0, A([0.05,1.15,3.5]), A([0.05,1.12,3.4]), A([0.15,0.65,1.8]), A([0.15,0.65,1.8]), 48,46),   # I 구멍 너머: 잭이 케이를 안아 일으킴
 (32.0,DUR, A([0.53,0.62,3.45]), A([0.51,0.55,3.41]), A([0.45,0.08,3.28]), A([0.45,0.08,3.28]), 40,36),   # J 픽시 얼굴 위에서, 눈물(자리는 아래 TEARCAM이 고침)
]
# 컷마다 카메라 움직임(극장9 사용자: "모든 장면이 서서히 줌되는 게 부자연스러움"): in 다가감 · still 가만히 · out 물러남. 환경변수 CAMMODE로 바꿀 수 있음
CAMMODE=json.loads(os.environ.get("CAMMODE",json.dumps(['still','in','still','in','still','still','out','out','still','in'])))
def _vary(c,m):
  if m=="still": return (c[0],c[1],c[2],c[2],c[4],c[4],c[6],c[6])
  if m=="out": return (c[0],c[1],c[3],c[2],c[5],c[4],c[7],c[6])
  return c
CAMS=[_vary(c,CAMMODE[k] if k<len(CAMMODE) else "in") for k,c in enumerate(CAMS)]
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
  k=cut(t); c=CAMS[k]; u=min(1,(t-c[0])/(c[1]-c[0])); x=sm(u)
  cp=c[2]*(1-x)+c[3]*x; tg=c[4]*(1-x)+c[5]*x; fov=c[6]+(c[7]-c[6])*x
  sh=lambda s,amp: amp*np.array([math.sin(s*1.3+0.4)+0.5*math.sin(s*2.9),0.6*math.sin(s*1.7+1.1),math.sin(s*1.1+2.0)])
  return cp+sh(t,0.005),tg+sh(t+5,0.0015),fov,k
NAMES={'K':0,'B':1,'S':2,'J':3,'X':4}
def look_at(i,t):
  cur=pos(i)+fwd(i)*2
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    tgt=pos(NAMES[v]) if isinstance(v,str) else v
    cur=cur*(1-x)+np.array(tgt)*x
  return cur
def frame(t):
  global PL; PL=place(t)
  cp,tg,fov,k=camera_at(t); poses=[]
  for i in range(NP):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    lean=[0,0,0]; yaw=0; pit=1.2*math.sin(t*2*math.pi*0.35+i*2); tilt=0
    for (t0,t1,who,kind) in EXTRA:
      if who==i and t0<=t<t1 and kind=='droop': lean=[12,0,0]
    if i==J_ and t<S_[1]: lean=[6,0,0]
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[kk,round(v,3)] for kk,v in f.items() if v>0.01 and kk in ('neutral','smug','sad','focus','surp2','brow','annoy','aloof','frown','blink','glare','wide','eyeslit')]+[['talk',round(min(mo,1),3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{kk:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for kk,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":0,"kneeR":0})
  inside=IN0<=t<IN1
  post="WALLZ=-2.27;MSCALE(3,1);for(let i=0;i<5;i++)SITY(i);GARAGE(0);OUTSIDE(%d);BULBGLOW(1,%d);SHOWBULB(%d);FIRE(2,null);GLINT(1,0);SPARK(2,null);PROP(3,null);PROP(4,null)"%(0 if inside else 1,1 if inside else 0,1 if inside else 0)
  post+=''.join(';AVOID(%d,%s)'%(i,json.dumps(poses[i]['ik'])) for i in range(NP) if PL[i] is not FAR and not (i==X_ and t>=COL) and not (i==0 and t>=28.6) and not (i==J_ and t>=28.6))
  yog=lambda i,Y: ";use(%d);yoga(%s,{});__S.g2.updateWorldMatrix(true,true)"%(i,json.dumps(Y))
  if inside: post+=yog(0,KHUG if t<S_[3]-0.3 else KHUG2)
  mag=sm((t-MAG0)/0.8)*(1 if t<COL else 0)
  post+=";CRACK(%.3f,%.3f);HOLE(%d);%sDUST(%s);DARKMAGIC(4,%.3f,%.3f)"%(min(1,max(0,(t-MAG0-0.6)/3.4)) if t<COL else 1.0, mag if t<COL else max(0,0.6-(t-COL)*0.4), 1 if t>=COL else 0, ('ROOMSEE(1);' if (t>=COL and not inside) else ''), 'null' if t<COL else '%.3f'%(t-COL), mag, t)
  if t>=COL: post+=yog(X_,PSUP)
  if t>=28.6 and t<32.0: post+=yog(0,KHUG3)+yog(J_,JKNEEL)+";GROUNDM(3)"
  tl="null"
  if t<3.9: tl="'hammer'"
  elif t<IN0: tl="'drill'"
  post+=";TOOL(3,%s)"%tl
  post+=";SPARKS(%s,%.3f)"%("'tip'" if 4.3<=t<IN0 else "null",t)
  post+=";TEAR(4,%s)"%("%.3f"%((t-32.4)/1.4) if t>=32.4 else "null")
  post+=os.environ.get("POSTX","")
  return {"place":PL,"poses":poses,"post":post,"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR},open(sys.argv[1],'w')); print('dur',DUR)
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
