const {chromium}=require('playwright');const [,,out,...ids]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
for(const id of ids){const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>console.log('ERR',id,e.message));
await p.goto('http://127.0.0.1:8809/room1009/?dbg&outfit='+id);
await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:90000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const i of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(i);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.waitForTimeout(2500);await p.evaluate(()=>{K.cam={d:4.7,y:1.0,ly:0.86};K.g.rotation.y=0});await p.waitForTimeout(500);
await p.screenshot({path:out+'/g_'+id+'.png'});await p.close()}
await b.close()})();
