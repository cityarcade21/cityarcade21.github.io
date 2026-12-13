// 인물 장면 사진(2026-12-12 "단체3", 사용자 요청: 9명이 다양한 장소에서 앉기·점프·뛰기·먹기·댄스·요가·복싱 100장).
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/scene_photo.js <장면.json> <저장폴더> [이름,이름...]
// 장면.json: [{name, stage:'park'|'beach'|'gym'|'studio'|'club'|'cafe'|'street'|'rooftop'|'plate', plate:'배경.jpg'(stage plate일 때),
//   cam:{x,y,z,lx,ly,lz,fov}, people:[{id,x,z,yaw,ik:{l,r},legs:{l:[들기,벌리기,무릎,발목,돌림],r:[..]},pel:[..],spine,head,air,w:{fin},prop:[{b:'hand_r',k:'glove'}]}], props:[{k:'bench',x,z,yaw,s}]}]
// 크기 1080×1350(인스타 게시물). 팔은 목표 이름(group_photo.html target0), 다리는 각도. 몸은 가장 낮은 점이 땅(y 0)에 닿게 자동으로 세운다(air: 띄우기).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,SPEC,OUTD='.',ONLY]=process.argv,PORT=process.env.PORT||8802,W=+(process.env.W||1080),H=+(process.env.H||1350);
const MAIN=require.main===module,scenes=MAIN?JSON.parse(fs.readFileSync(SPEC,'utf8')).filter(s=>!ONLY||ONLY.split(',').includes(s.name)):[];if(MAIN)fs.mkdirSync(OUTD,{recursive:true});
// 무대·소품 만들기(페이지 안에서 돈다)
const BUILD=({sc:S,T,G})=>{const sc=G.sc,M=(c,o={})=>new T.MeshLambertMaterial({color:c,...o}),B=(w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.rotation.y=ry;sc.add(m);return m},
 C=(rt,rb,h,c,x,y,z,n=12)=>{const m=new T.Mesh(new T.CylinderGeometry(rt,rb,h,n),typeof c==='number'?M(c):c);m.position.set(x,y,z);sc.add(m);return m},
 Sp=(r,c,x,y,z,sx=1,sy=1,sz=1)=>{const m=new T.Mesh(new T.SphereGeometry(r,16,12),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.scale.set(sx,sy,sz);sc.add(m);return m},
 P=(w,d,c,y=0)=>{const m=new T.Mesh(new T.PlaneGeometry(w,d),typeof c==='number'?M(c):c);m.rotation.x=-Math.PI/2;m.position.y=y;sc.add(m);return m},
 grad=(a,b)=>{document.body.style.background=`linear-gradient(${a},${b})`},rnd=(()=>{let s=7;return()=>(s=(s*16807)%2147483647)/2147483647})();
 const tree=(x,z,s=1)=>{C(.8*s,1.1*s,10*s,0x6b4a2f,x,5*s,z);for(const [dx,dy,dz,r] of [[0,13,0,5],[-3,11,1,3.6],[3,11.5,-1,3.8],[0,16,0,3.4]])Sp(r*s,0x3f8a3a,x+dx*s,dy*s,z+dz*s)};
 const palm=(x,z,s=1)=>{const t=C(.6*s,.9*s,22*s,0x9b7a4c,x,11*s,z);t.rotation.z=.12;for(let i=0;i<7;i++){const l=new T.Mesh(new T.ConeGeometry(1.2*s,11*s,4),M(0x3c9a46));l.position.set(x+2.6*s+Math.cos(i*.9)*4*s,21.5*s,z+Math.sin(i*.9)*4*s);l.rotation.set(Math.sin(i*.9)*1.2,0,-Math.cos(i*.9)*1.2+.2);sc.add(l)}};
 const bench=(x,z,ry=0,w=16,h=4.6)=>{const g=new T.Group();const add=(m,px,py,pz)=>{m.position.set(px,py,pz);g.add(m)};add(new T.Mesh(new T.BoxGeometry(w,.5,4),M(0xa8743f)),0,h,0);add(new T.Mesh(new T.BoxGeometry(w,4,.4),M(0xa8743f)),0,h+2.6,-1.9);for(const sx of [-1,1])add(new T.Mesh(new T.BoxGeometry(.5,h,3.6),M(0x333340)),sx*(w/2-1),h/2,0);g.position.set(x,0,z);g.rotation.y=ry;sc.add(g)};
 const stool=(x,z,h)=>{C(1.8,1.8,.6,0xd94f6a,x,h-.3,z,20);C(.25,.35,h-.6,0xcccccc,x,(h-.6)/2,z,8)};
 const table=(x,z,r=4,h=7.5,c=0xf4efe6)=>{C(r,r,.5,c,x,h,z,24);C(.35,.6,h,0x444455,x,h/2,z,8)};
 const st={
  park:()=>{grad('#8fd3ff','#e8f7ff');P(600,400,0x7cc35a);P(40,400,0xd8c39a,.02).position.x=-10;for(let i=0;i<14;i++)tree(-90+i*14+rnd()*6,-60-rnd()*40,1+rnd()*.5);Sp(60,0x8ccf6e,0,-40,-230,4,1,1)},
  picnic:()=>{st.park();P(26,20,M(0xe8505b),.05);for(let i=0;i<6;i++)P(26,1.4,M(0xffffff),.06).position.z=-9+i*3.6},
  beach:()=>{grad('#4fb3ff','#ffe3b0');P(600,400,0xf2d79c);const sea=P(600,200,M(0x2a9fd6,{emissive:0x0a3550}),.05);sea.position.z=-160;P(600,8,M(0xffffff),.08).position.z=-60;Sp(14,M(0xfff3b0,{emissive:0xffd36a}),70,60,-300);palm(-30,-30);palm(38,-38,.9);
   C(.25,.25,16,0xffffff,24,8,-8);const u=new T.Mesh(new T.ConeGeometry(9,4,10),M(0xff5d73));u.position.set(24,16,-8);sc.add(u)},
  pool:()=>{grad('#5cc3ff','#e9f6ff');const X0=-34,X1=34,Z0=-40,Z1=8,deck=0xe9e2d4;   // 수영장(2026-12-13 비키니5): 물속 사람은 y -12(바닥)에 세우면 물이 가슴 아래까지
   P(600,Z0+200,deck).position.z=(Z0-200)/2+0;const f=P(600,300,deck);f.position.z=Z1+150;P(X0+300,Z1-Z0,deck).position.set((X0-300)/2,0,(Z0+Z1)/2);P(300-X1,Z1-Z0,deck).position.set((X1+300)/2,0,(Z0+Z1)/2);
   const tile=M(0x7fd3e8);B(X1-X0,.4,Z1-Z0,0x5ec4dc,0,-12.2,(Z0+Z1)/2);for(const [w,d,x,z] of [[X1-X0,.5,0,Z0],[X1-X0,.5,0,Z1],[.5,Z1-Z0,X0,(Z0+Z1)/2],[.5,Z1-Z0,X1,(Z0+Z1)/2]])B(w,12,d,tile,x,-6,z);
   for(const [w,d,x,z] of [[X1-X0+3,1.5,0,Z0-.6],[X1-X0+3,1.5,0,Z1+.6],[1.5,Z1-Z0,X0-.6,(Z0+Z1)/2],[1.5,Z1-Z0,X1+.6,(Z0+Z1)/2]])B(w,.35,d,0xf7f7f2,x,.1,z);   // 물가 돌
   const w=P(X1-X0,Z1-Z0,new T.MeshLambertMaterial({color:0x37b6e6,emissive:0x0b4a66,transparent:true,opacity:.62,depthWrite:false}),-1.2);w.position.x=0;w.position.z=(Z0+Z1)/2;w.renderOrder=5;
   for(let k=0;k<3;k++){const lg=new T.Group();lg.add(new T.Mesh(new T.BoxGeometry(6,.6,15),M(0xffffff)));const bk=new T.Mesh(new T.BoxGeometry(6,.6,6),M(0xffffff));bk.position.set(0,2.2,-7);bk.rotation.x=-.7;lg.add(bk);lg.position.set(48+k*9,2.2,-14);sc.add(lg)}
   C(.25,.25,16,0xffffff,-46,8,-18);const u=new T.Mesh(new T.ConeGeometry(9,4,10),M(0x2fb38a));u.position.set(-46,16,-18);sc.add(u);
   B(260,40,4,0xf3efe6,0,20,-110);for(let k=-5;k<=5;k++)B(10,14,.3,0x9fd8f0,k*22,24,-107.8);palm(-60,-70);palm(62,-74,.95);palm(-20,-90,.85)},
  gym:()=>{grad('#2b2d3a','#15161f');P(600,400,0x8a5a36);B(400,60,1,0x3d4252,0,30,-60);for(let i=-3;i<=3;i++)B(14,10,.3,M(0xffffff,{emissive:0x888888}),i*30,40,-59.4);
   const r=26;P(2*r,2*r,0x2f6fd6,.06).position.z=-14;for(const [x,z] of [[-r,-r-14],[r,-r-14],[-r,r-14],[r,r-14]])C(.6,.6,14,0xdddddd,x,7,z);
   for(const h of [6,9,12])for(const [a,b,len,ry,x,z] of [[0,0,2*r,0,0,-r-14],[0,0,2*r,Math.PI/2,-r,-14],[0,0,2*r,Math.PI/2,r,-14]]){const m=new T.Mesh(new T.CylinderGeometry(.15,.15,len,6),M(0xff3344));m.rotation.z=Math.PI/2;m.rotation.y=ry;m.position.set(x,h,z);sc.add(m)}
   for(const x of [-60,60]){C(.3,.3,10,0x888888,x,22,-50);C(2.4,2.4,9,0xc0302f,x,13,-50)}},
  studio:()=>{grad('#f6efe6','#e9dccb');P(600,400,0xc89b6d);B(400,80,1,0xf4ece0,0,40,-50);for(const x of [-45,-15,15,45])B(22,36,.3,M(0xdff1ff,{emissive:0x9fb8c8}),x,30,-49.4);
   for(const x of [-60,62]){C(3,2.4,5,0xffffff,x,2.5,-40);Sp(6,0x4c9a4f,x,9,-40,1,1.4,1)}},
  club:()=>{grad('#1a0630','#05010c');P(600,400,M(0x14101e));for(let i=-4;i<=4;i++)for(let j=0;j<4;j++)P(9.5,9.5,M([0xff3fa4,0x3fd0ff,0xffd23f,0x8a5cff][(i+j+8)%4],{emissive:[0x701440,0x145a70,0x705a14,0x3a2470][(i+j+8)%4]}),.04).position.set(i*10,.04,-j*10+6);
   B(400,80,1,0x0c0716,0,40,-60);for(let i=0;i<5;i++){const c=new T.Mesh(new T.ConeGeometry(14,60,24,1,true),new T.MeshBasicMaterial({color:[0xff4fd8,0x4fd8ff,0xfff04f,0xff4fd8,0x4fd8ff][i],transparent:true,opacity:.13,depthWrite:false,side:T.DoubleSide}));c.position.set(-60+i*30,40,-35);c.rotation.z=(i-2)*.25;sc.add(c)}
   Sp(4,M(0xdddddd,{emissive:0x666666}),0,62,-20)},
  cafe:()=>{grad('#ffe8cf','#f3c9a0');P(600,400,0x9c6b4a);B(400,80,1,0xf6e2c4,0,40,-45);for(const x of [-50,-20,10,40])B(20,26,.3,M(0xcfe9ff,{emissive:0x8ab0c8}),x,26,-44.4);B(60,10,6,0x6b3e26,60,5,-38)},
  street:()=>{grad('#7fb4ff','#ffd9b8');P(600,400,0x6a6a72);P(600,30,0xb9b4aa,.03).position.z=-22;for(let i=0;i<10;i++){const h=40+rnd()*60,w=22+rnd()*8,b=B(w,h,20,[0xd9a36b,0xc9785c,0xe6d3b3,0x9fb3c8][i%4],-110+i*26,h/2,-48);
    for(let y=8;y<h-4;y+=9)for(let x=-w/2+4;x<w/2-2;x+=6)B(3,5,.3,M(0x30405a,{emissive:0x1a2030}),b.position.x+x,y,-37.8)}},
  rooftop:()=>{grad('#ff9a6b','#3b2a6b');P(600,400,0x4a4652);B(400,5,1,0x777080,0,2.5,-30);for(let i=0;i<24;i++){const h=30+rnd()*120;B(20,h,20,M(0x2a2540,{emissive:0x120e22}),-260+i*24,h/2-60,-200-rnd()*60)}
   for(let i=0;i<9;i++){const b=Sp(.8,M(0xffd27a,{emissive:0xffb03a}),-60+i*15,22+(i%2)*1.5,-25)}},
  plate:()=>{document.body.style.background=`url(${S.plate}) center/cover`}};
 (st[S.stage]||st.park)();
 const pr={bench:(o)=>bench(o.x,o.z,o.yaw||0,o.w||16,o.h||4.6),stool:o=>stool(o.x,o.z,o.h||5),table:o=>table(o.x,o.z,o.r,o.h),mat:o=>{const m=P(7,17,M(o.c||0x7a5cff),.05);m.position.set(o.x,.05,o.z);m.rotation.z=(o.yaw||0)*Math.PI/180},
  box:o=>B(o.w,o.h,o.d,o.c,o.x,o.h/2+(o.y||0),o.z,(o.yaw||0)*Math.PI/180),tree:o=>tree(o.x,o.z,o.s||1),palm:o=>palm(o.x,o.z,o.s||1),
  ball:o=>Sp(o.r||1.6,o.c||0xffffff,o.x,o.y||(o.r||1.6),o.z),bag:o=>{C(.2,.2,8,0x888888,o.x,o.y+4,o.z);C(2.6,2.6,9,o.c||0xc0302f,o.x,o.y-2,o.z)}};
 for(const o of S.props||[])pr[o.k]&&pr[o.k](o);
 // 손에 드는 소품
 const HP={glove:(c)=>{const g=new T.Group(),m=new T.Mesh(new T.SphereGeometry(1,16,12),M(c||0xd92b2b));m.scale.set(.85,1,1.05);g.add(m);return g},
  cone:()=>{const g=new T.Group(),c=new T.Mesh(new T.ConeGeometry(.55,1.8,12),M(0xd8a25a));c.rotation.x=Math.PI;c.position.y=-.4;const s=new T.Mesh(new T.SphereGeometry(.65,12,10),M(0xffb3cf));s.position.y=.6;g.add(c,s);return g},
  burger:()=>{const g=new T.Group();[[0xd9963c,.5,.35],[0x5a3420,.25,0],[0x5cb84a,.12,-.2],[0xd9963c,.3,-.4]].forEach(([c,h,y])=>{const m=new T.Mesh(new T.CylinderGeometry(.85,.85,h,16),M(c));m.position.y=y;g.add(m)});return g},
  cup:()=>{const g=new T.Group(),m=new T.Mesh(new T.CylinderGeometry(.55,.45,1.4,14),M(0xffffff));g.add(m);const l=new T.Mesh(new T.CylinderGeometry(.57,.57,.25,14),M(0x5a3a22));l.position.y=.7;g.add(l);return g},
  mic:()=>{const g=new T.Group(),h=new T.Mesh(new T.CylinderGeometry(.18,.14,1.6,8),M(0x222222)),b=new T.Mesh(new T.SphereGeometry(.38,10,8),M(0x999999));b.position.y=.95;g.add(h,b);return g},
  phone:()=>{const g=new T.Group(),m=new T.Mesh(new T.BoxGeometry(.75,1.5,.12),M(0x1d1d24));g.add(m);const sc2=new T.Mesh(new T.PlaneGeometry(.62,1.3),M(0x5fa8ff,{emissive:0x2a5a90}));sc2.position.z=.07;g.add(sc2);return g},
  ball:()=>{const g=new T.Group();g.add(new T.Mesh(new T.SphereGeometry(1.2,20,14),M(0xe8762c)));return g},
  box:()=>{const g=new T.Group();g.add(new T.Mesh(new T.BoxGeometry(3.6,2.6,2.6),M(0xc89a5c)));const t=new T.Mesh(new T.BoxGeometry(3.62,.3,.6),M(0xe8d9b0));t.position.y=1.3;g.add(t);return g},
  balloon:()=>{const g=new T.Group(),b=new T.Mesh(new T.SphereGeometry(1.5,20,16),M(0xff4f7a,{emissive:0x401020}));b.scale.set(1,1.2,1);b.position.y=5;const s=new T.Mesh(new T.CylinderGeometry(.03,.03,3.4,4),M(0xffffff));s.position.y=1.7;g.add(b,s);return g},
 bowl:()=>{const g=new T.Group(),m=new T.Mesh(new T.SphereGeometry(1.1,16,8,0,Math.PI*2,Math.PI/2,Math.PI/2),M(0xf2f2f2,{side:T.DoubleSide}));const n=new T.Mesh(new T.CircleGeometry(1,16),M(0xf0c060));n.rotation.x=-Math.PI/2;n.position.y=-.15;g.add(m,n);return g}};
 for(const P2 of G.P)for(const q of P2.o.prop||[]){if((q.mid||q.wb)&&HP[q.k]){P2.K.root.updateMatrixWorld(true);const a=P2.K.B[q.wb||'hand_l'].getWorldPosition(new T.Vector3()),b2=P2.K.B[q.wb||'hand_r'].getWorldPosition(new T.Vector3()),m=HP[q.k](q.c);m.position.copy(a.add(b2).multiplyScalar(.5)).add(new T.Vector3(...(q.at||[0,0,0])).applyQuaternion(P2.K.root.quaternion));m.quaternion.copy(P2.K.root.quaternion);if(q.r)m.quaternion.multiply(new T.Quaternion().setFromEuler(new T.Euler(...q.r.map(a=>a*Math.PI/180))));m.scale.setScalar(q.s||1);sc.add(m);continue}   // mid: 두 손 가운데(상자·공), wb:'hand_r' 그 손 자리에 똑바로(마이크)
  const b=P2.K.B[q.b];if(!b||!HP[q.k])continue;const m=HP[q.k](q.c);const s=q.b.endsWith('_l')?1:-1;m.position.set(...(q.at||[s*.3,-.2,.9]));if(q.r)m.rotation.set(...q.r.map(a=>a*Math.PI/180));m.scale.setScalar(q.s||1);m.traverse(o=>o.frustumCulled=false);b.add(m);
  if(q.up||(q.up==null&&['cup','cone','balloon'].includes(q.k))){P2.K.root.updateMatrixWorld(true);m.quaternion.copy(b.getWorldQuaternion(new T.Quaternion()).invert().multiply(P2.K.root.quaternion));if(q.r)m.quaternion.multiply(new T.Quaternion().setFromEuler(new T.Euler(...q.r.map(a=>a*Math.PI/180))))}}   // up: 소품을 똑바로 세움(컵·아이스크림이 손 따라 눕지 않게)
 const c=S.cam||{};G.cam.fov=c.fov||30;G.cam.aspect=innerWidth/innerHeight;G.cam.updateProjectionMatrix();G.cam.position.set(c.x||0,c.y==null?14:c.y,c.z==null?70:c.z);G.cam.lookAt(c.lx||0,c.ly==null?9:c.ly,c.lz||0);
 G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)};
module.exports={BUILD};   // pool_reel.js가 무대를 빌려 씀
if(MAIN)(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const S of scenes){const p=await b.newPage({viewport:{width:W/(+(process.env.DSF||2)),height:H/(+(process.env.DSF||2))},deviceScaleFactor:+(process.env.DSF||2)});p.on('pageerror',e=>console.log('ERR',e.message));
  const sc={...S,title:'',nofloor:true,people:S.people.map(o=>({w:{fin:7,fins:null},...o,ik:o.ik||{}}))};
  if(S.plate&&!S.plate.startsWith('http'))sc.plate='/'+S.plate;
  await p.addInitScript(s=>{window.__scene=s},sc);await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);
  await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});const t=await p.title();if(t!=='ok'){console.log(S.name,t);await p.close();continue}
  await p.evaluate(`(${BUILD.toString()})({sc:window.__scene,T:THREE,G:window.__GP})`);
  const info=await p.evaluate(()=>window.__info);const bad=info.filter(([id,e])=>e==='없음'||Object.values(e).some(v=>v>1));
  await p.screenshot({path:path.join(OUTD,S.name+'.png')});console.log(S.name,t,bad.length?JSON.stringify(bad):'');await p.close()}
 await b.close()})();
