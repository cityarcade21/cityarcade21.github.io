// 세리나 혼자 코트를 실제로 벌리는 순서 사진(2026-12-13 사용자 "실제로 벌리는 모습을 순차적으로 스샷"). 맨몸이 보이는 사진이라 저장소에 넣지 않고 스크래치에만 저장한다.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/coat_open_seq.js <저장폴더> [장수 10]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,OUTD='.',NS='10']=process.argv,PORT=process.env.PORT||8802,N=+NS;fs.mkdirSync(OUTD,{recursive:true});
const scene={people:[{id:'ember',x:0,z:0,yaw:0,t:.9,w:{fin:7,fins:null}}],title:'',rise:0,nofloor:1,cam:{z:40,y:13,ly:10,fov:34}};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.addInitScript(s=>{window.__scene=s},scene);
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:180000});
 await p.addScriptTag({url:`http://127.0.0.1:${PORT}/tools/characters/coat_open.js`});
 await p.evaluate(`(${require('./reel_room3d.js').toString()})()`);await p.addStyleTag({content:'#t{display:none}html,body{background:#1a1416!important}'});
 for(let i=0;i<N;i++){const o=i/(N-1);await p.evaluate(o=>{const G=__GP,P=G.P[0],K=P.K,W=P.W,T=G.T;if(!P.R0)P.R0={l:{r:W.arm,f:W.fwd,e:W.el,t:0},r:{r:W.arm,f:W.fwd,e:W.el,t:0}};
   P.coat&&(P.coat.pull={});CoatOpen.set(P,o);const rp=K.root.position.clone();K.root.position.set(0,0,0);W.pl={...P.R0.l};W.pr={...P.R0.r};W.fin=7+93*Math.min(1,o*4);const kf=Math.min(1,o*4),FH=[90,95,100,105].map(x=>7+(x-7)*kf);W._x={head:[2-4*o,0,2],spine:[-3*o,0,0],hand:{l:FH,r:FH}};   // 손 전체로 쥐기
   G.poseX(K,W,P.o.t,null,0);
   const k=Math.min(1,o*4);   // 처음 1/4 동안 손이 깃으로 올라감
   for(const s of ['l','r']){const A=CoatOpen.hold(G,P,s,o),R=P.R0[s];if(k<1)P.coat.pull[s]=null;W['p'+s]={r:R.r+(A.r-R.r)*k,f:R.f+(A.f-R.f)*k,e:R.e+(A.e-R.e)*k,t:R.t+(A.t-R.t)*k}}
   CoatOpen.set(P,o,P.coat.pull);
   K.root.position.copy(rp);G.poseX(K,W,P.o.t,null,0);CoatOpen.thumb(G,P,kf);const v=new T.Vector3();K.B.spine_03.getWorldPosition(v);G.cam.fov=30;G.cam.updateProjectionMatrix();G.cam.position.set(v.x-1.2,v.y+1.2,v.z+28);G.cam.lookAt(v.x,v.y-.8,v.z);
   G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)},o);
  await p.screenshot({path:path.join(OUTD,'o'+i+'.png')});console.log('o'+i,o.toFixed(2))}
 await b.close()})();
