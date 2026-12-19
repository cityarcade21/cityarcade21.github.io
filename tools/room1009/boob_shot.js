// (페이블36 시험 도구. 서버: python3 -m http.server 8811 --bind 127.0.0.1, 끝나면 바로 끔) node tools/room1009/boob_shot.js <out.png> "<query>" [hold o] [extraEvalJS] : 가슴 모션 중간(벌림 최대)에서 정지 화면. env SCALE, T(ms after gesture start), CAM
const {chromium}=require('playwright');
const out=process.argv[2],q=process.argv[3]||'',hold=process.argv[4],extra=process.argv[5]||'';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.SCALE||1)});
const errs=[];p.on('console',m=>{if(m.type()=='error')errs.push(m.text())});p.on('pageerror',e=>errs.push('PE '+e.message));
await p.addInitScript(()=>{try{localStorage.setItem('r9_fails','2')}catch(e){}});
await p.addInitScript(`window.__GW='${process.env.GW||'boob'}';window.__HOLD=${hold==null||hold===''?'null':hold};`);
await p.clock.install();
await p.goto('http://127.0.0.1:8811/room1009/?dbg'+(q?'&'+q:''));
for(let i=0;i<160;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
if(extra)await p.evaluate(extra);
await p.evaluate(()=>{const G=window.GEST,gw=window.__GW||'boob',o=G[gw];G[gw]=d=>{window.__BT=performance.now();if(window.__HOLD!=null)window.COPEN_HOLD=0;return o(d)}});
await p.click('#visit');await p.clock.runFor(1500);{const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300)}
for(let t=0;t<3;t++){await p.click('#doorL',{position:{x:135,y:300+t*40}});await p.clock.runFor(240)}
const T=(process.env.T||'3300').split(',').map(Number);let k=0;
for(let i=0;i<1500&&k<T.length;i++){await p.clock.runFor(40);const u=await p.evaluate(()=>{if(!window.__BT)return -1;const u=performance.now()-window.__BT;if(window.__HOLD!=null){const s=x=>x<=0?0:x>=1?1:x*x*(3-2*x);window.COPEN_HOLD=window.__HOLD*s((u-2200)/750)}return u});
 if(u>=T[k]){if(process.env.CAM)await p.evaluate(process.env.CAM);
  if(process.env.HOLDS){let j=0;for(const h of process.env.HOLDS.split(',')){await p.evaluate(h=>{window.COPEN_HOLD=+h},h);await p.clock.runFor(40);await p.waitForTimeout(150);await p.screenshot({path:out.replace(/\.png$/,'_'+(j++)+'.png')})}k=T.length;break}
  await p.clock.runFor(40);await p.waitForTimeout(200);await p.screenshot({path:T.length>1?out.replace(/\.png$/,'_'+k+'.png'):out});k++}}
console.log('shots',k,errs.slice(0,5).join(' | '));await b.close()})();
