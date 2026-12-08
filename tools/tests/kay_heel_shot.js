// 하이힐 옷을 입은 걷는 K 가까이 찍기: node tools/tests/kay_heel_shot.js <출력 접두어> <fit id들,쉼표> [주소]
// 차에서 내린 뒤 자세를 멈추고(__kf) 카메라를 K 옆에 붙여 서기 앞·서기 발·걷기 옆·걷기 발·달리기 옆 5장을 찍는다(서버 8802)
const {chromium}=require('playwright');
const [,,OUT,FITS,BASE='http://127.0.0.1:8802/']=process.argv;
const V=[['stand',{sp:0,ph:0},[0,1.0,3.1],[0,.95,0]],['standfeet',{sp:0,ph:0},[.9,.25,.6],[0,.12,0]],['walk',{sp:2,ph:1.2},[3.1,1.0,0],[0,.95,0]],['walkfeet',{sp:2,ph:1.2},[1.1,.2,.2],[0,.15,0]],['run',{sp:8,ph:1.2},[3.1,1.0,.6],[0,.95,0]]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const fit of FITS.split(',')){
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=manhattan&hour=14&wx=clear&kay=1&fit=${fit}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.keyboard.press('KeyF');
 await p.waitForFunction(()=>window.__walker&&window.__walker.P&&window.__walker.P.K,null,{timeout:30000}).catch(()=>errs.push('케이 모델이 안 끼워짐'));await p.waitForTimeout(1200);
 await p.evaluate(()=>{const R=window.__R,orig=R.render.bind(R),T=THREE;window.__cv=null;
  R.render=(sc,cam)=>{const c=window.__cv,r=window.__walker.P.root;if(c){r.updateWorldMatrix(true,false);const P=new T.Vector3().setFromMatrixPosition(r.matrixWorld),q=new T.Quaternion();r.getWorldQuaternion(q);
    cam.position.copy(new T.Vector3(...c[0]).applyQuaternion(q).add(P));cam.lookAt(new T.Vector3(...c[1]).applyQuaternion(q).add(P));cam.near=.05;cam.fov=34;cam.updateProjectionMatrix();cam.updateMatrixWorld()}
   orig(sc,cam)}});
 await p.addStyleTag({content:'*{visibility:hidden!important} #view{visibility:visible!important}'});
 for(const [name,kf,cp,ct] of V){await p.evaluate(([kf,cp,ct])=>{window.__kf=kf;window.__cv=[cp,ct]},[kf,cp,ct]);await p.waitForTimeout(700);await p.screenshot({path:`${OUT}_${fit}_${name}.png`})}
 const h=await p.evaluate(()=>{const K=__walker.P.K;return {fit:window.__kayFit,heel:K.heel,g2y:+K.g2.position.y.toFixed(3)}});
 console.log(JSON.stringify(h),JSON.stringify(errs.slice(0,3)));await ctx.close()}
await b.close()})();
