const {chromium}=require('playwright');const [,,out,N,...ids]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
let q=ids.slice();
async function w(){const ctx=await b.newContext({viewport:{width:390,height:844}});
 while(q.length){const id=q.shift();const p=await ctx.newPage();await p.route(/outfits\/halter\.json/,r=>r.fulfill({contentType:'application/json',body:JSON.stringify({shape:'halter',meshes:[],hide:[],noBase:['slippers']})}));
 try{await p.goto('http://127.0.0.1:8809/room1009/?dbg&outfit=bikini_01'+(id=='base'?'':'&morph='+id));
 await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:180000});
 await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
  for(const i of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(i);if(e)e.style.visibility='hidden'}catch(e){}K.start();K.fc=true});
 await p.waitForTimeout(2000);
 await p.evaluate(()=>{K.cam={d:4.7,y:1.0,ly:0.86};K.g.rotation.y=0});await p.waitForTimeout(400);await p.screenshot({path:`${out}/${id}_f.png`});
 await p.evaluate(()=>{K.g.rotation.y=Math.PI/2});await p.waitForTimeout(400);await p.screenshot({path:`${out}/${id}_s.png`});
 await p.evaluate(()=>{K.g.rotation.y=Math.PI});await p.waitForTimeout(400);await p.screenshot({path:`${out}/${id}_b.png`});
 await p.evaluate(()=>{K.g.rotation.y=0;K.cam={d:1.2,y:1.62,ly:1.6}});await p.waitForTimeout(400);await p.screenshot({path:`${out}/${id}_h.png`});
 }catch(e){console.log('ERR',id,e.message.slice(0,100))}await p.close()}await ctx.close()}
await Promise.all(Array.from({length:+N},w));await b.close()})();
