// 베스 엉덩이 흔들기 후보를 멈춘 채 찍는다(2026-12-12 베스6): node tools/tests/hips_sheet.js <출력 폴더> [주소] [후보 JSON 배열]
// 후보마다 window.__hf={t,c}로 kayShake(index.html) 자세를 고정. 칸 = 박자 안 세 순간(왼쪽 끝·가운데·오른쪽 끝), 뒤쪽 비스듬히 본 모습
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,BASE='http://127.0.0.1:8802/',CJ='[{}]']=process.argv;const C=JSON.parse(CJ);
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(ch=>{try{localStorage.setItem('ca-player',JSON.stringify({char:ch,pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}},process.env.CH||'bess');
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=${process.env.HOUR||14}&wx=clear&kay=1&char=${process.env.CH||'bess'}&fit=${process.env.FIT||'dress'}`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(()=>{window.__kf={ph:0,sp:0};window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9});
 const dv=+(process.env.DV||Math.PI*.15);
 for(let c=0;c<C.length;c++){const f=C[c].f||1.6;for(const [i,ph] of [[0,.75],[1,0],[2,.25]]){
  await p.evaluate(([c,dv,t])=>{window.__hf={t,c};__walker.h=window.__h0;__walker.camYaw=window.__h0+dv},[C[c],dv,ph/f]);
  await p.waitForTimeout(c===0&&i===0?1500:400);await p.screenshot({path:`${OUT}/c${c}_${i}.png`,clip:{x:45,y:330,width:300,height:420}})}}
 console.log(JSON.stringify({errs}));await b.close()})();
