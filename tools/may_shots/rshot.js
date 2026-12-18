const {chromium}=require('playwright');
(async()=>{const [out,q,ry]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>{if(r.status()>=400)console.log('404',r.url())});
await p.goto('http://127.0.0.1:8811/room1009/?dbg&'+q);await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:90000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;for(const id of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.waitForTimeout(5000);if(ry)await p.evaluate(r=>{K.g.rotation.y=r*Math.PI/180},+ry);await p.waitForTimeout(600);await p.screenshot({path:out});await b.close()})();
