// 엘 찰텐 릴스 장면 찍기(2026-12-04). 로컬 서버(8802)를 띄우고 node tools/patagonia/reel_scenes.js → reel/s1~s5.png(1080×1920). 자막은 reel_captions.py
// 엘 찰텐 릴스 장면 찍기: 540×960 × 2 = 1080×1920. 화면 글자(HUD)는 장면마다 숨기거나 남긴다
const {chromium}=require('playwright');
const B='http://127.0.0.1:8802/?city=patagonia&';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
let CTX=null;const open=async(q,hideHud)=>{if(CTX)await CTX.close();CTX=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});const p=await CTX.newPage();
  await p.route(/open-meteo/,r=>r.abort());await p.goto(B+q);await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);
  return p};
const play=async(p,hide)=>{await p.evaluate(()=>document.getElementById('start').click());await p.waitForFunction(()=>window.CITY_X&&window.CITY_X.me,null,{timeout:30000});await p.waitForTimeout(1500);
  await p.addStyleTag({content:'#toast{display:none!important}'+'#touch{display:none!important}'+(hide?'#hud{display:none!important}':'')})};
// 1) 노을 마을과 피츠로이(시작 화면 카메라, 글자 숨김)
{const p=await open('hour=21.7&wx=clear');await p.addStyleTag({content:'#title,#splash,#loading{opacity:0!important}'});await p.waitForTimeout(19000);await p.screenshot({path:'reel/s1.png'})}
// 2) 국도 돌풍(바람 판 보이게)
{const p=await open('hour=16&wx=clear&wind=55,250,85&at=-72.8650,-49.3420');await play(p,false);await p.keyboard.down('KeyW');await p.waitForTimeout(5000);await p.screenshot({path:'reel/s2.png'});await p.keyboard.up('KeyW')}
// 3) 자갈길 먼지
{const p=await open('hour=15&wx=clear&wind=30,250,45&at=-72.8945,-49.3150');await play(p,true);await p.keyboard.down('KeyW');await p.waitForTimeout(3500);await p.screenshot({path:'reel/s3.png'});await p.keyboard.up('KeyW')}
// 4) 과나코
{const p=await open('hour=10&wx=clear');await play(p,true);await p.waitForFunction(()=>window.__guanacos&&window.__guanacos.length>4&&window.CITY_X.me,null,{timeout:30000});
  await p.evaluate(()=>{const G=window.__guanacos,m=CITY_X.me,X0=-863,Z0=246;
   [[0,0,'graze',0],[3,-2,'walk',1.2],[-4,-5,'graze',2],[6,-7,'graze',4]].forEach(([dx,dz,st,h],k)=>{const q=G[k];q.x=X0+dx;q.z=Z0+dz;q.st=st;q.t=99;q.sp=st==='walk'?.9:0;q.h=h});
   m.x=X0+2;m.z=Z0+15;m.h=Math.PI;m.vx=m.vz=0});
  for(let k=0;k<12;k++){await p.evaluate(()=>{const m=CITY_X.me;m.vx=m.vz=0;m.h=Math.PI});await p.waitForTimeout(200)}console.log(await p.evaluate(()=>{const G=window.__guanacos,m=CITY_X.me;return G.map(q=>Math.hypot(q.x-m.x,q.z-m.z)|0).sort((a,b)=>a-b).slice(0,4)}));await p.screenshot({path:'reel/s4.png'})}
// 5) 별밤 남쪽
{const p=await open('hour=23.6&wx=clear');await play(p,true);for(let i=0;i<30;i++){await p.evaluate(()=>{const m=CITY_X.me;m.h=0.12;m.vx=m.vz=0});await p.waitForTimeout(200)}await p.screenshot({path:'reel/s5.png'})}
await b.close();console.log('ok')})();
