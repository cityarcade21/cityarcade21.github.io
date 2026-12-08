// 케이 걷기·달리기 자세를 멈춘 채 여러 박자·각도로 찍는다(2026-12-06 어려운 일 6): node tools/tests/kay_run_sheet.js <출력 폴더> [주소] [후보 JSON 배열]
// 후보마다 window.__KR(달리기 값, index.html kayWalk의 KR)에 덮어쓸 값(걷기 값 KW는 후보 안 "W":{...}로). 줄 = 후보×(뒤·옆·앞), 칸 = 한 걸음 주기 8박자. 환경 변수 SP(속도 m/s, 기본 7=달리기) CITY HOUR
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,BASE='http://127.0.0.1:8802/',CJ='[{}]']=process.argv;const C=JSON.parse(CJ),SP=+(process.env.SP||7);
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=${process.env.HOUR||14}&wx=clear&kay=1`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(sp=>{window.__kf={ph:0,sp};window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9},SP);
 for(let c=0;c<C.length;c++)for(const [vn,dv] of [['back',0],['side',-Math.PI/2],['front',Math.PI]])for(let i=0;i<8;i++){
  await p.evaluate(([kr,dv,ph])=>{const W=kr.W||{};kr=Object.assign({},kr);delete kr.W;window.__KR&&Object.assign(window.__KR,window.__KR0||(window.__KR0=Object.assign({},window.__KR)),kr);window.__KW&&Object.assign(window.__KW,window.__KW0||(window.__KW0=Object.assign({},window.__KW)),W);window.__kf.ph=ph;__walker.h=window.__h0;__walker.camYaw=window.__h0+dv},[C[c],dv,i/8*2*Math.PI]);
  await p.waitForTimeout(120);await p.screenshot({path:`${OUT}/c${c}_${vn}_${i}.png`,clip:{x:95,y:420,width:200,height:300}})}
 console.log(JSON.stringify({errs}));await b.close()})();
