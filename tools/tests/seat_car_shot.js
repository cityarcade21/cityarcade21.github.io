// 운전석 인물이 차(문·계기판)를 뚫는지 차를 그린 채로 5방향에서 본다(2026-12-11 공주5, kay_seat_shot.js 변형). node seat_car_shot.js <out접두어> <fit id들,쉼표> [base]
const {chromium}=require('playwright');
const [,,OUT,FITS,BASE='http://127.0.0.1:8802/']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const fit of FITS.split(',')){
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=manhattan&hour=14&wx=clear&kay=1&fit=${fit}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});
 await p.waitForFunction(()=>window.__kayFit,null,{timeout:30000}).catch(()=>errs.push('no kayFit'));
 await p.waitForTimeout(4000);
 await p.evaluate(()=>{const R=window.__R,orig=R.render.bind(R),T=THREE;window.__view=0;
  R.render=(sc,cam)=>{let pel=null,foot=null;sc.traverse(o=>{if(o.isBone&&o.name==='pelvis'&&!pel){let a=o,w=false;while(a){if(window.__walker.P&&a===window.__walker.P.root)w=true;a=a.parent}if(!w){pel=o;foot=o.parent&&null}}});
   if(pel){let r=pel;while(r.parent&&r.parent.type!=='Scene'&&!(r.isGroup&&r.children.some(c=>c.isGroup&&c.scale.x<.2)))r=r.parent;const P=new T.Vector3();pel.getWorldPosition(P);let F=null;sc.traverse(o=>{if(!F&&o.isBone&&o.name==='foot_l'){let a=o;while(a&&a!==r)a=a.parent;if(a)F=o}});
    const Fp=new T.Vector3();F.getWorldPosition(Fp);const fw=Fp.sub(P);fw.y=0;fw.normalize();const sd=new T.Vector3().crossVectors(fw,new T.Vector3(0,1,0));
    const V=[[.1,.3,-1.7],[.1,.3,1.7],[2.4,.55,0],[-.2,1.9,-.9],[.9,.25,-.9]][window.__view];if(!V){orig(sc,cam);return};
    cam.position.copy(P).addScaledVector(fw,V[0]).addScaledVector(sd,V[2]);cam.position.y+=V[1];cam.lookAt(P.x+fw.x*.25,P.y+.2,P.z+fw.z*.25);cam.updateMatrixWorld();cam.near=.05;cam.fov=40;cam.updateProjectionMatrix();
   const hid=[];if(0)sc.traverse(o=>{if(o.isMesh&&o.visible){let a=o;while(a&&a!==r)a=a.parent;if(!a){o.visible=false;hid.push(o)}}});
   orig(sc,cam);for(const o of hid)o.visible=true;return}
   orig(sc,cam)}});
 await p.addStyleTag({content:'*{visibility:hidden!important} #view{visibility:visible!important}'});
 for(let v=0;v<5;v++){await p.evaluate(v=>window.__view=v,v);await p.waitForTimeout(700);await p.screenshot({path:`${OUT}_${fit}_${v}.png`})}
 console.log(fit,await p.evaluate(()=>window.__kayFit),JSON.stringify(errs.slice(0,3)));await ctx.close()}
 await b.close()})();
