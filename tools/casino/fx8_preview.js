(()=>{const T=THREE,lin=c=>new T.Color(c).convertSRGBToLinear();
const ZB=Z0+.11,FX=window.__FX={t:0};
// ---- ④ PBR: 금속(금 기둥·슬롯 몸통) ----
const env=null;
const gold=new T.MeshStandardMaterial({color:lin(0xe0b050),metalness:1,roughness:.2,envMap:env,envMapIntensity:window.__EI!==undefined?window.__EI:1.6});
const bodyM=new T.MeshStandardMaterial({color:lin(0x4a3668),metalness:.45,roughness:.38,envMap:env,envMapIntensity:(window.__EI!==undefined?window.__EI:1.6)*.8});
const velvet=new T.MeshStandardMaterial({color:lin(0x8a1030),metalness:0,roughness:1,side:T.DoubleSide});
const oldGold=PILLARS[0].material;
scene.traverse(n=>{if(!n.isMesh)return;if(n.material===oldGold)n.material=gold;
 else if(n.parent&&n.parent!==scene&&n.geometry.type==='BoxGeometry'&&n.material.isMeshLambertMaterial&&n.geometry.parameters.height===1.9)n.material=bodyM});
// ---- glow sprite texture ----
const gtex=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),r=g.createRadialGradient(64,64,0,64,64,64);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.25,'rgba(255,255,255,.45)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
const glow=(col,w,h,x,y,z,o,p)=>{const s=new T.Sprite(new T.SpriteMaterial({map:gtex,color:lin(col),blending:T.AdditiveBlending,depthWrite:false,transparent:true,opacity:o,fog:false}));s.scale.set(w,h,1);s.position.set(x,y,z);(p||scene).add(s);return s};
const made=[];const add=(o,p)=>{(p||scene).add(o);made.push(o);return o};
const basic=c=>new T.MeshBasicMaterial({color:lin(c)});
// ---- ② 코드로 모양: 아치 창문·처마 장식·기둥 머리·샹들리에 ----
const frameM=gold;
function rainTex(){const c=document.createElement('canvas');c.width=256;c.height=512;const g=c.getContext('2d');const gr=g.createLinearGradient(0,0,0,512);gr.addColorStop(0,'#0a1238');gr.addColorStop(.6,'#2a1a5a');gr.addColorStop(1,'#5a2a6a');g.fillStyle=gr;g.fillRect(0,0,256,512);
 let s=3;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<9;i++){const x=i*30-6,w=22+rnd()*14,h=120+rnd()*230;g.fillStyle='#070a1c';g.fillRect(x,512-h,w,h);for(let y=512-h+8;y<505;y+=11)for(let xx=x+4;xx<x+w-4;xx+=7)if(rnd()<.45){g.fillStyle=rnd()<.7?'#ffd98a':'#8ad8ff';g.fillRect(xx,y,3,5)}}
 for(let i=0;i<26;i++){g.globalAlpha=.25+rnd()*.3;g.fillStyle=['#ff5aa8','#5ad8ff','#ffd24a'][i%3];g.beginPath();g.arc(rnd()*256,300+rnd()*200,4+rnd()*9,0,7);g.fill()}g.globalAlpha=1;
 const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t}
function streakTex(){const c=document.createElement('canvas');c.width=128;c.height=256;const g=c.getContext('2d');let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;g.strokeStyle='rgba(200,225,255,.75)';g.lineWidth=1.3;for(let i=0;i<70;i++){const x=rnd()*128,y=rnd()*256,l=14+rnd()*26;g.globalAlpha=.3+rnd()*.6;g.beginPath();g.moveTo(x,y);g.lineTo(x-3,y+l);g.stroke()}const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;return t}
const skyT=rainTex(),rainT=streakTex();FX.rainT=rainT;
const glassM=new T.MeshBasicMaterial({map:skyT}),rainM=new T.MeshBasicMaterial({map:rainT,transparent:true,blending:T.AdditiveBlending,depthWrite:false,opacity:.8});
function windowAt(x,y0,w,h,wall){// wall: 'b' back, or side sign
 const g=new T.Group();const r=w/2;
 const gl=new T.Mesh(new T.PlaneGeometry(w,h),glassM);gl.position.y=h/2;g.add(gl);
 const ar=new T.Mesh(new T.CircleGeometry(r,20,0,Math.PI),glassM);ar.position.y=h;{const uv=ar.geometry.attributes.uv;for(let i=0;i<uv.count;i++)uv.setY(i,.85+uv.getY(i)*.15)}g.add(ar);
 const rn=new T.Mesh(new T.PlaneGeometry(w,h+r),rainM);rn.position.set(0,(h+r)/2,.01);g.add(rn);
 for(const sx of[-1,0,1])g.add(new T.Mesh(new T.BoxGeometry(sx?.1:.05,h,.1),frameM).translateX(sx*r).translateY(h/2));
 for(const yy of[0,h*.5,h])g.add(new T.Mesh(new T.BoxGeometry(w+.1,yy===h*.5?.05:.1,.1),frameM).translateY(yy));
 const arc=new T.Mesh(new T.TorusGeometry(r,.055,6,20,Math.PI),frameM);arc.position.y=h;g.add(arc);
 g.add(new T.Mesh(new T.BoxGeometry(w+.5,.12,.3),frameM).translateY(-.06));
 if(wall==='b')g.position.set(x,y0,ZB+.02);else{g.position.set(wall*(X1-.12),y0,x);g.rotation.y=-wall*Math.PI/2}
 add(g);g.userData.mir=1;return g}
