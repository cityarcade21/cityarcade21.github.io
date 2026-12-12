# 픽시의 방(콘크리트 방 회의) 90초 영상 프레임 만들기 (2026-12-12 촬영3). 대본 pixie_script.md
# python3 anim6.py <out.json> <kk 목소리 폴더> meta | all | t1,t2,..   (meta: 줄 시각·길이 → sub6.py가 씀)
# 0 케이 1 베스 2 딥다크 3 세리나. 말할 때 입은 사용자 선택 B(벌림 0.11·오므림 0.15, 미소 없음) → mk6.py의 FACES.talk
import json,math,sys,glob
import numpy as np, soundfile as sf
FPS=24; KK=sys.argv[2]
R=0.62; angs=[0,90,180,270]; FACEH=[1.56,1.57,1.66,1.57]
WHO={'kay':0,'bess':1,'dd':2,'se':3}
def pos(i,h=None): a=math.radians(angs[i]); return np.array([R*math.sin(a),FACEH[i] if h is None else h,R*math.cos(a)])
def nv(v): v=np.array(v,float); return v/np.linalg.norm(v)
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
# ---------- 팔 자세(인물 기준: x 왼쪽, y 위, z 앞) ----------
DOWN={"upperarm_l":[0.12,-1,0.02],"lowerarm_l":[0.08,-1,0.1],"upperarm_r":[-0.12,-1,0.02],"lowerarm_r":[-0.08,-1,0.1]}
RAW=dict(
 D={},
 HIP={"upperarm_l":[0.62,-0.72,-0.2],"lowerarm_l":[-0.4,-0.8,0.22],"upperarm_r":[-0.62,-0.72,-0.2],"lowerarm_r":[0.4,-0.8,0.22]},
 CROSS={"upperarm_l":[0.3,-0.85,0.45],"lowerarm_l":[-0.9,0.1,0.3],"upperarm_r":[-0.3,-0.85,0.45],"lowerarm_r":[0.9,0.15,0.3]},
 BEAT={"upperarm_l":[0.18,-0.95,0.25],"lowerarm_l":[0.1,0.35,1],"upperarm_r":[-0.18,-0.95,0.25],"lowerarm_r":[-0.1,0.35,1]},
 APART={"upperarm_l":[0.3,-0.6,0.74],"lowerarm_l":[0.05,0.45,0.9],"hand_l":[0,0.6,0.8],"upperarm_r":[-0.3,-0.6,0.74],"lowerarm_r":[-0.05,0.45,0.9],"hand_r":[0,0.6,0.8]},
 CLAP={"upperarm_l":[0.3,-0.55,0.78],"lowerarm_l":[-0.7,0.45,0.55],"hand_l":[-0.6,0.6,0.5],"upperarm_r":[-0.3,-0.55,0.78],"lowerarm_r":[0.7,0.45,0.55],"hand_r":[0.6,0.6,0.5]},
 COUNT={"upperarm_r":[-0.2,-0.95,0.2],"lowerarm_r":[0.15,0.55,0.82],"hand_r":[0.1,0.8,0.55],"upperarm_l":[0.3,-0.92,0.2],"lowerarm_l":[0.35,0.45,0.82],"hand_l":[0.3,0.6,0.7]},
 POINTW={"upperarm_r":[-0.55,-0.25,0.8],"lowerarm_r":[-0.6,0.05,0.8],"hand_r":[-0.6,0.05,0.8]},
 SHRUG={"upperarm_l":[0.3,-0.93,0.15],"lowerarm_l":[0.65,0.4,0.62],"hand_l":[0.7,0.5,0.5],"upperarm_r":[-0.3,-0.93,0.15],"lowerarm_r":[-0.65,0.4,0.62],"hand_r":[-0.7,0.5,0.5]},
 BOTTLE={"upperarm_r":[-0.25,-0.7,0.65],"lowerarm_r":[-0.1,0.55,0.83],"hand_r":[-0.1,0.7,0.7]},
 BOTTLE2={"upperarm_r":[-0.3,-0.6,0.72],"lowerarm_r":[-0.3,0.7,0.65],"hand_r":[-0.3,0.85,0.45]},
 UP={"upperarm_l":[0.3,0.94,0.15],"lowerarm_l":[0.12,1,0.12],"hand_l":[0.1,1,0.1],"upperarm_r":[-0.3,0.94,0.15],"lowerarm_r":[-0.12,1,0.12],"hand_r":[-0.1,1,0.1]},
 POINTUP={"upperarm_l":[0.35,0.6,0.7],"lowerarm_l":[0.2,0.9,0.4],"hand_l":[0.2,0.95,0.3],"upperarm_r":[-0.35,0.6,0.7],"lowerarm_r":[-0.2,0.9,0.4],"hand_r":[-0.2,0.95,0.3]},
 LAND={"upperarm_l":[0.65,-0.55,0.3],"lowerarm_l":[0.6,0.2,0.7],"upperarm_r":[-0.65,-0.55,0.3],"lowerarm_r":[-0.6,0.2,0.7]},
 PREP={"upperarm_l":[0.15,-0.8,0.55],"lowerarm_l":[0.1,-0.4,0.9],"upperarm_r":[-0.15,-0.8,0.55],"lowerarm_r":[-0.1,-0.4,0.9]},
 STACK={"upperarm_l":[0.25,-0.75,0.6],"lowerarm_l":[-0.35,0.05,0.94],"hand_l":[-0.35,0.05,0.94],"upperarm_r":[-0.25,-0.6,0.75],"lowerarm_r":[0.35,0.3,0.9],"hand_r":[0.35,0.3,0.9]},
 PUSH={"upperarm_l":[0.25,-0.55,0.8],"lowerarm_l":[-0.05,0.55,0.84],"hand_l":[0,0.95,0.3],"upperarm_r":[-0.25,-0.55,0.8],"lowerarm_r":[0.05,0.55,0.84],"hand_r":[0,0.95,0.3]},
 SNAP={"upperarm_r":[-0.35,-0.75,0.55],"lowerarm_r":[-0.2,0.85,0.5],"hand_r":[-0.2,0.95,0.25]},
 CLAPUP={"upperarm_l":[0.25,0.88,0.4],"lowerarm_l":[-0.55,0.7,0.45],"hand_l":[-0.6,0.7,0.3],"upperarm_r":[-0.25,0.88,0.4],"lowerarm_r":[0.55,0.7,0.45],"hand_r":[0.6,0.7,0.3]},
 UPOPEN={"upperarm_l":[0.45,0.85,0.25],"lowerarm_l":[0.3,0.9,0.3],"hand_l":[0.25,0.95,0.2],"upperarm_r":[-0.45,0.85,0.25],"lowerarm_r":[-0.3,0.9,0.3],"hand_r":[-0.25,0.95,0.2]},
 GR={"upperarm_r":[-0.3,-0.88,0.3],"lowerarm_r":[-0.25,0.2,1],"hand_r":[-0.2,0.35,1]},
 GRL={"upperarm_r":[-0.35,-0.92,0.12],"lowerarm_r":[-0.5,0.65,0.55],"hand_r":[-0.45,0.75,0.45],"upperarm_l":[0.3,-0.92,0.2],"lowerarm_l":[0.35,0.45,0.82],"hand_l":[0.3,0.6,0.7]},
 WIDE={"upperarm_l":[0.45,-0.85,0.25],"lowerarm_l":[0.5,0.6,0.62],"hand_l":[0.45,0.7,0.55],"upperarm_r":[-0.45,-0.85,0.25],"lowerarm_r":[-0.5,0.6,0.62],"hand_r":[-0.45,0.7,0.55]},
)
HANDS=dict(D=('relax','relax'),HIP=('relax','relax'),CROSS=('soft','soft'),BEAT=('soft','soft'),APART=('open','open'),CLAP=('open','open'),COUNT=('open','v'),
 POINTW=('relax','point'),SHRUG=('open','open'),BOTTLE=('relax','grip'),BOTTLE2=('relax','grip'),PICK=('relax','grip'),UP=('open','open'),POINTUP=('point','point'),LAND=('open','open'),
 PREP=('soft','soft'),STACK=('open','open'),PUSH=('open','open'),SNAP=('relax','v'),CLAPUP=('open','open'),UPOPEN=('open','open'),GR=('relax','open'),GRL=('open','open'),WIDE=('open','open'))
