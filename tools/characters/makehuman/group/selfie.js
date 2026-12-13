// 단체 셀카(2026-12-13 단체셀카1): 휴대폰 소품 + 휴대폰 시점 찍기 + 화면에 실시간 미리보기
// PHONE(i,how,tgt,sel): 사람 i의 손('r'|'l'|'b' 두 손 가운데)에 휴대폰. tgt [x,y,z] 세계 좌표.
//   sel=1(셀카): 화면이 tgt(보통 자기 얼굴들) 쪽, 앞카메라로 찍음. sel=0: 뒷면이 tgt(찍히는 사람) 쪽.
// PHONEAT(pos,tgt): 손 없이 그 자리에 세움(생수병에 기대 타이머). 앞면이 tgt 쪽.
// POV(tgt,fov,roll): 이번 컷을 휴대폰 카메라에서 찍음(휴대폰은 숨김). tgt 없으면 휴대폰이 보는 쪽
// SCREEN(on,tgt,fov): 휴대폰 화면에 그 휴대폰 카메라로 본 장면을 띄움(3인칭 컷에서 화면이 보이게)
// SCREENIMG(url): 화면에 이미 찍은 사진을 띄움(async, await 필요)
// PH_OFF(): 휴대폰 숨김
// 표정(웃음 금지 규칙: 입꼬리 0.35 이하, 입 벌림 없음)
FACES.pout={'mouth-pursing':0.6,'mouth-compression':0.1,'eyebrows-left-inner-up':0.2,'eyebrows-right-inner-up':0.2};
FACES.wink2={'eye-left-closure':0.95,'eyebrows-left-down':0.3,'eye-right-slit':0.1,'mouth-corner-puller':0.3,'mouth-pursing':0.15};
FACES.sexy={'eye-left-slit':0.38,'eye-right-slit':0.38,'mouth-corner-puller':0.22,'eyebrows-left-up':0.25,'eyebrows-right-up':0.25,'mouth-pursing':0.08};
HANDS.grip=HANDS.grip||{f:[52,60,64,68],t:28,s:0};HANDS.phone={f:[40,48,55,62],t:30,s:0};
(()=>{const {T,sc}=__S;if(__S.ph)return;
 const g=new T.Group();const W=0.072,H=0.152,D=0.0085;
 const body=new T.Mesh(new T.BoxGeometry(W,H,D),new T.MeshStandardMaterial({color:0x2a2c33,roughness:0.35,metalness:0.6}));g.add(body);
 const rt=new T.WebGLRenderTarget(540,1140);rt.texture.encoding=T.sRGBEncoding;
 const scrM=new T.MeshBasicMaterial({color:0x101014});const scr=new T.Mesh(new T.PlaneGeometry(W*0.92,H*0.94),scrM);scr.position.z=D/2+0.0006;g.add(scr);
 const back=new T.Mesh(new T.BoxGeometry(0.026,0.03,0.002),new T.MeshStandardMaterial({color:0x111111,roughness:0.2,metalness:0.8}));back.position.set(-0.016,0.052,-D/2-0.001);g.add(back);
 for(const [x,y] of [[-0.022,0.06],[-0.01,0.06],[-0.022,0.046]]){const l=new T.Mesh(new T.CircleGeometry(0.0045,16),new T.MeshStandardMaterial({color:0x050608,roughness:0.05,metalness:0.9}));l.position.set(x,y,-D/2-0.0022);l.rotation.y=Math.PI;g.add(l)}
 const fcam=new T.Mesh(new T.CircleGeometry(0.0022,12),new T.MeshBasicMaterial({color:0x000000}));fcam.position.set(0,H*0.455,D/2+0.0009);g.add(fcam);
 g.traverse(o=>{if(o.isMesh)o.castShadow=true});g.visible=false;sc.add(g);
 // 기대 세울 생수병(큰 2L)
 const bt=new T.Group();{const pm=new T.MeshStandardMaterial({color:0xcfe6f2,roughness:0.15,transparent:true,opacity:0.45,depthWrite:false});
  const pts=[[0,0],[0.05,0],[0.052,0.01],[0.052,0.24],[0.045,0.28],[0.018,0.32],[0.017,0.34]].map(p=>new T.Vector2(p[0],p[1]));bt.add(new T.Mesh(new T.LatheGeometry(pts,24),pm));
  const lab=new T.Mesh(new T.CylinderGeometry(0.0528,0.0528,0.08,24,1,true),new T.MeshStandardMaterial({color:0x2f7fd0,roughness:0.6}));lab.position.y=0.14;bt.add(lab);
  const cap=new T.Mesh(new T.CylinderGeometry(0.02,0.02,0.02,16),new T.MeshStandardMaterial({color:0x1b4fa0}));cap.position.y=0.35;bt.add(cap)}
 bt.visible=false;sc.add(bt);
 __S.ph={g,scr,scrM,rt,bt,W,H,D,cam:new T.PerspectiveCamera(68,9/16,0.03,60),img:null};
})();
window.PH_OFF=()=>{const p=__S.ph;p.g.visible=false;p.bt.visible=false;p.scrOn=false;p.img=null;p.scrM.map=null;p.scrM.color.setHex(0x101014);p.scrM.needsUpdate=true;__S.__POV=null};
const __place=(c,front,upHint)=>{const {T}=__S,p=__S.ph;const z=front.clone().normalize();let up=upHint.clone();up.sub(z.clone().multiplyScalar(up.dot(z))).normalize();const x=new T.Vector3().crossVectors(up,z);
 const m=new T.Matrix4().makeBasis(x,up,z);p.g.quaternion.setFromRotationMatrix(m);p.g.position.copy(c);p.g.visible=true;p.g.updateMatrixWorld(true)};
