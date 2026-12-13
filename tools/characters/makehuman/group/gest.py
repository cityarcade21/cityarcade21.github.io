# 손동작 사진 프레임(2026-12-12 손동작개선2): python3 gest.py <out.json> <목록>   목록 "이름:사람:카메라,..." 또는 all(50개×두 사람=100장)
# 찍기: HELPX="$(cat fx_ep2.js check.js gest_hands.js)" python3 mk_ep1.py <makehuman> out.json spec.json → group.js (MHDIRS=케이,베스,세리나)
import json,sys,os
import numpy as np
G0=os.path.dirname(os.path.abspath(__file__))
OUT=sys.argv[1]; ARG=sys.argv[2]
sys.argv=[sys.argv[0],OUT,os.environ.get('KK','ep2'),'meta']
src=open(G0+'/ep2.py').read(); exec(src[:src.index("mode=sys.argv[3]")])
exec(open(G0+'/gestures.py').read())
if os.environ.get('GEXTRA'): exec(open(os.environ['GEXTRA']).read())   # 시험 후보(G['이름']=...)를 더함
CAM={'r':([-0.6,1.55,2.1],[0,1.42,0.2],34),'l':([0.6,1.55,2.1],[0,1.42,0.2],34),'c':([0.0,1.45,2.1],[0,1.28,0.1],38),
     'hr':([-0.55,1.45,1.25],[-0.05,1.3,0.3],28),'hl':([0.55,1.45,1.25],[0.05,1.3,0.3],28),'s':([2.1,1.42,0.35],[0,1.3,0.1],38),'sq':([0.25,1.5,1.5],[0,1.36,0],36)}
names=list(G)
BOTHN={n for n,v in G.items() if v['l'] is not P['D']['l'] and v['r'] is not P['D']['r']}
if ARG in('k1000','k2000'):
  lst=[]   # k1000: 1~100, k2000: 101~300(손동작개선4)
  for k,n in (list(enumerate(names))[:100] if ARG=='k1000' else list(enumerate(names))[100:]):
    for j in (0,1):
      for ck in ('c','r','l','s','h'): lst.append((n,(k+j)%3,ck))
elif ARG=='all': lst=[(n,(k+j)%3,('r' if j==0 else 'l')) for k,n in enumerate(names) for j in (0,1)]
else: lst=[(a.split(':')[0],int(a.split(':')[1]),a.split(':')[2]) for a in ARG.split(',')]
FAR=[[50,50,0],[60,50,0],[70,50,0]]; fr=[]
for nm,who,ck in lst:
  g=G[nm]; hc=None
  if ck=='h':
    hc='r' if nm.endswith(('_HIP','_BELLY')) else 'b' if nm in BOTHN else ('l' if g['r'] is P['D']['r'] else 'r'); ck='c'
  c,t,fov=CAM[ck]; pl=[list(x) for x in FAR]; pl[who]=[0,0,0]; poses=[]
  for i in range(3):
    a={s:g[s] for s in 'lr'} if i==who else {sd:dict(P['D'][sd]) for sd in 'lr'}
    poses.append({"look":[0,FACEH[who],3] if i==who else [0,1.5,3],"ik":{sd:{k:(None if v is None else ([round(float(x),4) for x in v] if hasattr(v,'__len__') else round(v,2))) for k,v in a[sd].items()} for sd in 'lr'},"arms":{"l":{},"r":{}},
      "hl":g['h'][0] if i==who else 'relax',"hr":g['h'][1] if i==who else 'relax',"fm":[["neutral",1]],"lean":[0,0,0],"extra":[0,0,0],"kneeL":0,"kneeR":0})
  avo=os.environ.get("AVOID","1")=="1"
  post=("AVOID(%d,%s);"%(who,json.dumps(poses[who]["ik"])) if avo else "")+"CAMUP([0,1,0]);SHOWBULB(0);BULB(1.0);BULBGLOW(1,0);FIRE(2,null);GLINT(1,0);PIXIE(null,0,[]);DOOR(0,0);CHECK(%d)"%who+(";HANDCAM(%d,'%s')"%(who,hc) if hc else "")+(";BOTTLE(%d,1)"%who if nm in("BOTTLE","DRINK") else ";BOTTLE(0,0);BOTTLE(1,0);BOTTLE(2,0)")   # 병 동작이 아니면 병 숨김(2026-12-13: 앞 장면 병이 몸 앞에 떠 있었음)
  fr.append({"place":pl,"poses":poses,"post":post,"cam":c,"tgt":t,"fov":fov,"title":nm})
json.dump(fr,open(OUT,'w')); json.dump([[n,w,c] for n,w,c in lst],open(OUT+'.idx','w')); print(len(fr))
