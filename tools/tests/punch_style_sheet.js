// 복싱 주먹 자세 후보(PUNCH.st)를 단계별로 멈춰 찍는다(2026-12-13 기술1): node tools/tests/punch_style_sheet.js <출력 폴더> <후보 JSON 배열> [주소]
// 후보마다 window.__pf={u,c,st}. 줄 = 후보, 칸 = 단계(가드·감기·맞는 순간·거두기). 기술 종류는 PK(0 잽·1 스트레이트·2 훅·3 어퍼컷, 기본 1), 보는 각도 YAW(라디안, 기본 2.0)
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,CJ,BASE='http://127.0.0.1:8802/']=process.argv;const C=JSON.parse(CJ);
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(ch=>{try{localStorage.setItem('ca-player',JSON.stringify({char:ch,pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}},process.env.CH||'kay');
 await p.goto(`${BASE}?city=${process.env.CITY||'manhattan'}&hour=14&wx=clear&kay=1`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(MV=>{window.__kf={ph:0,sp:0};window.__h0=__walker.h;const m=MV;__walker.x+=Math.sin(__walker.h)*m;__walker.z+=Math.cos(__walker.h)*m;document.querySelectorAll('#hud,#touch,#b-ab,#b-foot,#toast').forEach(e=>e&&(e.style.visibility='hidden'))},+(process.env.MV||9));
 const pk=+(process.env.PK??1),yaw=+(process.env.YAW||2.0);
 for(let c=0;c<C.length;c++){const it=C[c],st=it.st||it,ent=it.s,us=it.us||[st.a,st.s0-.02,st.s1+.03,(st.h+st.r)/2];   // 줄마다 {st,s(기술 값),us(찍을 u들)}도 됨
  for(let i=0;i<us.length;i++){
  await p.evaluate(([st,u,pk,yaw,ent,FACE])=>{window.__pf={u,c:{s:ent||__PU.list[pk]},st};__walker.h=window.__h0+FACE;__walker.camYaw=window.__h0+yaw},[st,us[i],pk,yaw,ent,+(process.env.FACE||0)]);
  await p.waitForTimeout(c===0&&i===0?1500:400);await p.screenshot({path:`${OUT}/c${c}_${i}.png`,clip:{x:+(process.env.CX||60),y:+(process.env.CY||330),width:+(process.env.CW||270),height:+(process.env.CH2||400)}})}}
 console.log(JSON.stringify({errs}));await b.close()})();
