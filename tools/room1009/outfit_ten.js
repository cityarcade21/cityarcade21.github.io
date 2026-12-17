// 옷 사진 여러 장(2026-12-13 비키니2): node tools/room1009/outfit_ten.js <목록.json> <저장 접두어>  목록 = [{g:'m048',ry:0,c:{x,y,width,height}},...]. 서버 python3 -m http.server 8811, outfit은 OUTFIT 환경값(기본 bikini_01)
const {chromium}=require('playwright');
const L=JSON.parse(require('fs').readFileSync(process.argv[2]));const out=process.argv[3];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
for(let i=0;i<L.length;i++){const s=L[i];
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:3});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8811/room1009/?dbg&outfit='+(process.env.OUTFIT||'bikini_01')+'');
await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:90000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.waitForTimeout(4000);
const ok=await p.evaluate(([g,ry])=>{if(!R9.GEST[g])return 'no '+g;K.g.rotation.y=ry*Math.PI/180;R9.GEST[g](6000);return 'ok'},[s.g,s.ry]);
console.log(i,s.g,ok);await p.waitForTimeout(s.ms||2200);
await p.screenshot({path:`${out}_${i}.png`,clip:s.c});await p.close()}
await b.close()})();
