const {chromium}=require('playwright');const [,,S,out]=process.argv;const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:300,height:380}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/view.html',r=>r.fulfill({contentType:'text/html',body:fs.readFileSync(S+'/code/view.html')}));
await p.route('**/fit/**',r=>{const f=S+'/fit/'+decodeURIComponent(new URL(r.request().url()).pathname.split('/fit/')[1]);r.fulfill({body:fs.readFileSync(f)})});
await p.route('**/hairsrc/**',r=>{const f=S+'/dl/hair/'+decodeURIComponent(new URL(r.request().url()).pathname.split('/hairsrc/')[1]);fs.existsSync(f)?r.fulfill({body:fs.readFileSync(f)}):r.fulfill({status:404,body:''})});
await p.goto('http://127.0.0.1:8809/view.html');await p.evaluate(()=>init('/fit/','/room1009/kay/'));
const ids=fs.readdirSync(S+'/fit').filter(f=>/^\d+\.json$/.test(f)).map(f=>f.slice(0,-5)).sort((a,b)=>a-b);
const yaws=(process.env.YAWS||'0,35').split(',').map(Number);
for(const id of ['base',...ids]){const m=id=='base'?null:JSON.parse(fs.readFileSync(S+'/fit/'+id+'.json'));
 for(const y of yaws){await p.evaluate(([u,t,y])=>show(u,t,y),[id=='base'?null:'/fit/'+id+'.json',m&&m.tex?'/hairsrc/'+id+'/'+m.tex:null,y]);
 await p.screenshot({path:`${out}/${id}_${y}.png`})}}
await b.close()})();
