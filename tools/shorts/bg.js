// 쇼츠 배경: 게임의 낮 거리를 걷는 시점으로 찍는다(버튼·글자 숨김, 1080×1920). 서버 8802. node bg.js <저장.png> [시각 12] [도시 manhattan]
const {chromium}=require('playwright');const [,,OUT,HOUR='12',CITY='manhattan']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:540,height:960},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/8802\/(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('function abilityKind(){','window.__G=()=>({toggleFoot,walker,player,camera,scene});function abilityKind(){');r.fulfill({response:res,body:t})});
 await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},JSON.stringify({char:'ember',pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto(`http://127.0.0.1:8802/?city=${CITY}&hour=${HOUR}&wx=clear&kay=1`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.evaluate(()=>__G().toggleFoot());await p.waitForTimeout(2500);
 await p.evaluate(()=>{const G=__G();for(const k of ['g','mesh','group','root','obj','m'])for(const o of [G.walker,G.player,G.walker.P])if(o[k]&&o[k].isObject3D)o[k].visible=false;if(G.walker.P.root)G.walker.P.root.visible=false;
   for(const e of document.querySelectorAll('body *')){if(e.tagName==='CANVAS'&&e.clientWidth>=innerWidth-2)continue;if(e.tagName!=='CANVAS'&&[...e.querySelectorAll('canvas')].some(c=>c.clientWidth>=innerWidth-2))continue;e.style.visibility='hidden'}});
 await p.waitForTimeout(500);await p.screenshot({path:OUT});console.log(errs.slice(0,3).join('\n'));await b.close()})();
