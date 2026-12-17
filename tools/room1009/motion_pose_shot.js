// 사용: node pose.js out_prefix poses.js  (poses.js: module.exports=[{n:'name',pose:'(P,now,t)=>{...}',post:'...',cam:{d,y,ly},ry:deg}])
const {chromium}=require('playwright');
const [,,out,file]=process.argv;const poses=require(require('path').resolve(file));
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:+process.env.DSF||1});
p.on('console',m=>console.log('C',m.text().slice(0,200)));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(''+(process.env.BASE||'http://127.0.0.1:8811/')+'room1009/?dbg&outfit='+(process.env.OUTFIT||'slip_01'));
await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:60000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}
 K.start()});
for(const q of poses){await p.evaluate(q=>{K.pose=q.pose?eval(q.pose):null;K.post=q.post?eval(q.post):null;K.cam=Object.assign({d:4.7,y:1.0,ly:0.86},q.cam||{});K.g.rotation.y=(q.ry??-12)*Math.PI/180;K.gx=q.gx||0},q);
 await p.waitForTimeout(400);await p.screenshot({path:out+'_'+q.n+'.png'})}
await b.close()})();
