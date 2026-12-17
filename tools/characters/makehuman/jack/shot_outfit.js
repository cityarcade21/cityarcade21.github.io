const {chromium}=require('playwright');
(async()=>{const [,,out,...qs]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:744},deviceScaleFactor:+(process.env.DSF||1)});
p.on('pageerror',e=>console.log('ERR',e.message));
let i=0;for(const q of qs){await p.goto('http://localhost:8123/view.html?'+q);await p.waitForFunction(()=>document.title=='done'||document.title.startsWith('err'),null,{timeout:90000}).catch(()=>{});const t=await p.title();if(t!='done')console.log(t);await p.screenshot({path:out+'_'+(i++)+'.png'})}
await b.close()})();
