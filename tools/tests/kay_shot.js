// 걷는 주인공(케이 MakeHuman 모델) 확인: node tools/tests/kay_shot.js <출력 접두어> [주소] [kay 1|0] [hour] [city]
// 휴대폰 세로(390×844)로 출발 → 차에서 내림 → 서 있기·걷기(뒤/앞)·달리기를 찍고, 걷는 동안 4초 프레임 수를 잰다(그래픽 카드 없는 곳에서는 kay=1과 0을 서로 비교하는 데만 쓴다)
const {chromium}=require('playwright');
const [,,OUT,BASE='http://127.0.0.1:8802/',KAY='1',HOUR='14',CITY='manhattan']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=${CITY}&hour=${HOUR}&wx=clear&kay=${KAY}${process.env.FIT?"&fit="+process.env.FIT:""}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.keyboard.press('KeyF');
 await p.waitForFunction(k=>window.__walker&&window.__walker.P&&(k==='0'||window.__walker.P.K),KAY,{timeout:30000}).catch(()=>errs.push('케이 모델이 안 끼워짐'));
 await p.waitForTimeout(1500);let n=0;const shot=async name=>p.screenshot({path:`${OUT}_${n++}_${name}.png`});
 const fps=async ms=>{await p.evaluate(()=>{window.__fn=0;const f=()=>{window.__fn++;window.__fr=requestAnimationFrame(f)};f()});await p.waitForTimeout(ms);return p.evaluate(ms=>{cancelAnimationFrame(window.__fr);return Math.round(window.__fn/ms*10000)/10},ms)};
 await shot('stand');
 await p.keyboard.down('KeyS');await p.waitForTimeout(1300);await shot('front');await p.waitForTimeout(350);await shot('front2');await p.keyboard.up('KeyS');await p.waitForTimeout(600);await shot('frontstand');
 await p.keyboard.down('KeyW');await p.waitForTimeout(2500);await shot('walk');const f=await fps(4000);await p.waitForTimeout(170);await shot('walk2');
 await p.keyboard.down('ShiftLeft');await p.waitForTimeout(1200);await shot('run');await p.waitForTimeout(130);await shot('run2');await p.keyboard.up('ShiftLeft');await p.keyboard.up('KeyW');
 const info=await p.evaluate(()=>({kay:!!(__walker.P&&__walker.P.K),tris:__R.info.render.triangles,calls:__R.info.render.calls,geo:__R.info.memory.geometries,tex:__R.info.memory.textures}));
 console.log(JSON.stringify({kay:KAY,hour:HOUR,fps:f,...info,errs}));await b.close()})();
