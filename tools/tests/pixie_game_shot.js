// 요정 게임 연결 확인(2026-12-11, blackred_game_shot.js를 본뜸): 고르기 카드 + 운전석 + 걷기. 서버 8802. node tools/tests/pixie_game_shot.js <접두어>
const {chromium}=require('playwright');const [,,OUT]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const mk=async ls=>{const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();
  p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
  if(ls)await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},ls);return p};
 // 1 고르기 카드(처음 온 사람)
 let p=await mk(null);await p.goto('http://127.0.0.1:8802/?city=manhattan');await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');
 await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});for(let i=0;i<6&&!(await p.isVisible('#chList button[data-id=pixie]'));i++)await p.click('#chNext');/* 고르기 목록이 3명씩 넘기는 방식으로 바뀜(0.36x) */await p.click('#chList button[data-id=pixie]');
 for(let i=0;i<6&&!(await p.isVisible('#chList button[data-id=pixie]'));i++)await p.click('#chNext');await p.waitForFunction(()=>!!document.querySelector('#chList button[data-id=pixie] canvas'),null,{timeout:90000}).catch(()=>errs.push('요정 카드 3D 안 됨'));await p.waitForTimeout(800);await p.screenshot({path:OUT+'_card.png'});
 // 2 운전석·걷기
 p=await mk(JSON.stringify({char:'pixie',pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto('http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1');
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(4000);
 await p.screenshot({path:OUT+'_drive.png'});
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000}).catch(()=>errs.push('걷기 안 됨'));await p.waitForTimeout(800);
 await p.evaluate(()=>{__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9});
 let i=0;for(const [sp,ph] of [[0,0],[2,2],[7,2]])for(const dv of [Math.PI,-Math.PI/2]){await p.evaluate(([sp,ph,dv])=>{window.__kf={ph,sp};__walker.camYaw=dv},[sp,ph,dv]);await p.waitForTimeout(400);
  await p.screenshot({path:`${OUT}_walk${i++}.png`,clip:{x:95,y:400,width:200,height:330}})}
 console.log(JSON.stringify(errs.slice(0,6)));await b.close()})();
