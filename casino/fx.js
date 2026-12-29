// 카지노 3D 꾸밈 8가지(2026-12-30 사용자 승인 시안 A, docs/mockups/casino_fx8.html)
// ①옷감(커튼 흔들림) ②코드로 모양(창·샹들리에·기둥 장식) ④금속 재질 ⑤빛 번짐 ⑥빛줄기·안개 ⑦창밖 비 ⑧바닥 반사
// index.html 본문 스크립트 뒤에 불러온다(scene·R·PILLARS·slots·X0.. 를 그대로 씀). 주소에 ?fx=0 이면 끔.
(()=>{if(/[?&]fx=0/.test(location.search))return;
const T=THREE,lin=c=>new T.Color(c).convertSRGBToLinear();
const ZB=Z0+.11,FX=window.__FX={};
// 조명 세기(2026-12-30 사용자 선택 시안 B = 50%): ?lt=빛줄기·안개 배율, ?gl=샹들리에·네온 번짐 배율(없으면 lt와 같음)
const qn=(k,d)=>{const m=new RegExp('[?&]'+k+'=([\\d.]+)').exec(location.search);return m?+m[1]:d},LT=qn('lt',.5),GL=qn('gl',LT);
// 같은 재질끼리 한 덩어리로 합쳐 그리기 횟수를 줄인다
const bins=new Map();
function collect(root,o){o=o||{};root.updateMatrixWorld(true);root.traverse(n=>{if(!n.isMesh)return;const key=n.material.uuid+'|'+(o.mir?1:0)+'|'+(o.tag||'');
  let b=bins.get(key);if(!b)bins.set(key,b={mat:n.material,mir:o.mir,tag:o.tag,p:[],n:[],u:[],c:[]});
  const src=n.geometry.index?n.geometry.toNonIndexed():n.geometry,col=n.userData.col;
  const one=M=>{const g=src.clone().applyMatrix4(M);b.p.push(...g.attributes.position.array);b.n.push(...g.attributes.normal.array);
   if(g.attributes.uv)b.u.push(...g.attributes.uv.array);else for(let i=0;i<g.attributes.position.count;i++)b.u.push(0,0);
   if(col)for(let i=0;i<g.attributes.position.count;i++)b.c.push(col.r,col.g,col.b)};
  if(n.isInstancedMesh){const M=new T.Matrix4();for(let i=0;i<n.count;i++){n.getMatrixAt(i,M);one(M.premultiply(n.matrixWorld))}}else one(n.matrixWorld)})}
const mir=new T.Group();mir.scale.y=-1;const tagged={};
function build(){bins.forEach(b=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(b.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(b.n,3));g.setAttribute('uv',new T.Float32BufferAttribute(b.u,2));
  if(b.c.length)g.setAttribute('color',new T.Float32BufferAttribute(b.c,3));
  const m=new T.Mesh(g,b.mat);scene.add(m);const L=[m];if(b.mir){const c=new T.Mesh(g,b.mat);c.renderOrder=-2;mir.add(c);L.push(c)}
  if(b.tag)(tagged[b.tag]=tagged[b.tag]||[]).push(...L)})}
// ---- ④ 금속 ----
const gold=new T.MeshStandardMaterial({color:lin(0xe0b050),metalness:1,roughness:.2});
const bodyM=new T.MeshStandardMaterial({color:lin(0x4a3668),metalness:.45,roughness:.38});
const velvet=new T.MeshStandardMaterial({color:lin(0x8a1030),metalness:0,roughness:1,side:T.DoubleSide});
const oldGold=PILLARS[0].material;
scene.traverse(n=>{if(!n.isMesh)return;if(n.material===oldGold)n.material=gold;
 else if(n.parent&&n.parent!==scene&&n.geometry.type==='BoxGeometry'&&n.material.isMeshLambertMaterial&&n.geometry.parameters.height===1.9&&n.geometry.parameters.width===1)n.material=bodyM});
const basic=c=>new T.MeshBasicMaterial({color:lin(c)});
// ---- ②⑦ 아치 창문과 창밖 비 ----
function skyTex(){const c=document.createElement('canvas');c.width=256;c.height=512;const g=c.getContext('2d');const gr=g.createLinearGradient(0,0,0,512);gr.addColorStop(0,'#0a1238');gr.addColorStop(.6,'#2a1a5a');gr.addColorStop(1,'#5a2a6a');g.fillStyle=gr;g.fillRect(0,0,256,512);
 let s=3;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<9;i++){const x=i*30-6,w=22+rnd()*14,h=120+rnd()*230;g.fillStyle='#070a1c';g.fillRect(x,512-h,w,h);for(let y=512-h+8;y<505;y+=11)for(let xx=x+4;xx<x+w-4;xx+=7)if(rnd()<.45){g.fillStyle=rnd()<.7?'#ffd98a':'#8ad8ff';g.fillRect(xx,y,3,5)}}
 for(let i=0;i<26;i++){g.globalAlpha=.25+rnd()*.3;g.fillStyle=['#ff5aa8','#5ad8ff','#ffd24a'][i%3];g.beginPath();g.arc(rnd()*256,300+rnd()*200,4+rnd()*9,0,7);g.fill()}
 const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t}
