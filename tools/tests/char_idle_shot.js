// 캐릭터 고르기 카드 대기 동작 확인(2026-12-08): node tools/tests/char_idle_shot.js <출력 접두어> [주소]
// 저장을 지운 휴대폰 세로(390×844)·가로(844×390)에서 Tap to start → Choose player를 열고, 평소·목 풀기·허리 돌리기의 양쪽 끝 순간을 찍는다(팔이 카드에서 잘리지 않는지). 오류·404, 움직임 줄이기 설정에서 캔버스가 없는지도 본다
const {chromium}=require('playwright');const [,,OUT,BASE='http://127.0.0.1:8802/']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const res={};
 for(const [name,vp,rm] of [['port',{width:390,height:844},0],['small',{width:320,height:640},0],['land',{width:844,height:390},0],['still',{width:390,height:844},1]]){
  const ctx=await b.newContext({viewport:vp,deviceScaleFactor:1,hasTouch:true,isMobile:true,reducedMotion:rm?'reduce':'no-preference'});const p=await ctx.newPage(),errs=[];
  p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
  await p.goto(BASE);await p.waitForSelector('#tapStart',{state:'visible',timeout:60000});await p.click('#tapStart');await p.waitForSelector('#chPanel',{state:'visible',timeout:20000});
  if(rm){await p.waitForTimeout(3000);res[name]={canvas:await p.evaluate(()=>document.querySelectorAll('#chList canvas').length),errs};await ctx.close();continue}
  await p.waitForFunction(()=>document.querySelectorAll('#chList canvas').length===2,null,{timeout:60000}).catch(()=>errs.push('캔버스 2개가 안 생김'));
  let i=0;for(const s of [{t:0},{t:1,act:'neck',u:.25},{t:1,act:'neck',u:.75},{t:1,act:'twist',u:.25},{t:1,act:'twist',u:.75}]){await p.evaluate(s=>{window.__idle=s},s);await p.waitForTimeout(500);await p.screenshot({path:`${OUT}_${name}_${i++}.png`})}
  res[name]={errs};await ctx.close()}
 console.log(JSON.stringify(res));await b.close()})();
