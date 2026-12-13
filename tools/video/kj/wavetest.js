const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',x=>console.log('ERR',x.message));p.on('console',m=>{if(m.text().startsWith('HAND'))console.log(m.text())});
await require('./hook.js')(p);await p.goto('http://127.0.0.1:8802/?city=manhattan&hour=17.6&wx=clear');await p.waitForTimeout(4000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});await p.waitForTimeout(8000);
await require('./lib.js').setup(p,{DPR:1});await p.addScriptTag({path:path.join(__dirname,'ik_page.js')});
await p.evaluate(async()=>{const G=__G;const e=G.DEDGES.filter(e=>e.name==='W 44 ST').sort((a,b)=>Math.hypot(a.mid.x-G.TSQ.x-120,a.mid.z-G.TSQ.z)-Math.hypot(b.mid.x-G.TSQ.x-120,b.mid.z-G.TSQ.z))[0],pt=G.edgeAt(e,e.len*.62),o=G.pedOffset(e,1);
 window.__S={x:pt.x-pt.dz*o,z:pt.z+pt.dx*o,dx:pt.dx,dz:pt.dz,n:[-pt.dz,pt.dx]};window.__k=await __load('kay','offknit_04');window.__j=await __load('jack','suit_02')});
for(const st of ['A','B','C','D'])for(const [ph,nm] of [[0,'1'],[.5,'2']]){
 await p.evaluate(([st,ph])=>{const S=__S,yaw=Math.atan2(S.dx,S.dz)+Math.PI,W=(f,s)=>[S.x+S.dx*f+S.n[0]*s,0,S.z+S.dz*f+S.n[1]*s];
  [[__k,.75],[__j,-.75]].forEach(([I,s])=>{I.root.position.set(...W(0,s));I.root.rotation.y=yaw;__G.kayModel.ch=I.ch;__G.kayWalk(I.K,1,0);I.root.updateMatrixWorld(true);__wave(I,st,ph/__WAVES[st].hz,1);I.root.updateMatrixWorld(true);const v=new THREE.Vector3();I.K.B.hand_r.getWorldPosition(v);console.log("HAND",I.ch,st,v.y.toFixed(2))});
  const c=__cam;c.fov=36;c.updateProjectionMatrix();c.position.set(...W(-8.5,0.0).map((v,i)=>i==1?1.2:v));c.lookAt(...W(0,0).map((v,i)=>i==1?1.05:v));__render()},[st,ph+.25]);
 await p.screenshot({path:`w_${st}${nm}.jpg`,quality:80})}
await b.close()})();