window.PHONE=(i,how,tgt,sel,o)=>{o=o||{};const {T}=__S,m=__S.MS[i];m.g2.updateWorldMatrix(true,true);const w=n=>m.BB[n].getWorldPosition(new T.Vector3());
 const pc=s=>{const h=w('hand_'+s),md=w('middle_01_'+s),ix=w('index_01_'+s),pk=w('pinky_01_'+s);const dir=md.clone().sub(h).normalize();const ac=ix.clone().sub(pk).normalize();
  let pn=new T.Vector3().crossVectors(dir,ac).normalize();if(s=='l')pn.negate();   // 손바닥 쪽
  return {c:h.clone().lerp(md,0.75).add(pn.clone().multiplyScalar(o.off??0.03)),dir,pn}};
 let c,dir;if(how=='b'){const a=pc('l'),b=pc('r');c=a.c.clone().lerp(b.c,0.5);dir=a.dir.clone().add(b.dir).normalize()}else{const a=pc(how);c=a.c;dir=a.dir}
 const T3=new T.Vector3(...tgt);const toT=T3.clone().sub(c).normalize();
 const front=sel?toT:toT.clone().negate();   // 화면(+z)이 향할 쪽
 const upH=o.land?dir.clone().cross(front):(o.up?new T.Vector3(...o.up):new T.Vector3(0,1,0));
 __place(c,front,upH);__S.ph.sel=sel;__S.ph.who=i;__S.ph.side=how;__S.ph.tgt=T3;__S.ph.bt.visible=false};
window.PHONEAT=(pos,tgt,o)=>{o=o||{};const {T}=__S,p=__S.ph;const c=new T.Vector3(...pos);const T3=new T.Vector3(...tgt);
 __place(c,T3.clone().sub(c).normalize().negate(),new T.Vector3(0,1,0));p.sel=0;p.who=null;p.tgt=T3;   // 뒷카메라가 tgt 쪽
 if(o.bottle!==0){p.bt.visible=true;const bk=new T.Vector3(0,0,1).applyQuaternion(p.g.quaternion);bk.y=0;bk.normalize();p.bt.position.set(c.x+bk.x*0.07,0,c.z+bk.z*0.07)}};
// 휴대폰 카메라 자세: 셀카면 화면 쪽(+z)으로, 아니면 뒤(-z)로 봄
const __phcam=(tgt,fov,roll,back)=>{const {T}=__S,p=__S.ph;const cm=p.cam;const c=p.g.position.clone();const zf=new T.Vector3(0,0,1).applyQuaternion(p.g.quaternion);
 const fw=p.sel?zf:zf.clone().negate();cm.position.copy(c).add(fw.clone().multiplyScalar(0.006)).add(new T.Vector3(0,(p.sel?0.065:0.05),0).applyQuaternion(p.g.quaternion));
 cm.up.set(0,1,0).applyQuaternion(p.g.quaternion);if(roll)cm.up.applyAxisAngle(fw,roll*__S.D2R);
 if(back){const lk=(tgt?new T.Vector3(...tgt):p.tgt).clone().sub(cm.position).normalize();cm.position.sub(lk.multiplyScalar(back))}
 cm.lookAt(tgt?new T.Vector3(...tgt):(p.tgt||c.clone().add(fw)));cm.fov=fov||68;cm.updateProjectionMatrix();return cm};
