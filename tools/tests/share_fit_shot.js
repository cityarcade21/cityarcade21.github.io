// 의상공유1 확인(2026-12-12): node tools/tests/share_fit_shot.js <접두어> <char> <fit>  운전석 가까이 4장(_seat0~3) + 걷기 멈춤·걷기·달리기 × 뒤·앞(_walk0~5). 서버 8802
const {chromium}=require('playwright');const [,,OUT,CH,FIT]=process.argv;
(async()=>{const b=await chromium.launch();const errs=[];
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,hasTouch:true,isMobile:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED/.test(m.text()))errs.push('console '+m.text())});p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(v=>{try{localStorage.setItem('ca-player',v)}catch(e){}},JSON.stringify({char:CH,pid:'qa0',name:'ClaudeTest',sent:1}));
 await p.goto(`http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1&char=${CH}&fit=${FIT}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(5000);
 await p.screenshot({path:OUT+'_drive.png'});
 await p.evaluate(()=>{const R=window.__R,orig=R.render.bind(R),T=THREE;window.__view=0;
  R.render=(sc,cam)=>{let pel=null;sc.traverse(o=>{if(o.isBone&&o.name==='pelvis'&&!pel){let a=o,w=false;while(a){if(window.__walker.P&&a===window.__walker.P.root)w=true;a=a.parent}if(!w)pel=o}});
   const V=[[1.5,1.45,-.25,.25,.2],[.3,.1,-2.4,.4,-.1],[1.9,.3,.4,.45,-.1],[1.6,-.1,-1.6,.5,-.15],null][window.__view];
   if(pel&&V){let r=pel;while(r.parent&&r.parent.type!=='Scene'&&!(r.isGroup&&r.children.some(c=>c.isGroup&&c.scale.x<.2)))r=r.parent;const P=new T.Vector3();pel.getWorldPosition(P);let F=null;sc.traverse(o=>{if(!F&&o.isBone&&o.name==='foot_l'){let a=o;while(a&&a!==r)a=a.parent;if(a)F=o}});
    const Fp=new T.Vector3();F.getWorldPosition(Fp);const fw=Fp.sub(P);fw.y=0;fw.normalize();const sd=new T.Vector3().crossVectors(fw,new T.Vector3(0,1,0));
    const c0=cam.position.clone(),q0=cam.quaternion.clone(),f0=cam.fov,n0=cam.near;
    cam.position.copy(P).addScaledVector(fw,V[0]).addScaledVector(sd,V[2]);cam.position.y+=V[1];cam.lookAt(P.x+fw.x*V[3],P.y+V[4],P.z+fw.z*V[3]);cam.updateMatrixWorld();cam.near=.05;cam.fov=40;cam.updateProjectionMatrix();
    const hid=[];if(window.__view>0)sc.traverse(o=>{if(o.isMesh&&o.visible){let a=o;while(a&&a!==r)a=a.parent;if(!a){o.visible=false;hid.push(o)}}});
    orig(sc,cam);for(const o of hid)o.visible=true;cam.position.copy(c0);cam.quaternion.copy(q0);cam.fov=f0;cam.near=n0;cam.updateProjectionMatrix();return}
   orig(sc,cam)}});
 await p.addStyleTag({content:'*{visibility:hidden!important} #view{visibility:visible!important}'});
 for(let v=0;v<4;v++){await p.evaluate(v=>window.__view=v,v);await p.waitForTimeout(700);await p.screenshot({path:`${OUT}_seat${v}.png`})}
 await p.evaluate(()=>window.__view=4);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000}).catch(()=>errs.push('걷기 안 됨'));await p.waitForTimeout(800);
 await p.evaluate(()=>{__walker.x+=Math.sin(__walker.h)*9;__walker.z+=Math.cos(__walker.h)*9});
 let i=0;for(const [sp,ph] of [[0,0],[2,2],[7,2]])for(const dv of [Math.PI,0]){await p.evaluate(([sp,ph,dv])=>{window.__kf={ph,sp};__walker.camYaw=dv},[sp,ph,dv]);await p.waitForTimeout(500);
  await p.screenshot({path:`${OUT}_walk${i++}.png`,clip:{x:95,y:380,width:200,height:360}})}
 console.log(CH,FIT,JSON.stringify(errs.slice(0,6)));await b.close()})();