function streakTex(){const c=document.createElement('canvas');c.width=128;c.height=256;const g=c.getContext('2d');let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;g.strokeStyle='rgba(200,225,255,.75)';g.lineWidth=1.3;for(let i=0;i<70;i++){const x=rnd()*128,y=rnd()*256,l=14+rnd()*26;g.globalAlpha=.3+rnd()*.6;g.beginPath();g.moveTo(x,y);g.lineTo(x-3,y+l);g.stroke()}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;return t}
const rainT=streakTex();
const glassM=new T.MeshBasicMaterial({map:skyTex()}),rainM=new T.MeshBasicMaterial({map:rainT,transparent:true,blending:T.AdditiveBlending,depthWrite:false,opacity:.8});
function windowAt(x,y0,w,h,wall){const g=new T.Group(),r=w/2;
 const gl=new T.Mesh(new T.PlaneGeometry(w,h),glassM);gl.position.y=h/2;g.add(gl);
 const ar=new T.Mesh(new T.CircleGeometry(r,20,0,Math.PI),glassM);ar.position.y=h;{const uv=ar.geometry.attributes.uv;for(let i=0;i<uv.count;i++)uv.setY(i,.85+uv.getY(i)*.15)}g.add(ar);
 const rn=new T.Mesh(new T.PlaneGeometry(w,h+r),rainM);rn.position.set(0,(h+r)/2,.01);g.add(rn);
 for(const sx of[-1,0,1])g.add(new T.Mesh(new T.BoxGeometry(sx?.1:.05,h,.1),gold).translateX(sx*r).translateY(h/2));
 for(const yy of[0,h*.5,h])g.add(new T.Mesh(new T.BoxGeometry(w+.1,yy===h*.5?.05:.1,.1),gold).translateY(yy));
 const arc=new T.Mesh(new T.TorusGeometry(r,.055,6,20,Math.PI),gold);arc.position.y=h;g.add(arc);
 g.add(new T.Mesh(new T.BoxGeometry(w+.5,.12,.3),gold).translateY(-.06));
 if(wall==='b')g.position.set(x,y0,ZB+.02);else{g.position.set(wall*(X1-.12),y0,x);g.rotation.y=-wall*Math.PI/2}
 collect(g,{mir:1})}
windowAt(-6.1,1.5,1.9,2.4,'b');windowAt(6.1,1.5,1.9,2.4,'b');
for(const side of[-1,1])for(let i=0;i<6;i++)windowAt(1.45-i*3.1,2.75,1.5,1.7,side);
// ---- ② 처마 몰딩·네온 줄, 기둥 머리·받침·홈 ----
{const g=new T.Group();for(const side of[-1,1]){g.add(new T.Mesh(new T.BoxGeometry(.35,.3,Z1-Z0),gold).translateX(side*(X1-.25)).translateY(H-.25).translateZ((Z0+Z1)/2))}
 g.add(new T.Mesh(new T.BoxGeometry(X1-X0,.3,.35),gold).translateY(H-.25).translateZ(Z0+.25));collect(g);
 const n=new T.Group();for(const side of[-1,1])n.add(new T.Mesh(new T.BoxGeometry(.06,.06,Z1-Z0),basic(side<0?0xff3d8b:0x29d6ff)).translateX(side*(X1-.5)).translateY(H-.5).translateZ((Z0+Z1)/2));collect(n,{mir:1})}
