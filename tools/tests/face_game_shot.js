// 게임 안 말할 때 눈·눈썹(kayFace) 확인(어려운 일 23, 2026-12-14): 운전석·걷기 인물 얼굴을 보통 / 말할 때 / 말하며 눈 감음으로 찍는다. 서버 8802.
// node tools/tests/face_game_shot.js <저장 접두어> [인물=bess] [주소=http://127.0.0.1:8802] [덧붙일 쿼리 예: fit=longtee]   → <접두어>_<인물>.jpg (위 운전석, 아래 걷기)
const {chromium}=require('playwright');const [,,OUT,CH='bess',BASE='http://127.0.0.1:8802',Q='']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});const errs=[];
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},JSON.stringify({char:CH,pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto(BASE+'/?city=manhattan&hour=14&wx=clear&kay=1&char='+CH);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});
 await p.waitForFunction(()=>window.__mouth&&__mouth.kayMouth.M&&__mouth.kayMouth.M.mo,null,{timeout:30000}).catch(async()=>errs.push('입 준비 안 됨 '+await p.evaluate(()=>JSON.stringify({m:!!window.Mouth,M:!!(window.__mouth&&__mouth.kayMouth.M),e:window.__mouthErr}))));
 // 얼굴 가까이: 머리뼈 앞에서 찍는다(게임 카메라와 따로, 같은 작업 안에서 그려 바로 읽음)
 const face=async(which,open,file)=>{const d=await p.evaluate(([which,open])=>{const T=THREE,{kayMouth,kaySeat}=__mouth,renderer=__R,scene=__scene,K=which==='seat'?(kaySeat.L.map(a=>a[2].KD).filter(Boolean).pop()||{}).K:__walker.P&&__walker.P.K;if(!K)return null;
   const h=K.B.head;h.updateWorldMatrix(true,false);const hp=h.getWorldPosition(new T.Vector3()),q=K.root.getWorldQuaternion(new T.Quaternion()),f=new T.Vector3(0,0,1).applyQuaternion(q),sc=h.getWorldScale(new T.Vector3()).x;
   const M=kayMouth.M,mo=M.mo,hb=M.bones.find(x=>x.name==='head'),tg=new T.Vector3(0,mo.yL-hb.head[1]+.15*mo.L,mo.zF-hb.head[2]).multiplyScalar(sc).applyMatrix4(new T.Matrix4().extractRotation(h.matrixWorld)).add(hp);
   const cam=new T.PerspectiveCamera(30,1,.01,50);cam.position.copy(tg).add(f.multiplyScalar(1.2*mo.L*sc/Math.tan(15*Math.PI/180)));cam.lookAt(tg);
   const r=renderer,sz=r.getSize(new T.Vector2());r.setSize(400,400,false);r.render(scene,cam);const u=r.domElement.toDataURL('image/jpeg',.9);r.setSize(sz.x,sz.y,false);return u},[which,open]);
  if(d)IM.push(d);else errs.push(which+' 인물 없음')};const IM=[];

 // 상태 고정: 말하기(입 0.3 벌림이 10초 이어지는 가짜 대사) · 눈 감음(깜빡임 한가운데에 붙잡아 둠)
 const st=async(talk,blink)=>{await p.evaluate(([talk,blink])=>{const {kayMouth,kayFace,ac}=__mouth;clearInterval(window.__bi);kayFace.n=1e9;kayFace.s=-1;
   if(talk){kayMouth.tr={open:new Float32Array(1200).fill(.3),round:new Float32Array(1200)};kayMouth.t0=ac().currentTime;kayMouth.on=1}else{kayMouth.on=0;kayMouth.M.mo.set(0,0)}
   if(blink)window.__bi=setInterval(()=>{kayFace.s=.085},4)},[talk,blink]);await p.waitForTimeout(900)};
 const info=()=>p.evaluate(()=>{const f=__mouth.kayFace;return {표정메시:f.G?f.G.length:0,talk:+f.talk.toFixed(2),key:f.k}});
 await p.waitForTimeout(3000);const log=[];
 for(const w of ['seat','walk']){if(w==='walk'){await st(0,0);await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000}).catch(()=>errs.push('걷기 안 됨'));await p.waitForTimeout(1500)}
  await st(0,0);await face(w,null);await st(1,0);await face(w,null);log.push(await info());await st(1,1);await face(w,null);log.push(await info())}
 const p2=await b.newPage({viewport:{width:1200,height:800}});await p2.setContent('<body style="margin:0;display:grid;grid-template-columns:repeat(3,400px)">'+IM.map(u=>'<img width=400 height=400 src="'+u+'">').join('')+'</body>');await p2.screenshot({path:OUT+'_'+CH+(Q?'_'+Q.replace(/\W/g,''):'')+'.jpg',type:'jpeg',quality:85});
 console.log(CH,Q,JSON.stringify(log),JSON.stringify(errs.slice(0,6)));await b.close()})();
