const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const mode of ['pc','phone']){
 const ctx=await b.newContext(mode==='pc'?{viewport:{width:1000,height:580},deviceScaleFactor:2}:{viewport:{width:780,height:390},deviceScaleFactor:2,hasTouch:true,isMobile:true});
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/\/nd\/$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('function updatePickups(dt){','window.__TF=()=>({player,mission,toggleFoot,newMission,startMission,set stars(v){stars=v;escapeT=0},finishMission,get act(){return act}});function updatePickups(dt){');r.fulfill({response:res,body:t})});
 await p.goto('http://127.0.0.1:8770/nd/');await p.waitForTimeout(6000);await p.screenshot({path:`en_${mode}_title.png`});
 if(mode==='pc'){await p.click('#start');await p.waitForTimeout(1200);await p.screenshot({path:'en_pc_1.png'});
  const texts=[];const grab=async l=>texts.push(l+': '+(await p.evaluate(()=>[document.querySelector('#mtag').textContent,document.querySelector('#mtext').textContent,document.querySelector('#mdist').textContent,document.querySelector('#toast').innerText.replace(/\n/g,' / '),document.querySelector('#heatlbl').textContent,document.querySelector('#gear').textContent].join(' | '))));
  for(const t of ['delivery','walk','race','escape']){await p.evaluate(t=>{const T=__TF();T.mission.type=t;T.mission.phase='start';T.player.x=T.mission.x;T.player.z=T.mission.z;T.player.vx=T.player.vz=0},t);await p.waitForTimeout(900);await grab(t)}
  await p.screenshot({path:'en_pc_2.png'});
  await p.evaluate(()=>{const T=__TF();T.stars=0});await p.waitForTimeout(700);await grab('after escape');
  await p.keyboard.press('KeyF');await p.waitForTimeout(700);await grab('on foot');await p.screenshot({path:'en_pc_3.png'});await p.keyboard.press('KeyP');await p.waitForTimeout(300);await p.screenshot({path:'en_pc_4.png'});
  console.log(texts.join('\n'))}
 else{await p.tap('#start');await p.waitForTimeout(1500);await p.screenshot({path:'en_phone_1.png'})}
 const han=await p.evaluate(()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(/[가-힣]/.test(n.textContent)&&n.parentElement.tagName!=='SCRIPT'&&n.parentElement.tagName!=='STYLE')out.push(n.textContent.trim().slice(0,40))}return out});
 console.log(mode,'korean left in page:',han,'errs',errs);await ctx.close()}
await b.close()})();
