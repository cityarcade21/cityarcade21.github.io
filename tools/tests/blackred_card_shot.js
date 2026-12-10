// 블랙레드 카드 시안(2026-12-10): 서버 8802에서 index.html·idle.js를 그 자리에서 고쳐(CHARS·WHO에 blackred 추가, 카드 폭 같게) 고르기 화면을 찍는다. node tools/tests/blackred_card_shot.js <접두어>
const {chromium}=require('playwright');const fs=require('fs');const [,,OUT]=process.argv;const BASE='http://127.0.0.1:8802/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage(),errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();
   t=t.replace("const CHARS=[{id:'jack',name:'JACK',tag:'Knows every shortcut'},{id:'kay',name:'KAY',tag:'Loves the open road'}];","const CHARS=[{id:'jack',name:'JACK',tag:'Knows every shortcut'},{id:'kay',name:'KAY',tag:'Loves the open road'},{id:'blackred',name:'BLACKRED',tag:'Talks too much'}];let char0=0;").replace('</style>','#chList button{flex:1 1 0;min-width:0}#chList button[data-id=blackred] b{font-size:15px;letter-spacing:-.02em;line-height:27px}</style>');
   r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
 await p.route(/chars\/idle\.js/,async r=>{const res=await r.fetch();let t=await res.text();
   t=t.replace("kay:{acts:","blackred:{acts:['neck','twist'],tw:22,tuck:0,tf:0,file:'blackred_game.json',arm:-21,fwd:-3,el:8,leg:5.5,clav:-7,hang:0,fz:-18,fin:34,asp:309/583,cut:.50},\n           kay:{acts:");
   t=t.replace("for(const m of M.meshes)for(const p of m.pos)","for(const m of M.meshes)if(m.name!=='swords')for(const p of m.pos)");
   r.fulfill({response:res,body:t})});
 await p.route(/img\/chars\/blackred\.webp/,r=>r.fulfill({path:'img/chars/jack.webp',contentType:'image/webp'}));
 await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 await p.waitForFunction(()=>document.querySelectorAll('#chList canvas').length===3,null,{timeout:90000}).catch(()=>errs.push('캔버스 3개 안 됨'));
 await p.evaluate(()=>{const x=[...document.querySelectorAll('#chList button')];x.forEach(e=>e.setAttribute('aria-checked',String(e.dataset.id==='blackred')))});
 let i=0;for(const s of [{t:0},{t:1,act:'neck',u:.25},{t:1,act:'twist',u:.25}]){await p.evaluate(s=>{window.__idle=s},s);await p.waitForTimeout(800);await p.screenshot({path:`${OUT}_${i++}.png`})}
 console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('#chList .chF')].map(f=>{const c=f.querySelector('canvas'),i=f.querySelector('img');return [c&&c.style.cssText,c&&c.width,c&&c.height,i&&getComputedStyle(i).visibility,i&&getComputedStyle(i).opacity,f.clientWidth,f.clientHeight]}))));console.log(JSON.stringify(errs));await b.close()})();
