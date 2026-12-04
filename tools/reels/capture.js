// 릴스 장면 찍기(공용). 사용: 저장소 맨 위에서 python3 -m http.server 8802 --bind 127.0.0.1 을 띄우고
//   node tools/reels/capture.js <도시> [장면이름]
// 도시 설정: tools/reels/cities/<도시>.js (장면 목록). 출력: rv/<도시>/<장면>/0000.jpg ... (30fps, 1080x1920)
// 게임 시계(performance.now·requestAnimationFrame)를 직접 넘겨서, 느린 컴퓨터에서도 매 장면이 정확히 1/30초씩 진행된다.
// 장면 함수(setup·each)는 브라우저 안에서 돈다. 내 차는 __me()로 얻는다(엔진의 window.__player, 없으면 도시 extras의 CITY_X.me).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const CITY=process.argv[2],ONLY=process.argv[3];
if(!CITY){console.log('사용: node tools/reels/capture.js <도시> [장면]');process.exit(1)}
const CFG=require(path.join(__dirname,'cities',CITY+'.js'));
const BASE=(process.env.REEL_BASE||'http://127.0.0.1:8802/')+'?city='+(CFG.city||CITY)+'&';const FPS=30;
const OUT=path.join(process.env.REEL_OUT||'rv',CITY);
const INIT=`(()=>{const rn=performance.now.bind(performance),rr=window.requestAnimationFrame.bind(window);let man=false,vn=0,q=[];
 performance.now=()=>man?vn:rn();window.requestAnimationFrame=cb=>{if(!man)return rr(cb);q.push(cb);return q.length};
 window.__manualOn=()=>{vn=rn();man=true};window.__step=ms=>{vn+=ms;const a=q;q=[];for(const f of a)try{f(vn)}catch(e){console.error(e)}};
 window.__me=()=>window.__player||(window.CITY_X&&window.CITY_X.me)||null})();`;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const s of CFG.scenes){if(ONLY&&ONLY!==s.name)continue;const dir=path.join(OUT,s.name);fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
  const ctx=await b.newContext({viewport:{width:432,height:768},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});await ctx.addInitScript(INIT);
  const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',s.name,e.message));await p.route(/open-meteo|fonts\./,r=>r.abort());
  await p.goto(BASE+s.q);await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(2500);
  let css='#toast,#touch{display:none!important}'+(s.hud?'':'#hud{display:none!important}');
  if(s.title){css+='#title,#splash,#loading{opacity:0!important}'}
  else{await p.evaluate(()=>document.getElementById('start').click());
    const ok=await p.waitForFunction(()=>window.__me(),null,{timeout:30000}).then(()=>true,()=>false);
    if(!ok){if(s.setup||s.each){console.log('FAIL',s.name,'내 차(__me)를 못 찾음: 엔진에 window.__player가 없고 도시 extras에도 CITY_X.me가 없다. 이 장면은 키 입력(keys)만 쓰게 바꾸거나 엔진에 한 줄이 필요');await ctx.close();continue}
      console.log('note',s.name,'__me 없음(키 입력만 씀)')}
    await p.waitForTimeout(2500)}
  await p.addStyleTag({content:css});
  // 위에서 내려오는 목적지 빛기둥은 홍보 화면에서 숨김
  await p.evaluate(()=>{window.__hideBeam=()=>window.__scene&&window.__scene.traverse(o=>{const m=o.material;if(o.isMesh&&m&&m.blending===2&&o.geometry&&o.geometry.type==='CylinderGeometry')o.visible=false});__hideBeam()});
  if(s.setup)await p.evaluate(s.setup);
  await p.evaluate(()=>window.__manualOn());
  for(const k of s.keys||[])await p.keyboard.down(k);
  for(let i=0;i<(s.warm||20);i++)await p.evaluate(ms=>__step(ms),1000/FPS);   // 몇 장면 미리 돌리기
  const N=Math.round(s.sec*FPS);
  for(let i=0;i<N;i++){if(s.each)await p.evaluate(s.each,i);await p.evaluate(()=>__hideBeam());await p.evaluate(ms=>__step(ms),(s.speed||1)*1000/FPS);
    await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
  console.log(s.name,N,'frames');await ctx.close()}
await b.close()})();
