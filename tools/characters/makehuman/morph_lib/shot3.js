// node shot3.js <스크래치> <prev폴더> <사진폴더>
const {chromium}=require('playwright');const [,,S,PV,out]=process.argv;const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:240,height:480}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/view.html',r=>r.fulfill({contentType:'text/html',body:fs.readFileSync(process.env.VIEW)}));
await p.route('**/fit/**',r=>r.fulfill({body:fs.readFileSync(PV+'/'+decodeURIComponent(new URL(r.request().url()).pathname.split('/fit/')[1]))}));
await p.route('**/src/**',r=>{const f=S+'/cloth/'+decodeURIComponent(new URL(r.request().url()).pathname.split('/src/')[1]);fs.existsSync(f)?r.fulfill({body:fs.readFileSync(f)}):r.fulfill({status:404,body:''})});
await p.goto('http://127.0.0.1:8809/view.html');await p.evaluate(()=>init('/fit/','/room1009/kay/'));
const I=JSON.parse(fs.readFileSync(S+'/dl/items.json'));const only=process.env.ONLY?process.env.ONLY.split(','):null;
const shots=[['base','full'],['base','face'],['base','hand']];for(const it of I)if(fs.existsSync(PV+'/'+it.nid+'.json')&&(!only||only.includes(String(it.nid))))shots.push([it.nid,it.mode]);
for(const [id,mode] of shots){const ys=mode=='hand'?[0]:mode=='face'?[0,40]:[0,90];
 for(const y of ys){try{await p.evaluate(([u,m,y])=>show(u,m,y),[id=='base'?null:'/fit/'+id+'.json',mode,y]);await p.screenshot({path:`${out}/${id}_${mode}_${y}.png`,clip:{x:0,y:0,width:240,height:mode=='full'?480:240}})}catch(e){console.log('ERR',id,e.message)}}}
await b.close()})();
