// 케이 밝기 후보를 한 장에 나란히(2026-12-07 어려운 일 7): node tools/tests/kay_light_sheet.js <저장.png> [주소] [city] [hour] [wx] '[후보 JSON]'
// 후보: {e:자체 발광(0~1, 지금 .204), c:바탕색 배율(1 그대로), label}. 걷는 케이 재질(운전석과 공유)을 그 자리에서 바꿔 찍는다
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const [,,OUT,BASE='http://127.0.0.1:8802/',CITY='patagonia',HOUR='13.7',WX='cloudy',CJ='[{}]']=process.argv;const C=JSON.parse(CJ);
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'kls-'));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=${CITY}&hour=${HOUR}&wx=${WX}&kay=1`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:120000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(1500);
 await p.keyboard.down('KeyW');await p.waitForTimeout(1500);await p.keyboard.up('KeyW');await p.waitForTimeout(700);
 await p.evaluate(()=>{const d=document.createElement('div');d.id='klsL';d.style.cssText='position:fixed;left:101px;top:386px;z-index:99999;font:700 15px/1 monospace;color:#fff;background:#000a;padding:4px 6px;border-radius:4px';document.body.appendChild(d)});
 for(let c=0;c<C.length;c++){await p.evaluate(([o,c])=>{const ms=new Set();__walker.P.K.root.traverse(n=>{if(n.material)ms.add(n.material)});
   for(const m of ms){if(!m.userData.c0)m.userData.c0=m.color.clone();m.emissive.setScalar(o.e===undefined?.204:o.e);m.emissiveIntensity=1;m.color.copy(m.userData.c0).multiplyScalar(o.c||1)}
   document.getElementById('klsL').textContent=(c+1)+(o.label?' '+o.label:'')},[C[c],c]);
  await p.waitForTimeout(400);await p.screenshot({path:path.join(tmp,c+'.png'),clip:{x:95,y:380,width:200,height:340}})}
 await b.close();const args=['-loglevel','error','-y'];for(let c=0;c<C.length;c++)args.push('-i',path.join(tmp,c+'.png'));
 const n=C.length,lay=['0_0','w0_0','0_h0','w0_h0'].slice(0,n).join('|');if(n>1)args.push('-filter_complex',`xstack=inputs=${n}:layout=${lay}`);args.push(OUT);execFileSync('ffmpeg',args);
 fs.rmSync(tmp,{recursive:true,force:true});console.log(JSON.stringify({saved:OUT,errs}))})();
