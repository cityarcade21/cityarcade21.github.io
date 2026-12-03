const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,REPO,MH,OUT,MODEL,CLIP,SPEC]=process.argv;const OPT={hide:!!process.env.HIDE_RB,night:!!process.env.NIGHT,expr:JSON.parse(process.env.EXPR||'{}'),arm:+(process.env.ARM||0),yaw:+(process.env.ARMY||0),ext:+(process.env.ARME||0)};
const types={'.html':'text/html','.js':'application/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg'};
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1200,height:900}});
 p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>{if(m.text().startsWith('LOG'))console.log(m.text())});
 await p.route('http://local/**',r=>{let u=new URL(r.request().url()).pathname;let f=u.startsWith('/mh/')?path.join(MH,u.slice(4)):path.join(REPO,u==='/'?'index.html':u);
   if(!fs.existsSync(f))return r.fulfill({status:404,body:''});let body=fs.readFileSync(f);if(f.endsWith('index.html'))body=body.toString().replace('function loadCrewModels(','window.__heroine=heroine;function loadCrewModels(');
   r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body})});
 await p.goto('http://local/index.html');await p.waitForTimeout(1500);
 await p.evaluate(async({MODEL,CLIP,OPT})=>{
  const T=THREE,W=1200,H=900;const cv=document.createElement('canvas');cv.style.cssText='position:fixed;left:0;top:0;z-index:99999';document.body.appendChild(cv);
  const r=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.outputEncoding=T.sRGBEncoding;
  const sc=new T.Scene();sc.background=new T.Color(0x24252e);
  sc.add(new T.HemisphereLight(0xffffff,0x554444,0.75));const k=new T.DirectionalLight(0xfff2e6,0.9);k.position.set(3,6,8);sc.add(k);const f=new T.DirectionalLight(0xbfd0ff,0.35);f.position.set(-6,3,-4);sc.add(f);
  const floor=new T.Mesh(new T.PlaneGeometry(20,20),new T.MeshLambertMaterial({color:0x2c2d38}));floor.rotation.x=-Math.PI/2;sc.add(floor);
  // Rocketbox heroine
  const P=await window.__heroine();const rb=P.root;sc.add(rb);rb.updateWorldMatrix(true,true);
  rb.traverse(o=>{if(o.isMesh)o.material.emissive.setHex(0)});
  const hp=new T.Vector3();P.B.Pelvis.getWorldPosition(hp);const fp=new T.Vector3();P.B.LFoot.getWorldPosition(fp);
  rb.position.x+=-0.55-hp.x;rb.position.z-=hp.z;rb.position.y-=fp.y-0.08;rb.updateWorldMatrix(true,true);
  const anim=(await (await fetch('/crew/anim_f.json')).json())[CLIP];
  // MakeHuman rigged
  const M=await (await fetch('/mh/'+MODEL)).json();const g2=new T.Group();g2.scale.setScalar(0.1);g2.position.x=0.55;{let mn=1e9;for(const m of M.meshes)for(const p of m.pos)mn=Math.min(mn,p[1]);g2.position.y=-mn*0.1+0.01;}sc.add(g2);
  const bones=[],BB={};for(const bd of M.bones){const bn=new T.Bone();bn.name=bd.name;const ph=bd.parent?M.bones.find(x=>x.name===bd.parent).head:[0,0,0];
    bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);if(bd.parent)BB[bd.parent].add(bn);else g2.add(bn);BB[bd.name]=bn;bones.push(bn)}
  g2.updateWorldMatrix(true,true);const skel=new T.Skeleton(bones);
  const L=new T.TextureLoader();let pend=0;
  await new Promise(res=>{for(const m of M.meshes){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);g.computeVertexNormals();
   const mk=m.morph?Object.keys(m.morph):[];if(mk.length){g.morphAttributes.position=mk.map(k=>{const a=new Float32Array(m.pos.length*3);const M2=m.morph[k];M2.i.forEach((vi,j)=>{a[vi*3]=M2.d[j*3];a[vi*3+1]=M2.d[j*3+1];a[vi*3+2]=M2.d[j*3+2]});return new T.Float32BufferAttribute(a,3)});g.morphTargetsRelative=true}
   g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
   pend++;const t=L.load('/mh/'+m.tex,()=>{if(--pend==0)res()});t.encoding=T.sRGBEncoding;t.anisotropy=8;
   const mat=new T.MeshStandardMaterial({map:t,skinning:true,morphTargets:mk.length>0,roughness:m.name=='eyes'?0.2:0.75,side:(m.alpha||['teeth','tongue','shorts','tee','cap'].includes(m.name))?T.DoubleSide:T.FrontSide,transparent:m.alpha,alphaTest:m.alpha?0.35:0,depthWrite:!m.alpha||m.name=='hair'});
   if(m.name=='tee'){mat.emissive=new T.Color(0x3a3a3a);mat.emissiveMap=t}  // white cotton scatters light: no deep shadows under the bust
   if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3));mat.vertexColors=true}
   if(m.nrm){pend++;mat.normalMap=L.load('/mh/'+m.nrm,()=>{if(--pend==0)res()});mat.normalScale.set(0.8,0.8)}
   const add=(mt,ord)=>{const me=new T.SkinnedMesh(g,mt);me.frustumCulled=false;me.renderOrder=ord;g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld);if(mk.length){me.morphTargetInfluences=mk.map(k=>OPT.expr[k]||0)}};
   if(m.name=='hair'){mat.roughness=0.42;mat.transparent=false;mat.alphaTest=0.55;mat.depthWrite=true;const soft=mat.clone();soft.transparent=true;soft.alphaTest=0.04;soft.depthWrite=false;add(soft,5)}
   add(mat,m.order)}});
  // retarget map
  const MAP=[['Pelvis','pelvis','Spine'],['Spine','spine_01','Spine1'],['Spine1','spine_02','Spine2'],['Spine2','spine_03','Neck'],['Neck','neck_01','Head'],['Head','head','HeadNub'],
   ...['L','R'].flatMap(s=>{const m=s.toLowerCase();return [[s+'Clavicle','clavicle_'+m,s+'UpperArm'],[s+'UpperArm','upperarm_'+m,s+'Forearm'],[s+'Forearm','lowerarm_'+m,s+'Hand'],[s+'Hand','hand_'+m,s+'Finger2'],
     ...[['0','thumb'],['1','index'],['2','middle'],['3','ring'],['4','pinky']].flatMap(([a,b])=>[[s+'Finger'+a,b+'_01_'+m,s+'Finger'+a+'1'],[s+'Finger'+a+'1',b+'_02_'+m,s+'Finger'+a+'2'],[s+'Finger'+a+'2',b+'_03_'+m,s+'Finger'+a+'Nub']]),
     [s+'Thigh','thigh_'+m,s+'Calf'],[s+'Calf','calf_'+m,s+'Foot'],[s+'Foot','foot_'+m,s+'Toe0'],[s+'Toe0','ball_'+m,s+'Toe0Nub']]})];
  const wq=b=>b.getWorldQuaternion(new T.Quaternion()),wp=b=>b.getWorldPosition(new T.Vector3());
  rb.updateWorldMatrix(true,true);const rest={};
  for(const [a,m,c] of MAP){const A=P.B[a];if(!A||!BB[m])continue;let C=P.B[c];
    const dr=C?wp(C).sub(wp(A)):null;const bd=M.bones.find(x=>x.name===m);const dm=new T.Vector3(bd.tail[0]-bd.head[0],bd.tail[1]-bd.head[1],bd.tail[2]-bd.head[2]);
    const al=(dr&&dr.length()>1e-4)?new T.Quaternion().setFromUnitVectors(dm.normalize(),dr.normalize()):new T.Quaternion();
    rest[m]={A,q0inv:wq(A).invert(),al}}
  console.log('LOG sides RB L x',wp(P.B.LUpperArm).x.toFixed(2),'pelvis',wp(P.B.Pelvis).x.toFixed(2),'MH l x',BB.upperarm_l.getWorldPosition(new T.Vector3()).x.toFixed(2),'g',g2.position.x);
  const ymean=anim.y.reduce((a,b)=>a+b,0)/anim.y.length;const pel0=BB.pelvis.position.clone();
  const mhOrder=M.bones.map(x=>x.name);const FWD=new T.Vector3(0,0,1),UP=new T.Vector3(0,1,0);const Wm={};
  window.frame=(i)=>{
    for(const kk in anim.bones){const bb=P.B[kk];const v=anim.bones[kk];if(!bb||kk==='')continue;const q=v.q?v.q.slice(i*4,i*4+4):v.s;bb.quaternion.set(q[0],q[1],q[2],q[3])}
    rb.updateWorldMatrix(true,true);
    for(const n of mhOrder){const bn=BB[n],par=bn.parent;const pw=(par&&par.isBone)?Wm[par.name]:new T.Quaternion();
      if(rest[n]){const R=rest[n];let w=wq(R.A).multiply(R.q0inv).multiply(R.al);if(OPT.arm){const k={upperarm_l:1,upperarm_r:-1,lowerarm_l:0.6,lowerarm_r:-0.6}[n];if(k)w=new T.Quaternion().setFromAxisAngle(FWD,k*OPT.arm*Math.PI/180).multiply(w);if(OPT.ext&&(n=='lowerarm_l'||n=='lowerarm_r')){const sd=n.slice(-1).toUpperCase();const ua=wp(P.B[sd+'UpperArm']),fa=wp(P.B[sd+'Forearm']),ha=wp(P.B[sd+'Hand']);const l=ha.clone().sub(fa).normalize(),u=fa.clone().sub(ua).normalize();w=new T.Quaternion().setFromUnitVectors(l,l.clone().lerp(u,OPT.ext).normalize()).multiply(w)}
      const y={lowerarm_l:1,lowerarm_r:-1,hand_l:1,hand_r:-1}[n];if(y&&OPT.yaw)w=new T.Quaternion().setFromAxisAngle(UP,y*OPT.yaw*Math.PI/180).multiply(w)}Wm[n]=w;bn.quaternion.copy(pw.clone().invert().multiply(w))}
      else{bn.quaternion.identity();Wm[n]=pw.clone()}}
    BB.pelvis.position.set(pel0.x,pel0.y+(anim.y[i]-ymean)*10*0.9,pel0.z);
    g2.updateWorldMatrix(true,true);
  };
  const cam=new T.PerspectiveCamera(30,W/H,.05,100);
  window.shot=(cx,cy,cz,tx,ty,tz,fov)=>{cam.fov=fov;cam.updateProjectionMatrix();cam.position.set(cx,cy,cz);cam.lookAt(tx,ty,tz);r.render(sc,cam)};
  window.nframes=anim.n;
  if(OPT.hide)rb.visible=false;
  if(OPT.night){sc.background=new T.Color(0x07080f);sc.fog=new T.Fog(0x07080f,4,14);
    sc.children.filter(o=>o.isLight).forEach(o=>o.intensity*=0.25);
    floor.material=new T.MeshStandardMaterial({color:0x15161c,roughness:0.25,metalness:0.4});
    const pk=new T.PointLight(0xff3c9a,2.2,7);pk.position.set(-1.2,2.2,1.4);sc.add(pk);
    const cy=new T.PointLight(0x33d6ff,1.8,7);cy.position.set(2.6,1.8,-1.2);sc.add(cy);
    const st=new T.SpotLight(0xffe2b0,1.4,12,0.5,0.6);st.position.set(0.55,5.5,2.5);st.target.position.set(0.55,0.9,0);sc.add(st);sc.add(st.target);
    for(let i=0;i<6;i++){const s=new T.Mesh(new T.PlaneGeometry(0.9,2.4),new T.MeshBasicMaterial({color:[0xff2f8f,0x29c9ff,0xffb52e][i%3]}));s.position.set(-3+i*1.3,1.8,-4.5);sc.add(s)}}
 },{MODEL,CLIP,OPT});
 await p.waitForTimeout(2000);
 const n=await p.evaluate('nframes');console.log('frames',n);
 const spec=JSON.parse(SPEC);let i=0;
 for(const s of spec){await p.evaluate(`frame(${Math.min(s.f,n-1)});${s.js}`);await p.screenshot({path:OUT+'_'+(i++)+'.png'})}
 await b.close()})();
