const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-precise-memory-info']});
const p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8898/view.html');await p.waitForFunction('window.READY');
// drive route, 1 frame = 1/60 s at 25 m/s
const r=await p.evaluate(async()=>{const A=API;const WP=[[2.2950,48.8738],[2.3212,48.8656],[2.3330,48.8617],[2.3499,48.8530],[2.3300,48.8580],[2.2990,48.8610],[2.2945,48.8583]].map(q=>A.ll(...q));
 let frames=0,stall=0,maxFrame=0;const v=25/60;
 for(let s=0;s<WP.length-1;s++){const[a,b]=[WP[s],WP[s+1]];const L=Math.hypot(b[0]-a[0],b[1]-a[1]),hd=Math.atan2(b[0]-a[0],b[1]-a[1]);
  for(let d=0;d<L;d+=v){const x=a[0]+(b[0]-a[0])*d/L,z=a[1]+(b[1]-a[1])*d/L;const t0=performance.now();A.setCar(x,z,hd);A.stream(x,z);A.pump(x,z);
   if(frames%6===0){A.render();A.info();}frames++;const ft=performance.now()-t0;maxFrame=Math.max(maxFrame,ft);
   if(frames%30===0)await new Promise(r=>setTimeout(r,0));}}
 const mem=performance.memory?performance.memory.usedJSHeapSize/1e6:0;
 return {frames,km:(frames*v/1000).toFixed(1),...A.stats,avgBuild:A.stats.sumBuild/A.stats.builds,heapMB:mem};});
console.log(JSON.stringify(r));
await b.close();})();