def A(d):
  r={k:list(v) for k,v in DOWN.items()}; r.update(d)
  for s in 'lr': r.setdefault('hand_'+s,r['lowerarm_'+s])
  return {k:nv(v) for k,v in r.items()}
# 팔은 "손이 갈 자리"(어깨 기준, 팔 길이 단위, 인물 기준 x 왼쪽 y 위 z 앞)로 정하고 mk6.py의 IKAPPLY가 팔꿈치를 풀어 놓는다
# 한 팔: t 손목 자리, p 팔꿈치가 나갈 쪽, hd 손 방향, hu 손바닥 방향(None이면 안 정함), cl 어깨 올림(도)
FA=0.52
def fk(u,f,h,s):
  u,f=nv(u),nv(f); t=FA*u+(1-FA)*f; n=t/np.linalg.norm(t); E=FA*u; p=E-np.dot(E,n)*n
  if np.linalg.norm(p)<0.03: p=np.array([1.0 if s=='l' else -1.0,-1,0])
  return dict(t=t,p=nv(p),hd=nv(h),hu=None,cl=0.0)
def side(t,p,hd,hu=None,cl=0.0): return dict(t=np.array(t,float),p=nv(p),hd=nv(hd),hu=None if hu is None else nv(hu),cl=float(cl))
def mir(k): return dict(t=k['t']*[-1,1,1],p=k['p']*[-1,1,1],hd=k['hd']*[-1,1,1],hu=None if k['hu'] is None else k['hu']*[-1,1,1],cl=k['cl'])
def both(l): return {'l':l,'r':mir(l)}
P={}
for k,v in RAW.items():
  a=A(v); P[k]={s:fk(a['upperarm_'+s],a['lowerarm_'+s],a['hand_'+s],s) for s in 'lr'}
