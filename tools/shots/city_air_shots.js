/* 도시 상공·거리 사진 찍기(jamsil_air_shots.js를 도시 고를 수 있게, 2026-12-14 단셀10 롱폼 오프닝). CITY=manhattan VW=540 VH=960 DSF=2 node tools/shots/city_air_shots.js <저장폴더> <JSON [{name,hour,cam:[경도,위도,높이],look:[...],fn,ff}]>. 서버 8765 */
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const ROOT=process.cwd(),OUT=process.argv[2],LIST=JSON.parse(process.argv[3]);
(async()=>{let s=fs.readFileSync(path.join(ROOT,'index.html'),'utf8');const o="camera.lookAt(TITLE_C[0],10,TITLE_C[1]);";
 s=s.replace(o,o+"if(window.__SHOT){const S=window.__SHOT,a=LL(S.cam[0],S.cam[1]),b=LL(S.look[0],S.look[1]);camera.position.set(a[0],S.cam[2],a[1]);camera.lookAt(b[0],S.look[2],b[1]);if(scene.fog&&S.ff){scene.fog.near=S.fn;scene.fog.far=S.ff}}");
 const tmp=path.join(ROOT,'t_shot.html');fs.writeFileSync(tmp,s);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 try{for(const S of LIST){const c=await b.newContext({viewport:{width:+(process.env.VW||390),height:+(process.env.VH||844)},deviceScaleFactor:+(process.env.DSF||2)});
  await c.addInitScript(()=>localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'shot',name:'ClaudeTest'})));await c.route(/script\.google|open-meteo|fonts\./,r=>r.abort());
  const p=await c.newPage();await p.goto(`http://127.0.0.1:8765/t_shot.html?city=${process.env.CITY||"jamsil"}&hour=${S.hour}&wx=clear`);await p.waitForFunction(()=>window.__cityReady,null,{timeout:120000});
  await p.addStyleTag({content:'#title,#splash,#cityIntro,.arcTop,#ver,#idPanel{display:none!important}'});await p.evaluate(S=>window.__SHOT=S,S);
  await p.waitForFunction(()=>{const e=document.querySelector("canvas");return true},null);await p.waitForTimeout(+(process.env.WAIT||20000));await p.screenshot({path:`${OUT}/${S.name}.png`});await c.close();console.log(S.name)}}
 finally{fs.unlinkSync(tmp);await b.close()}})();
