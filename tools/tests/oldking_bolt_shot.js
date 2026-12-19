// 올드킹 벼락 기술 확인(2026-12-13 킹2): 걷기로 내려 기술 버튼을 누르고 0.15·0.5·1.5초에 찍는다. 서버 8802. node tools/tests/oldking_bolt_shot.js <접두어>
const {chromium}=require('playwright');const [,,OUT]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},JSON.stringify({char:'oldking',pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto('http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1');
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000}).catch(()=>errs.push('걷기 안 됨'));await p.waitForTimeout(1500);
 await p.evaluate(()=>{__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9});await p.waitForTimeout(300);
 await p.screenshot({path:OUT+'_btn.png'});await p.evaluate(()=>document.getElementById('b-ab').dispatchEvent(new PointerEvent('pointerdown',{bubbles:true})));
 for(const [n,ms] of [['a',280],['b',280],['c',900]]){await p.waitForTimeout(ms);await p.screenshot({path:`${OUT}_${n}.png`})}
 console.log(JSON.stringify(errs.slice(0,6)));await b.close()})();
