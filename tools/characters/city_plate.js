// 장면 사진용 게임 도시 배경 찍기(2026-12-12 "단체3"). tools/shots/loading_shots.js와 같은 방법으로 index.html 사본에 카메라 고리를 넣어
// 도시 안 원하는 자리(땅 높이)에서 1080×1350으로 찍는다. 인물은 scene_photo.js가 stage:'plate'로 그 위에 얹는다.
// 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/city_plate.js <저장.png> <도시> <시각> <경도,위도,높이> <경도,위도,높이(바라볼 곳)> [fov]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,OUT,CITY,HOUR,CAM,LOOK,FOV]=process.argv,PORT=process.env.PORT||8802,ROOT=path.join(__dirname,'..','..');
(async()=>{let s=fs.readFileSync(path.join(ROOT,'index.html'),'utf8');const o="camera.lookAt(TITLE_C[0],10,TITLE_C[1]);";if(!s.includes(o))throw new Error('제목 카메라 줄을 못 찾음');
 s=s.replace(o,o+"if(window.__SHOT){const S=window.__SHOT,a=LL(S.cam[0],S.cam[1]),b=LL(S.look[0],S.look[1]);camera.position.set(a[0],S.cam[2],a[1]);camera.lookAt(b[0],S.look[2],b[1]);if(S.fov){camera.fov=S.fov;camera.updateProjectionMatrix()}}");
 const tmp=path.join(ROOT,'t_plate.html');fs.writeFileSync(tmp,s);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{const c=await b.newContext({viewport:{width:540,height:675},deviceScaleFactor:2});
  await c.addInitScript(()=>localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'shot',name:'ClaudeTest'})));await c.route(/script\.google/,r=>r.abort());
  const p=await c.newPage();await p.goto(`http://127.0.0.1:${PORT}/t_plate.html?city=${CITY}&hour=${HOUR}&wx=clear`);await p.waitForFunction(()=>window.__cityReady,null,{timeout:180000});
  await p.addStyleTag({content:'body>*:not(canvas){display:none!important}'});
  await p.evaluate(S=>window.__SHOT=S,{cam:CAM.split(',').map(Number),look:LOOK.split(',').map(Number),fov:FOV?+FOV:0});
  await p.waitForTimeout(7000);await p.screenshot({path:OUT});console.log('saved',OUT)}
 finally{fs.unlinkSync(tmp);await b.close()}})();
