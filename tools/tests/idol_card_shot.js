// 아이돌(idol) 고르기 카드 찍기(2026-12-12 아이돌 게임연결, ember_card_shot.js 복사): 서버 8802(저장소 맨 위)에서. node tools/tests/idol_card_shot.js <접두어>
// <접두어>_panel.png(고르기 화면), <접두어>_card.png(카드 3D 캔버스, 대체 사진 img/chars/idol.webp 만들 때 씀)
const {chromium}=require('playwright');const [,,OUT]=process.argv;const BASE='http://127.0.0.1:8802/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage(),errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')errs.push(m.text().slice(0,200))});p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 for(let i=0;i<5;i++){if(await p.$('#chList button[data-id="idol"]:not(.off)'))break;const n=await p.$('#chNext');if(!n||await n.isDisabled())break;await n.click();await p.waitForTimeout(400)}
 const bt=await p.$('#chList button[data-id="idol"]');if(!bt)errs.push('아이돌 카드 없음');else await bt.click();
 await p.waitForFunction(()=>{const c=document.querySelector('#chList button[data-id="idol"] canvas');return c&&c.width>0},null,{timeout:90000}).catch(()=>errs.push('아이돌 캔버스 없음'));
 await p.evaluate(()=>{window.__idle={t:0}});await p.waitForTimeout(4000);await p.screenshot({path:`${OUT}_panel.png`});
 // 초록 배경(글자·테두리 숨김)으로 카드 캔버스만 찍음 → 초록을 빼서 img/chars/idol.webp
 await p.addStyleTag({content:'html,body,#chPanel,#chPanel *:not(canvas){background:#00ff00!important;color:transparent!important;border-color:transparent!important;box-shadow:none!important;text-shadow:none!important}#chPanel svg,#chPanel img{visibility:hidden!important}#chPanel *::before,#chPanel *::after{display:none!important}'});await p.waitForTimeout(800);
 const c=await p.$('#chList button[data-id="idol"] canvas');if(c)await c.screenshot({path:`${OUT}_card.png`});
 console.log(JSON.stringify(errs));await b.close()})();