# 새로 손 자리로 정한 자세(2026-12-12 촬영3 사용자: 손뼉·팔 올림·생수병·세리나 팔 어색)
P['UP']=both(side([0.3,0.94,0.14],[1,0.1,-0.2],[0.25,1,0.18],None,14))
P['POINTUP']=both(side([0.16,0.84,0.5],[1,-0.4,0],[0.12,0.88,0.5],None,9))
P['UPOPEN']=both(side([-0.06,0.86,0.3],[1,0.15,-0.1],[-0.05,1,0.25],[-1,0,0],14))
P['CLAPUP']=both(side([-0.22,0.82,0.36],[1,0.2,-0.1],[-0.02,1,0.2],[1,0,0],10))   # 손동작개선2: hu는 손등 쪽이라 왼손은 +x(예전 -x는 손등끼리 맞닿았음)   # 손이 맞닿게(손동작개선1)
P['APART']=both(side([0.03,-0.12,0.6],[1,-1,-0.3],[-0.15,0.55,0.8],[-1,0,0]))
P['CLAP']=both(side([-0.212,-0.11,0.61],[1,-1,-0.3],[0,0.55,0.8],[1,0,0]))   # 손동작개선2: 손바닥끼리(예전엔 손등끼리), 손가락 엇갈림 없게 0.212   # 손끝이 안으로 엇갈리지 않고 손바닥이 맞닿게
P['PREP']=both(side([0.08,-0.8,0.5],[0.3,-1,-0.2],[0.05,-0.6,0.8]))
P['LAND']={'l':side([0.72,-0.25,0.5],[0.2,-1,-0.3],[0.8,0,0.6]),'r':side([0.02,-0.95,0.32],[-1,-0.2,0],[0,-0.7,0.7])}
P['POINTW']={'l':P['D']['l'],'r':side([-0.48,-0.04,0.66],[-0.3,-1,0.1],[-0.5,0.12,0.85])}
P['CROSS']={'l':side([-0.36,-0.42,0.42],[0.5,-1,0.1],[-1,0.05,-0.15],[0,0.15,1]),'r':side([0.36,-0.33,0.5],[-0.5,-1,0.1],[1,0.05,-0.15],[0,0.15,1])}   # 팔짱: 손이 반대 팔 위에 얹힘(손목 36·43°). 1화·2화에는 사용자 요청으로 안 씀
P['SNAP']={'l':P['D']['l'],'r':side([-0.14,0.06,0.68],[-1,-0.3,0.3],[-0.1,1,0.6])}   # 위팔이 가슴을 뚫지 않게 팔꿈치를 밖으로(손목 57°)
P['BOTTLE']={'l':P['D']['l'],'r':side([0.1,-0.3,0.72],[-0.3,-1,0],[0.15,0.05,1],[-1,0,0])}
P['BOTTLE2']={'l':P['D']['l'],'r':side([0.14,-0.18,0.7],[-0.3,-1,0],[0.15,0.25,1],[-1,0,0])}
P['STACK']={'l':side([-0.06,-0.32,0.72],[0.6,-1,0],[-0.5,0.05,0.85],[0,1,0.05]),'r':side([0.06,-0.2,0.74],[-0.6,-1,0],[0.5,0.05,0.85],[0,1,0.05])}   # 손바닥 아래로 위아래 포개기
P['PICK']={'l':side([0.25,-0.75,0.45],[1,0,-0.3],[0.2,-0.5,0.8]),'r':side([0.02,-0.95,0.35],[-0.5,0,-0.3],[0,-1,0.3],[-1,0,0])}
# ---------- 목소리 ----------
L=json.load(open(KK+'/lines.json')); aud={}; env={}
for n in range(len(L)):
  f=sorted(glob.glob(f'{KK}/l{n:02d}_*.wav'))[0]; a,sr=sf.read(f); aud[n]=(a,sr)
  hop=sr//FPS; k=len(a)//hop; r=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(k)]); env[n]=np.clip(r/(np.percentile(r,90)+1e-6),0,1.2)
