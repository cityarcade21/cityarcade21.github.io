// 성능 비교: node tools/tests/perf.js 기본주소 seoul[,manhattan,...]  → 로딩 시간, 화면 안 삼각형 합계(TOTAL frustum)와 많이 쓰는 물체 순위
// 그래픽 카드 없는 클라우드에서는 숫자를 도시끼리 비교하는 데만 쓴다. 서울 CX.cam(시험용)이 있어야 화면 안만 센다
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const base=process.argv[2],cities=process.argv[3].split(','),out={};
for(const c of cities){
 const ctx=await b.newContext({viewport:{width:900,height:600},deviceScaleFactor:1});const p=await ctx.newPage();const e=[];p.on('crash',()=>console.log('CRASH',c));p.on('pageerror',x=>e.push(x.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
 let bytes=0;p.on('response',async r=>{try{const h=await r.headerValue('content-length');if(h)bytes+=+h;}catch(x){}});
 const t0=Date.now();console.log('goto');await p.goto(base+'?city='+c);console.log('loaded',Date.now()-t0);
 await p.waitForFunction(()=>typeof __scene!=='undefined'&&__scene,null,{timeout:60000,polling:200}).catch(()=>{});const tScene=Date.now()-t0;
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});const tTap=Date.now()-t0;
 await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);const t1=Date.now();await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:60000,polling:100}).catch(()=>{});const tGo=Date.now()-t1;
 console.log('steps',c,tScene,tTap,tGo);await p.waitForTimeout(3000);
 await p.evaluate(()=>{window.__fc=0;const f=()=>{window.__fc++;requestAnimationFrame(f)};requestAnimationFrame(f)}).catch(x=>console.log('E1',x.message));
 const f0=Date.now();await p.waitForTimeout(5000);
 const m=await p.evaluate(()=>{const K={};const T=window.THREE,cam=window.CITY_X&&window.CITY_X.cam&&window.CITY_X.cam(),F=new T.Frustum();if(cam){cam.updateMatrixWorld();F.setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse))}let tot=0;__scene.traverse(o=>{if(!o.isMesh)return;let v=true,q=o;while(q){if(!q.visible){v=false;break}q=q.parent}if(!v)return;if(cam&&o.frustumCulled){o.updateMatrixWorld();if(!F.intersectsObject(o))return}tot+=(o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count)/3*(o.isInstancedMesh?o.count:1);const g=o.geometry,n=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1);const mt=[].concat(o.material)[0];
  const k=(o.isInstancedMesh?'I ':'')+g.type+' '+(mt.color?mt.color.getHexString():'')+(mt.map?' tex':'')+(o.name?' '+o.name:'')+' v'+(g.attributes.position.count);(K[k]=K[k]||[0,0]);K[k][0]+=n;K[k][1]++});
  K['TOTAL '+(cam?'frustum':'nocam')]=[tot,0];return Object.entries(K).sort((a,b)=>b[1][0]-a[1][0]).slice(0,22).map(([k,[t,c]])=>Math.round(t/1000)+'k '+c+'x '+k)});
 console.log(m.join('\n'));
 out[c]=Object.assign({sceneMs:tScene,tapMs:tTap,goMs:tGo,MB:+(bytes/1048576).toFixed(1),err:e.slice(0,2)},m);await ctx.close()}
console.log(JSON.stringify(out,null,0).replace(/\},/g,'},\n'));await b.close()})();
