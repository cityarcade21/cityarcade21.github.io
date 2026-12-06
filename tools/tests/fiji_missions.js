/* 피지 전용 미션 4개(dunes·cane·kava = 손님 태우기, fruit = 배달)를 끝까지 해 보는 시험 (2026-12-06, 새로운도시2 세션)
   차를 미션 표시 자리로 옮겨(순간 이동) 멈춰 세우면 손님이 타고, 도착 자리로 옮기면 내리며 돈을 받는지 본다
   - 손님 미션은 출발·도착 자리가 city.js의 from·to 경위도에서 130m 안(길 찾기 rideSnap이 길을 찾았는지)
   - 손님 상태가 road(길가) → car(조수석) → out(내림)으로 바뀌는지
   - 돈이 늘고, 다음 미션이 새로 나오는지
   사용: node tools/tests/fiji_missions.js [주소]   (기본 http://127.0.0.1:8802/, 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1) */
const {chromium}=require('playwright');
const BASE=(process.argv[2]||'http://127.0.0.1:8802/').replace(/\/?$/,'/');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:844,height:390}});const p=await ctx.newPage();
  const errs=[];p.on('pageerror',e=>errs.push(e.message));
  await p.goto(BASE+'?city=fiji&wx=clear&hour=11');
  await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});
  await p.waitForTimeout(1000);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(2500);
  const want=['dunes','cane','fruit','kava'],done={};let bad=0;
  const go=async(x,z)=>{await p.evaluate(([x,z])=>{const P=window.__player;P.x=x;P.z=z;P.vx=0;P.vz=0;if('speed' in P)P.speed=0},[x,z]);await p.waitForTimeout(900)};
  for(let it=0;it<60&&Object.keys(done).length<want.length;it++){
    const m=await p.evaluate(()=>{const M=window.__mission.m,C=window.CITY,O=window.CITY_MAP.origin,kx=111320*Math.cos(O[1]*Math.PI/180),ky=110574;
      const T=(C.missions.add||{})[M.type]||null,d=(a)=>a?Math.min(...a.map(f=>Math.hypot((f[0]-O[0])*kx-M.x,-(f[1]-O[1])*ky-M.z))):null;
      return {type:M.type,base:M.base,phase:M.phase,x:M.x,z:M.z,fromD:T&&T.from?Math.round(d(T.from)):null,cash:window.__mission.cash,ride:window.__mission.ride.where}});
    if(!want.includes(m.type)||done[m.type]){await p.evaluate(()=>window.__mission.done());await p.waitForTimeout(400);continue}   // 기본 미션이나 이미 한 것은 건너뛰기
    const r={type:m.type,base:m.base,fromD:m.fromD,ride0:m.ride};
    await go(m.x,m.z);   // 출발 자리에 멈춰 서기 → 미션 시작
    const s=await p.evaluate(()=>{const M=window.__mission.m,C=window.CITY,O=window.CITY_MAP.origin,kx=111320*Math.cos(O[1]*Math.PI/180),ky=110574,T=C.missions.add[M.type];
      return {phase:M.phase,x:M.x,z:M.z,place:M.place,cargo:M.cargo,ride:window.__mission.ride.where,toD:T.to?Math.round(Math.min(...T.to.map(f=>Math.hypot((f[0]-O[0])*kx-M.x,-(f[1]-O[1])*ky-M.z)))):null}});
    Object.assign(r,{phase1:s.phase,ride1:s.ride,toD:s.toD,place:s.place,cargo:s.cargo});
    await go(s.x,s.z);await p.waitForTimeout(600);   // 도착 자리에 멈춰 서기 → 끝
    const e=await p.evaluate(()=>({cash:window.__mission.cash,ride:window.__mission.ride.where,type:window.__mission.m.type,phase:window.__mission.m.phase}));
    Object.assign(r,{earned:e.cash-m.cash,ride2:e.ride,next:e.type});
    const ride=m.base==='ride';
    r.ok=s.phase==='active'&&r.earned>0&&(!ride||(r.ride0==='road'&&r.ride1==='car'&&(r.ride2==='out'||r.ride2==='road')&&r.fromD<130&&r.toD<130));
    if(!r.ok)bad++;done[m.type]=1;console.log((r.ok?'OK  ':'FAIL')+' '+JSON.stringify(r))}
  const miss=want.filter(k=>!done[k]);if(miss.length){bad++;console.log('FAIL 나오지 않은 미션: '+miss.join(','))}
  if(errs.length){bad++;console.log('FAIL 오류: '+errs.slice(0,3).join(' | '))}
  console.log(bad?`FAIL ${bad}`:'ALL OK 피지 미션 4개');await b.close();process.exit(bad?1:0)})();