PILLARS.forEach((p,i)=>{const g=new T.Group();g.position.set(p.position.x,0,p.position.z);
 for(const[y,r1,r2,h]of[[.12,.48,.52,.24],[.36,.36,.46,.24],[H-.3,.55,.36,.4],[H-.62,.36,.36,.08]])g.add(new T.Mesh(new T.CylinderGeometry(r1,r2,h,16),gold).translateY(y));
 for(let k=0;k<12;k++){const a=k/12*Math.PI*2;g.add(new T.Mesh(new T.CylinderGeometry(.035,.035,H-1.2,5),gold).translateX(Math.cos(a)*.3).translateY(H/2).translateZ(Math.sin(a)*.3))}
 g.add(new T.Mesh(p.geometry,gold).translateY(H/2));p.layers.set(1);collect(g,{mir:1,tag:'p'+i})});// 원래 기둥은 안 그리고(visible 값만 씀) 합친 것이 대신 그려짐
// ---- ② 샹들리에 ----
const cryM=new T.MeshBasicMaterial({color:lin(0xfff0c8)});
function chandelier(x,z){const g=new T.Group();g.position.set(x,H-1.5,z);
 g.add(new T.Mesh(new T.CylinderGeometry(.03,.03,1.4,6),gold).translateY(.75));
 [[1.0,0,18],[.65,-.35,12],[.3,-.65,7]].forEach(([r,y,n])=>{g.add(new T.Mesh(new T.TorusGeometry(r,.035,6,28),gold).rotateX(Math.PI/2).translateZ(-y));
  for(let i=0;i<n;i++){const a=i/n*Math.PI*2;for(let j=0;j<3;j++){const c=new T.Mesh(new T.OctahedronGeometry(.05,0),cryM);c.scale.y=1.8;c.position.set(Math.cos(a)*r,y-.12-j*.17,Math.sin(a)*r);g.add(c)}}});
 collect(g,{mir:1})}
chandelier(0,-5);chandelier(0,-11);
// ---- ① 옷감: 벨벳 커튼 ----
const cloth=[];
{const rods=new T.Group();for(const x of[-7.55,-4.65,4.65,7.55]){const w=1.3,h=4.6,geo=new T.PlaneGeometry(w,h,28,10),m=new T.Mesh(geo,velvet);m.position.set(x,h/2+.05,ZB+.12);scene.add(m);
  cloth.push({geo,base:new Float32Array(geo.attributes.position.array),w,h,ph:x});
  const r=new T.Mesh(new T.CylinderGeometry(.05,.05,w+.3,8),gold);r.rotation.z=Math.PI/2;r.position.set(x,h+.08,ZB+.17);rods.add(r)}collect(rods)}
const clothStep=t=>cloth.forEach(c=>{const p=c.geo.attributes.position,b=c.base;for(let i=0;i<p.count;i++){const x=b[i*3],y=b[i*3+1],low=(c.h/2-y)/c.h;
  const fold=Math.sin(x/c.w*Math.PI*9)*(.07+.05*low),sway=Math.sin(t*1.6+y*1.4+c.ph)*.06*low+Math.sin(t*2.7+x*5+c.ph)*.02*low;
  p.setZ(i,fold+sway+.09);p.setX(i,x*(1-.12*Math.sin(low*Math.PI)))}p.needsUpdate=true;c.geo.computeVertexNormals()});
clothStep(0);
// ---- ⑤ 빛 번짐(네온·슬롯 화면·샹들리에): 더하기 판 한 덩어리 ----
const dot=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.45)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
const glowM=new T.MeshBasicMaterial({map:dot,vertexColors:true,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false,side:T.DoubleSide});
{const g=new T.Group();const glow=(col,w,h,x,y,z,o,ry)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),glowM);m.position.set(x,y,z);m.rotation.y=ry||0;m.userData.col=new T.Color(col).multiplyScalar(o).convertSRGBToLinear()/* 밝기는 sRGB 값에 곱한다(출력 변환 뒤 섞이므로) */;g.add(m)};
 glow(0xff3d8b,17,5.2,0,4.3,Z0+.5,.45*GL);glow(0x29d6ff,11,1.6,0,3.2,Z0+.52,.5*GL);
 for(const z of[-5,-11]){glow(0xffd9a0,3.2,3.2,0,H-1.9,z+.05,.3*GL);glow(0xffd9a0,3.2,3.2,0,H-1.9,z,.3*GL,Math.PI/2)}
 slots.forEach((s,i)=>glow(slotCols[i%4],2.6,2.2,s.x-s.side*.48,1.35,s.z,.5,-s.side*Math.PI/2));collect(g)}
