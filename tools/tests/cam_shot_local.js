// 자유 카메라로 장면 찍기: node tools/tests/cam_shot.js '?city=seoul&hour=22&at=경도,위도' '[["이름",[카메라x,y,z],[보는곳x,y,z]]]' 저장앞글자 [기본주소]
// (2026-12-04) 게임 렌더러(window.__R)를 쓰고 모든 물체를 보이게 한 뒤 찍는다. 차에서 멀면 건물이 숨겨지므로 at=을 찍을 곳 가까이 둔다. Driver ID 창은 건너뛰고 통계 전송은 막는다
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const [q,shots]=[process.argv[2],JSON.parse(process.argv[3])];
const p=await b.newPage({viewport:{width:900,height:600}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(m.type()==='error')e.push(m.text())});
await p.route(/cityarcade21.github.io/,async r=>{const u=new URL(r.request().url());let f=decodeURIComponent(u.pathname).replace(/^\//,'')||'index.html';if(f.endsWith('/'))f+='index.html';const fp=process.cwd()+'/'+f;if(require('fs').existsSync(fp))return r.fulfill({path:fp});return r.continue()});await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto((process.argv[5]||'http://127.0.0.1:8765/')+q);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(6000);
const info=await p.evaluate(()=>({lm10:window.__lm10,lm11:window.__lm11,villa:window.__villa,parks:(window.__parks||[]).map(o=>o.name+':'+o.trees+(o.big?'B':'')).join(' '),media:(window.__media||[]).length,exits:(window.__exits||[]).length,gn:window.__gnScreens,can:window.__gnCanopy}));
for(const [tag,c,l] of shots){const d=await p.evaluate(([c,l])=>{const T=window.THREE;const r=window.__R||window.__r||(window.__r=new T.WebGLRenderer({preserveDrawingBuffer:true}));if(!window.__R)r.setSize(900,600);   // 게임 렌더러로 찍는다(올린 뒤 JS 사본을 버리므로 새 렌더러로는 합친 물체가 안 보임). 차 뒤쪽도 보이게 숨김을 푼다
 const cam=new T.PerspectiveCamera(60,1.5,.1,1500);cam.position.set(...c);cam.lookAt(...l);r.render(window.__scene,cam);return r.domElement.toDataURL()},[c,l]);
 require('fs').writeFileSync(process.argv[4]+tag+'.png',Buffer.from(d.split(',')[1],'base64'))}
await p.screenshot({path:process.argv[4]+'game.png'});
console.log(JSON.stringify(info),e.slice(0,5));await b.close()})();
