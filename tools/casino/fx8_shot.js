const {chromium}=require('playwright');const fs=require('fs');
const DPR=+process.argv[2]||1, FX=process.argv[3], OUT=process.argv[4]||'out';
const VIEWS=[[[0,3.4,6.6],[0,1.9,-6]],[[-3.2,2.3,3.5],[9,2.6,-9]],[[1.5,1.7,-9],[-4,2.6,-20]]];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:DPR});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
await p.goto('http://127.0.0.1:8811/casino/');await p.waitForTimeout(3000);await p.click('#ttlGo');await p.waitForTimeout(9000);
const fpsOf=()=>p.evaluate(()=>new Promise(r=>{let n=0,t0=performance.now();(function f(){n++;if(performance.now()-t0>4000)r(n/4);else requestAnimationFrame(f)})()}));
const st=()=>p.evaluate(()=>({calls:R.info.render.calls,tris:R.info.render.triangles}));
console.log('before',JSON.stringify(await st()),'fps',(await fpsOf()).toFixed(1));
if(FX!=='-'){await p.addScriptTag({content:fs.readFileSync(FX,'utf8')});await p.waitForTimeout(1500);console.log('after',JSON.stringify(await st()),'fps',(await fpsOf()).toFixed(1))}
await p.evaluate(()=>{paused=true;tables[0].g.dealer&&(tables[0].g.dealer.visible=false);document.querySelectorAll('.say,.bub,#joy,#stick,#say,[id*=say],[class*=say]').forEach(e=>e.style.visibility='hidden')});
for(let i=0;i<VIEWS.length;i++){await p.evaluate(([c,l])=>{cam.position.set(...c);cam.lookAt(...l);R.render(scene,cam)},VIEWS[i]);await p.screenshot({path:OUT+'_v'+i+'.png'})}
await b.close()})();
