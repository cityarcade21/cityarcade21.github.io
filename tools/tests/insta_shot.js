// 인스타 세로 사진(1080×1350) 여러 장 찍기(2026-12-10 잠실9): node tools/tests/insta_shot.js 설정.json  — 설정: [{q:'?city=..&hour=..&at=경도,위도', dir:'저장폴더', fog:[250,1400](사진에서만 회색 안개를 멀리 밀고 숨은 건물을 다시 보임), s:[[이름,[카메라xyz],[보는곳xyz],화각]]}]. 실제 주소를 연다. 첫 페이지가 밤처럼 어둡게 나올 때가 있어 맨 앞에 버릴 장 하나를 둔다
const {chromium}=require('playwright');const fs=require('fs');
const G=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const g of G){const p=await b.newPage({viewport:{width:1080,height:1350}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.github.io/'+g.q);await p.waitForTimeout(6000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(9000);
if(g.fog)await p.evaluate(f=>{window.__FOGN=f[0];window.__FOGF=f[1]},g.fog);const info=await p.evaluate(()=>JSON.stringify({fogc:window.__scene.fog.color.getHexString(),bg:window.__scene.background&&window.__scene.background.getHexString(),far:window.__scene.fog.far,h:window.__lm7&&window.__lm7.hotelLake,d:window.__lm7&&window.__lm7.duck}));console.log(g.q,info,e.slice(0,2));
for(const [tag,c,l,fov] of g.s){const d=await p.evaluate(([c,l,fov])=>{const T=window.THREE,r=window.__R;r.setRenderTarget(null);r.setScissorTest(false);r.setSize(1080,1350);r.setViewport(0,0,1080,1350);r.autoClear=true;r.setClearColor(window.__scene.background||0x888888,1);const cam=new T.PerspectiveCamera(fov||55,1080/1350,.1,3000);cam.position.set(...c);cam.lookAt(...l);cam.updateMatrixWorld();if(window.__FOGF){window.__scene.fog.near=window.__FOGN;window.__scene.fog.far=window.__FOGF;if(typeof cullFar==="function")cullFar(cam)}r.render(window.__scene,cam);return r.domElement.toDataURL('image/png')},[c,l,fov]);
 fs.writeFileSync((g.dir||'insta')+'/'+tag+'.png',Buffer.from(d.split(',')[1],'base64'))}
await p.close()}await b.close()})();
