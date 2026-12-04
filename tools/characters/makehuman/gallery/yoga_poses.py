# 요가 자세 10개 찍기용 자료 만들기 (2026-12-04): python3 yoga_poses.py 출력폴더 → 출력폴더/yoga.json
# 찍기: EXTRA=yoga.js MODEL=hero_game.json MHDIR=모델폴더 python3 gallery/run.py 출력폴더/yoga.json 접두어
import json,sys
S=sys.argv[1]
def sh(name,Y,yaw,mood='day',hl='open',hr='open',extra=None):
    o={'yaw':yaw,'hl':hl,'hr':hr,'post':'yoga('+json.dumps(Y)+',o)'}
    if extra:o.update(extra)
    return name,{'P':{'face':{}},'mood':mood,'o':o}
allfours=dict(pelvis=[1,0,0,90],thigh_l=[0.12,-1,0],thigh_r=[-0.12,-1,0],calf_l=[0.05,-0.02,-1],calf_r=[-0.05,-0.02,-1],foot_l=[0,-0.25,-1],foot_r=[0,-0.25,-1],
  upperarm_l=[0.05,-1,0.05],upperarm_r=[-0.05,-1,0.05],lowerarm_l=[0,-1,0],lowerarm_r=[0,-1,0],hand_l=[0,-0.12,1],hand_r=[0,-0.12,1])
P=[]
P.append(sh('고양이 자세',{**allfours,'spine_01':[0,0.8,1],'spine_02':[0,0.2,1],'spine_03':[0,-0.45,1],'neck_01':[0,-0.9,0.4],'head':[0,-1,0.05]},90))
P.append(sh('소 자세',{**allfours,'spine_01':[0,-0.3,1],'spine_02':[0,-0.15,1],'spine_03':[0,0.15,1],'neck_01':[0,0.6,0.8],'head':[0,0.85,0.5]},90))
P.append(sh('아래를 보는 개',dict(pelvis=[1,0,0,135],spine_01=[0,-0.7,0.7],spine_02=[0,-0.7,0.7],spine_03=[0,-0.7,0.7],neck_01=[0,-0.8,0.6],head=[0,-0.85,0.5],
  thigh_l=[0.1,-0.72,-0.69],thigh_r=[-0.1,-0.72,-0.69],calf_l=[0.02,-0.72,-0.69],calf_r=[-0.02,-0.72,-0.69],foot_l=[0,-0.2,1],foot_r=[0,-0.2,1],
  upperarm_l=[0.12,-0.7,0.7],upperarm_r=[-0.12,-0.7,0.7],lowerarm_l=[0.05,-0.72,0.7],lowerarm_r=[-0.05,-0.72,0.7],hand_l=[0,-0.12,1],hand_r=[0,-0.12,1]),90))
P.append(sh('아기 자세',dict(pelvis=[1,0,0,100],spine_01=[0,-0.1,1],spine_02=[0,-0.18,1],spine_03=[0,-0.22,1],neck_01=[0,-0.5,1],head=[0,-0.75,1],
  thigh_l=[0.3,-0.3,1],thigh_r=[-0.3,-0.3,1],calf_l=[0,-0.02,-1],calf_r=[0,-0.02,-1],foot_l=[0,0.1,-1],foot_r=[0,0.1,-1],
  upperarm_l=[0.1,-0.3,1],upperarm_r=[-0.1,-0.3,1],lowerarm_l=[0,-0.1,1],lowerarm_r=[0,-0.1,1],hand_l=[0,-0.05,1],hand_r=[0,-0.05,1]),70))
P.append(sh('코브라 자세',dict(pelvis=[1,0,0,90],spine_01=[0,0.15,1],spine_02=[0,0.55,0.85],spine_03=[0,0.85,0.5],neck_01=[0,0.9,0.4],head=[0,0.85,0.5],
  thigh_l=[0.08,-0.03,-1],thigh_r=[-0.08,-0.03,-1],calf_l=[0.02,0,-1],calf_r=[-0.02,0,-1],foot_l=[0,-0.15,-1],foot_r=[0,-0.15,-1],
  upperarm_l=[0.2,-0.75,-0.6],upperarm_r=[-0.2,-0.75,-0.6],lowerarm_l=[0.05,-0.85,0.5],lowerarm_r=[-0.05,-0.85,0.5],hand_l=[0,-0.1,1],hand_r=[0,-0.1,1]),70))