dur=lambda n: len(aud[n][0])/aud[n][1]
spk_of=lambda n: WHO[L[n][0]]
# ---------- 시간표 ----------
lines=[]; beats=[]   # beats: (시작, 이름)
t=1.0; PAD=0.85
def say(n,gap):
  global t; lines.append((t,t+dur(n),n)); t0=t; t+=dur(n)+gap+PAD; return t0
ARM=[[(0,'D',0.5)] for _ in range(4)]; FACE=[[(0,{'neutral':1},0.5)] for _ in range(4)]
LOOKK=[[] for _ in range(4)]; KNEE=[[(0,0,0.5)] for _ in range(4)]; JUMPS=[[] for _ in range(4)]; HOPS=[]
EXTRA=[]   # (t0,t1,i,kind)
def arm(i,tk,nm,tr=0.45): ARM[i].append((tk,nm,tr))
def face(i,tk,f,tr=0.4): FACE[i].append((tk,f,tr))
def look(i,tk,tgt,tr=0.5): LOOKK[i].append((tk,tgt,tr))
def jump(i,tk,h): JUMPS[i].append((tk,h))
CAMS=[]   # (컷 시각, 카메라)
CLAPS=[]   # 손뼉 소리 시각
LEAN1=[(0,0,0.5)]   # 베스 허리 숙임(도)
def cam(tk,c): CAMS.append((tk,c))
# 0 케이: 비상 회의(손뼉 한 번, 손가락 셋)
b=t; cam(0,(196,202,3.2,2.3,1.68,'g',(0,'m'),30,17))
for i in (1,2,3): arm(i,0,['D','HIP','CROSS','D'][i])
face(0,b,{'focus':1}); arm(0,b-0.2,'APART',0.25); arm(0,b+0.15,'CLAP',0.12); CLAPS.append(b+0.25); arm(0,b+0.45,'APART',0.2); arm(0,b+1.4,'COUNT',0.4); arm(0,b+dur(0)+0.2,'D',0.6)
say(0,0.6)
# 1 세리나: 문은 원래 없었다(팔짱 → 벽 가리키기)
b=t; cam(b-0.25,(110,112,3.0,1.65,1.65,(3,'m'),(3,'m'),18,16))
arm(3,b-0.3,'CROSS'); arm(3,b+1.6,'POINTW',0.5); look(3,b+1.5,'wallR',0.5); look(3,b+dur(1)+0.2,None,0.5); face(3,b,{'neutral':1,'smug':0.3}); face(0,b,{'neutral':1}); arm(3,b+dur(1)+0.3,'CROSS',0.6)
say(1,0.5)
# 2 베스: 바닥 생수병 줍기 → 세워 쥐고 손목으로 흔들기 → 으쓱
b=t; cam(b-1.5,(250,248,3.1,1.5,1.62,(1,1.2),(1,'f'),22,14))
pk=b-1.3; arm(1,pk,'PICK',0.55); KNEE[1].append((pk,72,0.55)); LEAN1.append((pk,38,0.55)); look(1,pk,'floor',0.4)
EXTRA.append((pk+0.55,b+dur(2)-1.4,1,'bottle'))
arm(1,pk+0.75,'BOTTLE',0.6); KNEE[1].append((pk+0.75,0,0.6)); LEAN1.append((pk+0.75,0,0.6)); look(1,pk+0.9,None,0.5)
EXTRA.append((b+0.5,b+2.2,1,'bshake'))
arm(1,b+dur(2)-1.4,'SHRUG',0.5); face(1,b,{'sad':0.35}); face(1,b+dur(2)-2.0,{'focus':0.6,'sad':0.3}); arm(1,b+dur(2)+0.4,'D',0.6); face(1,b+dur(2)+0.4,{'neutral':1})
say(2,0.4)
# 3 딥다크: Schlecht.(허리에 손, 끄덕)
b=t; cam(b-0.25,(338,338,3.0,1.75,1.75,(2,'f'),(2,'f'),11,10))
arm(2,b-0.4,'HIP'); EXTRA.append((b+0.1,b+1.0,2,'nod')); face(2,b,{'neutral':1,'focus':0.3})
say(3,0.9)
# 4 케이: 천장! (두 팔로 천장 가리킴)
b=t; cam(b-0.25,(160,164,3.3,1.7,1.6,(0,'m'),(0,1.75),22,26))
face(0,b,{'smug':0.35}); arm(0,b+1.7,'POINTUP',0.5); face(0,b+1.7,{'surp2':0.8,'focus':0.2}); look(0,b+1.9,'up')
for i in (1,2,3): look(i,b+2.2,'up',0.7); look(i,b+dur(4)+0.4,None,0.5)
say(4,0.3)
# 5 케이 점프 두 번(손 뻗음) → Nope
b=t; cam(b-0.15,(198,200,3.4,1.45,1.5,(0,1.45),(0,1.5),34,30))
look(0,b+0.2,'up'); arm(0,b+0.05,'PREP',0.25); face(0,b,{'focus':1})
jump(0,b+0.45,0.32); arm(0,b+0.42,'UP',0.18); arm(0,b+1.05,'PREP',0.25)
jump(0,b+1.75,0.36); arm(0,b+1.72,'UP',0.18); arm(0,b+2.4,'D',0.4)
t=b+2.75; look(0,t-0.3,None,0.4); face(0,t,{'sad':0.4,'focus':0.2})
cam(t-0.2,(202,202,3.1,1.65,1.65,(0,'m'),(0,'f'),17,13))
arm(0,t+0.3,'SHRUG',0.4); arm(0,t+dur(5)+0.2,'D',0.6)
say(5,0.8)
# 6 세리나: 해 볼게(어깨 돌리고 무릎 굽힘)
b=t; cam(b-0.25,(112,108,3.3,1.45,1.35,(3,'m'),(3,1.2),20,30))
face(3,b,{'focus':0.7,'smug':0.3}); EXTRA.append((b+0.2,b+dur(6)+0.6,3,'shoulder')); face(0,b,{'neutral':1})
say(6,0.2)
# 7 세리나 큰 점프 → 착지 출렁·휘청 → school was a long time ago
b=t; KNEE[3].append((b-0.2,22,0.4)); arm(3,b,'PREP',0.4); look(3,b+0.2,'up')
cam(b+0.1,(110,112,3.6,1.45,1.5,(3,1.5),(3,1.5),38,36))
jump(3,b+0.9,0.5); arm(3,b+0.86,'UP',0.18); KNEE[3].append((b+0.85,0,0.1))
tl=b+0.9+2*math.sqrt(2*0.5/9.8); arm(3,tl-0.05,'LAND',0.15); face(3,tl,{'surp2':0.8,'focus':0.3}); EXTRA.append((tl,tl+1.4,3,'wobble')); look(3,tl,None,0.4)
for i in (0,1,2): face(i,tl+0.1,{'surp2':0.6})
t=tl+1.5; arm(3,t,'D',0.7); face(3,t,{'sad':0.3,'neutral':1})
cam(t-0.2,(68,70,3.0,1.65,1.65,(3,'m'),(3,'f'),17,13))
for i in (0,1,2): face(i,t+0.5,{'neutral':1})
say(7,0.6)
# 8 베스: 어깨 위에 서서 탑 쌓기(손바닥 쌓는 손짓)
b=t; cam(b-0.25,(292,290,3.0,1.6,1.62,(1,'m'),(1,'m'),18,15))
face(1,b,{'focus':0.5}); arm(1,b+0.8,'STACK',0.5); EXTRA.append((b+0.8,b+4.6,1,'stack')); arm(1,b+4.8,'GRL',0.5); arm(1,b+dur(8)+0.3,'D',0.6)
say(8,0.5)
# 9 케이: 절대 안 돼(두 손으로 막으며 고개 저음)
b=t; cam(b-0.25,(202,200,3.0,1.6,1.62,(0,'m'),(0,'f'),17,13))
face(0,b,{'surp2':0.7}); arm(0,b+0.6,'PUSH',0.35); EXTRA.append((b+0.6,b+2.2,0,'shake')); face(0,b+2.0,{'focus':0.7}); arm(0,b+dur(9)+0.3,'D',0.6)
say(9,0.5)
# 10 딥다크: 픽시가 보고 있다(전구 올려다봄, 셋 얼어붙음)
b=t; cam(b-0.25,(18,22,3.0,1.35,1.45,(2,'f'),(2,'f'),13,12))
look(2,b-0.1,'bulb',0.8); face(2,b,{'neutral':1,'focus':0.4})
for i in (0,1,3): face(i,b+1.8,{'surp2':1},0.25); look(i,b+2.0,'bulb',0.6); KNEE[i].append((b+1.8,4,0.25))
t0=say(10,1.0)
look(2,t0+dur(10)+0.3,None,0.6)
for i in (0,1,3): look(i,t0+dur(10)+0.6,None,0.5); KNEE[i].append((t0+dur(10)+0.6,0,0.4))
# 11 세리나: 쇼를 원한다(손가락 튕김)
b=t; cam(b-0.25,(68,72,3.0,1.65,1.65,(3,'m'),(3,'f'),16,13))
face(3,b,{'focus':0.6}); arm(3,b+1.3,'SNAP',0.35); face(3,b+1.6,{'smug':0.5}); arm(3,b+dur(11)+0.2,'D',0.6)
for i in (0,1,2): face(i,b+0.5,{'neutral':1})
say(11,0.4)
# 12 베스: 쇼 할 수 있어! 다 같이(통통 뛰며 손뼉)
b=t; cam(b-0.25,(250,250,3.2,1.6,1.6,(1,'m'),(1,1.4),20,24))
face(1,b,{'surp2':0.6,'focus':0.2}); hop0=b+0.6
for k in range(int((dur(12)-0.4)/0.55)): jump(1,hop0+k*0.55,0.07); arm(1,hop0+k*0.55-0.1,'APART',0.12); arm(1,hop0+k*0.55+0.12,'CLAP',0.1); CLAPS.append(hop0+k*0.55+0.2)
arm(1,b+dur(12)+0.2,'D',0.3)
say(12,0.2)
# 13 다 같이 점프 + 머리 위 손뼉(딥다크는 작게 한 번), 전구 깜빡
b=t; cam(b-0.1,(14,40,3.7,2.1,2.0,(0,1.3,0),(0,1.35,0),40,38)); EXTRA.append((b+0.5,b+4.6,-1,'flicker'))
for i,h in ((0,0.3),(1,0.36),(3,0.32)):
  for k in range(3):
    tk=b+0.5+k*1.35+[0,0.06,0,0.03][i]; jump(i,tk,h); arm(i,tk-0.32,'UPOPEN',0.2); arm(i,tk+0.18,'CLAPUP',0.1); CLAPS.append(tk+0.26); arm(i,tk+0.32,'UPOPEN',0.1)
  arm(i,b+4.7,'D',0.6); face(i,b,{'focus':0.6,'surp2':0.4})
