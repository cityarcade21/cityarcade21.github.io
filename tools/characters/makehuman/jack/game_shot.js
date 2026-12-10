const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,FIT]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'jack',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1&char=jack&fit=${FIT}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 const fit=await p.evaluate(()=>window.__kayFit);
 await p.evaluate(()=>{window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9});
 let i=0;for(const [sp,ph] of [[0,0],[2,2],[7,2]])for(const dv of [Math.PI,-Math.PI/2,0]){
  await p.evaluate(([sp,ph,dv])=>{window.__kf={ph,sp};__walker.camYaw=dv},[sp,ph,dv]);await p.waitForTimeout(400);
  await p.screenshot({path:`${OUT}_${i++}.png`,clip:{x:95,y:400,width:200,height:330}})}
 console.log(JSON.stringify({fit,errs:errs.slice(0,3)}));await b.close()})();
