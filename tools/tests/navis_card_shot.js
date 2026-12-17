// 네이비스 카드 + 3x2 배열 시안(2026-12-11): 서버 8802에서 index.html·idle.js를 읽을 때만 고쳐 고르기 화면을 찍는다.
// node tools/tests/navis_card_shot.js <접두어> [a|b]   a = 여섯째 칸에 "곧 추가" 카드, b = 여섯째 칸 비움 + 아래 띠 그대로
const {chromium}=require('playwright');const [,,OUT,VAR='a']=process.argv;const BASE='http://127.0.0.1:8802/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage(),errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();const k="{id:'pixie',name:'PIXIE',tag:'Small but trouble'}";
   if(!t.includes(k))errs.push('CHARS 못 찾음');t=t.replace(k,k+",{id:'navis',name:'NAVIS',tag:'Half machine'}");
   t=t.replace('</style>',`#chList{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#chList .chF{height:min(168px,22vh)}#chList b{font-size:17px}#chList b.long{font-size:13px;line-height:24px}
     #chList .soon{border:1px dashed var(--line);border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#8a7fa6;font-size:11px;text-align:center;padding:6px}#chList .soon u{text-decoration:none;font:34px 'Bungee',sans-serif;color:#5d5280;margin-bottom:6px}${VAR==='a'?'#chSoon{display:none}':''}</style>`);
   r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
 await p.route(/chars\/idle\.js/,async r=>{const res=await r.fetch();let t=await res.text();
   t=t.replace("kay:{acts:","navis:{acts:['neck','twist'],tw:20,tuck:9,tf:0,file:'navis_game.json',arm:-31,fwd:0,el:10,leg:0,clav:0,hang:0,fz:0,fin:16,asp:284/531,cut:.47},\n           kay:{acts:");
   r.fulfill({response:res,body:t})});
 await p.route(/img\/chars\/navis\.webp/,r=>r.fulfill({path:'img/chars/kay.webp',contentType:'image/webp'}));
 await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 await p.waitForFunction(()=>document.querySelectorAll('#chList canvas').length===5,null,{timeout:90000}).catch(()=>errs.push('캔버스 5개 안 됨'));
 await p.evaluate(v=>{const L=document.querySelector('#chList'),x=[...L.querySelectorAll('button')];x.forEach(e=>e.setAttribute('aria-checked',String(e.dataset.id==='navis')));
   if(v==='a'){const d=document.createElement('div');d.className='soon';d.innerHTML='<u>?</u>More players<br>coming soon';L.append(d)}},VAR);
 await p.evaluate(()=>{window.__idle={t:0}});await p.waitForTimeout(1200);await p.screenshot({path:`${OUT}_${VAR}.png`});
 console.log(JSON.stringify(errs));await b.close()})();