jump(2,b+1.85,0.08); arm(2,b+1.55,'UPOPEN',0.3); arm(2,b+2.0,'CLAPUP',0.12); CLAPS.append(b+2.1); arm(2,b+2.6,'HIP',0.6)
t=b+5.6
# 14 딥다크 Gut. / 케이 Did that work? (눈썹 올린 채 서로 바라봄)
b=t; cam(b-0.3,(336,336,3.0,1.75,1.75,(2,'f'),(2,'f'),11,10.5)); face(2,b,{'neutral':1,'smug':0.2})
say(13,0.5)
b=t; cam(b-0.25,(200,196,3.0,1.68,1.7,(0,'f'),(0,'m'),13,19))
for i in range(4): face(i,b-0.2,{'surp2':0.9})
say(14,0.0)
DUR=t+3.2
for i in range(4): look(i,b+dur(14)+0.3,'cross',0.6)
# ---------- 계산 ----------
for KS in ARM+FACE+LOOKK+KNEE+[LEAN1]: KS.sort(key=lambda k:k[0])
CAMS.sort(key=lambda c:c[0])
def track(keys,t,blend,init):
  cur=init
  for (k0,v,tr) in keys:
    x=sm((t-k0)/max(tr,1e-3))
    if x<=0: break
    cur=blend(cur,v,x)
  return cur
