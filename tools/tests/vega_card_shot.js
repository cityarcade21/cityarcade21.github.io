// 베가 카드 시안(2026-12-11): 서버 8802에서 index.html·idle.js를 읽을 때만 고쳐(CHARS·WHO에 vega 추가) 고르기 화면을 찍는다. node tools/tests/vega_card_shot.js <접두어>
const {chromium}=require('playwright');const [,,OUT]=process.argv;const BASE='http://127.0.0.1:8802/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage(),errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();const k="{id:'blackred',name:'BLACKRED',tag:'Talks too much'}";
   if(!t.includes(k))errs.push('CHARS 못 찾음');t=t.replace(k,k+",{id:'vega',name:'VEGA',tag:'Half machine. Full throttle.'}");
   r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
 await p.route(/chars\/idle\.js/,async r=>{const res=await r.fetch();let t=await res.text();
   t=t.replace("kay:{acts:","vega:{acts:['neck','twist'],tw:20,tuck:9,tf:0,file:'vega_game.json',arm:-31,fwd:0,el:10,leg:0,clav:0,hang:0,fz:0,fin:16,asp:284/531,cut:.47},\n           kay:{acts:");
   r.fulfill({response:res,body:t})});
 await p.route(/img\/chars\/vega\.webp/,r=>r.fulfill({path:'img/chars/kay.webp',contentType:'image/webp'}));
 await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 await p.waitForFunction(()=>document.querySelectorAll('#chList canvas').length===4,null,{timeout:90000}).catch(()=>errs.push('캔버스 4개 안 됨'));
 await p.evaluate(()=>{const x=[...document.querySelectorAll('#chList button')];x.forEach(e=>e.setAttribute('aria-checked',String(e.dataset.id==='vega')))});
 let i=0;for(const s of [{t:0},{t:1,act:'twist',u:.25}]){await p.evaluate(s=>{window.__idle=s},s);await p.waitForTimeout(900);await p.screenshot({path:`${OUT}_${i++}.png`})}
 console.log(JSON.stringify(errs));await b.close()})();
