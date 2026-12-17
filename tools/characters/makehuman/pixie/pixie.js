window.addPixie=function(opt){const S=__S,T=S.T;if(window.__px){__px.forEach(o=>o.parent.remove(o))}window.__px=[];
S.g2.updateWorldMatrix(true,true);const ws=S.g2.getWorldScale(new T.Vector3()).y;const box=new T.Box3().setFromObject(S.g2);const u=(box.max.y-box.min.y)/ws/17;
const L=b=>S.g2.worldToLocal(S.BB[b].getWorldPosition(new T.Vector3()));
// 날개 4장 (투명, 무지개빛 가장자리)
const wg=new T.Group();wg.position.copy(L('spine_03'));
const wm=new T.MeshPhysicalMaterial({color:0xdff6ff,transparent:true,opacity:.38,side:T.DoubleSide,roughness:.1,metalness:0,iridescence:1,emissive:0x6fb8d8,emissiveIntensity:.25,depthWrite:false});
const em=new T.LineBasicMaterial({color:0xffffff,transparent:true,opacity:.8});
for(const sg of[1,-1])for(const [len,wid,ang,dy] of [[4.6,1.5,.55,.3],[3.4,1.1,-.35,-.7]]){
 const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(len*.3,wid,len*.85,wid*1.1,len,wid*.2);sh.bezierCurveTo(len*.9,-wid*.5,len*.4,-wid*.5,0,0);
 const g=new T.ShapeGeometry(sh,24);const m=new T.Mesh(g,wm);const ln=new T.LineLoop(new T.BufferGeometry().setFromPoints(sh.getPoints(40).map(p=>new T.Vector3(p.x,p.y,0))),em);
 const w=new T.Group();w.add(m,ln);w.scale.set(sg*u,u,u);w.rotation.z=sg*ang;w.position.set(sg*.3*u,dy*u,-1.1*u);w.rotation.y=sg*.5;wg.add(w)}
// 뾰족한 귀
const hg=new T.Group();hg.position.copy(L('head'));hg.scale.setScalar((opt&&opt.hs)||1);
const sk=new T.MeshStandardMaterial({color:0xfbf3f2,emissive:0xeef6ff,emissiveIntensity:(opt&&opt.glow!=null)?opt.glow:.15,roughness:.5});
// opt.ears: 0이면 뾰족 귀를 달지 않음(몸의 진짜 귀를 뾰족하게 만든 경우), 'leaf'면 귓바퀴·귓속이 있는 잎 모양 큰 귀, 없으면 원뿔 귀. opt.earLen은 길이 배율
const EM=opt&&opt.ears;const EL=(opt&&opt.earLen)||1;
if(EM==='leaf'){const sk2=new T.MeshStandardMaterial({color:0xf3c9c6,emissive:0xeef6ff,emissiveIntensity:.02,roughness:.6});
 for(const sg of[1,-1]){const sh=new T.Shape();sh.moveTo(-.16,0);sh.bezierCurveTo(-.3,.35,-.16,.9,.06,1.25*EL);sh.bezierCurveTo(.12,.8,.24,.35,.14,0);sh.bezierCurveTo(.05,-.1,-.08,-.1,-.16,0);
  const g=new T.ExtrudeGeometry(sh,{depth:.035,bevelEnabled:true,bevelThickness:.03,bevelSize:.03,bevelSegments:3,curveSegments:16});const e=new T.Mesh(g,sk);
  const ih=new T.Shape();ih.moveTo(-.07,.08);ih.bezierCurveTo(-.17,.35,-.08,.75,.04,1.02*EL);ih.bezierCurveTo(.06,.7,.12,.35,.07,.08);ih.bezierCurveTo(.02,.03,-.03,.03,-.07,.08);
  const iq=new T.Mesh(new T.ShapeGeometry(ih,16),sk2);iq.position.z=.068;const o=new T.Group();o.add(e,iq);o.scale.set(sg*u*((opt&&opt.earW)||1),u,u);o.position.set(sg*.5*u,.22*u,.02*u);o.rotation.order='YZX';o.rotation.z=-sg*.95;o.rotation.y=sg*.5;hg.add(o)}}
else if(EM!==0){for(const sg of[1,-1]){const cg=new T.ConeGeometry(.16*u,.75*u,10);cg.translate(0,.3*u,0);const c=new T.Mesh(cg,sk);c.scale.z=.45;c.position.set(sg*.6*u,.3*u,.12*u);c.rotation.z=-sg*1.0;hg.add(c)}}
// 꽃잎 치마
// opt.skirt={r:허리에서 떨어진 거리,tilt:벌어지는 각,w:꽃잎 너비,len:길이,off:1이면 꽃잎 치마 없음} 타이트한 원피스는 off:1로 두고 dress.py의 HEMD로 길이를 정한다
const SK=Object.assign({r:1.25,tilt:-.42,w:1,len:1},opt&&opt.skirt);
const pg=new T.Group();pg.position.copy(L('pelvis'));pg.position.y+=0.15*u;
const pm=new T.MeshStandardMaterial({color:0x5a84c6,side:T.DoubleSide,roughness:.55});const pm2=new T.MeshStandardMaterial({color:0x4672b8,side:T.DoubleSide,roughness:.55});
if(!SK.off)for(let r=0;r<2;r++)for(let i=0;i<10;i++){const a=(i+(r?.5:0))/10*Math.PI*2;const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(.9,-.8,.7,-2.6,0,-3.2);sh.bezierCurveTo(-.7,-2.6,-.9,-.8,0,0);
 const m=new T.Mesh(new T.ShapeGeometry(sh,12),r?pm2:pm);m.scale.set(u*(r?.95:1.1)*SK.w,u*(r?.95:1.1)*SK.len,1);const o=new T.Group();o.rotation.y=a;m.position.set(0,-(r?.2:0)*u,SK.r*u);m.rotation.x=SK.tilt;o.add(m);pg.add(o)}
// 반짝이 가루
const sp=new T.Group();const sm=new T.MeshBasicMaterial({color:0xfff2a8});let s=7;const rnd=()=>(s=(s*9301+49297)%233280)/233280;
for(let i=0;i<70;i++){const t=rnd();const m=new T.Mesh(new T.SphereGeometry((.03+rnd()*.05)*u,6,4),sm);m.position.set((Math.sin(t*9)*3+(rnd()-.5)*2)*u,(1+t*14)*u,(-1.5+rnd()*2)*u);sp.add(m)}
// 꽃잎 신 (선택): 발등과 발꿈치를 꽃잎 5장이 감싸고 발끝은 뾰족하게 말려 올라감
const fs=new T.Group();if(opt&&opt.shoes){const fm=new T.MeshStandardMaterial({color:0xe0604c,side:T.DoubleSide,roughness:.5});const fm2=new T.MeshStandardMaterial({color:0xffd0c4,side:T.DoubleSide,roughness:.5});
 for(const sd of['l','r']){const a=L('foot_'+sd),b=L('ball_'+sd);const f=new T.Group();const dir=b.clone().sub(a);const len=dir.length();dir.y=0;f.position.set((a.x+b.x)/2,b.y-.12*u,(a.z+b.z)/2);f.rotation.y=Math.atan2(dir.x,dir.z);
  const sl=new T.Mesh(new T.SphereGeometry(1,24,12,0,Math.PI*2,0,Math.PI/2),fm);sl.scale.set(.47*u,.5*u,len*1.05);sl.position.z=.22*u;f.add(sl);
  for(let i=0;i<7;i++){const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(.4,.3,.3,.9,0,1.1);sh.bezierCurveTo(-.3,.9,-.4,.3,0,0);
   const m=new T.Mesh(new T.ShapeGeometry(sh,10),i%2?fm2:fm);m.scale.setScalar(.55*u);const o=new T.Group();o.rotation.y=i/7*Math.PI*2;m.position.set(0,.25*u,.32*u);m.rotation.x=.35;o.add(m);o.position.z=-len*.45;f.add(o)}
  const tip=new T.Mesh(new T.ConeGeometry(.16*u,.6*u,10),fm2);tip.position.set(0,.14*u,len*1.0+.28*u);tip.rotation.x=1.25;f.add(tip);fs.add(f)}}
// 빛나는 흰 피부(opt.glow, 기본 켬)와 머리 빈틈 메우기. opt.dim(예: 0.85)은 피부 밝기를 낮춰 조명에 하얗게 날아가는 것을 막는다
const gl=(opt&&opt.glow!=null)?opt.glow:.15;const dim=(opt&&opt.dim)||1;S.g2.traverse(o=>{if(!o.isMesh)return;const m=o.material;
 if(o.name=='body'){m.emissive=new T.Color(0xeef6ff);m.emissiveIntensity=gl;m.roughness=.5;m.color.setScalar(dim)}
 if(o.name=='hair'&&!m.transparent){m.alphaTest=.25;m.needsUpdate=true}});
for(const o of[wg,hg,pg,sp,fs]){S.g2.add(o);__px.push(o)}};
// 귓불 크리스탈 귀걸이 반짝임(earcrystal.py가 모델에 적어 둔 M.earcrystal 자리에 네 갈래 빛). 자세를 잡은 뒤 post에서 pxEarGlint(크기 m, 세기) 호출
window.pxEarGlint=function(size,op){const S=__S,T=S.T,me=S.g2.children.find(c=>c.name=='earrings');if(!me||!S.M.earcrystal)return;window.__px=window.__px||[];
 const cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d');const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(0.18,'rgba(210,240,255,0.55)');g.addColorStop(1,'rgba(200,230,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);
 x.strokeStyle='rgba(255,255,255,0.95)';x.lineWidth=1.6;x.beginPath();x.moveTo(32,2);x.lineTo(32,62);x.moveTo(2,32);x.lineTo(62,32);x.stroke();
 const tx=new T.CanvasTexture(cv);S.g2.updateWorldMatrix(true,true);const sk=me.skeleton,i=sk.bones.indexOf(S.BB.head);
 for(const v of S.M.earcrystal){const p=new T.Vector3(...v).applyMatrix4(me.bindMatrix).applyMatrix4(sk.boneInverses[i]).applyMatrix4(S.BB.head.matrixWorld).applyMatrix4(me.bindMatrixInverse);me.localToWorld(p);
  const sp=new T.Sprite(new T.SpriteMaterial({map:tx,blending:T.AdditiveBlending,depthWrite:false,transparent:true,opacity:op||1}));sp.scale.set(size||0.02,size||0.02,1);sp.position.copy(p);sp.renderOrder=9;S.sc.add(sp);__px.push(sp)}};
