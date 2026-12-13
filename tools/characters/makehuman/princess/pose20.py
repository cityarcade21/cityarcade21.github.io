import json
def M(*ds,**kw):
  o={}
  for d in ds:o.update(d)
  o.update(kw);return o
def sym(**kw):
  o={}
  for k,v in kw.items(): o[k+'_l']=v;o[k+'_r']=[-v[0],v[1],v[2]]
  return o
ARMS=sym(upperarm=[0.16,-1,0.02],lowerarm=[0.08,-1,0.12],hand=[0.03,-1,0.12])
LEGS=sym(thigh=[0.05,-1,0],calf=[0.02,-1,0],foot=[0,-0.5,1])
def run(a=1):
  return dict(spine_01=[0,1,0.15],spine_02=[0,1,0.1],thigh_l=[0,-0.75,0.66],calf_l=[0,-1,-0.4],foot_l=[0,-0.35,1],
   thigh_r=[0,-0.94,-0.34],calf_r=[0,-0.45,-0.9],foot_r=[0,-0.8,-0.6],
   upperarm_r=[-0.12,-0.6,0.8],lowerarm_r=[-0.1,0.5,0.86],hand_r=[-0.05,0.5,0.86],
   upperarm_l=[0.18,-0.75,-0.63],lowerarm_l=[0.08,-0.9,0.42],hand_l=[0.05,-0.9,0.42])
def walk():
  return M(ARMS,thigh_l=[0.03,-0.94,0.34],calf_l=[0.02,-1,0.08],foot_l=[0,-0.4,1],thigh_r=[-0.03,-0.95,-0.3],calf_r=[-0.02,-0.85,-0.52],foot_r=[0,-0.85,0.5],
    upperarm_r=[-0.15,-0.95,0.25],upperarm_l=[0.17,-0.95,-0.22])
CH=dict(**sym(thigh=[0.03,-0.08,1],calf=[0.01,-1,0.06],foot=[0,-0.4,1],upperarm=[0.12,-1,0.12],lowerarm=[-0.12,-0.35,1],hand=[-0.1,-0.3,1]))
CROSS=M(CH,thigh_r=[0.22,0.12,1],calf_r=[0.06,-0.85,0.5],foot_r=[0,-0.2,1])
HUG=dict(spine_01=[0,1,0.25],spine_02=[0,1,0.2],**sym(thigh=[0.06,0.62,0.78],calf=[0.0,-0.5,-0.87],foot=[0,-0.1,1],upperarm=[0.2,-0.45,0.87],lowerarm=[-0.75,-0.2,0.62],hand=[-0.8,-0.2,0.5]))
LEAN=dict(spine_01=[0,1,-0.35],spine_02=[0,1,-0.2],**sym(thigh=[0.04,-0.06,1],calf=[0.01,-0.04,1],foot=[0,0.7,0.7],upperarm=[0.3,-0.75,-0.6],lowerarm=[0.1,-0.9,-0.4],hand=[0.1,-0.9,-0.6]))
SEIZA=dict(**sym(thigh=[0.06,-0.12,1],calf=[0.02,-0.03,-1],foot=[0,0.15,-1],upperarm=[0.12,-1,0.12],lowerarm=[-0.12,-0.35,1],hand=[-0.1,-0.3,1]))
WAVE=M(ARMS,LEGS,upperarm_r=[-0.62,0.55,0.25],lowerarm_r=[-0.1,1,0.1],hand_r=[0,1,0.05])
HIP=M(ARMS,LEGS,upperarm_l=[0.75,-0.62,-0.2],lowerarm_l=[-0.55,-0.75,0.1],hand_l=[-0.6,-0.7,0.2])
UP=M(LEGS,sym(upperarm=[0.15,1,0.02],lowerarm=[0.05,1,0],hand=[0,1,0]))
BASE=M(ARMS,LEGS)
OVER=M(BASE,rot={'neck_01':[0,1,0,-30],'head':[0,1,0,-35]})
L=[('front',BASE,0,{}),('34_hip',HIP,35,{}),('side',BASE,90,{}),('back',BASE,180,{}),('over_shoulder',OVER,150,{}),('stretch_up',UP,20,{}),('wave',WAVE,10,{}),
 ('walk_side',walk(),90,{}),('walk_34',walk(),30,{}),('run_side',run(),90,{}),('run_34',run(),35,{}),('run_front',run(),5,{}),('run_back34',run(),145,{}),
 ('leap',M(run(),thigh_l=[0,-0.25,0.97],calf_l=[0,-0.95,0.3],thigh_r=[0,-0.6,-0.8],calf_r=[0,0.3,-0.95],foot_r=[0,0.5,-0.86]),80,{}),
 ('chair_front',CH,15,{'chair':1}),('chair_side',CH,90,{'chair':1}),('chair_cross',CROSS,35,{'chair':1}),
 ('floor_hug',HUG,70,{}),('floor_lean',LEAN,80,{'zoom':0.95}),('seiza',SEIZA,30,{})]
CHAIR="if(o.chair){const {T,g2,BB}=__S;const v=new T.Vector3();BB.pelvis.getWorldPosition(v);const top=v.y-0.085;const m=new T.Mesh(new T.BoxGeometry(0.46,top,0.42),new T.MeshStandardMaterial({color:0x8a6a4a,roughness:0.7}));const l=g2.worldToLocal(v.clone());m.position.set(l.x,(top/2-g2.position.y)/0.1,l.z-0.55);m.scale.setScalar(10);m.castShadow=true;g2.add(m);window.__bx=m}"
out=[]
for n,Y,yaw,ex in L:
  o={'yaw':yaw,'hl':'relax','hr':'relax','zoom':1.2,**ex,'post':"if(window.__bx){__S.g2.remove(__bx);__bx=null};yoga("+json.dumps(Y)+",o);"+CHAIR}
  out.append({'P':{'face':{'mouth-corner-puller':0.5,'mouth-elevation':0.15}},'mood':'day','o':o})
json.dump(out,open('p20.json','w'));json.dump([x[0] for x in L],open('p20_names.json','w'));print(len(out))
