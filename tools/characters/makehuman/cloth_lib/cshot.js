const {chromium}=require('playwright');const [,,S,out]=process.argv;const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:240,height:480}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/view.html',r=>r.fulfill({contentType:'text/html',body:fs.readFileSync(S+'/code/view2.html')}));
await p.route('**/fit/**',r=>{const f=S+'/'+(process.env.FIT||'fitc')+'/'+decodeURIComponent(new URL(r.request().url()).pathname.split('/fit/')[1]);r.fulfill({body:fs.readFileSync(f)})});
await p.route('**/clothsrc/**',r=>{const f=S+'/dl/cloth/'+decodeURIComponent(new URL(r.request().url()).pathname.split('/clothsrc/')[1]);fs.existsSync(f)?r.fulfill({body:fs.readFileSync(f)}):r.fulfill({status:404,body:''})});
await p.goto('http://127.0.0.1:8809/view.html');await p.evaluate(()=>init('/fit/','/room1009/kay/'));
const ids=fs.readdirSync(S+'/'+(process.env.FIT||'fitc')).filter(f=>/^\d+\.json$/.test(f)).map(f=>f.slice(0,-5)).sort((a,b)=>a-b);
const yaws=(process.env.YAWS||'0,180').split(',').map(Number);
for(const id of ['base',...ids]){const m=id=='base'?null:JSON.parse(fs.readFileSync(S+'/'+(process.env.FIT||'fitc')+'/'+id+'.json'));
 for(const y of yaws){await p.evaluate(([u,t,y])=>show(u,t,y),[id=='base'?null:'/fit/'+id+'.json',m&&m.tex?'/clothsrc/'+id+'/'+m.tex:null,y]);
 await p.screenshot({path:`${out}/${id}_${y}.png`})}}
await b.close()})();
