/* 같은 페이지에서 도시 바꾸기 시험(2026-12-08). 휴대폰 세로 화면, 저장 없는 브라우저.
   ?city=paris → Tap → 캐릭터·ClaudeTest → Manhattan 고르고 Go → 전체 화면이 ON 1번·OFF 0번인지, 틀 안에서 맨해튼이 출발해 차가 움직이는지,
   한 번 더 도시를 바꿔도(틀 안에서) 유지되는지, 메모리(JS 힙)가 쌓이지 않는지 본다
   사용: node tools/tests/city_switch.js [주소]  (기본 http://127.0.0.1:8802/) */
const {chromium}=require('playwright');
const BASE=(process.argv[2]||'http://127.0.0.1:8802/').replace(/\/?$/,'/');
(async()=>{
  const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=document-user-activation-required','--js-flags=--expose-gc']});
  const ctx=await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true,deviceScaleFactor:1});
  await ctx.addInitScript(()=>{if(window.top!==window)return;window.fsLog=[];document.addEventListener('fullscreenchange',()=>window.fsLog.push(document.fullscreenElement?'ON':'OFF'));
    window.__nav=0;addEventListener('pagehide',e=>{if(e.isTrusted)sessionStorage.setItem('navs',(+sessionStorage.getItem('navs')||0)+1)})});
  const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.route(/fonts\.(googleapis|gstatic)|script\.google/,r=>r.abort());
  const out={};let bad=0;const chk=(k,ok,v)=>{out[k]=v===undefined?ok:v;if(!ok){bad++;console.log('FAIL '+k+' '+JSON.stringify(v))}};
  await p.goto(BASE+'?city=paris',{waitUntil:'load',timeout:120000});
  await p.waitForFunction(()=>window.__cityReady,null,{timeout:90000});
  await p.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:30000}).catch(()=>{});
  await p.waitForTimeout(800);
  await p.tap('#tapStart');await p.waitForTimeout(600);
  // 캐릭터·플레이어 정보(처음이면)
  for(let i=0;i<6&&await p.evaluate(()=>document.getElementById('cityPanel').hidden);i++){
    const st=await p.evaluate(()=>({ch:!document.getElementById('chPanel').hidden,id:!document.getElementById('idPanel').hidden}));
    if(st.ch)await p.tap('#chGo');
    else if(st.id){await p.fill('#idName','ClaudeTest');await p.tap('#idGo')}
    await p.waitForTimeout(600)}
  chk('cityPanel',!await p.evaluate(()=>document.getElementById('cityPanel').hidden));
  chk('fsAfterTap',JSON.stringify(await p.evaluate(()=>window.fsLog))==='["ON"]',await p.evaluate(()=>window.fsLog));
  const heap=async()=>{const c=await ctx.newCDPSession(p);await c.send('HeapProfiler.collectGarbage');await c.send('HeapProfiler.collectGarbage');const r=await c.send('Runtime.getHeapUsage');await c.detach();return Math.round(r.usedSize/1e6)};
  out.heapTitleMB=await heap();
  // Manhattan 고르고 Go
  const pick=async(F,name)=>{await F.evaluate(n=>{[...document.querySelectorAll('#cpList .cp')].find(x=>x.querySelector('.cpT b')&&x.querySelector('.cpT b').textContent===n).click()},name);await F.waitForTimeout(200);await F.tap('#start')};
  await pick(p,'Manhattan');
  const frameOf=async()=>{await p.waitForSelector('#shellF',{timeout:15000});return (await p.$('#shellF')).contentFrame()};
  let F=await frameOf();
  await F.waitForFunction(()=>window.__cityReady&&window.CITY&&window.CITY.id==='manhattan'&&!document.getElementById('hud').hidden,null,{timeout:120000});
  await p.waitForTimeout(2500);
  chk('url',/[?]city=manhattan$/.test(p.url()),p.url());
  chk('overlayGone',!await p.$('#loading'));
  chk('topClean',await p.evaluate(()=>document.body.children.length===1&&!window.CITY&&!window.__R));
  out.audio=await F.evaluate(()=>{try{const A=new AudioContext();const s=A.state;A.close();return s}catch(e){return 'err'}});
  const drive=async(F)=>{const box=await F.evaluate(()=>{const e=document.querySelector('#b-gas,#gas,[data-k="gas"]');if(!e)return null;const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]});
    out.gasBtn=!!box;const c=await ctx.newCDPSession(p);let v=0;
    if(box){await c.send('Input.dispatchTouchEvent',{type:'touchStart',touchPoints:[{x:box[0],y:box[1]}]});}
    else await p.keyboard.down('KeyW');
    for(let i=0;i<8;i++){await p.waitForTimeout(500);v=Math.max(v,+await F.evaluate(()=>document.getElementById('kmh').textContent)||0)}
    if(box)await c.send('Input.dispatchTouchEvent',{type:'touchEnd',touchPoints:[]});else await p.keyboard.up('KeyW');await c.detach();return v};
  chk('kmh1',(out.kmh1=await drive(F))>5,out.kmh1);
  chk('fsAfterGo',JSON.stringify(await p.evaluate(()=>window.fsLog))==='["ON"]',await p.evaluate(()=>window.fsLog));
  out.heapCity1MB=await heap();
  // 틀 안에서 다시 불러와(게임 끝난 뒤처럼) 첫 화면 → 다른 도시로
  for(const name of ['Seoul','Paris']){
    await F.evaluate(()=>location.reload());await p.waitForTimeout(1500);F=await frameOf();
    await F.waitForFunction(()=>window.__cityReady&&document.getElementById('tapStart'),null,{timeout:120000});
    await F.waitForFunction(()=>!document.getElementById('splash'),null,{timeout:30000}).catch(()=>{});await p.waitForTimeout(600);
    await F.tap('#tapStart');await p.waitForTimeout(700);
    await pick(F,name);await p.waitForTimeout(2500);F=await frameOf();
    await F.waitForFunction(n=>window.__cityReady&&window.CITY&&window.CITY.name===n&&!document.getElementById('hud').hidden,name,{timeout:120000});
    await p.waitForTimeout(2500);
    const k='kmh_'+name;chk(k,(out[k]=await drive(F))>5,out[k]);
    out['heap_'+name+'MB']=await heap()}
  // 메모리: 틀을 비우면 앞 도시들이 모두 풀리는지(맨 위 문서에 엔진이 남아 있으면 수십 MB가 남는다)
  await p.evaluate(()=>{document.getElementById('shellF').src='about:blank'});await p.waitForTimeout(1500);
  chk('heapEmptyMB',(out.heapEmptyMB=await heap())<25,out.heapEmptyMB);
  chk('urlEnd',/[?]city=paris$/.test(p.url()),p.url());
  chk('fsEnd',JSON.stringify(await p.evaluate(()=>window.fsLog))==='["ON"]',await p.evaluate(()=>window.fsLog));
  chk('topNavs',await p.evaluate(()=>!sessionStorage.getItem('navs')),await p.evaluate(()=>sessionStorage.getItem('navs')));
  chk('errors',!errs.length,errs.slice(0,5));
  console.log(JSON.stringify(out));console.log(bad?'FAIL '+bad:'ALL OK');await b.close();process.exit(bad?1:0)})();
