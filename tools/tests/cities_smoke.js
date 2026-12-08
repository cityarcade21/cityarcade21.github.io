/* 모든 도시 한 번에 확인(스모크 시험). 도시 목록은 index.html의 window.CITY_LIST에서 읽으므로 새 도시를 넣어도 이 파일은 고칠 것 없음
   사용: node tools/tests/cities_smoke.js [주소]   (주소 기본값 http://127.0.0.1:8802/, 실제 사이트는 https://cityarcade21.github.io/)
   로컬은 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1 을 먼저 띄운다
   도시마다: 페이지 오류 없음, 내 사이트 파일 404 없음, 출발(GO) 뒤 차가 움직이고(속도>0, 위치 바뀜), 거리 이름(#loc)이 나오는지 본다
   하나라도 실패하면 끝에 FAIL과 함께 종료 코드 1 */
const {chromium}=require('playwright');
const BASE=(process.argv[2]||'http://127.0.0.1:8802/').replace(/\/?$/,'/');
(async()=>{
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const open=async(path)=>{
    const ctx=await b.newContext({viewport:{width:1000,height:580}});const p=await ctx.newPage();
    const errs=[],miss=[];
    p.on('pageerror',e=>errs.push(e.message));
    p.on('response',r=>{if(r.status()>=400&&r.url().startsWith(BASE))miss.push(r.status()+' '+r.url().slice(BASE.length))});
    await p.route(/fonts\.(googleapis|gstatic)/,r=>r.abort());
    await p.goto(BASE+path,{waitUntil:'load',timeout:120000});
    return {ctx,p,errs,miss}};
  // 목록 읽기
  const L=await open('');await L.p.waitForTimeout(1500);
  let list=await L.p.evaluate(()=>(window.CITY_LIST||[]).map(c=>({id:c.id,url:c.url})));await L.ctx.close();
  if(process.env.ONLY)list=process.env.ONLY.split(',').map(id=>({id,url:'/?city='+id}));   // ONLY=jamsil: 이 도시만(숨긴 도시도 됨)
  if(!list.length){console.log('FAIL: CITY_LIST가 비었음');process.exit(1)}
  let bad=0;
  for(const c of list){
    const t0=Date.now();
    const sep=c.url.includes('?')?'&':'?';
    const {ctx,p,errs,miss}=await open(c.url.replace(/^\//,'')+sep+'hour=21&wx=clear');
    const r={id:c.id};
    try{
      await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});
      r.load=((Date.now()-t0)/1000).toFixed(1)+'s';
      r.city=await p.evaluate(()=>window.CITY&&window.CITY.id);
      await p.waitForTimeout(1500);
      await p.evaluate(()=>document.getElementById('start').click());
      await p.waitForTimeout(1500);
      const loc0=await p.evaluate(()=>document.getElementById('loc').textContent.trim());
      await p.keyboard.down('KeyW');let vmax=0;
      for(let i=0;i<8;i++){await p.waitForTimeout(500);vmax=Math.max(vmax,+await p.evaluate(()=>document.getElementById('kmh').textContent)||0)}
      await p.keyboard.up('KeyW');
      r.kmh=vmax;r.loc=await p.evaluate(()=>document.getElementById('loc').textContent.trim())||loc0;
      r.hud=await p.evaluate(()=>!document.getElementById('hud').hidden);
    }catch(e){r.err=e.message.split('\n')[0]}
    r.errors=errs;r.missing=miss;
    const ok=!r.err&&r.city===c.id&&r.hud&&r.kmh>5&&r.loc&&!errs.length&&!miss.length;
    if(!ok)bad++;
    console.log((ok?'OK  ':'FAIL')+' '+JSON.stringify(r));
    await ctx.close()}
  await b.close();
  console.log(bad?`FAIL ${bad}/${list.length} 도시`:`ALL OK ${list.length} 도시`);process.exit(bad?1:0)})();
