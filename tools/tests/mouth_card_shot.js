// 고르기 카드 인사·입 벌림 확인(2026-12-12 입벌림개선1): 카드를 누르면 인사 목소리 + 카드 속 입이 움직이는지. 서버 8802.
// node tools/tests/mouth_card_shot.js <저장 접두어> [인물=blackred] [주소]
const {chromium}=require('playwright');const [,,OUT,CH='blackred',BASE='http://127.0.0.1:8802']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});const errs=[];
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:3,hasTouch:true,isMobile:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.goto(BASE+'/?city=manhattan');await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');
 await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 // 인물이 있는 쪽으로 넘기기
 for(let k=0;k<4;k++){if(await p.$eval(`#chList button[data-id=${CH}]`,e=>!e.classList.contains('off')))break;await p.click('#chNext');await p.waitForTimeout(600)}
 await p.waitForFunction(id=>{const f=document.querySelector(`#chList button[data-id=${id}] .chF`);return f&&f._ci&&f._ci.K&&f.querySelector('canvas')},CH,{timeout:90000}).catch(()=>errs.push('카드 3D 안 됨'));await p.waitForTimeout(500);
 await p.click(`#chList button[data-id=${CH}]`);
 const v=[];for(let i=0;i<14;i++){await p.waitForTimeout(120);const r=await p.evaluate(id=>{const H=document.querySelector(`#chList button[data-id=${id}] .chF`)._ci;return H&&H.mo?+H.mo.open.toFixed(2):-1},CH);v.push(r);
  if(i===3||i===6){const bx=await p.$eval(`#chList button[data-id=${CH}] .chF`,e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}});await p.screenshot({path:`${OUT}_card${i}.jpg`,type:'jpeg',quality:88,clip:{x:bx.x,y:bx.y,width:bx.width,height:bx.height*.45}})}}
 console.log('카드 입 벌림(0.12초마다, -1=입 없음):',v.join(' '));console.log(JSON.stringify(errs.slice(0,6)));await b.close()})();
