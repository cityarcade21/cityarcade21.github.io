// 고르기 화면 늘어나는 격자 시안(2026-12-11 PO9): node tools/tests/char_grid_shot.js <접두어> [N]   N=8이면 6~8번째는 그림자 카드(아직 없는 인물)로 채움
// 서버 8802. index.html을 읽을 때만 고쳐(네이비스 추가, 3열 격자, 카드 높이는 줄 수에 맞춰 줄임) 찍는다
const {chromium}=require('playwright');const [,,OUT,NS='5']=process.argv;const N=+NS,BASE='http://127.0.0.1:8802/';
const MORE=[['elizabeth','ELIZABETH','Royal pain'],['scarlet','SCARLET','Seren-ity'],['deepdark','DEEPDARK','Casts no shadow']];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage(),errs=[];
 p.on('pageerror',e=>errs.push(e.message));
 await p.route(/open-meteo|script\.google|googleusercontent/,r=>r.abort());
 const rows=Math.ceil((N+1)/3),hh=rows<=2?168:104;
 await p.route(/\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();const k="{id:'pixie',name:'PIXIE',tag:'Small but trouble'}";
   const add=[",{id:'navis',name:'NAVIS',tag:'Half machine'}"].concat(MORE.slice(0,Math.max(0,N-5)).map(m=>`,{id:'${m[0]}',name:'${m[1]}',tag:'${m[2]}'}`)).join('');
   t=t.replace(k,k+add);
   t=t.replace('</style>',`#chList{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#chList .chF{height:${hh}px}#chList b{font-size:${rows<=2?17:15}px}#chList b.long{font-size:${rows<=2?13:12}px;line-height:24px}#chList i{font-size:${rows<=2?13:10}px;${rows<=2?"":"line-height:1.3;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;display:block"}}
     #chList .soon{border:1px dashed var(--line);border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#8a7fa6;font-size:11px;text-align:center;padding:6px}#chList .soon u{text-decoration:none;font:${rows<=2?34:26}px 'Bungee',sans-serif;color:#5d5280;margin-bottom:6px}#chSoon{display:none}
     #chList button.ghost img{filter:brightness(0) invert(.25);opacity:.8}</style>`);
   r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
 await p.route(/img\/chars\/(elizabeth|scarlet|deepdark)\.webp/,r=>r.fulfill({path:'img/chars/kay.webp',contentType:'image/webp'}));
 await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
 await p.waitForTimeout(6000);
 await p.evaluate(()=>{const L=document.querySelector('#chList'),x=[...L.querySelectorAll('button')];x.forEach(e=>{e.setAttribute('aria-checked',String(e.dataset.id==='navis'));if(/elizabeth|scarlet|deepdark/.test(e.dataset.id)){e.classList.add('ghost');const c=e.querySelector('canvas');if(c)c.remove();const i=e.querySelector('img');if(i)i.style.visibility=''}});
   const d=document.createElement('div');d.className='soon';d.innerHTML='<u>?</u>More players<br>coming soon';L.append(d)});
 await p.evaluate(()=>{window.__idle={t:0}});await p.waitForTimeout(1500);await p.screenshot({path:`${OUT}_${N}.png`});
 console.log(JSON.stringify(errs));await b.close()})();
