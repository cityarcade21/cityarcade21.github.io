// 무게 분석: node tools/tests/weight.js 도시 [주소]  → 프레임당 그리기 호출·삼각형·JS 시간, 전체 장면 물체 수·기하/텍스처 메모리, 종류별 순위(2026-12-04)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const city=process.argv[2]||'seoul';
const p=await b.newPage({viewport:{width:900,height:600}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}
 window.__dc={calls:0,tris:0};const G=HTMLCanvasElement.prototype.getContext;
 HTMLCanvasElement.prototype.getContext=function(t,o){const g=G.call(this,t,o);if(g&&/webgl/.test(t)&&!g.__w){g.__w=1;
  const de=g.drawElements.bind(g),da=g.drawArrays.bind(g);g.drawElements=(m,c,ty,of)=>{__dc.calls++;__dc.tris+=c/3;de(m,c,ty,of)};g.drawArrays=(m,f,c)=>{__dc.calls++;__dc.tris+=c/3;da(m,f,c)};
  const x=g.getExtension.bind(g);g.getExtension=n=>{const r=x(n);if(r&&n==='ANGLE_instanced_arrays'&&!r.__w){r.__w=1;const a=r.drawElementsInstancedANGLE.bind(r);r.drawElementsInstancedANGLE=(m,c,ty,of,pc)=>{__dc.calls++;__dc.tris+=c/3*pc;a(m,c,ty,of,pc)}}return r};
  if(g.drawElementsInstanced){const a=g.drawElementsInstanced.bind(g);g.drawElementsInstanced=(m,c,ty,of,pc)=>{__dc.calls++;__dc.tris+=c/3*pc;a(m,c,ty,of,pc)}}}
  return g};
 const R=window.requestAnimationFrame.bind(window);window.__ft=[];window.requestAnimationFrame=f=>R(t=>{const a=performance.now();f(t);window.__ft.push(performance.now()-a)});
});
await p.goto((process.argv[3]||'http://127.0.0.1:8802/')+'?city='+city);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});await p.waitForTimeout(7000);
await p.evaluate(()=>{__dc.calls=0;__dc.tris=0;__ft.length=0});await p.waitForTimeout(4000);
const r=await p.evaluate(()=>{const n=__ft.length,ft=__ft.slice().sort((a,b)=>a-b);
 const out={frames:n,callsPerFrame:Math.round(__dc.calls/n),trisPerFrame:Math.round(__dc.tris/n),jsAvg:+(ft.reduce((a,b)=>a+b,0)/n).toFixed(1),jsP90:+ft[Math.floor(n*.9)].toFixed(1)};
 const K={},tex=new Map();let meshes=0,vis=0,nocull=0,tri=0,geoB=0,cpuB=0;const geos=new Set();
 const visible=o=>{let q=o;while(q){if(!q.visible)return false;q=q.parent}return true};
 __scene.traverse(o=>{if(!o.isMesh&&!o.isPoints&&!o.isLine)return;meshes++;const v=visible(o);if(v)vis++;if(v&&!o.frustumCulled)nocull++;
  const g=o.geometry,t=(g.index?g.index.count:g.attributes.position.count)/3*(o.isInstancedMesh?o.count:1);let gb=0;
  if(!geos.has(g)){geos.add(g);for(const a of [...Object.values(g.attributes),...(g.index?[g.index]:[])]){gb+=a.gpuBytes||a.array.byteLength;cpuB+=a.array.byteLength}geoB+=gb}
  const mt=[].concat(o.material)[0];for(const m of [].concat(o.material))for(const k of ['map','alphaMap','emissiveMap']){const tx=m[k];if(tx&&tx.image&&!tex.has(tx)){tex.set(tx,(tx.image.width||0)*(tx.image.height||0)*4*(tx.generateMipmaps!==false?1.33:1))}}
  if(v)tri+=t;
  let nm=o.name,q=o.parent;while(!nm&&q&&q!==__scene){nm=q.name;q=q.parent}
  const k=(o.isInstancedMesh?'I ':'')+(nm?'['+nm+'] ':'')+g.type.replace('Geometry','')+' #'+(mt.color?mt.color.getHexString():'')+(mt.map?' tex':'')+(mt.transparent?' tr':'');
  const e=K[k]=K[k]||{tri:0,n:0,vis:0,gb:0,tb:0};e.n++;if(v){e.vis++;e.tri+=t}e.gb+=gb;if(mt.map&&mt.map.image)e.tb+=(mt.map.image.width||0)*(mt.map.image.height||0)*4});
 out.meshes=meshes;out.visibleMeshes=vis;out.noFrustumCull=nocull;out.visibleTrisK=Math.round(tri/1000);out.geoMB=+(geoB/1048576).toFixed(1);out.geoCpuMB=+(cpuB/1048576).toFixed(1);   // geoMB=그래픽 카드 쪽 크기, geoCpuMB=JS 쪽에 남은 사본(엔진이 올린 뒤 버리면 줄어든다)

 let tb=0;const tsz={};for(const [t,s] of tex){tb+=s;const k=t.image.width+'x'+t.image.height;tsz[k]=(tsz[k]||0)+1}out.textures=tex.size;out.texMB=+(tb/1048576).toFixed(1);
 out.texSizes=Object.entries(tsz).sort((a,b)=>b[1]-a[1]).slice(0,10).map(([k,v])=>k+'×'+v).join(' ');
 const L=Object.entries(K);const f=(s,key)=>s.sort((a,b)=>b[1][key]-a[1][key]).slice(0,14).map(([k,v])=>`${(key==='tri'?Math.round(v.tri/1000)+'k tri':key==='n'?v.n+' 개':(v[key]/1048576).toFixed(1)+'MB')} | ${v.n}개(보임 ${v.vis}) ${k}`);
 out.byTri=f(L.slice(),'tri');out.byCount=f(L.slice(),'n');out.byGeo=f(L.slice(),'gb');out.byTex=f(L.slice(),'tb');
 out.renderInfo=null;return out});
console.log(JSON.stringify(r,null,1));console.log('err',e.slice(0,3));await b.close()})();
