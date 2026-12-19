// 인물 능력 확인(2026-12-12): 딥다크 까마귀 떼·세리나 화염 벽·올드킹 벼락. 서버 8802. node tools/tests/ability_shot.js <접두어> [deepdark|ember|oldking] [crow|fog|eye|fire|meteor|ring|bolt]
const {chromium}=require('playwright');const [,,OUT,CH='deepdark',KIND='']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/8802\/(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('function abilityKind(){','window.__AB=()=>({abilityUse,player,police,spawnPolice,AB,set stars(v){stars=v},get stars(){return stars}});function abilityKind(){');r.fulfill({response:res,body:t})});
 await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},JSON.stringify({char:CH,pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto('http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1');
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.screenshot({path:OUT+'_0.png'});
 // 경찰 한 대를 차 뒤 15m에 놓고 쫓아오게 한다
 await p.evaluate(K=>{const T=__AB();T.stars=2;for(let i=0;i<30&&T.police.length<2;i++)T.spawnPolice();const q=T.player;T.police.forEach((c,i)=>{const a=i?5:-5,b=15+i*4;c.x=q.x-Math.sin(q.h)*b+Math.cos(q.h)*a;c.z=q.z-Math.cos(q.h)*b-Math.sin(q.h)*a;c.h=q.h;c.speed=0});if(K)T.AB.cur=K;T.AB.chase=true;T.AB.wait=0.01},KIND);await p.waitForTimeout(300);
 const d0=await p.evaluate(()=>{const T=__AB(),c=T.police[0],q=T.player;return Math.hypot(c.x-q.x,c.z-q.z)});
 await p.screenshot({path:OUT+'_r.png'});const rd=await p.evaluate(()=>__AB().AB.ready);errs.push('ready='+rd.toFixed(1)+' '+JSON.stringify(await p.evaluate(()=>{const b=document.getElementById('b-ab');const r=b.getBoundingClientRect();return [b.hidden,b.className,r.x,r.y,document.elementFromPoint(r.x+34,r.y+34)?.id]})));await p.tap('#b-ab',{force:true});errs.push(JSON.stringify(await p.evaluate(()=>{const T=__AB();return {r:T.AB.ready,c:T.AB.crows.length,w:!!T.AB.wall,fx:T.AB.fx.length,fog:T.AB.fogT,s:T.stars}})));await p.waitForTimeout(900);await p.screenshot({path:OUT+'_1.png'});
 await p.waitForTimeout(1500);const r=await p.evaluate(()=>{const T=__AB(),q=T.player;return {ready:T.AB.ready,wait:T.AB.wait,crows:T.AB.crows.length,wall:!!T.AB.wall,d:T.police.map(c=>Math.hypot(c.x-q.x,c.z-q.z).toFixed(1)),blind:T.police.map(c=>c.blindT),lost:T.police.map(c=>c.lostT),ram:T.police.map(c=>c.ramT),fx:T.AB.fx.length,cur:T.AB.cur}});
 await p.screenshot({path:OUT+'_2.png'});console.log(JSON.stringify({d0,r,errs:errs.slice(0,5)}));await b.close()})();