// ---- ⑥ 빛줄기·옅은 안개 ----
{const c=document.createElement('canvas');c.width=4;c.height=128;const x=c.getContext('2d'),r=x.createLinearGradient(0,0,0,128);r.addColorStop(0,'rgba(255,255,255,.9)');r.addColorStop(.5,'rgba(255,255,255,.3)');r.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=r;x.fillRect(0,0,4,128);
 const coneM=new T.MeshBasicMaterial({map:new T.CanvasTexture(c),vertexColors:true,transparent:true,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false});
 const g=new T.Group();const cone=(x,z,col,rt,rb,o)=>{const m=new T.Mesh(new T.CylinderGeometry(rt,rb,H-.2,20,1,true),coneM);m.position.set(x,H/2-.05,z);m.userData.col=new T.Color(col).multiplyScalar(o*LT).convertSRGBToLinear()/* 밝기는 sRGB 값에 곱한다(출력 변환 뒤 섞이므로) */;g.add(m)};
 for(let z=4;z>Z0;z-=6){cone(0,z,0xffe1a0,1.0,2.6,.1);cone(0,z,0xffe1a0,.5,1.5,.08)}
 PILLARS.forEach((p,i)=>cone(p.position.x*.62,p.position.z-2.5,i%2?0xff7ac0:0x7ac8ff,.25,1.6,.13));collect(g)}
{const c=document.createElement('canvas');c.width=256;c.height=64;const x=c.getContext('2d'),r=x.createLinearGradient(0,0,0,64);r.addColorStop(0,'rgba(255,255,255,0)');r.addColorStop(.7,'rgba(255,255,255,.5)');r.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=r;x.fillRect(0,0,256,64);
 const hazeM=new T.MeshBasicMaterial({map:new T.CanvasTexture(c),color:lin(0xff9ad0),transparent:true,opacity:.13*LT,blending:T.AdditiveBlending,depthWrite:false,fog:false});
 const g=new T.Group();for(const z of[-17.5,-13,-8.5])g.add(new T.Mesh(new T.PlaneGeometry(22,2.6),hazeM).translateY(1.2).translateZ(z));collect(g)}
// ---- ⑧ 바닥 반사: 빛나는 것만 뒤집어 바닥 아래에 두고, 바닥을 조금 비치게 ----
const floor=scene.children.find(n=>n.isMesh&&n.geometry.type==='PlaneGeometry'&&n.material.map&&n.material.map.repeat.x===20);
if(floor){floor.material.transparent=true;floor.material.opacity=.74;floor.renderOrder=-1;floor.material.needsUpdate=true}
const cl=n=>{n.updateWorldMatrix(true,false);const c=new T.Mesh(n.geometry,n.material);c.matrix.copy(n.matrixWorld);c.matrix.decompose(c.position,c.quaternion,c.scale);c.renderOrder=-2;mir.add(c)};
{const lamps=new T.Group();scene.children.slice().forEach(n=>{if(!n.isMesh||n===floor||!n.material.isMeshBasicMaterial||n.position.y<=1)return;
  if(n.geometry.type==='BoxGeometry'&&n.geometry.parameters.height===.05){const c=new T.Mesh(n.geometry,n.material);c.position.copy(n.position).y*=-1;lamps.add(c)}else cl(n)});
 slots.forEach(s=>scene.children.forEach(g=>{if(g.isGroup&&g.position.x===s.x&&g.position.z===s.z)g.children.forEach(n=>{if(n.material===s.m)cl(n)})}));
 build();if(floor)scene.add(mir);
 if(lamps.children.length){bins.clear();collect(lamps);build()}}
