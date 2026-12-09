/* 로딩 화면 배경 사진 만들기(2026-12-04 사용자 승인 시안: 첫 화면 카메라 장면 + 글자는 아래).
   도시마다 첫 화면(제목) 카메라 장면을 휴대폰 세로(390×844, 배율 2)로 찍어 img/cities/<id>_ld.jpg(720×1560)로 저장한다.
   사용: 저장소 맨 위에서 python3 -m http.server 8772 를 띄우고  node tools/shots/loading_shots.js [도시,도시...]
   찍는 동안만 index.html 사본(t_shot.html)에 카메라 고리를 넣었다가 지운다. 글자·로고는 숨긴다.
   PC·가로 화면용: WIDE=1 node tools/shots/loading_shots.js → 1280×720 화면(배율 1.25)으로 찍어 img/cities/<id>_ldw.jpg(1600×900)로 저장(2026-12-09 사용자 선택: PC 로딩 사진이 세로 사진을 늘려 너무 당겨 보임).
   도시를 고치면(건물·지형이 바뀌면) 다시 돌린다. 시각(hour)과 카메라는 아래 SHOT에서 도시마다 정한다 */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');const {execFileSync}=require('child_process');
const WIDE=!!process.env.WIDE;const ROOT=path.join(__dirname,'..','..'),BASE=process.env.BASE||'http://localhost:8772/';
// hour: 찍을 현지 시각(밝기). cam: [경도,위도,높이] 카메라 자리, look: [경도,위도,높이] 바라볼 곳. 없으면 첫 화면 카메라 그대로
const SHOT={manhattan:{hour:19},paris:{hour:18},seoul:{hour:19},patagonia:{hour:14},vik:{hour:12},lofoten:{hour:14},
  bangkok:{hour:20},
  // 이 도구로 찍지 않는 도시(2026-12-09): kathmandu·honolulu·geneva·fiji의 _ld/_ldw는 실제 사진(img/cities/CREDITS.md), jamsil은 tools/shots/jamsil_air_shots.js(가로는 VW=1280 VH=720)
  valley:{hour:17,drive:1,face:[-110.1000,36.9860]}};   // 밸리: 첫 화면 자리는 빈 사막이고 바위산 그림은 달릴 때만 그려져서, 출발한 뒤 차 뒤 카메라(US-163에서 바위산 쪽)로 찍는다
(async()=>{
  let s=fs.readFileSync(path.join(ROOT,'index.html'),'utf8');
  const o="camera.lookAt(TITLE_C[0],10,TITLE_C[1]);";if(!s.includes(o))throw new Error('제목 카메라 줄을 못 찾음');
  s=s.replace(o,o+"if(window.__SHOT){const S=window.__SHOT,a=LL(S.cam[0],S.cam[1]),b=LL(S.look[0],S.look[1]);camera.position.set(a[0],S.cam[2],a[1]);camera.lookAt(b[0],S.look[2],b[1])}");
  const pm=s.match(/^const player=.*$/m);if(!pm)throw new Error('player 줄을 못 찾음');
  s=s.replace(pm[0],pm[0]+"window.__PL=player;window.__LL=LL;");
  const tmp=path.join(ROOT,'t_shot.html');fs.writeFileSync(tmp,s);
  const b=await chromium.launch();
  try{for(const id of (process.argv[2]||Object.keys(SHOT).join(',')).split(',')){const S=SHOT[id]||{hour:19};
    const c=await b.newContext({viewport:WIDE?{width:1280,height:720}:{width:390,height:844},deviceScaleFactor:WIDE?1.25:2});
    await c.addInitScript(()=>localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'shot',name:'ClaudeTest'})));await c.route(/script\.google/,r=>r.abort());
    const p=await c.newPage();await p.goto(`${BASE}t_shot.html?city=${id}&hour=${S.hour}&wx=clear`);await p.waitForFunction(()=>window.__cityReady,null,{timeout:120000});
    await p.addStyleTag({content:'#title,#splash,#cityIntro,.arcTop,#ver,#idPanel{display:none!important}'});
    if(S.cam)await p.evaluate(S=>window.__SHOT=S,S);
    if(S.drive){await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());if(S.face)await p.evaluate(f=>{const P=window.__PL,b=window.__LL(f[0],f[1]);P.h=Math.atan2(b[0]-P.x,b[1]-P.z);P.vx=P.vz=0},S.face);await p.waitForTimeout(2500);await p.addStyleTag({content:'body *{visibility:hidden!important}body>canvas{visibility:visible!important}'})}   // face: 차 머리를 그쪽으로(카메라가 차 뒤에서 따라 봄)
    await p.waitForTimeout(6000);const png=path.join(ROOT,`t_shot_${id}.png`);await p.screenshot({path:png});await c.close();
    const out=path.join(ROOT,'img','cities',`${id}_ld${WIDE?'w':''}.jpg`);
    execFileSync('python3',['-c',`from PIL import Image;Image.open('${png}').convert('RGB').resize(${WIDE?'(1600,900)':'(720,1560)'},Image.LANCZOS).save('${out}',quality=70,optimize=True)`]);
    fs.unlinkSync(png);console.log(id,Math.round(fs.statSync(out).size/1024)+'KB')}}
  finally{fs.unlinkSync(tmp);await b.close()}
})();
