// 운전석 케이 확인(2026-12-06 어려운 일 6): node tools/tests/kay_drive_shot.js <출력 접두어> [주소] [kay 1|0] [hour] [city] [추가 쿼리]
// 휴대폰 세로(390×844)로 출발해 직진·좌회전 중 운전 화면을 찍고 4초 프레임 수·그리기 횟수를 잰다(그래픽 카드 없는 곳에서는 kay=1과 0 비교용)
const {chromium}=require('playwright');
const [,,OUT,BASE='http://127.0.0.1:8802/',KAY='1',HOUR='14',CITY='seoul',EX='']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=${CITY}&hour=${HOUR}&wx=clear&kay=${KAY}${EX}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:120000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 if(KAY==='1')await p.waitForFunction(()=>{const m=window.__player&&__player.parts.models;return m&&m[0]&&m[0].KD},null,{timeout:30000}).catch(()=>errs.push('운전석 케이가 안 끼워짐'));
 await p.waitForTimeout(800);await p.screenshot({path:`${OUT}_0_stop.png`});
 if(process.env.CLOSE){   // 가까이 찍기: 차 기준 자리에 따로 둔 카메라로 그린다(앞 비스듬·옆·뒤 비스듬·위)
  await p.evaluate(()=>{const o=__R.render.bind(__R);__R.render=(s,c)=>o(s,window.__cam||c);window.__setCam=(a,b)=>{if(!a){window.__cam=null;return}const T=THREE,c=window.__cam||(window.__cam=new T.PerspectiveCamera(34,390/844,.05,3000));
    const m=__player.mesh;m.updateWorldMatrix(true,true);c.position.copy(m.localToWorld(new T.Vector3(...a)));c.lookAt(m.localToWorld(new T.Vector3(...b)));c.updateMatrixWorld()}});
  const V={front:[[2.2,1.9,2.6],[.42,1.15,-.3]],side:[[3.6,1.3,-.2],[.42,1.1,-.2]],rear:[[1.9,2.0,-3.0],[.42,1.15,-.2]],top:[[.9,3.4,-1.6],[.42,1.0,-.2]],low:[[2.6,.35,1.6],[.42,.5,.2]],under:[[.42,-1.2,.3],[.42,.6,.1]]};
  for(const st of ['','A']){if(st)await p.keyboard.down('KeyA');for(const k in V){await p.evaluate(v=>window.__setCam(v[0],v[1]),V[k]);await p.waitForTimeout(250);await p.screenshot({path:`${OUT}_c_${k}${st}.png`,clip:{x:0,y:200,width:390,height:440}})}if(st)await p.keyboard.up('KeyA')}
  await p.evaluate(()=>window.__setCam(null))}
 await p.keyboard.down('KeyW');await p.waitForTimeout(1800);await p.screenshot({path:`${OUT}_1_go.png`});
 await p.keyboard.down('KeyA');await p.waitForTimeout(500);await p.screenshot({path:`${OUT}_2_left.png`});await p.keyboard.up('KeyA');
 await p.evaluate(()=>{window.__fn=0;const f=()=>{window.__fn++;window.__fr=requestAnimationFrame(f)};f()});await p.waitForTimeout(4000);
 const info=await p.evaluate(()=>({fps:window.__fn/4,tris:__R.info.render.triangles,calls:__R.info.render.calls,geo:__R.info.memory.geometries,tex:__R.info.memory.textures}));await p.keyboard.up('KeyW');
 console.log(JSON.stringify({kay:KAY,hour:HOUR,ex:EX,...info,errs}));await b.close()})();