FX.mir=mir;FX.cloth=clothStep;
// ---- ⑧ 사람 바닥 반사: 같은 뼈대를 쓰는 뒤집힌 짝을 바닥 아래에 그림. 카메라에서 RD 미터 안의 사람만(멀면 거의 안 보이고 휴대폰에 무거움) ----
const RD=(x=>x?+x[1]:8)(/[?&]refl=([\d.]+)/.exec(location.search)),pairs=[],done=new WeakSet(),OU=T.Object3D.prototype.updateMatrixWorld;
function scan(){if(!floor||!(RD>0))return;scene.traverse(n=>{if(!n.isSkinnedMesh||done.has(n))return;done.add(n);for(let q=n.parent;q;q=q.parent)if(q===mir)return;
  const c=new T.SkinnedMesh(n.geometry,n.material);c.skeleton=n.skeleton;c.bindMatrix=n.bindMatrix;c.updateMatrixWorld=function(f){OU.call(this,f);this.bindMatrixInverse.identity()};/* 뼈가 낸 실제 자리를 그대로 받아 위아래만 뒤집음 */
  if(n.morphTargetInfluences){c.morphTargetInfluences=n.morphTargetInfluences;c.morphTargetDictionary=n.morphTargetDictionary}
  c.frustumCulled=false;c.renderOrder=-2;c.visible=false;done.add(c);mir.add(c);pairs.push([n,c])})}
function reflStep(){const cx=cam.position.x,cz=cam.position.z;for(const[n,c]of pairs){let v=n.visible;if(v){const e=n.skeleton.bones[0].matrixWorld.elements,dx=e[12]-cx,dz=e[14]-cz;v=dx*dx+dz*dz<RD*RD&&e[12]>X0&&e[12]<X1}
  if(v)for(let q=n.parent;q;q=q.parent)if(!q.visible){v=false;break}c.visible=v}}
FX.pairs=pairs;
// ---- ① 인물 치마·머리 흔들림 갱신(준비는 casino/kay.js) ----
const _hp=new T.Vector3(),_hq=new T.Quaternion(),_hs=new T.Vector3();
function hairStep(K,dt){const hb=K.B.head;if(!hb)return;hb.getWorldPosition(_hp);const sc=K.root.getWorldScale(_hs).x*(K.g2?K.g2.scale.x:1)||1;let s=K.hs;
 if(!s||!(dt>0)||dt>.2||s.q.distanceTo(_hp)>2){K.hs=s={q:_hp.clone(),v:new T.Vector3()};K.hairU.value.set(0,0,0);return}
 const n=Math.max(1,Math.round(dt*120)),h=dt/n,w=11,z=.35;for(let i=0;i<n;i++){s.v.x+=(w*w*(_hp.x-s.q.x)-2*z*w*s.v.x)*h;s.v.y+=(w*w*(_hp.y-s.q.y)-2*z*w*s.v.y)*h;s.v.z+=(w*w*(_hp.z-s.q.z)-2*z*w*s.v.z)*h;s.q.addScaledVector(s.v,h)}
 const cl=x=>.6*Math.tanh(x/.6);_hs.copy(s.q).sub(_hp).divideScalar(sc).applyQuaternion(K.g2.getWorldQuaternion(_hq).invert());K.hairU.value.set(cl(_hs.x),0,cl(_hs.z))}
function swayStep(dt){const L=window.__SWK;if(!L)return;for(const K of L){if(!K.root.parent)continue;let v=true;for(let q=K.root;q;q=q.parent)if(!q.visible){v=false;break}if(!v){K.sw=K.hs=null;continue}
  if(K.sway&&window.Dance)Dance.sway(K,dt);if(K.hairU)hairStep(K,dt)}}
// ---- 움직임: 비·커튼(커튼은 두 번에 한 번), 기둥이 숨으면 장식도 숨김 ----
let k=0,lastT=0;(function tick(now){requestAnimationFrame(tick);if(document.hidden||(typeof paused!=='undefined'&&paused))return;const t=now/1000,dt=Math.min(.1,t-lastT);lastT=t;if(!(k%90))scan();reflStep();swayStep(dt);rainT.offset.y=t*1.7;rainT.offset.x=-t*.12;if(!(k++&1))clothStep(t);
 PILLARS.forEach((p,i)=>{const L=tagged['p'+i];if(L&&L[0].visible!==p.visible)L.forEach(m=>m.visible=p.visible)})})(0);
})();
