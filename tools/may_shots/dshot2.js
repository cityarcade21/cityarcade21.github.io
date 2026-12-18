const {chromium}=require('playwright');
(async()=>{const [out,q]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:700}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>{if(r.status()>=400)console.log('404',r.url())});
await p.goto('http://localhost:8811/'+q);await p.waitForTimeout(12000);await p.screenshot({path:out});await b.close()})();
