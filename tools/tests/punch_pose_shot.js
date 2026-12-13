// 펀치 자세 점검 사진(2026-12-13 기술1): node tools/tests/punch_pose_shot.js <출력.png> [주소]
// 줄 = 보는 쪽(정면·비스듬·옆), 칸 = 가드·잽·스트레이트·훅·어퍼컷(맞는 순간)·위빙 바닥. 지금 index.html의 PUNCH 값 그대로
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
const [,,OUT,BASE='http://127.0.0.1:8802/']=process.argv;const TMP=OUT+'_f';
(async()=>{fs.mkdirSync(TMP,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(ch=>{try{localStorage.setItem('ca-player',JSON.stringify({char:ch,pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}},process.env.CH||'kay');
 await p.goto(`${BASE}?city=manhattan&hour=14&wx=clear&kay=1`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(()=>{window.__kf={ph:0,sp:0};window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9;document.querySelectorAll('#hud,#touch,#b-ab,#b-foot,#toast').forEach(e=>e&&(e.style.visibility='hidden'))});
 const views=[[0,0],[0,.75],[0,1.57]],cols=[[1,.2],[0,.45],[1,.45],[2,.45],[3,.45],[4,.46]];let k=0;
 for(const [fc,yw] of views)for(const [pk,u] of cols){await p.evaluate(([fc,yw,pk,u])=>{const st=__PU.st;window.__pf={u,c:{s:__PU.list[pk]},st};__walker.h=window.__h0+fc;__walker.camYaw=window.__h0+fc+Math.PI+yw},[fc,yw,pk,u]);
  await p.waitForTimeout(k===0?1500:350);await p.screenshot({path:`${TMP}/${String(k++).padStart(2,'0')}.png`,clip:{x:105,y:340,width:180,height:390}})}
 await b.close();execSync(`python3 -c "
from PIL import Image
import glob
fs=sorted(glob.glob('${TMP}/*.png'));W,H=180,390;im=Image.new('RGB',(W*6,H*3))
for i,f in enumerate(fs):im.paste(Image.open(f).resize((W,H)),((i%6)*W,(i//6)*H))
im.save('${OUT}')"`);console.log(JSON.stringify({errs}))})();
