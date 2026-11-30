const {chromium}=require('playwright');
(async()=>{const pw={chromium};
const b=await pw.chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const mode of ['pc','touch']){
 const ctx=await b.newContext(mode==='pc'?{viewport:{width:1000,height:580},deviceScaleFactor:2}:{viewport:{width:844,height:390},deviceScaleFactor:2,hasTouch:true,isMobile:true});
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\./,r=>r.abort());await p.route(/\/nd\/$/,async r=>{const res=await r.fetch();let b=await res.text();b=b.replace('function updatePickups(dt){','window.__near=()=>{const q=pickups[0];player.x=q.x-Math.sin(player.h)*13;player.z=q.z-Math.cos(player.h)*13;player.vx=player.vz=0;const D=Math.abs(Math.sin(player.h))>.5;};window.__face=()=>{const q=pickups[0];player.h=Math.atan2(q.x-player.x,q.z-player.z)};function updatePickups(dt){');r.fulfill({response:res,body:b})});
 await p.goto('http://127.0.0.1:8770/nd/');await p.waitForTimeout(6000);
 if(mode==='pc'){await p.click('#start');await p.keyboard.down('KeyW');await p.waitForTimeout(2500);await p.screenshot({path:'nd_pc1.png'});
   await p.keyboard.down('ShiftLeft');await p.waitForTimeout(1800);await p.screenshot({path:'nd_pc2.png'});await p.waitForTimeout(6000);
   await p.keyboard.up('ShiftLeft');await p.keyboard.up('KeyW');const w0=await p.evaluate(()=>document.querySelector('#boost i').style.width);await p.waitForTimeout(5000);console.log('regen 5s:',w0,'->',await p.evaluate(()=>document.querySelector('#boost i').style.width),'nitro',await p.textContent('#nitro'));await p.evaluate(()=>{__near();__face()});await p.waitForTimeout(1200);await p.screenshot({path:'nd_pick.png'});await p.keyboard.down('KeyW');await p.waitForTimeout(2600);await p.screenshot({path:'nd_pick2.png'});console.log('after boost: nitro',await p.textContent('#nitro'),'bar',await p.evaluate(()=>document.querySelector('#boost i').style.width),'kmh',await p.textContent('#kmh'));await p.keyboard.up('ShiftLeft');await p.keyboard.up('KeyW')}
 else{await p.tap('#start');await p.waitForTimeout(2500);await p.screenshot({path:'nd_touch.png'})}
 console.log(mode,errs);await ctx.close()}
await b.close()})();
