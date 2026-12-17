import json,copy
exec(open('pose20.py').read().split("out=[]")[0])   # sym, M, ARMS, LEGS, run, CHAIR, L ...
RM="if(window.__bx){__S.g2.remove(__bx);__bx=null};"
def E(Y,yaw,post_extra='',**o2):
  o={'yaw':yaw,'hl':'relax','hr':'relax','zoom':1.2,**o2,'post':RM+"yoga("+json.dumps(Y)+",o);"+CHAIR+post_extra}
  return {'P':{'face':{'mouth-corner-puller':0.5,'mouth-elevation':0.15}},'mood':'day','o':o}
out=[];names=[]
def add(n,e):names.append(n);out.append(e)
# 1) 요가 35 (다리 벌리는 자세 뺌)
Y=json.load(open('y/yoga.json'));YN=json.load(open('y/yoga_names.json'))
SKIP={'나비 자세','여신 자세','깊은 스쿼트(말라아사나)','넓게 서서 숙이기','명상 앉기'}
yog=[]
for n,e in zip(YN,Y):
  if n in SKIP:continue
  e['o']['post']=RM+e['o']['post'];add('yoga_'+n,e);yog.append(e)
# 2) 기존 20
base=[]
for n,Yd,yaw,ex in L: e=E(Yd,yaw,**ex);add(n,e);base.append((n,Yd,yaw,ex))
# 3) 가까이 15
ZI=['front','34_hip','side','back','over_shoulder','stretch_up','wave','walk_34','run_34','chair_front','chair_side','chair_cross','floor_hug','seiza','floor_lean']
for k,(n,Yd,yaw,ex) in enumerate([b for b in base if b[0] in ZI]):
  f="focus(o,'head',0.95,0.04)" if k%2==0 else "focus(o,'spine_03',1.75,0.15)"
  add('zoomin_'+n,E(Yd,yaw,f,**ex))
# 4) 멀리 10
for k,e in enumerate(yog[::3][:6]+[E(run(),35),E(run(),90),E(base[14][1],15,chair=1),E(base[0][1],0)]):
  e=copy.deepcopy(e);e['o']['zoom']=2.4;add('zoomout_%02d'%k,e)
# 5) 점프 8 (pad = 띄우는 높이)
up=sym(upperarm=[0.15,1,0.02],lowerarm=[0.05,1,0],hand=[0,1,0])
pt=dict(foot_l=[0,-1,0.25],foot_r=[0,-1,0.25])
J=[('jump_straight',M(sym(thigh=[0.03,-1,0.02],calf=[0,-1,0]),pt,up,pad=0.35),15),
 ('jump_tuck',M(sym(thigh=[0.05,0.35,0.94],calf=[0,-0.9,-0.43],foot=[0,-0.6,0.8],upperarm=[0.2,-0.3,0.93],lowerarm=[-0.5,-0.4,0.75]),pad=0.45),60),
 ('jump_leap_side',M(run(),thigh_l=[0,-0.05,1],calf_l=[0,-0.1,1],thigh_r=[0,-0.25,-0.97],calf_r=[0,-0.1,-1],foot_r=[0,-0.2,-1],foot_l=[0,0,1],pad=0.4),90),
 ('jump_stag',M(run(),thigh_l=[0,-0.1,1],calf_l=[0,-0.95,0.2],thigh_r=[0,-0.3,-0.95],calf_r=[0,-0.15,-1],pad=0.4),75),
 ('jump_kick_back',M(sym(thigh=[0.04,-0.95,-0.2],calf=[0,0.6,-0.8],foot=[0,0.9,-0.3]),up,pad=0.4),60),
 ('jump_v_arms',M(sym(thigh=[0.03,-1,0.02],calf=[0,-1,0],upperarm=[0.6,0.8,0.05],lowerarm=[0.6,0.8,0.05],hand=[0.6,0.8,0]),pt,pad=0.35),0),
 ('jump_knee_wave',M(ARMS,sym(thigh=[0.03,-1,0.02],calf=[0,-1,0]),pt,thigh_l=[0,0.1,1],calf_l=[0,-1,0.1],upperarm_r=[-0.62,0.55,0.25],lowerarm_r=[-0.1,1,0.1],hand_r=[0,1,0.05],pad=0.4),30),
 ('jump_twist',M(sym(thigh=[0.03,-0.97,0.2],calf=[0,-0.9,-0.4],upperarm=[1,0.05,0],lowerarm=[1,0.05,0],hand=[1,0,0]),pt,rot={'spine_02':[0,1,0,25]},pad=0.4),20)]
