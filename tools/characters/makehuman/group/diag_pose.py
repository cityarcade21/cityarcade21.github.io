# 자세 진단 사진 (2026-12-12 촬영4): 한 사람만 세우고 앞·옆·손 확대로 찍어 손목·팔 꺾임을 본다
# python3 diag_pose.py <out.json> <목록.json>   목록: [[사람, 자세이름 또는 {l:..,r:..}, 손(l,r), 카메라(front|side|back|hand_r|hand_l), 제목], ...]
# 자세는 ep2.py의 P(팔 도구)를 그대로 쓴다. 각 장면 post에 손목 각도를 LOG로 찍는다
import json,sys,os,math
import numpy as np
G=os.path.dirname(os.path.abspath(__file__))
sys.argv=[sys.argv[0],sys.argv[1],os.environ.get('KK','ep2'),'meta']+sys.argv[2:]
src=open(G+'/ep2.py').read(); src=src[:src.index("mode=sys.argv[3]")]
exec(src)
OUT=sys.argv[1]; LST=json.load(open(sys.argv[4]))
FAR=[[50,50,0],[60,50,0],[70,50,0]]
fr=[]
for who,pose,hands,camk,title,*rest in LST:
  FM=rest[0] if rest else [['neutral',1]]
  arms=eval(pose[1:]) if isinstance(pose,str) and pose.startswith('=') else P[pose] if isinstance(pose,str) else {sd:side(**pose[sd]) if isinstance(pose[sd],dict) else P[pose[sd]][sd] for sd in 'lr'}
  pl=[list(x) for x in FAR]; pl[who]=[0,0,0]; p=np.array([0,0,0.0])
  f=np.array([0,0,1.0]); l=np.array([1,0,0.0]); h=FACEH[who]
  cams={'front':(np.array([0.35,1.35,2.6]),np.array([0,1.2,0]),34),'side':(np.array([2.6,1.35,0.4]),np.array([0,1.2,0]),34),'back':(np.array([-0.5,1.45,-2.4]),np.array([0,1.25,0]),34),
        'hand_r':(np.array([-0.9,1.55,1.1]),np.array([-0.3,1.4,0.35]),26),'hand_l':(np.array([0.9,1.55,1.1]),np.array([0.3,1.4,0.35]),26),
        'q':(np.array([1.3,1.55,1.9]),np.array([0,1.3,0.2]),30),'qr':(np.array([-1.3,1.55,1.9]),np.array([0,1.3,0.2]),30),'chest':(np.array([0.5,1.35,1.5]),np.array([0,1.15,0.1]),30),
        'sh':(np.array([0.3,1.5,1.55]),np.array([0,1.36,0]),34),'shb':(np.array([-0.3,1.5,-1.55]),np.array([0,1.36,0]),34),'shq':(np.array([1.0,1.5,1.2]),np.array([0,1.36,0]),34),'eye':(np.array([0.02,h+0.01,0.45]),np.array([0.02,h+0.01,0]),20),'face':(np.array([0.05,h+0.02,0.75]),np.array([0,h,0]),24),'faceq':(np.array([0.4,h+0.02,0.65]),np.array([0,h,0]),24),'hf':(np.array([0.75,1.5,1.75]),np.array([0,1.38,0.45]),24),'hfr':(np.array([-0.75,1.5,1.75]),np.array([0,1.38,0.45]),24)}
  c,t,fov=cams[camk]
  poses=[]
  for i in range(3):
    a=arms if i==who else {sd:dict(P['D'][sd]) for sd in 'lr'}
    poses.append({"look":[0,h,3] if i==who else [0,1.5,3],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in a[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},
      "hl":hands[0],"hr":hands[1],"fm":FM if i==who else [["neutral",1]],"lean":[0,0,0],"extra":[0,0,0],"kneeL":0,"kneeR":0})
  post="CAMUP([0,1,0]);SHOWBULB(0);BULB(1.0);BULBGLOW(1,0);FIRE(2,null);GLINT(1,0);PIXIE(null,0,[]);DOOR(0,0);WRIST(%d)"%who
  fr.append({"place":pl,"poses":poses,"post":post,"cam":list(map(float,c)),"tgt":list(map(float,t)),"fov":fov,"title":title})
json.dump(fr,open(OUT,'w')); print(len(fr))
