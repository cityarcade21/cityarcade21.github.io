// node oshot.js <out> <N> <id:mode> ...   mode: body|shoe|head|glove
const {chromium}=require('playwright');const [,,out,N,...jobs]=process.argv;
const FULL={d:4.7,y:1.0,ly:0.86},FACE={d:1.2,y:1.62,ly:1.6},FEET={d:2.0,y:0.35,ly:0.18},HAND={d:2.6,y:0.92,ly:0.86};
const V={body:[[0,FULL],[45,FULL],[90,FULL],[180,FULL]],shoe:[[0,FULL],[0,FEET],[60,FEET],[180,FEET]],head:[[0,FULL],[180,FULL],[0,FACE],[60,FACE]],glove:[[0,FULL],[0,HAND],[180,HAND],[90,HAND]]};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});let q=jobs.slice();
async function w(){const ctx=await b.newContext({viewport:{width:390,height:844}});
 while(q.length){const [id,mode]=q.shift().split(':');const p=await ctx.newPage();
 try{await p.goto('http://127.0.0.1:8809/room1009/?dbg&outfit='+id);
 await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:180000});
 await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
  for(const i of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(i);if(e)e.style.visibility='hidden'}catch(e){}K.start();K.fc=true});
 await p.waitForTimeout(2000);
 for(const [k,[r,c]] of V[mode].entries()){await p.evaluate(([r,c])=>{K.g.rotation.y=r*Math.PI/180;K.cam=c},[r,c]);await p.waitForTimeout(350);await p.screenshot({path:`${out}/${id}_${k}.png`})}
 }catch(e){console.log('ERR',id,e.message.slice(0,100))}await p.close()}await ctx.close()}
await Promise.all(Array.from({length:+N},w));await b.close()})();
