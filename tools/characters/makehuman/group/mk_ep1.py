# ep1.py 프레임 → group.js spec(1화, PLACE로 세움 + 불길 fx_ep1.js). python3 mk_ep1.py <makehuman> <frames.json> <spec.json>  (2026-12-12 촬영4)
import json,sys,os
G=os.path.dirname(os.path.abspath(__file__));MH=sys.argv[1]
H=open(MH+'/gallery/enh.js').read()+open(MH+'/gallery/yoga.js').read()+open(MH+'/gallery/fight.js').read()+open(G+'/scene.js').read()+open(G+'/room_concrete.js').read()+open(G+'/bounce.js').read()+open(G+'/fx_ep1.js').read()
H+=""";FACES.surp2=Object.assign({},FACES.surprise);delete FACES.surp2['mouth-open'];delete FACES.surp2['mouth-pursing'];
FACES.talk={'mouth-open':0.11,'mouth-pursing':0.15};
FACES.eyeslit={'eye-left-slit':0.35,'eye-right-slit':0.35};
FACES.brow={'eyebrows-left-up':1,'eyebrows-right-up':1};
FACES.annoy={'mouth-depression':0.7,'eye-left-closure':0.42,'eye-right-closure':0.42,'eyebrows-left-down':0.2,'eyebrows-right-down':0.2};
FACES.aloof={'eye-left-slit':0.3,'eye-right-slit':0.3,'mouth-compression':0.25,'eyebrows-left-up':0.25,'eyebrows-right-up':0.25};
FACES.frown={'eyebrows-left-down':1.1,'eyebrows-right-down':1.1,'eye-left-slit':0.2,'eye-right-slit':0.2,'mouth-compression':0.2};
FACES.blink={'eye-left-closure':1,'eye-right-closure':1};
FACES.glare={'eyebrows-left-down':0.85,'eyebrows-right-down':0.85,'eye-left-slit':0.45,'eye-right-slit':0.45,'mouth-compression':0.45};
FACES.wide={'eye-left-opened-up':1,'eye-right-opened-up':1,'eyebrows-left-up':0.8,'eyebrows-right-up':0.8,'eyebrows-left-inner-up':0.3,'eyebrows-right-inner-up':0.3};
HANDS.grip={f:[52,60,64,68],t:28,s:0};
window.IKAPPLY=(i,ik)=>{if(!ik)return;use(i);const {BB,T,g2,qa,Z}=__S;g2.updateWorldMatrix(true,true);
 const loc=n=>{BB[n].updateWorldMatrix(true,false);return g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
 for(const s of ['l','r']){const k=ik[s];if(!k)continue;const sg=s=='l'?1:-1;
  if(k.cl){BB['clavicle_'+s].quaternion.multiply(qa(Z,sg*k.cl*(window.CLS??1)));BB['clavicle_'+s].updateWorldMatrix(false,true)}
  let S=loc('upperarm_'+s);const E0=loc('lowerarm_'+s),H0=loc('hand_'+s);const a=E0.distanceTo(S),b=H0.distanceTo(E0);
  let D=new T.Vector3(...k.t).multiplyScalar(a+b);D.setLength(Math.max(Math.min(D.length(),(a+b)*0.985),Math.abs(a-b)+0.05));
  const elb=D=>{const dd=D.length(),x=(a*a-b*b+dd*dd)/(2*dd),h=Math.sqrt(Math.max(0,a*a-x*x)),n=D.clone().normalize();
   const p=new T.Vector3(...k.p);p.sub(n.clone().multiplyScalar(p.dot(n)));if(p.length()<1e-4)p.set(sg,-1,0);p.normalize();return n.clone().multiplyScalar(x).add(p.multiplyScalar(h))};
  /* 팔을 어깨 위로 들면 쇄골도 따라 올림(2026-12-13 신체오류수정1: 두 팔 들면 어깨가 꼬집히듯 좁아짐). 손 자리는 그대로 두고 팔을 다시 푼다.
     AUTOCL=[시작 각도, 비율, 최대](위팔이 수평에서 위로 든 각도 기준), AUTOCL=0이면 끔 */
  const AC=window.AUTOCL===0?null:(window.AUTOCL||[-30,0.35,28]);
  if(AC){const el=Math.asin(Math.max(-1,Math.min(1,elb(D).normalize().y)))*180/Math.PI,c=Math.max(0,Math.min(AC[2],(el-AC[0])*AC[1]));
   if(c>0.5){const W=S.clone().add(D);BB['clavicle_'+s].quaternion.multiply(qa(Z,sg*c*(window.CLS??1)));BB['clavicle_'+s].updateWorldMatrix(false,true);
    S=loc('upperarm_'+s);D=W.sub(S);D.setLength(Math.max(Math.min(D.length(),(a+b)*0.985),Math.abs(a-b)+0.05))}
   if(window.CLLOG)window.__LOG=(window.__LOG||'')+'LOG autocl '+s+' el '+el.toFixed(0)+' cl '+c.toFixed(1)+'\\n'}
  const E=elb(D);
  wdir('upperarm_'+s,E.toArray());wdir('lowerarm_'+s,D.clone().sub(E).toArray());
  if(k.hu)wdir2('hand_'+s,k.hd,k.hu.map(v=>v*(window.HUS??1)),s);else wdir('hand_'+s,k.hd)}
 g2.updateWorldMatrix(true,true)};
window.BOTTLE=(i,on)=>{const m=__S.MS[i];const {T}=__S;if(!m.bot){const g=new T.Group();
 const glass=new T.MeshStandardMaterial({color:0xd8ecf6,roughness:0.12,metalness:0,transparent:true,opacity:0.5});
 const body=new T.Mesh(new T.CylinderGeometry(0.33,0.33,1.6,20),glass);const sh=new T.Mesh(new T.CylinderGeometry(0.15,0.33,0.4,20),glass);sh.position.y=1.0;
 const water=new T.Mesh(new T.CylinderGeometry(0.3,0.3,1.3,20),new T.MeshStandardMaterial({color:0xa6d0e6,roughness:0.2,transparent:true,opacity:0.45}));water.position.y=-0.1;
 const lab=new T.Mesh(new T.CylinderGeometry(0.336,0.336,0.45,20,1,true),new T.MeshStandardMaterial({color:0x2f7fc0,roughness:0.6}));lab.position.y=0.15;
 const cap=new T.Mesh(new T.CylinderGeometry(0.14,0.14,0.16,16),new T.MeshStandardMaterial({color:0x1f5fa8}));cap.position.y=1.28;
 g.add(body,sh,water,lab,cap);g.traverse(o=>{if(o.isMesh)o.castShadow=true});m.g2.add(g);m.bot=g}
 m.bot.visible=!!on;if(!on)return;use(i);const {BB,g2}=__S;g2.updateWorldMatrix(true,true);
 const loc=n=>{BB[n].updateWorldMatrix(true,false);return g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
 const h=loc('hand_r'),md=loc('middle_01_r'),ix=loc('index_01_r'),pk=loc('pinky_01_r');const dir=md.clone().sub(h).normalize();
 const ax=ix.clone().sub(pk).normalize();const pn=new T.Vector3().crossVectors(dir,ax).normalize().multiplyScalar(window.PNS??-1);
 const c=h.clone().lerp(md,window.BLR??0.75).add(pn.multiplyScalar(window.BOF??0.42)).add(ax.clone().multiplyScalar(-0.15));
 m.bot.position.copy(c);m.bot.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),ax)};
window.BULB=(k)=>{const {sc}=__S;if(!__S.bl){sc.traverse(o=>{if(o.isPointLight)__S.pl=o;if(o.isMesh&&o.material&&o.material.isMeshBasicMaterial&&o.geometry.type=='SphereGeometry')__S.bl=o});__S.pli=__S.pl.intensity}
 __S.pl.intensity=__S.pli*k;__S.bl.material.color.setHex(k<0.5?0x6b5a40:0xfff1c8)};
"""
H+=os.environ.get('HELPX','')+(open(os.environ['HELPXF']).read() if os.environ.get('HELPXF') else '')   # 길면 파일로(단셀8: 자료실 포즈를 넣어 환경 변수 한도 넘음)
fr=json.load(open(sys.argv[2])); out=[]
for s in fr:
  js="(()=>{PLACE(%s);"%json.dumps(s['place'])
  for rep in range(2):
    for i,o in enumerate(s['poses']): js+="POSE(%d,%s);IKAPPLY(%d,%s);"%(i,json.dumps(o),i,json.dumps(o.get("ik")))
  js+=s.get('post','')+";return SHOOT(%s,%s,%s)+(window.__LOG||'')})()"%(json.dumps(s['cam']),json.dumps(s['tgt']),json.dumps(s['fov']))
  out.append(js)
json.dump({'helpers':H,'shots':out},open(sys.argv[3],'w'))
