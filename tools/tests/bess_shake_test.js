// 베스 기술(엉덩이 흔들기) 시험(2026-12-12 베스6): node tools/tests/bess_shake_test.js <출력 폴더> [주소]
// 내려서 X → 모인 행인 수·오류 확인, 2.5초·5초 뒤 화면을 찍고, 걸으면 멈추는지 본다
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,BASE='http://127.0.0.1:8802/']=process.argv;
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'bess',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=14&wx=clear&kay=1&char=bess&fit=${process.env.FIT||'suit'}`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 // 행인이 많은 보도(가장 가까운 걷는 행인 옆)로 옮긴다
 await p.evaluate(()=>{const w=__walker;let best=null,bd=1e9;for(const q of __peds){if(q.state!=='walk')continue;let n=0;for(const o of __peds)if(Math.hypot(o.x-q.x,o.z-q.z)<25)n++;const d=-n+Math.hypot(q.x-w.x,q.z-w.z)/1000;if(d<bd){bd=d;best=q}}w.x=best.x+1;w.z=best.z+1});await p.waitForTimeout(600);
 await p.keyboard.press('KeyX');const r={};
 r.t0=await p.evaluate(()=>({hs:__walker.hs}));
 await p.waitForTimeout(2500);await p.screenshot({path:`${OUT}/s1.png`});
 await p.waitForTimeout(2500);await p.screenshot({path:`${OUT}/s2.png`});
 r.mid=await p.evaluate(()=>({hs:+__walker.hs.toFixed(2),fans:__peds.filter(q=>q.state==='fan').length,near:__peds.filter(q=>q.state==='fan'&&Math.hypot(q.x-__walker.x,q.z-__walker.z)<4.5).length}));
 await p.keyboard.down('KeyW');await p.waitForTimeout(600);await p.keyboard.up('KeyW');r.walk=await p.evaluate(()=>({hs:+__walker.hs.toFixed(2)}));await p.waitForTimeout(3000);r.after=await p.evaluate(()=>__peds.filter(q=>q.state==='fan').map(q=>[+q.left.toFixed(1),Math.round(Math.hypot(q.x-__walker.x,q.z-__walker.z))]));
 await p.screenshot({path:`${OUT}/s3.png`});
 console.log(JSON.stringify({r,errs}));await b.close()})();
