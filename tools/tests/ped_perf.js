// node perf.js <쿼리> : 휴대폰 세로 화면에서 그리기 횟수·삼각형·프레임 시간
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/'+process.argv[2]);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
const out=await p.evaluate(()=>new Promise(res=>{const r=__R;let n=0,t0=performance.now(),tri=0,calls=0;const f=()=>{n++;tri+=r.info.render.triangles;calls+=r.info.render.calls;if(n<60)requestAnimationFrame(f);else res({ms:+((performance.now()-t0)/n).toFixed(1),tri:Math.round(tri/n),calls:Math.round(calls/n)})};requestAnimationFrame(f)}));
console.log(process.argv[2],JSON.stringify(out),e.slice(0,3));await b.close()})();
