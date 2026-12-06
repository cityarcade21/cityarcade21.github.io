// node pshot.js <out prefix> <override dir|-> <query>
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const [,,OUT,OV,QUERY='outfit=slip_01']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|script\.google|googleusercontent/,r=>r.abort());
 if(OV!=='-')await p.route('**/room1009/outfits/**',r=>{const f=path.join(OV,decodeURIComponent(new URL(r.request().url()).pathname.split('/outfits/')[1]));if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,body:fs.readFileSync(f),contentType:f.endsWith('.json')?'application/json':f.endsWith('.png')?'image/png':'image/jpeg'})});
 await p.addInitScript(()=>{try{localStorage.setItem('r9_fails','2')}catch(e){}});
 const t0=Date.now();await p.goto('http://127.0.0.1:8811/room1009/?dbg&'+QUERY);
 await p.waitForFunction(()=>window.K&&window.K.ok,null,{timeout:120000}).catch(()=>errs.push('K 안 뜸'));const tK=Date.now()-t0;
 await p.click('#visit');await p.waitForTimeout(3500);await p.click('#doorL',{position:{x:135,y:300}}).catch(e=>errs.push('click'));await p.waitForTimeout(300);await p.click('#doorL',{position:{x:135,y:340}}).catch(()=>{});
 let n=0;for(const w of (process.env.TIMES||'2500,1500,2000,2500,3000').split(',')){await p.waitForTimeout(+w);await p.screenshot({path:`${OUT}_${n++}.png`})}
 await p.evaluate(()=>{window.__fn=0;const f=()=>{window.__fn++;requestAnimationFrame(f)};f()});await p.waitForTimeout(4000);const fps=await p.evaluate(()=>window.__fn/4);
 console.log(JSON.stringify({ov:OV,tK,fps,errs}));await b.close()})();
