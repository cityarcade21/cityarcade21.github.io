// 치마 확대 한 장(2026-12-12 룸1009호8, 스킬 skirt-fix): 몸짓을 시작하고 waitms 뒤 한 장(배율 2)
// 사용: node tools/room1009/skirt_hold.js <저장.png> <옷 id> <몸짓> <waitms> [몸 돌림 도]
//   환경: CX,CY,CW,CH=자를 곳(기본 95,480,200,300 = 엉덩이~무릎), NOCOV=1 이면 K.cover를 끄고(고치기 전 모습) 찍음
const {chromium}=require('playwright');
const [,,out,outfit,g,ms,ry]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8811/room1009/?dbg&outfit='+outfit);
await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:90000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.waitForTimeout(1500);
await p.evaluate(v=>window.NOCOV=v,+(process.env.NOCOV||0));await p.evaluate(([g,ry])=>{if(window.NOCOV)K.cover=null;if(ry)K.g.rotation.y=+ry*Math.PI/180;R9.GEST[g](0);},[g,ry]);
await p.waitForTimeout(+ms);await p.screenshot({path:out,clip:{x:+(process.env.CX||95),y:+(process.env.CY||480),width:+(process.env.CW||200),height:+(process.env.CH||300)}});await b.close()})();