windowAt(-6.1,1.5,1.9,2.4,'b');windowAt(6.1,1.5,1.9,2.4,'b');
for(const side of[-1,1])for(let i=0;i<6;i++)windowAt(1.45-i*3.1,2.75,1.5,1.7,side);
// 처마(금 몰딩)+네온 줄, 기둥 머리·받침
for(const side of[-1,1]){add(new T.Mesh(new T.BoxGeometry(.35,.3,Z1-Z0),gold)).position.set(side*(X1-.25),H-.25,(Z0+Z1)/2);
 const n=add(new T.Mesh(new T.BoxGeometry(.06,.06,Z1-Z0),basic(side<0?0xff3d8b:0x29d6ff)));n.position.set(side*(X1-.5),H-.5,(Z0+Z1)/2);n.userData.mir=1}
add(new T.Mesh(new T.BoxGeometry(X1-X0,.3,.35),gold)).position.set(0,H-.25,Z0+.25);
PILLARS.forEach(p=>{for(const[y,r1,r2,h]of[[.12,.48,.52,.24],[.36,.36,.46,.24],[H-.3,.55,.36,.4],[H-.62,.36,.36,.08]]){const c=add(new T.Mesh(new T.CylinderGeometry(r1,r2,h,16),gold));c.position.set(p.position.x,y,p.position.z)}
 for(let k=0;k<12;k++){const a=k/12*Math.PI*2;const f=add(new T.Mesh(new T.CylinderGeometry(.035,.035,H-1.2,5),gold));f.position.set(p.position.x+Math.cos(a)*.3,H/2,p.position.z+Math.sin(a)*.3)}p.userData.mir=1});
// 샹들리에
function chandelier(x,z){const g=new T.Group();g.position.set(x,H-1.5,z);
 g.add(new T.Mesh(new T.CylinderGeometry(.03,.03,1.4,6),gold).translateY(.75));
 const cry=new T.MeshBasicMaterial({color:lin(0xfff0c8)});const N=[[1.0,0,18],[.65,-.35,12],[.3,-.65,7]];let cnt=0;N.forEach(a=>cnt+=a[2]*3);
 const im=new T.InstancedMesh(new T.OctahedronGeometry(.05,0),cry,cnt);let k=0;const M=new T.Matrix4();
 N.forEach(([r,y,n])=>{g.add(new T.Mesh(new T.TorusGeometry(r,.035,6,28),gold).rotateX(Math.PI/2).translateZ(-y));
  for(let i=0;i<n;i++){const a=i/n*Math.PI*2;for(let j=0;j<3;j++){M.makeScale(1,1.8,1);M.setPosition(Math.cos(a)*r,y-.12-j*.17,Math.sin(a)*r);im.setMatrixAt(k++,M)}}});
 g.add(im);add(g);g.userData.mir=1;glow(0xffd9a0,3.2,3.2,x,H-1.9,z,.3);return g}
chandelier(0,-5);chandelier(0,-11);
// ---- ① 옷감: 벨벳 커튼(바람에 흔들림) ----
FX.cloth=[];
function curtain(x,z,ry,w){const h=4.6,geo=new T.PlaneGeometry(w,h,28,10);const m=new T.Mesh(geo,velvet);m.position.set(x,h/2+.05,z);m.rotation.y=ry;add(m);
 const p=geo.attributes.position,base=new Float32Array(p.array);FX.cloth.push({geo,base,w,h,ph:x});
 add(new T.Mesh(new T.CylinderGeometry(.05,.05,w+.3,8),gold).rotateZ(Math.PI/2)).position.set(x,h+.08,z+.05);return m}
