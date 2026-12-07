/* 카트만두 확인 사진: node tools/tests/ktm_shot.js <폴더> [주소] [배율]
   장면마다 ?city=kathmandu&hour=&wx=&at= 로 열고 출발해서 조금 달린 뒤 휴대폰 세로(390×844)로 찍는다. 오류·사원 수·칸 만들기 시간도 적는다 */
const {chromium}=require('playwright');
const OUT=process.argv[2]||'.',BASE=(process.argv[3]||'http://127.0.0.1:8802/').replace(/\/?$/,'/'),DPR=+process.argv[4]||1;
const SC=[
  ['1_durbar','hour=18&wx=clear&at=85.3082,27.7036',2],
  ['2_himal','hour=7&wx=clear',3],
  ['2b_kanti','hour=10&wx=clear&at=85.3146,27.7060',1],
  ['3_thamel','hour=21&wx=clear&at=85.3108,27.7138',2],
  ['4_stupa','hour=22&wx=clear&at=85.3099,27.7080',1],
  ['5_rain','hour=19&wx=rain&at=85.3140,27.7100',2],
  ['6_tihar','hour=20&wx=clear&tihar=1&at=85.3108,27.7072',2]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const only=process.env.ONLY;
  for(const [n,q,sec] of SC){if(only&&!n.startsWith(only))continue;
    const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:DPR,isMobile:true,hasTouch:true});const p=await ctx.newPage();const errs=[];
    p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
    await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
    await p.goto(BASE+'?city=kathmandu&'+q,{waitUntil:'load',timeout:120000});
    try{await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1200);
      await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(2500);
      await p.keyboard.down('KeyW');await p.waitForTimeout(sec*1000);await p.keyboard.up('KeyW');await p.waitForTimeout(1500);
      const info=await p.evaluate(()=>({ktm:window.__ktm&&{t:__ktm.temples,tihar:__ktm.tihar},flags:window.__flags,wires:window.__wires,tile:window.__city&&{max:Math.round(__city.max),last:Math.round(__city.last)},loc:document.getElementById('loc').textContent,kmh:document.getElementById('kmh').textContent}));
      await p.screenshot({path:OUT+'/'+n+'.png'});console.log(n,JSON.stringify(info),errs.slice(0,3))}catch(e){console.log(n,'FAIL',e.message.split('\n')[0],errs.slice(0,3))}
    await ctx.close()}
  await b.close()})();
