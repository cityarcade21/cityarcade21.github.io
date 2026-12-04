/* 비크 화면 찍기(시험). 사용: node tools/tests/vik_shot.js 저장폴더 [주소덧붙임 ...]
   예: node tools/tests/vik_shot.js /tmp/out "hour=23&kp=5&wx=clear" "hour=13&wx=cloudy&sheep=1" "hour=18&wx=rain&wind=21"
   로컬 서버: 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1. 휴대폰 세로(390×844)로 찍고, 출발 뒤 몇 초 달린다 */
const {chromium}=require('playwright');
const OUT=process.argv[2]||'.',QS=process.argv.slice(3),BASE=process.env.BASE||'http://127.0.0.1:8802/';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  for(const [n,q] of QS.entries()){
    const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,isMobile:true,hasTouch:true});const p=await ctx.newPage();const errs=[];
    p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});
    await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
    const t0=Date.now();await p.goto(BASE+'?city=vik&'+q,{waitUntil:'load',timeout:120000});
    try{await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:120000})}catch(e){errs.push('ready timeout')}
    const load=((Date.now()-t0)/1000).toFixed(1);
    await p.waitForTimeout(2500);await p.screenshot({path:`${OUT}/vik_${n}_title.png`});
    await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(1500);
    const drive=+(process.env.DRIVE||4);await p.keyboard.down('KeyW');await p.waitForTimeout(drive*1000);await p.keyboard.up('KeyW');
    await p.waitForTimeout(+(process.env.WAIT||800));
    await p.screenshot({path:`${OUT}/vik_${n}_drive.png`});
    const info=await p.evaluate(()=>{const v=window.__vik;return v?{kp:v.kp,aurora:v.aurora,sheep:v.sheep,wind:v.wind,poles:v.poles(),stacks:(v.stacks()||[]).length,churches:v.churches(),kmh:document.getElementById('kmh').textContent,loc:document.getElementById('loc').textContent,wx:document.getElementById('wx').innerText}:null});
    console.log(q,'load',load+'s',JSON.stringify(info),'errors',JSON.stringify(errs.slice(0,5)));
    await ctx.close()}
  await b.close()})();
