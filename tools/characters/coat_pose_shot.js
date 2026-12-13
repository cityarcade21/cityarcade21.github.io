// 세리나 혼자 코트 벌리는 자세 후보 10장(2026-12-13 사용자: "코트 열어서 보여 주는 장면이 어색, 케이 없이 세리나만 스샷 10장").
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/coat_pose_shot.js <저장폴더>
// 후보마다 팔 목표(group_photo.html target)·머리·허리 값. 배경은 3D 침실(reel_room3d.js). 1080×1920 한 장씩 → 저장폴더/c0.png ~ c9.png
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,OUTD='.']=process.argv,PORT=process.env.PORT||8802;fs.mkdirSync(OUTD,{recursive:true});
const ch=(x,y,z)=>({l:{n:'chest',d:[x,y,z]},r:{n:'chest',d:[-x,y,z]}});
const C=[
 {arms:ch(1.7,.2,.9),h:[1,0,2],sp:[-3,0,0]},                     // A 지금 영상(가슴 옆을 잡고 벌림)
 {arms:ch(2.6,.4,.6),h:[-4,0,0],sp:[-4,0,0]},                    // B 더 넓게
 {arms:ch(1.4,1.3,1.0),h:[-6,0,5],sp:[-2,0,0]},                  // C 깃을 잡고(높게)
 {arms:{l:'present',r:'present'},h:[-8,0,0],sp:[-6,0,0]},        // D 팔을 옆 아래로 활짝
 {arms:ch(2.2,-1.0,1.2),h:[2,0,-4],sp:[0,0,0]},                  // E 허리 높이에서 벌림
 {arms:{l:{n:'chest',d:[2.2,.3,.8]},r:'hip'},h:[-3,-12,6],sp:[0,-8,0]},   // F 한쪽만 젖힘
 {arms:ch(3.2,.2,.3),h:[-10,0,0],sp:[-8,0,0]},                   // G 끝까지 활짝 + 뒤로 젖힘
 {arms:{l:'shrug',r:'shrug'},h:[0,0,10],sp:[-2,0,0]},            // H 으쓱하듯 벌림
 {arms:ch(1.9,.8,1.4),h:[6,0,0],sp:[6,0,0]},                     // I 앞으로 숙이며 내밈
 {arms:ch(2.4,.2,.9),h:[-5,8,-8],sp:[-3,10,0]}];                 // J 몸을 살짝 틀어 비스듬히
const scene={people:[{id:'ember',x:0,z:0,yaw:0,t:.9,w:{fin:7,fins:null}}],title:'',rise:0,nofloor:1,cam:{z:40,y:13,ly:10,fov:34}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});
 await p.evaluate(`(${require('./reel_room3d.js').toString()})()`);await p.addStyleTag({content:'#t{display:none}html,body{background:#1a1416!important}'});
 for(let i=0;i<C.length;i++){await p.evaluate(c=>{const G=__GP,P=G.P[0],K=P.K,W=P.W;if(!P.R0)P.R0={l:{...(W.pl||{r:W.arm,f:W.fwd,e:W.el,t:0})},r:{...(W.pr||{r:W.arm,f:W.fwd,e:W.el,t:0})}};
   const rp=K.root.position.clone();K.root.position.set(0,0,0);W.pl={...P.R0.l};W.pr={...P.R0.r};W._x={head:c.h,spine:c.sp};G.poseX(K,W,P.o.t,null,0);
   const out={};for(const s of ['l','r']){G.solveArm(K,W,s,c.arms[s],P.o.t,null,0);out[s]={...W['p'+s]}}W.pl=out.l;W.pr=out.r;K.root.position.copy(rp);
   G.poseX(K,W,P.o.t,null,0);const v=new G.T.Vector3();K.B.spine_03.getWorldPosition(v);G.cam.fov=30;G.cam.updateProjectionMatrix();G.cam.position.set(v.x-1.5,v.y+1.5,v.z+30);G.cam.lookAt(v.x,v.y-.5,v.z);
   G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)},C[i]);
  await p.screenshot({path:path.join(OUTD,'c'+i+'.png')});console.log('c'+i)}
 await b.close()})();
