/* 카트만두 교통 막힘 재기: node tools/tests/ktm_stall.js [주소]. 15초마다 30초 넘게 선 차와 그 앞을 막은 차(ah 앞 거리, side 옆 거리)를 적는다. window.__ktmTr(extras.js 시험용) */
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const ctx=await b.newContext({viewport:{width:390,height:844}});await ctx.addInitScript(()=>{const iv=setInterval(()=>{if(window.CITY_X&&CITY_X.spawnTraffic&&!CITY_X.__w){const f=CITY_X.spawnTraffic;CITY_X.spawnTraffic=A=>{window.__ktmTr=A.traffic;return f(A)};CITY_X.__w=1;clearInterval(iv)}},1)});const p=await ctx.newPage();
await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
await p.goto((process.argv[2]||'http://127.0.0.1:8802/')+'?'+(process.env.Q||"city=kathmandu&hour=10&wx=clear&at=85.3176,27.7105")+'',{waitUntil:'load'});
await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});
await p.evaluate(()=>{const f=CITY_X.spawnTraffic;CITY_X.spawnTraffic=A=>{window.__ktmTr=A.traffic;return f(A)}});
await p.waitForTimeout(1000);await p.evaluate(()=>document.getElementById('start').click());
for(let i=0;i<(+process.env.N||4);i++){await p.waitForTimeout(15000);
 const r=await p.evaluate(()=>{const T=window.__traffic||window.__ktmTr||[],P=window.__player;const out={n:T.length,stuck:[],sn:0};for(const t of T){t._sv=(t._sv||0);if(t.v<.2){t._st=(t._st||0)+1}else t._st=0;
   if(t._st>=2){let blk=null,bd=99;for(const o of T){if(o===t)continue;const dx=o.x-t.x,dz=o.z-t.z,ah=dx*t.fx+dz*t.fz,side=Math.abs(-dx*t.fz+dz*t.fx);if(ah>0&&ah<11&&side<2.6&&ah<bd){bd=ah;blk={half:o.half,ah:+ah.toFixed(1),side:+side.toFixed(1),v:+o.v.toFixed(1),st:o._st}}}
     out.sn++;const pd=P?Math.round(Math.hypot(P.x-t.x,P.z-t.z)):-1;if(!blk&&pd<22)out.me=(out.me||0)+1;if(out.stuck.length<3)out.stuck.push({pd,half:t.half,cruise:+t.cruise.toFixed(1),stop:+(t.stop||0).toFixed(1),lo:t.lo,blk})}}return out});
 console.log(i,JSON.stringify(r))}
await b.close()})();