def slerp_t(a,b,x):   # 손 자리: 방향은 돌려서, 길이는 따로 섞음(내렸다 올릴 때 팔이 접히지 않게)
  la,lb=np.linalg.norm(a),np.linalg.norm(b); ua,ub=a/la,b/lb; c=float(np.clip(np.dot(ua,ub),-1,1))
  if c>0.9995: u=ua*(1-x)+ub*x
  else:
    if c<-0.95: mid=nv(np.array([0,0,1.0])-np.dot([0,0,1.0],ua)*ua); return slerp_t(a,mid*(la+lb)/2,2*x) if x<0.5 else slerp_t(mid*(la+lb)/2,b,2*x-1)
    th=math.acos(c); u=(math.sin((1-x)*th)*ua+math.sin(x*th)*ub)/math.sin(th)
  return nv(u)*(la*(1-x)+lb*x)
def blend_arm(a,nm,x):
  r={}
  for sd in 'lr':
    A0,B0=a[sd],P[nm][sd]
    if A0['hu'] is not None and B0['hu'] is not None: hu=A0['hu']*(1-x)+B0['hu']*x
    else: hu=B0['hu'] if x>0.5 else A0['hu']
    r[sd]=dict(t=slerp_t(A0['t'],B0['t'],x),p=A0['p']*(1-x)+B0['p']*x,hd=A0['hd']*(1-x)+B0['hd']*x,hu=hu,cl=A0['cl']*(1-x)+B0['cl']*x)
  return r
def blend_face(a,f,x):
  r={k:v*(1-x) for k,v in a.items()}
  for k,v in f.items(): r[k]=r.get(k,0)+v*x
  return r
def hand_at(i,t):
  h=HANDS['D']
  for (k0,nm,tr) in ARM[i]:
    if t>=k0+tr*0.5: h=HANDS[nm]
  return h
