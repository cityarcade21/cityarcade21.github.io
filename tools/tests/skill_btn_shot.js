// 기술 버튼 하나(2026-12-12): 내려서 오른쪽 둥근 버튼(PUNCH·WAND·LASER·SHAKE) 확인, 요정은 요술봉 내려치기. 서버 8802
// node tools/tests/skill_btn_shot.js <접두어> <인물>
const {chromium}=require('playwright');const [,,OUT,CH='pixie']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const errs=[];
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/8802\/(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('function footSkill(){','window.__T=()=>({walker,peds,get onFoot(){return onFoot}});function footSkill(){');r.fulfill({response:res,body:t})});
 await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},JSON.stringify({char:CH,pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto('http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1');
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(2500);
 await p.tap('#b-foot',{force:true}).catch(e=>errs.push('foot '+e.message));await p.waitForTimeout(2500);
 const info=await p.evaluate(()=>{const b=document.getElementById('b-ab'),r=b.getBoundingClientRect(),a=document.getElementById('t-atk').getBoundingClientRect();return {onFoot:__T().onFoot,hidden:b.hidden,cls:b.className,x:r.x|0,y:r.y|0,atkW:a.width}});
 // 행인 하나를 앞 1.2m에 세운다
 await p.evaluate(()=>{const T=__T(),w=T.walker,q=T.peds.find(q=>q.state!=='dead');if(q){q.x=w.x+Math.sin(w.h)*1.2;q.z=w.z+Math.cos(w.h)*1.2;q.state='watch';window.__q=q}});
 await p.screenshot({path:OUT+'_0.png'});
 await p.tap('#b-ab',{force:true});await p.waitForTimeout(90);await p.screenshot({path:OUT+'_1.png'});await p.waitForTimeout(110);await p.screenshot({path:OUT+'_2.png'});
 await p.waitForTimeout(500);await p.screenshot({path:OUT+'_3.png'});const st=await p.evaluate(()=>window.__q&&window.__q.state);
 console.log(JSON.stringify({info,st,errs:errs.slice(0,5)}));await b.close()})();