P.append(sh('나무 자세',dict(thigh_l=[0.7,-0.45,0.5],calf_l=[-0.88,-0.24,-0.4],foot_l=[0,-1,0.1],thigh_r=[0,-1,0.03],calf_r=[0,-1,0],
  upperarm_l=[0.25,1,0.05],upperarm_r=[-0.25,1,0.05],lowerarm_l=[-0.55,1,0.1],lowerarm_r=[0.55,1,0.1],hand_l=[-0.1,1,0.15],hand_r=[0.1,1,0.15]),15))
P.append(sh('전사 자세 2',dict(thigh_l=[0.93,-0.36,0.05],calf_l=[0.03,-1,0],foot_l=[1,-0.25,0],thigh_r=[-0.73,-0.68,0],calf_r=[-0.73,-0.68,0],foot_r=[-0.2,-0.3,1],
  upperarm_l=[1,0.02,0],upperarm_r=[-1,0.02,0],lowerarm_l=[1,0.02,0],lowerarm_r=[-1,0.02,0],hand_l=[1,0,0],hand_r=[-1,0,0],rot={'neck_01':[0,1,0,30],'head':[0,1,0,40]}),0))
P.append(sh('삼각 자세',dict(pelvis=[0,0,1,-15],spine_01=[0.6,0.8,0],spine_02=[0.85,0.5,0],spine_03=[0.94,0.34,0],neck_01=[0.94,0.34,0.05],head=[0.9,0.4,0.15],
  thigh_l=[0.45,-0.89,0],calf_l=[0.45,-0.89,0],foot_l=[1,-0.25,0],thigh_r=[-0.45,-0.89,0],calf_r=[-0.45,-0.89,0],foot_r=[-0.2,-0.3,1],
  upperarm_l=[0,-1,0.02],lowerarm_l=[0,-1,0.02],hand_l=[0,-1,0.05],upperarm_r=[0,1,0],lowerarm_r=[0,1,0],hand_r=[0,1,0]),0))
P.append(sh('편안한 앉은 자세(명상)',dict(thigh_l=[0.72,-0.08,0.69],thigh_r=[-0.72,-0.08,0.69],calf_l=[-0.92,-0.05,0.38],calf_r=[0.92,0.02,0.2],foot_l=[-0.3,-0.3,-0.9],foot_r=[0.3,-0.3,-0.9],
  upperarm_l=[0.35,-0.92,0.15],upperarm_r=[-0.35,-0.92,0.15],lowerarm_l=[0.35,-0.35,0.87],lowerarm_r=[-0.35,-0.35,0.87],hand_l=[0.3,-0.5,0.8],hand_r=[-0.3,-0.5,0.8],head=[0,1,0.05]),25,mood='sunset',hl='soft',hr='soft',extra={'zoom':1.9}))
P.append(sh('보트 자세',dict(pelvis=[1,0,0,-40],spine_01=[0,0.75,-0.65],spine_02=[0,0.78,-0.6],spine_03=[0,0.8,-0.55],neck_01=[0,0.9,-0.3],head=[0,1,-0.1],
  thigh_l=[0.08,0.7,0.7],thigh_r=[-0.08,0.7,0.7],calf_l=[0.03,0.72,0.69],calf_r=[-0.03,0.72,0.69],foot_l=[0,0.6,0.8],foot_r=[0,0.6,0.8],
  upperarm_l=[0.1,-0.1,1],upperarm_r=[-0.1,-0.1,1],lowerarm_l=[0,-0.05,1],lowerarm_r=[0,-0.05,1],hand_l=[0,0,1],hand_r=[0,0,1]),70))
json.dump([p for _,p in P],open(S+'/yoga.json','w'),ensure_ascii=False)
json.dump([n for n,_ in P],open(S+'/yoga_names.json','w'),ensure_ascii=False)
