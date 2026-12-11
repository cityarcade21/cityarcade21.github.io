// 맨손 공격 시험(2026-12-11 PO9): 내려서 앞에 행인 하나를 세우고 X를 눌러 넘어짐→도망·별+1·오류 없음 확인. node tools/tests/punch_test.js [주소] [저장 접두어]
const {chromium}=require('playwright');const [,,BASE='http://127.0.0.1:8802/',OUT]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1000,height:600}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.goto(BASE+'?city=manhattan&hour=14&wx=clear');await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);
 await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P,null,{timeout:30000});await p.waitForTimeout(800);
 const put=()=>p.evaluate(()=>{const w=__walker,q=__ped.peds.find(q=>q.state==='walk');q.state='watch';q.dur=99;q.t=0;q.foe=null;q.x=w.x+Math.sin(w.h)*1;q.z=w.z+Math.cos(w.h)*1;window.__tq=q;return q.i});
 const st=()=>p.evaluate(()=>({s:__tq.state,fall:+(__tq.fall||0).toFixed(2),stars:document.querySelectorAll('#stars .on,#stars i.on').length,pu:__walker.pu,pk:__walker.pk}));
 await put();await p.evaluate(v=>{__walker.camYaw=__walker.h+v},+(process.env.CY||0));await p.waitForTimeout(400);await p.keyboard.press('KeyX');await p.waitForTimeout(150);if(OUT)await p.screenshot({path:OUT+'_1.png'});const a=await st();
 await p.waitForTimeout(600);if(OUT)await p.screenshot({path:OUT+'_2.png'});const b2=await st();await p.waitForTimeout(4500);const c=await st();
 await p.mouse.click(500,300);await p.waitForTimeout(100);const d=await st();await p.waitForTimeout(600);
 console.log(JSON.stringify({a,b:b2,c,click:d,errs}));await b.close()})();
