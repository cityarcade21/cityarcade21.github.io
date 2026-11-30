const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const cases=[['live',360,640,true],['live',412,780,true],['live',740,360,true],['live',1000,580,false],['nd',412,780,true]];
for(const [d,w,h,t] of cases){const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:2,hasTouch:t,isMobile:t});const p=await ctx.newPage();const e=[];p.on('pageerror',x=>e.push(x.message));await p.route(/fonts\./,r=>r.abort());
 await p.goto('http://127.0.0.1:8770/'+d+'/');await p.waitForTimeout(3500);
 const m=await p.evaluate(()=>{const o=document.querySelector('#title'),c=o.querySelector('.card').getBoundingClientRect(),b=document.querySelector('#start').getBoundingClientRect(),h1=o.querySelector('h1').getBoundingClientRect();return {cardTop:Math.round(c.top),h1Top:Math.round(h1.top),startBottom:Math.round(b.bottom),vh:innerHeight,scrollable:o.scrollHeight>o.clientHeight}});
 await p.screenshot({path:`t_${d}_${w}.png`});console.log(d,w,h,JSON.stringify(m),e);await ctx.close()}
await b.close()})();
