// 실제 주소에서 파리 명소를 카메라 고정으로 찍는다(시작 화면 CHOOSE PLAYER → 정보 입력 → 도시 고르기 → GO를 넘김).
// 사용: node tools/tests/paris_live_shots.js <저장폴더> [주소]
const {chromium}=require('playwright');const fs=require('fs');
const OUT=process.argv[2]||'.',BASE=process.argv[3]||'https://cityarcade21.github.io/';
const SHOTS=[['printemps',[528,14,-1035],[533,30,-1095]],['odeon',[1365,14,1515],[1336,8,1605]],['halles',[2030,45,345],[1955,8,235]]];
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844}});const errs=[],js=[];p.on('pageerror',e=>errs.push(e.message));
p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url());if(/extras\.js/.test(r.url()))js.push(r.url().replace(/^.*cities\//,''))});
await p.route(u=>{const s=u.toString();return s.startsWith(BASE)&&new URL(s).pathname==new URL(BASE).pathname},async rt=>{const r=await rt.fetch();let t=await r.text();
 t=t.split('window.__sky.position.copy(camera.position);').join('if(window.__camOv)window.__camOv(camera);window.__sky.position.copy(camera.position);');rt.fulfill({response:r,body:t})});
await p.goto(BASE+'?city=paris&wx=clear&v='+Date.now(),{timeout:90000});await p.waitForTimeout(8000);
const ver=await p.textContent('#ver').catch(()=>'?');
await p.click('#tapStart');await p.waitForTimeout(1500);if(await p.isVisible('#chGo'))await p.click('#chGo');await p.waitForTimeout(1000);
if(await p.isVisible('#idName')){await p.fill('#idName','ClaudeTest');await p.click('text=30s');await p.click('#idGo');await p.waitForTimeout(1500)}
await p.click('#start');await p.waitForTimeout(12000);
for(const [n,pos,look] of SHOTS){await p.evaluate(([a,l])=>{const P=window.__player;if(P){P.x=a[0]+(a[0]-l[0])*.5;P.z=a[2]+(a[2]-l[2])*.5;P.speed=0}window.__camOv=c=>{c.position.set(...a);c.lookAt(...l)}},[pos,look]);await p.waitForTimeout(9000);await p.screenshot({path:OUT+'/'+n+'.png'})}
console.log('ver',ver,'| extras',js.join(','),'| errs',errs.slice(0,8));await b.close()})();
