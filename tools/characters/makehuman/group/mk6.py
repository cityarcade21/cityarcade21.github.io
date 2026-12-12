# anim6.py 프레임 → group.js spec. python3 mk6.py <makehuman> <frames.json> <spec.json>
import json,sys,os
G=os.path.dirname(os.path.abspath(__file__));MH=sys.argv[1]
H=open(MH+'/gallery/enh.js').read()+open(MH+'/gallery/yoga.js').read()+open(G+'/scene.js').read()+open(G+'/room_concrete.js').read()+open(G+'/bounce.js').read()
H+=""";FACES.surp2=Object.assign({},FACES.surprise);delete FACES.surp2['mouth-open'];delete FACES.surp2['mouth-pursing'];
FACES.talk={'mouth-open':0.11,'mouth-pursing':0.15};
window.BOTTLE=(i,on)=>{const m=__S.MS[i];if(!m.bot){const {T}=__S;const g=new T.Group();
 const body=new T.Mesh(new T.CylinderGeometry(0.33,0.33,2.1,20),new T.MeshStandardMaterial({color:0xcfe6f2,roughness:0.15,metalness:0,transparent:true,opacity:0.55}));
 const water=new T.Mesh(new T.CylinderGeometry(0.3,0.3,1.6,20),new T.MeshStandardMaterial({color:0x9cc8e0,roughness:0.2,transparent:true,opacity:0.5}));water.position.y=-0.2;
 const lab=new T.Mesh(new T.CylinderGeometry(0.335,0.335,0.6,20,1,true),new T.MeshStandardMaterial({color:0x2f7fc0,roughness:0.6}));
 const neck=new T.Mesh(new T.CylinderGeometry(0.13,0.3,0.4,16),body.material);neck.position.y=1.25;const cap=new T.Mesh(new T.CylinderGeometry(0.14,0.14,0.18,16),new T.MeshStandardMaterial({color:0x1f5fa8}));cap.position.y=1.54;
 g.add(body,water,lab,neck,cap);g.traverse(o=>{if(o.isMesh)o.castShadow=true});
 const h=m.BB.hand_r;h.add(g);g.position.set(-0.15,0.75,0.35);g.rotation.set(0,0,Math.PI/2);m.bot=g}
 m.bot.visible=!!on};
window.BULB=(k)=>{const {sc}=__S;if(!__S.bl){sc.traverse(o=>{if(o.isPointLight)__S.pl=o;if(o.isMesh&&o.material&&o.material.isMeshBasicMaterial&&o.geometry.type=='SphereGeometry')__S.bl=o});__S.pli=__S.pl.intensity}
 __S.pl.intensity=__S.pli*k;__S.bl.material.color.setHex(k<0.5?0x6b5a40:0xfff1c8)};
"""
fr=json.load(open(sys.argv[2])); out=[]
for s in fr:
  js="(()=>{CIRCLE(%s,%s);"%(json.dumps(s['R']),json.dumps(s['angs']))
  for rep in range(2):
    for i,o in enumerate(s['poses']): js+="POSE(%d,%s);"%(i,json.dumps(o))
  js+=s.get('post','')+";return SHOOT(%s,%s,%s)})()"%(json.dumps(s['cam']),json.dumps(s['tgt']),json.dumps(s['fov']))
  out.append(js)
json.dump({'helpers':H,'shots':out},open(sys.argv[3],'w'))
