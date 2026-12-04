// 사용: 로컬 서버(8802) 띄우고 node tools/patagonia/reel_capture.js [장면이름]. 게임 시계(performance.now·requestAnimationFrame)를 직접 넘겨 30fps로 찍음
// 엘 찰텐 릴스: 게임 시계를 직접 넘기며 30fps 장면 찍기(실제 주행). 출력 rv/<장면>/0000.jpg
const {chromium}=require('playwright');const fs=require('fs');
const BASE='http://127.0.0.1:8802/?city=patagonia&';const FPS=30;
const INIT=`(()=>{const rn=performance.now.bind(performance),rr=window.requestAnimationFrame.bind(window);let man=false,vn=0,q=[];
 performance.now=()=>man?vn:rn();window.requestAnimationFrame=cb=>{if(!man)return rr(cb);q.push(cb);return q.length};
 window.__manualOn=()=>{vn=rn();man=true};window.__step=ms=>{vn+=ms;const a=q;q=[];for(const f of a)try{f(vn)}catch(e){console.error(e)}}})();`;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const only=process.argv[2];
async function scene(name,q,opt){if(only&&only!==name)return;const dir='rv/'+name;fs.mkdirSync(dir,{recursive:true});
  const ctx=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});await ctx.addInitScript(INIT);
  const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',name,e.message));await p.route(/open-meteo|fonts\./,r=>r.abort());
  await p.goto(BASE+q);await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(2500);
  let css='#toast,#touch{display:none!important}'+(opt.hud?'':'#hud{display:none!important}');
  if(opt.title){css+='#title,#splash,#loading{opacity:0!important}'}else{await p.evaluate(()=>document.getElementById('start').click());await p.waitForFunction(()=>window.CITY_X&&CITY_X.me,null,{timeout:30000});await p.waitForTimeout(2500)}
  await p.addStyleTag({content:css});
  await p.evaluate(()=>{window.__hideBeam=()=>window.__scene.traverse(o=>{const m=o.material;if(o.isMesh&&m&&m.blending===2&&o.geometry&&o.geometry.type==='CylinderGeometry')o.visible=false});__hideBeam()});
  if(opt.setup)await p.evaluate(opt.setup);
  await p.evaluate(()=>window.__manualOn());
  for(const k of opt.keys||[])await p.keyboard.down(k);
  for(let i=0;i<(opt.warm||20);i++)await p.evaluate(ms=>__step(ms),1000/FPS);   // 몇 장면 미리 돌리기
  const N=Math.round(opt.sec*FPS);
  for(let i=0;i<N;i++){if(opt.each)await p.evaluate(opt.each,i);await p.evaluate(()=>__hideBeam());await p.evaluate(ms=>__step(ms),(opt.speed||1)*1000/FPS);
    await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
  console.log(name,N,'frames');await ctx.close()}
// 1) 바람: 국도, 돌풍(바람 판 보이게)
await scene('wind','hour=16&wx=clear&wind=55,250,85&at=-72.8520,-49.3470',{hud:false,keys:['KeyW'],sec:3.2,warm:45});
// 2) 자갈길 먼지
await scene('ripio','hour=15&wx=clear&wind=30,250,45&at=-72.8945,-49.3150',{keys:['KeyW'],sec:2.8,warm:30});
// 3) 과나코가 바로 앞을 건넘(차는 일정한 속도로)
await scene('guanaco','hour=10&wx=clear&at=-72.8520,-49.3470',{sec:3.2,warm:5,
  setup:()=>{const P=CITY_X.me;window.__h0=P.h},
  each:i=>{const P=CITY_X.me,G=window.__guanacos,v=Math.max(4,11-i*.09);P.h=window.__h0;P.vx=Math.sin(P.h)*v;P.vz=Math.cos(P.h)*v;
    if(i===0){const fx=Math.sin(P.h),fz=Math.cos(P.h),rx=-fz,rz=fx;
    [[34,-9],[38,-12],[31,-14],[41,-16]].forEach(([f,r],k)=>{const q=G[k];q.x=P.x+fx*f+rx*r;q.z=P.z+fz*f+rz*r;q.h=Math.atan2(rx,rz);q.st='cross';q.t=30;q.sp=4.2+k*.3})}}});
// 4) 노을 마을: San Martín 길에서 피츠로이(서북서) 쪽을 보며 천천히
await scene('village','hour=21.7&wx=clear&at=-72.8880,-49.3270',{sec:3.0,warm:10,
  each:i=>{const P=CITY_X.me;P.h=-2.2+i*.0015;const v=5;P.vx=Math.sin(P.h)*v;P.vz=Math.cos(P.h)*v}});
// 5) 별밤: 남쪽을 보고 천천히
await scene('stars','hour=23.6&wx=clear',{sec:3.6,warm:10,setup:()=>{const m=CITY_X.me;m.h=0.12;m.vx=m.vz=0},
  each:i=>{const m=CITY_X.me;m.h=0.12;const s=1.2;m.vx=Math.sin(m.h)*s;m.vz=Math.cos(m.h)*s}});
await b.close()})();
