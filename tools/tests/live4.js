const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const U='https://trimarrai.github.io/nightdrive/?v='+Date.now();
const han=p=>p.evaluate(()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(/[가-힣]/.test(n.textContent)&&!['SCRIPT','STYLE'].includes(n.parentElement.tagName))out.push(n.textContent.trim().slice(0,30))}return out});
{const ctx=await b.newContext({viewport:{width:1000,height:580},deviceScaleFactor:2});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.goto(U,{waitUntil:'load',timeout:60000});await p.waitForTimeout(8000);const ver=await p.textContent('#title .eyebrow'),title=await p.title();
 await p.click('#start');await p.keyboard.down('KeyW');await p.waitForTimeout(3500);await p.keyboard.down('KeyD');const sp=[];
 for(let i=0;i<14;i++){await p.waitForTimeout(500);sp.push(+(await p.textContent('#kmh')))}
 await p.screenshot({path:'live4_pc.png'});console.log('PC |',title,'|',ver,'| kmh while steering into walls:',sp.join(' '),'| korean:',await han(p),'| errs',errs);await ctx.close()}
{const ctx=await b.newContext({viewport:{width:780,height:390},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto(U,{waitUntil:'load',timeout:60000});await p.waitForTimeout(7000);await p.screenshot({path:'live4_phone_title.png'});await p.tap('#start');await p.waitForTimeout(2000);await p.screenshot({path:'live4_phone.png'});
 console.log('PHONE | korean:',await han(p),'| errs',errs);await ctx.close()}
await b.close()})();