for n,Yd,yaw in J: add(n,E(Yd,yaw))
# 6) 스트레칭 12
BASE2=M(ARMS,LEGS)
S12=[('st_sidebend_l',M(LEGS,spine_01=[0.15,1,0],spine_02=[0.35,0.94,0],spine_03=[0.45,0.9,0],upperarm_r=[0.35,0.94,0.05],lowerarm_r=[0.6,0.8,0],hand_r=[0.6,0.8,0],upperarm_l=[0.3,-0.95,0.1],lowerarm_l=[0.2,-0.95,0.2]),0),
 ('st_sidebend_r',M(LEGS,spine_01=[-0.15,1,0],spine_02=[-0.35,0.94,0],spine_03=[-0.45,0.9,0],upperarm_l=[-0.35,0.94,0.05],lowerarm_l=[-0.6,0.8,0],hand_l=[-0.6,0.8,0],upperarm_r=[-0.3,-0.95,0.1],lowerarm_r=[-0.2,-0.95,0.2]),0),
 ('st_quad',M(BASE2,thigh_r=[0,-1,-0.05],calf_r=[0,0.95,-0.3],foot_r=[0,0.5,0.85],upperarm_r=[-0.15,-0.75,-0.65],lowerarm_r=[0,-0.3,-0.95],upperarm_l=[0.95,0.2,0.1],lowerarm_l=[0.95,0.25,0]),75),
 ('st_cross_arm',M(BASE2,upperarm_l=[-0.55,-0.05,0.83],lowerarm_l=[-0.9,0,0.4],upperarm_r=[-0.2,-0.6,0.77],lowerarm_r=[0.3,0.7,0.65]),25),
 ('st_triceps',M(BASE2,upperarm_r=[-0.1,1,0.05],lowerarm_r=[0.3,-0.9,-0.2],upperarm_l=[0.3,0.95,0],lowerarm_l=[-0.95,0.2,0]),40),
 ('st_neck',M(BASE2,rot={'neck_01':[0,0,1,15],'head':[0,0,1,18]}),10),
 ('st_back_arch',M(LEGS,up,spine_01=[0,1,-0.2],spine_02=[0,1,-0.35],spine_03=[0,1,-0.45]),80),
 ('st_twist',M(BASE2,upperarm_l=[0.8,-0.5,0.3],lowerarm_l=[-0.7,-0.2,0.7],upperarm_r=[-0.5,-0.7,-0.5],lowerarm_r=[0.6,-0.2,-0.7],rot={'spine_02':[0,1,0,30],'spine_03':[0,1,0,15]}),10),
 ('st_seated_hamstring',M(spine_01=[0,1,0.5],spine_02=[0,0.8,0.6],spine_03=[0,0.6,0.8],thigh_l=[0.05,-0.05,1],calf_l=[0,-0.05,1],foot_l=[0,0.8,0.6],thigh_r=[-0.5,0.3,0.8],calf_r=[0.55,-0.25,-0.8],foot_r=[0.6,0,0.8],**sym(upperarm=[0.05,-0.3,0.95],lowerarm=[-0.05,-0.3,0.95],hand=[0,-0.3,1])),75),
 ('st_hands_behind',M(LEGS,sym(upperarm=[0.1,-0.85,-0.5],lowerarm=[-0.5,-0.6,-0.6],hand=[-0.6,-0.5,-0.4]),spine_03=[0,1,-0.15]),160),
 ('st_reach_forward',M(LEGS,sym(upperarm=[0.08,0.1,1],lowerarm=[0.05,0.1,1],hand=[0,0,1]),foot_l=[0,-0.9,0.45],foot_r=[0,-0.9,0.45]),60),
 ('st_hip_flexor',M(spine_01=[0,1,-0.1],thigh_l=[0.05,-0.2,0.98],calf_l=[0,-1,0.05],foot_l=[0,-0.4,1],thigh_r=[0,-0.85,-0.5],calf_r=[0,-0.05,-1],foot_r=[0,0.2,-1],**sym(upperarm=[0.15,1,0.05],lowerarm=[0.05,1,0],hand=[0,1,0])),90)]
for n,Yd,yaw in S12: add(n,E(Yd,yaw))
json.dump(out,open('p100.json','w'));json.dump(names,open('p100_names.json','w'),ensure_ascii=False);print(len(out))