G=9.8; LEG=0.85
def jumpstate(i,t):   # (몸 높이 m, 무릎 각도)
  y=0; kn=0
  for (tk,h) in JUMPS[i]:
    Ta=2*math.sqrt(2*h/G); cr=min(0.32,0.12+h*0.5); kc=min(32,12+h*60)
    if tk-cr<=t<tk: kn=max(kn,kc*sm((t-(tk-cr))/(cr*0.8)))
    elif tk<=t<tk+Ta: s=t-tk; y=max(y,h*4*(s/Ta)*(1-s/Ta)); kn=max(kn,kc*(1-sm(s/0.08))+6)
    elif tk+Ta<=t<tk+Ta+0.6: s=t-tk-Ta; kn=max(kn,kc*1.1*math.sin(min(1,s/0.12)*math.pi/2)*(1-sm((s-0.1)/0.5)))
  return y,kn
def knee_base(i,t): return track(KNEE[i],t,lambda a,v,x:a*(1-x)+v*x,0)
# 가슴 출렁임: 몸통 높이의 가속도로 움직이는 감쇠 용수철(dm 단위)
SIM={}
for i in range(4):
  dt=1/480; n=int((t+3)/dt)+2; ys=np.zeros(n)
  for k in range(n):
    tt=k*dt; y,kn=jumpstate(i,tt); kb=knee_base(i,tt); kk=math.radians(max(kn,0)+kb); ys[k]=y-LEG*(1-math.cos(kk))
  acc=np.gradient(np.gradient(ys,dt),dt); acc=np.convolve(acc,np.ones(9)/9,'same')
  w=2*math.pi*[3.0,3.3,2.6,2.9][i]; z=0.22; x=0; v=0; out=np.zeros(n)
  for k in range(n):
    a=-w*w*x-2*z*w*v-acc[k]; v+=a*dt; x+=v*dt; out[k]=x
  SIM[i]=(dt,np.clip(out*10*[1.0,1.0,1.15,1.0][i],-0.36,0.34))
def bounce(i,t): dt,o=SIM[i]; return float(o[min(int(t/dt),len(o)-1)])
def mouth(i,t):
  m=0
  for (t0,t1,n) in lines:
    if spk_of(n)==i and t0<=t<t1: k=int((t-t0)*FPS); e=env[n]; m=max(m,e[min(k,len(e)-1)])
  return m
def speaker_at(t):   # 지금 말하는(또는 마지막으로 말한) 사람
  s=lines[0]
  for l in lines:
    if t>=l[0]-0.3: s=l
  return s
def camera_at(t):
  k=max(j for j,(tk,_) in enumerate(CAMS) if t>=tk or j==0); t0,c=CAMS[k]; t1=CAMS[k+1][0] if k+1<len(CAMS) else DUR
  u=(t-t0)/(t1-t0); x=sm(u*1.15)
  def tp(T):
    if T=='g': return np.array([0,1.2,0.0])
    if len(T)==3: return np.array(T,float)
    i,kk=T
    if kk=='f': return pos(i)
    if kk=='m': return pos(i,1.38)
    return pos(i,kk)
  ang=c[0]+(c[1]-c[0])*u; a=math.radians(ang); h=c[3]+(c[4]-c[3])*x
  cp=np.array([c[2]*math.sin(a),h,c[2]*math.cos(a)]); tg=tp(c[5])*(1-x)+tp(c[6])*x; fov=c[7]+(c[8]-c[7])*x
  sh=lambda s,amp: amp*np.array([math.sin(s*1.3+0.4)+0.5*math.sin(s*2.9),0.6*math.sin(s*1.7+1.1),math.sin(s*1.1+2.0)])
  return cp+sh(t,0.01),tg+sh(t+5,0.003*(30/fov)),fov,ang
BULB=np.array([0,2.27,0])
def wall(i):
  a=math.radians(angs[i]); X=np.array([-math.cos(a),0,math.sin(a)]); Z=np.array([-math.sin(a),0,-math.cos(a)]); return pos(i)+2.5*(-0.55*X+0.83*Z)
def look_default(i,t,cang):
  s=speaker_at(t); sp=spk_of(s[2])
  if sp!=i: return pos(sp)
  others=[j for j in range(4) if j!=i]; j=min(others,key=lambda j:abs(((angs[j]-cang)+180)%360-180)); return pos(j)
def look_at(i,t,cang):
  base=look_default(i,t,cang); cur=base
  for (k0,v,tr) in LOOKK[i]:
    x=sm((t-k0)/tr)
    if x<=0: break
    tgt=base if v is None else (pos(i)*np.array([0.55,0,0.55]) if v=='floor' else wall(i) if v=='wallR' else np.array([pos(i)[0]*0.1,2.9,pos(i)[2]*0.1]) if v=='up' else BULB if v=='bulb' else pos([2,3,0,1][i]) if v=='cross' else v)
    cur=cur*(1-x)+tgt*x
  return cur
