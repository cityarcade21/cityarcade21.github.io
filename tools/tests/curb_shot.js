// 연석(보도 턱·돌 테두리·둥근 모서리) 확인: node tools/tests/curb_shot.js <출력 접두어> <도시들,쉼표> [주소] [시각]
// 도시마다 차에서 가장 가까운 네거리를 찾아 위에서(top)·거리 높이에서(street)·걷는 눈높이로(walk) 3장 찍고, 그린 삼각형 수를 적는다(서버 8802). 추가 주소 값은 환경 변수 Q(예: Q='&nofeat=curb')
const {chromium}=require('playwright');
const [,,OUT,CITIES,BASE='http://127.0.0.1:8802/',HOUR='14']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const city of CITIES.split(',')){
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+(process.env.DSF||1),hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url())});
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 const t0=Date.now();await p.goto(`${BASE}?city=${city}&hour=${HOUR}&wx=clear${process.env.Q||''}`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:120000,polling:100}).catch(()=>{});const load=Date.now()-t0;await p.waitForTimeout(2500);
 const info=await p.evaluate(()=>{const R=window.__R,orig=R.render.bind(R),T=THREE;let cp=null;window.__cv=null;
  R.render=(sc,cam)=>{if(!cp)cp=cam.position.clone();const c=window.__cv;if(c){cam.position.set(...c[0]);cam.up.set(...(c[2]||[0,1,0]));cam.lookAt(...c[1]);cam.near=.1;cam.fov=c[3]||50;cam.updateProjectionMatrix();cam.updateMatrixWorld()}orig(sc,cam)};
  return new Promise(res=>requestAnimationFrame(()=>requestAnimationFrame(()=>{let best=null,bd=1e9;const sk=+(new URLSearchParams(location.search).get('skip')||0);const C=[],pl=window.__player||{},px=pl.x!=null?pl.x:cp.x,pz=pl.z!=null?pl.z:cp.z;
   const NODES=window.__nodes;for(const n of NODES){if(n.e.length<3||Math.hypot(n.x-px,n.z-pz)<25)continue;const d=Math.hypot(n.x-px,n.z-pz);C.push([d,n])}C.sort((a,b)=>a[0]-b[0]);if(new URLSearchParams(location.search).get('wide')){const W=C.filter(c=>c[0]<350);W.sort((a,b)=>Math.max(...b[1].e.map(e=>e.hw))-Math.max(...a[1].e.map(e=>e.hw)));C.length=0;C.push(...W)}   /* Q='&wide=1': 350m 안에서 가장 넓은 길의 교차로 */best=(C[sk]||C[0]||[0,NODES[0]])[1];
   const e=best.e.slice().sort((a,b)=>b.hw-a.hw)[0],A=e.a===best.id,q=A?e.pts[1]:e.pts[e.pts.length-2],l=Math.hypot(q[0]-best.x,q[1]-best.z)||1;res({px:Math.round(px),pz:Math.round(pz),x:best.x,z:best.z,ux:(q[0]-best.x)/l,uz:(q[1]-best.z)/l,hw:e.hw,deg:best.e.length,})})))});
 await p.addStyleTag({content:'*{visibility:hidden!important} #view{visibility:visible!important}'});
 const {x,z,ux,uz,hw}=info,rx=-uz,rz=ux;
 const V={top:[[x,30+hw*3.2,z],[x,0,z],[ux,0,uz],50],street:[[x+ux*26+rx*1,3.2,z+uz*26+rz*1],[x,0,z],null,50],walk:[[x+ux*(hw+9)+rx*(hw+2.2),1.7,z+uz*(hw+9)+rz*(hw+2.2)],[x+rx*(hw-1),0,z+rz*(hw-1)],null,55]};
 await p.screenshot({path:`${OUT}_${city}_game.png`});for(const k in V){await p.evaluate(v=>window.__cv=v,V[k]);await p.waitForTimeout(900);await p.screenshot({path:`${OUT}_${city}_${k}.png`})}
 const tri=await p.evaluate(()=>{window.__cv=null;return new Promise(r=>setTimeout(()=>r({tris:__R.info.render.triangles,calls:__R.info.render.calls,geo:__R.info.memory.geometries}),600))});
 console.log(city,JSON.stringify({load,...info,...tri}),JSON.stringify(errs.slice(0,3)));await ctx.close()}
await b.close()})();
