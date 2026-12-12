// 선비 고르기 카드 찍기(2026-12-12, ember_card_shot.js와 같은 방식): 서버 8802. node tools/tests/seonbi_card_shot.js <접두어>
// <접두어>_panel.png(고르기 화면), <접두어>_card.png(선비 카드 3D 캔버스, 대체 사진 img/chars/seonbi.webp 만들 때 씀)
const {chromium}=require('playwright');const [,,OUT]=process.argv;const BASE='http://127.0.0.1:8802/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage(),errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')errs.push(m.text().slice(0,200))});p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 for(let i=0;i<5;i++){if(await p.$('#chList button[data-id="seonbi"]:not(.off)'))break;const n=await p.$('#chNext');if(!n||await n.isDisabled())break;await n.click();await p.waitForTimeout(400)}
 const bt=await p.$('#chList button[data-id="seonbi"]');if(!bt)errs.push('선비 카드 없음');else await bt.click();
 await p.waitForFunction(()=>{const c=document.querySelector('#chList button[data-id="seonbi"] canvas');return c&&c.width>0},null,{timeout:90000}).catch(()=>errs.push('선비 캔버스 없음'));
 await p.evaluate(()=>{window.__idle={t:0}});await p.waitForTimeout(4000);await p.screenshot({path:`${OUT}_panel.png`});
 const c=await p.$('#chList button[data-id="seonbi"] canvas');if(c)await c.screenshot({path:`${OUT}_card.png`,omitBackground:true});
 console.log(JSON.stringify(errs));await b.close()})();
