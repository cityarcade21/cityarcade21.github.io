# 세리나 EP.1 인물 프레임 장면 만들기: 장면 4개(소개·화염 벽·유성우·화염 고리)의 팔 동작 + 표정 + 목소리 크기에 맞춘 입 벌림
# 실행: python3 make_anim.py <작업폴더>   (작업폴더/voice/v1~4.wav 필요, 결과 작업폴더/anim2.json → gallery/run.py로 찍음)
import json,math,sys,os,numpy as np,soundfile as sf
W=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__))
skill=json.load(open(HERE+'/../../characters/makehuman/ember/skill_pose.json'))[0]['o']['post']
head=skill.split("aim('upperarm_l'")[0]          # 다리 모으기 + aim 함수
GREEN="__S.sc.background=new __S.T.Color(0x00ff00);__S.sc.fog=null;__S.floor.visible=false;if(__S.blob)__S.blob.visible=false;"   # 초록 배경(나중에 뺌)
orbc=skill[skill.index("__S.g2.updateWorldMatrix(true,true);{const sc=__S.sc;"):]     # 손바닥 불씨
noorb="{const sc=__S.sc;for(const nm of ['orb','orb_l','orb_r']){const o=sc.getObjectByName(nm);if(o)sc.remove(o)}}"
RL={'upperarm_l':[0.14,-1,0.06],'lowerarm_l':[0.06,-1,0.18],'hand_l':[0.06,-1,0.18]}
REST={**RL,**{k.replace('_l','_r'):[-v[0],v[1],v[2]] for k,v in RL.items()}}   # 팔 내린 자세
CH={'upperarm_l':'lowerarm_l','lowerarm_l':'hand_l','hand_l':'middle_01_l','upperarm_r':'lowerarm_r','lowerarm_r':'hand_r','hand_r':'middle_01_r'}
# 장면별 목표 자세(뼈가 향할 방향: x 왼쪽+ · y 위 · z 앞)
T=[{'upperarm_r':[-0.3,-0.9,0.35],'lowerarm_r':[0.85,0.35,0.45],'hand_r':[0.9,0.35,0.1]},   # 손을 가슴에
   {'upperarm_l':[0.35,-0.1,1],'lowerarm_l':[0.12,0.05,1],'hand_l':[0.05,0.75,0.65],'upperarm_r':[-0.35,-0.1,1],'lowerarm_r':[-0.12,0.05,1],'hand_r':[-0.05,0.75,0.65]},   # 두 손 앞으로
   {'upperarm_r':[-0.3,1,0.2],'lowerarm_r':[-0.1,1,0.15],'hand_r':[0,1,0.1]},   # 한 팔 위로
   {'upperarm_l':[0.8,-1,0.25],'lowerarm_l':[0.8,-0.9,0.4],'hand_l':[0.9,-0.5,0.4],'upperarm_r':[-0.8,-1,0.25],'lowerarm_r':[-0.8,-0.9,0.4],'hand_r':[-0.9,-0.5,0.4]}]   # 두 팔 벌림
ORB=[None,['l','r'],['r'],['l','r']];CAM=[(3.7,1.2),(3.7,1.2),(4.1,1.35),(4.7,1.15)]
EXP=[{'mouth-corner-puller':0.5,'eyebrows-left-up':0.45,'eyebrows-right-up':0.45,'eyebrows-left-inner-up':0.3,'eyebrows-right-inner-up':0.3},
     {'eyebrows-left-down':0.5,'eyebrows-right-down':0.5,'eye-left-slit':0.2,'eye-right-slit':0.2},
     {'mouth-corner-puller':0.6,'eyebrows-left-up':0.6,'eyebrows-right-up':0.6,'eye-left-opened-up':0.3,'eye-right-opened-up':0.3},
     {'mouth-corner-puller':0.55,'eye-left-slit':0.3,'eye-right-slit':0.3,'eyebrows-left-up':0.5}]
FPS=24;D=[3.4,2.9,2.6,3.3];M0=[0.6,0.25,0.25,0.25];MD=0.5;st=[0,3.4,6.3,8.9]   # compose.py의 SC와 같은 값
BLINK=[2.2,1.9,1.9,2.4];VOICE=0.15;MOUTH=0.38   # 목소리 시작(초)·입 최대 벌림
def nz(v):
    l=math.sqrt(sum(x*x for x in v));return [x/l for x in v]
def shot(s,p):
    e=(p/12)**2*(3-2*p/12);post=head
    for b in CH:
        a=REST[b];c=T[s].get(b,a)
        if b.startswith('hand') and b not in T[s]: continue
        post+=f"aim('{b}','{CH[b]}',{json.dumps([round(x,4) for x in nz([a[k]*(1-e)+c[k]*e for k in range(3)])])});"
    if ORB[s] and p>=8: post+=orbc.replace("for(const s of ['l','r'])","for(const s of "+json.dumps(ORB[s])+")")
    else: post+="__S.g2.updateWorldMatrix(true,true);"+noorb
    d,ty=CAM[s]
    return {'P':{'spine':[6,0,0]} if s==1 else {},'mood':'day','o':dict(d=d,ty=ty,yaw=0,post=post+GREEN,hl='open' if s in(1,3) else 'relax',hr='open')}
env=[]
for i in range(4):
    v,sr=sf.read(f'{W}/voice/v{i+1}.wav');w=int(sr/FPS)
    r=np.array([np.sqrt((v[k*w:(k+1)*w]**2).mean()) for k in range(len(v)//w)]);env.append(np.clip(r/np.percentile(r,95),0,1.15))
N=int(round(sum(D)*FPS));sc=lambda n:max(k for k in range(4) if st[k]<=n/FPS+1e-9)
mo=[]
for n in range(N):
    i=sc(n);k=int(round((n/FPS-st[i]-VOICE)*FPS));mo.append(float(env[i][k]) if 0<=k<len(env[i]) else 0)
mo=np.clip(np.convolve(mo,[0.2,0.6,0.2],'same'),0,1)**0.8*MOUTH
blink={int((st[i]+b)*FPS)+d for i,b in enumerate(BLINK) for d in (0,1)};shots=[]
for n in range(N):
    i=sc(n);t=n/FPS-st[i];p=max(0,min(12,int(round((t-M0[i])/MD*12))));sh=shot(i,p)
    f=dict(EXP[i]);f['mouth-open']=round(float(mo[n]),3)
    if n in blink: f['eye-left-closure']=1;f['eye-right-closure']=1
    sh['P']['face']=f;shots.append(sh)
json.dump(shots,open(W+'/anim2.json','w'));print('frames',N)
