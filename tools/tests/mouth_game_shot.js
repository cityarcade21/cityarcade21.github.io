// 게임 안 말할 때 입 벌림 확인(2026-12-12 입벌림개선1): 운전석·걷기 인물의 얼굴 가까이 사진 + 대사 중 입 벌림 값. 서버 8802.
// node tools/tests/mouth_game_shot.js <저장 접두어> [인물=blackred] [주소=http://127.0.0.1:8802]
const {chromium}=require('playwright');const [,,OUT,CH='blackred',BASE='http://127.0.0.1:8802']=process.argv;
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
   if(open!=null)kayMouth.M.mo.set(open,0);const h=K.B.head;h.updateWorldMatrix(true,false);const hp=h.getWorldPosition(new T.Vector3()),q=K.root.getWorldQuaternion(new T.Quaternion()),f=new T.Vector3(0,0,1).applyQuaternion(q),sc=h.getWorldScale(new T.Vector3()).x;
   const M=kayMouth.M,mo=M.mo,hb=M.bones.find(x=>x.name==='head'),tg=new T.Vector3(0,mo.yL-hb.head[1]+.15*mo.L,mo.zF-hb.head[2]).multiplyScalar(sc).applyMatrix4(new T.Matrix4().extractRotation(h.matrixWorld)).add(hp);
   const cam=new T.PerspectiveCamera(30,1,.01,50);cam.position.copy(tg).add(f.multiplyScalar(1.2*mo.L*sc/Math.tan(15*Math.PI/180)));cam.lookAt(tg);
   const r=renderer,sz=r.getSize(new T.Vector2());r.setSize(400,400,false);r.render(scene,cam);const u=r.domElement.toDataURL('image/jpeg',.9);r.setSize(sz.x,sz.y,false);return u},[which,open]);
  if(d)require('fs').writeFileSync(file,Buffer.from(d.split(',')[1],'base64'));else errs.push(which+' 인물 없음')};
 await p.waitForTimeout(3000);await face('seat',0,OUT+'_seat0.jpg');await face('seat',.7,OUT+'_seat7.jpg');
 // 대사: 처음 부르면 목소리 파일을 받고, 받은 뒤 다시 부른다
 const vals=await p.evaluate(async()=>{const {kayMouth,say}=__mouth;kayMouth.M.mo.set(0,0);say('welcome_0');await new Promise(r=>setTimeout(r,2500));say('welcome_0');const v=[];for(let i=0;i<25;i++){await new Promise(r=>setTimeout(r,100));v.push(+kayMouth.M.mo.open.toFixed(2))}return v});
 console.log('대사 중 입 벌림(0.1초마다):',vals.join(' '));
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000}).catch(()=>errs.push('걷기 안 됨'));await p.waitForTimeout(1500);
 await face('walk',0,OUT+'_walk0.jpg');await face('walk',.7,OUT+'_walk7.jpg');
 console.log(JSON.stringify(errs.slice(0,6)));await b.close()})();
