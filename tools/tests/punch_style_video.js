// 복싱 주먹 후보를 차례로(A→B→C→D) 30fps 프레임으로 찍는다(2026-12-13 기술1): node tools/tests/punch_style_video.js <출력 폴더> <후보 JSON 배열> [주소]
// 후보마다 잽·스트레이트·훅을 실제 길이(dur)대로. 프레임 f00000.png..., 맞는 순간(초)·후보 시작(초)은 out.json에. 소리·글자는 ffmpeg로 따로 합친다
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,CJ,BASE='http://127.0.0.1:8802/']=process.argv;const C=JSON.parse(CJ);const FPS=30;
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(ch=>{try{localStorage.setItem('ca-player',JSON.stringify({char:ch,pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}},process.env.CH||'kay');
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=14&wx=clear&kay=1`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(()=>{window.__kf={ph:0,sp:0};window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9;document.querySelectorAll('#hud,#touch,#b-ab,#b-foot,#toast').forEach(e=>e&&(e.style.visibility='hidden'))});
 const yaw=+(process.env.YAW||1.75),PKS=(process.env.PKS||'0,1,2').split(',').map(Number);let n=0;const hits=[],starts=[];
 const shot=async(u,pk,st)=>{await p.evaluate(([st,u,pk,yaw,fc])=>{window.__pf={u,c:{s:__PU.list[pk]},st};__walker.h=window.__h0+fc;__walker.camYaw=window.__h0+yaw},[st,u,pk,st.yaw??yaw,st.face||0]);
  await p.waitForTimeout(n===0?1500:70);await p.screenshot({path:`${OUT}/f${String(n++).padStart(5,'0')}.png`,clip:{x:60,y:330,width:270,height:400}})};
 for(const st of C){starts.push(n/FPS);for(let k=0;k<8;k++)await shot(0,1,st);
  for(const pk of PKS){const N=Math.round(st.dur*FPS);hits.push((n+st.s1*N)/FPS);for(let f=0;f<=N;f++)await shot(f/N,pk,st);for(let k=0;k<4;k++)await shot(1,pk,st)}
  for(let k=0;k<6;k++)await shot(1,1,st)}
 fs.writeFileSync(`${OUT}/out.json`,JSON.stringify({hits,starts,end:n/FPS}));console.log(JSON.stringify({errs,frames:n}));await b.close()})();
