/* 비크 풍경 확인(시험): 출발 뒤 window.__vik.warp로 차를 옮겨 가며 찍는다. 사용: node tools/tests/vik_views.js 저장폴더
   로컬 서버: 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1. 휴대폰 세로(390×844) */
const {chromium}=require('playwright');
const OUT=process.argv[2]||'.',BASE=process.env.BASE||'http://127.0.0.1:8802/';
const VIEWS=JSON.parse(process.env.VIEWS||'null')||[
  ['beach_town','hour=13&wx=clear',-19.0080,63.4162,225],
  ['reynisfjara','hour=13&wx=clear',-19.0458,63.4062,160],
  ['ringroad','hour=13.5&wx=cloudy',-19.0300,63.4400,150],
  ['church','hour=12&wx=clear',-19.0072,63.4182,40],
  ['aurora','hour=22&wx=clear&kp=4',-18.9850,63.4178,350]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  for(const [name,q,lo,la,deg] of VIEWS){
    const ctx=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const p=await ctx.newPage();const errs=[];
    p.on('pageerror',e=>errs.push(e.message));await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
    await p.goto(BASE+'?city=vik&'+q,{waitUntil:'load',timeout:120000});
    await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:120000});
    await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(1200);
    await p.evaluate(([lo,la,deg])=>window.__vik.warp(lo,la,deg),[lo,la,deg]);await p.waitForTimeout(2500);
    await p.screenshot({path:`${OUT}/view_${name}.png`});console.log(name,JSON.stringify(errs))
    await ctx.close()}
  await b.close()})();
