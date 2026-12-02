const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,REPO,MH,OUT,MODEL]=process.argv;
const types={'.html':'text/html','.js':'application/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg'};
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1200,height:900}});
 p.on('pageerror',e=>console.log('E',e.message));
 await p.route('http://local/**',r=>{let u=new URL(r.request().url()).pathname;let f=u.startsWith('/mh/')?path.join(MH,u.slice(4)):path.join(REPO,u==='/'?'index.html':u);
   if(!fs.existsSync(f))return r.fulfill({status:404,body:''});let body=fs.readFileSync(f);if(f.endsWith('index.html'))body=body.toString().replace('function loadCrewModels(','window.__heroine=heroine;function loadCrewModels(');r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body})});
 await p.goto('http://local/index.html');await p.waitForTimeout(1500);
 await p.evaluate(async(MODEL)=>{
  const W=1200,H=900;const cv=document.createElement('canvas');cv.style.cssText='position:fixed;left:0;top:0;z-index:99999';document.body.appendChild(cv);
  const r=new THREE.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.outputEncoding=THREE.sRGBEncoding;
  const sc=new THREE.Scene();sc.background=new THREE.Color(0x24252e);
  sc.add(new THREE.HemisphereLight(0xffffff,0x554444,0.75));
  const k=new THREE.DirectionalLight(0xfff2e6,0.9);k.position.set(3,6,8);sc.add(k);
  const f=new THREE.DirectionalLight(0xbfd0ff,0.35);f.position.set(-6,3,-4);sc.add(f);
  // Rocketbox heroine (game build)
  const P=await window.__heroine();const rb=P.root;sc.add(rb);rb.updateWorldMatrix(true,true);
  let bb=new THREE.Box3().setFromObject(rb);
  window.rbBox=[bb.min.toArray(),bb.max.toArray()];
  // MakeHuman heroine
  const ms=await (await fetch('/mh/'+MODEL)).json();const g2=new THREE.Group();const L=new THREE.TextureLoader();let pend=0;
  await new Promise(res=>{for(const m of ms){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new THREE.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);g.computeVertexNormals();
   pend++;const t=L.load('/mh/'+m.tex,()=>{if(--pend==0)res()});t.encoding=THREE.sRGBEncoding;t.anisotropy=8;
   const mat=new THREE.MeshStandardMaterial({map:t,roughness:m.name=='eyes'?0.2:0.75,side:m.alpha?THREE.DoubleSide:THREE.FrontSide,transparent:m.alpha,alphaTest:m.alpha?0.35:0,depthWrite:!m.alpha||m.name=='hair'});
   if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));mat.vertexColors=true}
   if(m.nrm){pend++;mat.normalMap=L.load('/mh/'+m.nrm,()=>{if(--pend==0)res()});mat.normalScale.set(0.8,0.8)}
   if(m.name=='hair'){mat.roughness=0.42;mat.transparent=false;mat.alphaTest=0.55;mat.depthWrite=true;const soft=mat.clone();soft.transparent=true;soft.alphaTest=0.04;soft.depthWrite=false;const m2=new THREE.Mesh(g,soft);m2.renderOrder=5;g2.add(m2)}
   const me=new THREE.Mesh(g,mat);me.renderOrder=m.order;g2.add(me)}});
  g2.scale.setScalar(0.1);sc.add(g2);g2.updateWorldMatrix(true,true);
  const b2=new THREE.Box3().setFromObject(g2);
  // place both feet on y=0, same height scale reference kept real
  const hp=new THREE.Vector3();P.B.Pelvis.getWorldPosition(hp);rb.position.x+=-0.55-hp.x;rb.position.z-=hp.z;
  const fp=new THREE.Vector3();(P.B.LFoot||P.B.LToe0||P.B.Pelvis).getWorldPosition(fp);
  window.mats=[];rb.traverse(o=>{if(o.isMesh)window.mats.push(o.material.type+':'+(o.material.emissive?o.material.emissive.getHexString():'')+':'+(o.material.map?1:0))});
  window.feet=fp.toArray();rb.position.y-=fp.y-0.08;rb.traverse(o=>{if(o.isMesh){window.mats.push('ei'+o.material.emissiveIntensity+':'+(o.material.emissiveMap?1:0));o.material.emissive.setHex(0)}});window.bones=Object.keys(P.B).slice(0,80).join(',');
  g2.position.y-=b2.min.y;g2.position.x+=0.55;
  rb.updateWorldMatrix(true,true);g2.updateWorldMatrix(true,true);
  window.mhBox=[b2.min.toArray(),b2.max.toArray()];
  const cam=new THREE.PerspectiveCamera(30,W/H,.05,100);
  window.shot=(cx,cy,cz,tx,ty,tz,fov)=>{cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(cx,cy,cz);cam.lookAt(tx,ty,tz);r.render(sc,cam)};
  window.objs={rb,g2};window.ok=true;
 },MODEL);
 await p.waitForTimeout(2500);
 console.log(JSON.stringify(await p.evaluate(()=>({rb:rbBox,mh:mhBox,mats,feet,bones}))));
 const shots=JSON.parse(fs.readFileSync(OUT+'.json'));let i=0;
 for(const s of shots){await p.evaluate(s.js);await p.waitForTimeout(300);await p.screenshot({path:OUT+'_'+(i++)+'.png'})}
 await b.close()})();