def frame(t):
  cp,tg,fov,cang=camera_at(t); poses=[]; post=[]
  for i in range(4):
    arms=track(ARM[i],t,blend_arm,{sd:dict(P['D'][sd]) for sd in 'lr'})
    talking=mouth(i,t)>0 or any(spk_of(n)==i and t0-0.2<=t<t1+0.2 for t0,t1,n in lines)
    if talking:
      for side in 'lr':
        if arms[side]['t'][1]>-0.55 and arms[side]['t'][1]<0.3:
          ph=t*2*math.pi*0.7+(0 if side=='r' else 1.9)+i
          arms[side]=dict(arms[side]); arms[side]['t']=arms[side]['t']+np.array([0.025*math.sin(ph),0.04*math.sin(ph*1.37),0])
    lean=[0,0,0]; yaw=0; pit=1.5*math.sin(t*2*math.pi*0.35+i*2)+(1.2*math.sin(t*2*math.pi*1.1+i) if talking else 0); tilt=0
    for (t0,t1,who,kind) in EXTRA:
      if who!=i or not (t0<=t<t1): continue
      u=(t-t0)/(t1-t0); e=sm(u/0.15)*(1-sm((u-0.85)/0.15)); s=t-t0
      if kind=='nod': pit+=9*math.sin(math.pi*min(1,s/0.45))*e
      if kind=='shake': yaw+=13*math.sin(2*math.pi*2.4*s)*e
      if kind=='shoulder': lean=[3*math.sin(2*math.pi*1.1*s)*e,0,5*math.sin(2*math.pi*0.9*s)*e]; tilt+=4*math.sin(2*math.pi*0.9*s+1)*e
      if kind=='wobble': lean=[6*math.sin(2*math.pi*1.6*s)*math.exp(-s*1.6),0,9*math.sin(2*math.pi*1.25*s+0.4)*math.exp(-s*1.4)]
      if kind=='stack':
        k=0.5+0.5*math.sin(2*math.pi*1.0*s-math.pi/2)
        for sd,kk in (('l',k),('r',1-k)): arms[sd]=dict(arms[sd]); arms[sd]['t']=arms[sd]['t']+np.array([0,0.16*kk*e,0])
      if kind=='bshake':
        arms['r']=dict(arms['r']); w_=math.sin(2*math.pi*3.2*s)*e; arms['r']['hd']=arms['r']['hd']+np.array([0,0.45*w_,0]); arms['r']['t']=arms['r']['t']+np.array([0,0.025*w_,0])
    if i==1: lean=[lean[0]+track(LEAN1,t,lambda a,v,x:a*(1-x)+v*x,0),lean[1],lean[2]]
    jy,jk=jumpstate(i,t); kb=knee_base(i,t)
    f=track(FACE[i],t,blend_face,{'neutral':1}); mo=mouth(i,t)
    fm=[[k,round(v,3)] for k,v in f.items() if v>0.01]+[['talk',round(mo,3)]]
    hl,hr=hand_at(i,t); tgt=look_at(i,t,cang)
    poses.append({"look":[round(x,4) for x in tgt],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in arms[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},"hl":hl,"hr":hr,"fm":fm,
      "lean":[round(x,2) for x in lean],"extra":[round(yaw,2),round(pit,2),round(tilt,2)],"kneeL":round(jk+kb+(6 if i==3 else 0),2),"kneeR":round(jk+kb+(6 if i==0 else 0),2)})
    post.append("JUMP(%d,%.4f);BOUNCE(%d,%.4f)"%(i,jy,i,bounce(i,t)))
  bot=any(who==1 and kind=='bottle' and t0<=t<t1 for t0,t1,who,kind in EXTRA)
  fl=1.0
  for (t0,t1,who,kind) in EXTRA:
    if kind=='flicker' and t0<=t<t1:
      s=t-t0; fl=0.25 if (int(s*14)%5==0 or 1.6<s<1.75 or 3.1<s<3.3) else 1.0
  post.append("BOTTLE(1,%d);BULB(%.2f)"%(bot,fl))
  return {"R":R,"angs":angs,"poses":poses,"post":";".join(post),"cam":[round(x,4) for x in cp],"tgt":[round(x,4) for x in tg],"fov":round(fov,3)}
mode=sys.argv[3] if len(sys.argv)>3 else 'all'
if mode=='meta':
  LANDS=[(tk+2*math.sqrt(2*h/G),h) for i in range(4) for tk,h in JUMPS[i]]
  json.dump({'cuts':[c[0] for c in CAMS],'lines':lines,'dur':DUR,'claps':CLAPS,'lands':LANDS},open(sys.argv[1],'w')); print('dur',round(DUR,2),'frames',int(DUR*FPS))
else:
  ts=[float(x) for x in mode.split(',')] if mode!='all' else [f/FPS for f in range(int(FPS*DUR))]
  json.dump([frame(t) for t in ts],open(sys.argv[1],'w')); print(len(ts))