window.POV=(tgt,fov,roll,back)=>{__S.__POV=[tgt,fov,roll,back]};
window.SCREEN=(on,tgt,fov)=>{const p=__S.ph;p.scrOn=!!on;p.scrT=tgt;p.scrF=fov};
window.SCREENIMG=async(url)=>{const {T}=__S,p=__S.ph;const t=await new Promise(r=>new T.TextureLoader().load(url,r,undefined,()=>r(null)));if(!t)return;t.encoding=T.sRGBEncoding;
 // 9:16 화면에 3:4 사진을 가운데 넣기(위아래 검은 띠)
 const im=t.image,cv=document.createElement('canvas');cv.width=540;cv.height=1140;const g=cv.getContext('2d');g.fillStyle='#000';g.fillRect(0,0,540,1140);const h=540*im.height/im.width;g.drawImage(im,0,(1140-h)/2,540,h);
 g.fillStyle='rgba(255,255,255,0.9)';g.beginPath();g.arc(270,1060,34,0,7);g.fill();
 const ct=new T.CanvasTexture(cv);ct.encoding=T.sRGBEncoding;p.img=ct};
if(!window.__SHOOTPH){window.__SHOOTPH=window.SHOOT;window.SHOOT=(c,t,fov)=>{const {r,sc,T,W,H}=__S,p=__S.ph;
 if(p.g.visible&&!__S.__POV){if(p.img){p.scrM.map=p.img;p.scrM.color.setHex(0xffffff)}
  else if(p.scrOn){const cm=__phcam(p.scrT,p.scrF);cm.aspect=540/1140;cm.updateProjectionMatrix();p.g.visible=false;r.setRenderTarget(p.rt);r.render(sc,cm);r.setRenderTarget(null);p.g.visible=true;p.scrM.map=p.rt.texture;p.scrM.color.setHex(0xffffff)}
  else{p.scrM.map=null;p.scrM.color.setHex(0x101014)}p.scrM.needsUpdate=true}
 if(__S.__POV){const [tg,fv,rl,bk]=__S.__POV;__S.__POV=null;const bb=bk??(p.sel?0.04:0);const cm=__phcam(tg,fv,rl,bb);__S.cam.near=0.04;
  // 셀카: 든 손을 손목으로 접어 숨김(팔뚝이 화면 구석으로 자연스럽게 나감)
  let hb=null;if(p.sel&&p.who!=null&&p.side!='b'){hb=__S.MS[p.who].BB['hand_'+p.side];hb.scale.setScalar(0.001);__S.MS[p.who].g2.updateWorldMatrix(true,true)}const vis=p.g.visible;p.g.visible=false;
  // 셀카는 거울처럼 좌우가 바뀐 사진이 아니라 찍힌 그대로(요즘 휴대폰 기본)
  __S.cam.position.copy(cm.position);__S.cam.up.copy(cm.up);const d=new T.Vector3(0,0,-1).applyQuaternion(cm.quaternion);const tt=cm.position.clone().add(d);
  const out=window.__SHOOTPH(cm.position.toArray(),tt.toArray(),fv||68);__S.cam.up.set(0,1,0);__S.cam.near=0.05;if(hb){hb.scale.setScalar(1);__S.MS[p.who].g2.updateWorldMatrix(true,true)}p.g.visible=vis;return out}
 return window.__SHOOTPH(c,t,fov)}}
// 숙여 두 손 무릎 위 짚기(2026-12-13 단체셀카2): u 허벅지→무릎 비율, f 앞으로, dy 위로(미터). ARMTO(fx_ep1n.js) 필요
window.KNEEH=(i,u,f,dy,pe,hd)=>{use(i);const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);const wp=n=>{BB[n].updateWorldMatrix(true,false);return BB[n].getWorldPosition(new T.Vector3())};
  const fw=new T.Vector3(0,0,1).applyQuaternion(g2.getWorldQuaternion(new T.Quaternion()));
  for(const s of ['l','r']){const sg=s=='l'?1:-1;const t=wp('thigh_'+s).lerp(wp('calf_'+s),u??0.85).add(fw.clone().multiplyScalar(f??0.06));t.y+=dy??0.02;ARMTO(i,s,t.toArray(),'relax',pe?[sg*pe[0],pe[1],pe[2]]:[sg,-0.2,-0.5],hd?[sg*hd[0],hd[1],hd[2]]:[0,-1,0.15]);if(window.K17DBG)console.log('LOG '+s+' '+t.toArray().map(v=>v.toFixed(3))+' / '+wp('hand_'+s).toArray().map(v=>v.toFixed(3)))}};
// 사람 둘레 r 안의 바닥 생수병 숨기기
window.HIDEB=(x,z,r)=>{if(window.K17DBG)console.log('LOG nb '+__S.sc.children.filter(o=>o.isGroup).length);__S.sc.children.forEach(o=>{if(o.isGroup&&o.children.some(c=>c.geometry&&/Lathe/.test(c.geometry.type))&&Math.hypot(o.position.x-x,o.position.z-z)<r)o.visible=false})};
