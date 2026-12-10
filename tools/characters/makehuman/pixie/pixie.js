window.addPixie=function(){const S=__S,T=S.T;if(window.__px){__px.forEach(o=>o.parent.remove(o))}window.__px=[];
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
const hg=new T.Group();hg.position.copy(L('head'));
const sk=new T.MeshStandardMaterial({color:0xe9b9a2,roughness:.6});
for(const sg of[1,-1]){const c=new T.Mesh(new T.ConeGeometry(.16*u,.75*u,10),sk);c.scale.z=.45;c.position.set(sg*.82*u,.42*u,-.05*u);c.rotation.z=-sg*1.0;hg.add(c)}
// 꽃잎 치마
const pg=new T.Group();pg.position.copy(L('pelvis'));pg.position.y+=0.15*u;
const pm=new T.MeshStandardMaterial({color:0xff8f7a,side:T.DoubleSide,roughness:.55});const pm2=new T.MeshStandardMaterial({color:0xffc0b0,side:T.DoubleSide,roughness:.55});
for(let r=0;r<2;r++)for(let i=0;i<10;i++){const a=(i+(r?.5:0))/10*Math.PI*2;const sh=new T.Shape();sh.moveTo(0,0);sh.bezierCurveTo(.9,-.8,.7,-2.6,0,-3.2);sh.bezierCurveTo(-.7,-2.6,-.9,-.8,0,0);
 const m=new T.Mesh(new T.ShapeGeometry(sh,12),r?pm2:pm);m.scale.setScalar(u*(r?.95:1.1));const o=new T.Group();o.rotation.y=a;m.position.set(0,-(r?.2:0)*u,1.25*u);m.rotation.x=-.42;o.add(m);pg.add(o)}
// 반짝이 가루
const sp=new T.Group();const sm=new T.MeshBasicMaterial({color:0xfff2a8});let s=7;const rnd=()=>(s=(s*9301+49297)%233280)/233280;
for(let i=0;i<70;i++){const t=rnd();const m=new T.Mesh(new T.SphereGeometry((.03+rnd()*.05)*u,6,4),sm);m.position.set((Math.sin(t*9)*3+(rnd()-.5)*2)*u,(1+t*14)*u,(-1.5+rnd()*2)*u);sp.add(m)}
for(const o of[wg,hg,pg,sp]){S.g2.add(o);__px.push(o)}};
