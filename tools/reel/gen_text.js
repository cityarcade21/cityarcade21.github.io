const {chromium}=require('playwright');const L0=["next year,","2027","at this exact time","you'll be standing in the places","you used to dream about","living your most beautiful, rich life"];
const L=process.env.LINES?JSON.parse(process.env.LINES):L0;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(3000);await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<6;i++){await p.evaluate(([t,fs,nw])=>{if(nw)document.getElementById('t').style.whiteSpace='nowrap';const e=document.getElementById('t');e.innerHTML=t.split('|').map(x=>x.replace(/&/g,'&amp;').replace(/</g,'&lt;')).join('<br>');if(fs)e.style.fontSize=fs+'px'},[L[i],process.env.FS||'',process.env.NW||'']);await p.locator('#s').screenshot({path:process.argv[3]+'t'+(i+1)+'.png',omitBackground:true})}
console.log(await p.evaluate(()=>document.fonts.check("58px 'DM Serif Display'")));await b.close()})();
