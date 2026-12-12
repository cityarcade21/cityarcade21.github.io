// node vshot.js out.jpg "쿼리" [scale] ; 여러 장: node vshot.js --multi a.jpg "q1" b.jpg "q2" ...
const {chromium}=require('playwright');(async()=>{const a=process.argv.slice(2);let sc=1;const jobs=[];
if(a[0]=='--multi'){for(let i=1;i+1<a.length;i+=2)jobs.push([a[i],a[i+1]])}else{jobs.push([a[0],a[1]]);sc=+a[2]||1}
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:744},deviceScaleFactor:+process.env.SC||sc});
for(const [o,q] of jobs){await p.goto('http://127.0.0.1:8822/view.html?w=390&h=744&base=base.json&'+q);
 try{await p.waitForFunction(()=>document.title=='done'||document.title.startsWith('err'),{timeout:60000})}catch(e){}
 const t=await p.title();if(t!='done')console.log(o,'TITLE',t);
 await p.screenshot({path:o,type:'jpeg',quality:90,omitBackground:false})}
await b.close()})();