curtain(-7.55,ZB+.12,0,1.3);curtain(-4.65,ZB+.12,0,1.3);curtain(4.65,ZB+.12,0,1.3);curtain(7.55,ZB+.12,0,1.3);
FX.clothStep=t=>FX.cloth.forEach(c=>{const p=c.geo.attributes.position,b=c.base;for(let i=0;i<p.count;i++){const x=b[i*3],y=b[i*3+1],low=(c.h/2-y)/c.h;// 0 top..1 bottom
  const fold=Math.sin(x/c.w*Math.PI*9)*(.07+.05*low);const sway=Math.sin(t*1.6+y*1.4+c.ph)*.06*low+Math.sin(t*2.7+x*5+c.ph)*.02*low;
  p.setZ(i,fold+sway+.09);p.setX(i,x*(1-.12*Math.sin(low*Math.PI)))}p.needsUpdate=true;c.geo.computeVertexNormals()});
FX.clothStep(0);
// ---- ⑤ 스스로 빛남: 네온·슬롯 화면·조명 번짐 ----
glow(0xff3d8b,17,5.2,0,4.3,Z0+.5,.45);glow(0x29d6ff,11,1.6,0,3.2,Z0+.5,.5);
slots.forEach((s,i)=>glow(slotCols[i%4],2.6,2.2,s.x-s.side*.55,1.35,s.z,.5));
// ---- ⑥ 부피 안개·빛줄기 ----
const coneT=(()=>{const c=document.createElement('canvas');c.width=4;c.height=128;const g=c.getContext('2d'),r=g.createLinearGradient(0,0,0,128);r.addColorStop(0,'rgba(255,255,255,.9)');r.addColorStop(.5,'rgba(255,255,255,.3)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,4,128);return new T.CanvasTexture(c)})();
FX.cones=[];const cone=(x,z,col,rt,rb,o)=>{const m=new T.Mesh(new T.CylinderGeometry(rt,rb,H-.2,20,1,true),new T.MeshBasicMaterial({map:coneT,color:lin(col),transparent:true,opacity:o,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide,fog:false}));m.position.set(x,H/2-.05,z);add(m);FX.cones.push(m)};
for(let z=4;z>Z0;z-=6){cone(0,z,0xffe1a0,1.0,2.6,.1);cone(0,z,0xffe1a0,.5,1.5,.08)}
PILLARS.forEach((p,i)=>cone(p.position.x*.62,p.position.z-2.5,i%2?0xff7ac0:0x7ac8ff,.25,1.6,.13));
// 바닥 근처 옅은 안개 띠
{const c=document.createElement('canvas');c.width=256;c.height=64;const g=c.getContext('2d'),r=g.createLinearGradient(0,0,0,64);r.addColorStop(0,'rgba(255,255,255,0)');r.addColorStop(.7,'rgba(255,255,255,.5)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,256,64);const t=new T.CanvasTexture(c);
 for(const z of[-17.5,-13,-8.5]){const m=add(new T.Mesh(new T.PlaneGeometry(22,2.6),new T.MeshBasicMaterial({map:t,color:lin(0xff9ad0),transparent:true,opacity:.13,blending:T.AdditiveBlending,depthWrite:false,fog:false})));m.position.set(0,1.2,z)}}
// ---- ⑧ 바닥 반사: 빛나는 것만 뒤집어 바닥 아래에 ----
const floor=scene.children.find(n=>n.isMesh&&n.geometry.type==='PlaneGeometry'&&n.material.map&&n.material.map.repeat.x===20);
floor.material.transparent=true;floor.material.opacity=.74;floor.renderOrder=-1;floor.material.needsUpdate=true;
const mir=new T.Group();mir.scale.y=-1;scene.add(mir);
const cl=n=>{n.updateWorldMatrix(true,true);const c=n.clone();c.matrix.copy(n.matrixWorld);c.matrix.decompose(c.position,c.quaternion,c.scale);c.traverse(q=>{q.renderOrder=-2});mir.add(c)};
scene.children.slice().forEach(n=>{if(n===mir||n===floor)return;if(n.userData.mir)cl(n);else if(n.isMesh&&n.material.isMeshBasicMaterial&&!n.isSprite&&n.position.y>1)cl(n)});
slots.forEach(s=>{scene.children.forEach(g=>{if(g.isGroup&&g.position.x===s.x&&g.position.z===s.z)g.children.forEach(n=>{if(n.material===s.m)cl(n)})})});
// ---- 움직임 ----
(function tick(now){requestAnimationFrame(tick);const t=now/1000;FX.t=t;rainT.offset.y=t*1.7;rainT.offset.x=-t*.12;if(!window.__FXnoCloth)FX.clothStep(t);FX.cones.forEach((m,i)=>m.material.opacity=m.material.userData.o||(m.material.userData.o=m.material.opacity))})(0);
})();
