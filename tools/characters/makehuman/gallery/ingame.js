// 게임 적용 시안: 게임을 열어 걷는 Kay(상자 모양)를 MakeHuman 모델로 바꿔 끼우고 찍는다. 게임 파일은 바꾸지 않는다(읽어서 찍을 때만 고침).
// node ingame.js <저장소> <출력 접두어> '<shots JSON>'   shots: [{hour, mh:true|false, view:'game'|'close', w, h, at:[x,z]|'tsq', heading}]
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,REPO,OUT,SPEC]=process.argv;const MH=process.env.MHDIR||path.join(__dirname,'../preview_v2');const MODEL=process.env.MODEL||'hero_v2.json';
const types={'.html':'text/html','.js':'application/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg'};
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const shots=JSON.parse(SPEC);let n=0;
 for(const s of shots){
  const ctx=await b.newContext({viewport:{width:s.w||412,height:s.h||780},deviceScaleFactor:2,hasTouch:true,isMobile:true});const p=await ctx.newPage();
  p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>{if(m.text().startsWith('LOG'))console.log(m.text())});
  await p.route(/fonts\.|open-meteo/,r=>r.abort());
  await p.route('http://local/**',r=>{const u=decodeURIComponent(new URL(r.request().url()).pathname);let f=u==='/mh/model.json'?path.join(MH,MODEL):u.startsWith('/mh/')?path.join(MH,u.slice(4)):path.join(REPO,u==='/'?'index.html':u);
   if(!fs.existsSync(f))return r.fulfill({status:404,body:''});let body=fs.readFileSync(f);
   if(f===path.join(REPO,'index.html')){body=body.toString();const a='function animWalker(dt){',c='renderer.render(scene,camera);';
     if(!body.includes(a)||!body.includes(c))throw new Error('index.html 고칠 자리를 못 찾음');
     body=body.replace(a,'window.__G={scene,walker,camera,toggleFoot,TSQ,get onFoot(){return onFoot}};'+a);{const i=body.lastIndexOf(c);body=body.slice(0,i)+'if(window.__beforeRender)window.__beforeRender(camera);'+body.slice(i)}}
   r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body})});
  await p.goto('http://local/index.html?hour='+(s.hour??14)+'&wx=clear');await p.waitForTimeout(2500);
  await p.evaluate(()=>{try{localStorage.setItem('nick','ClaudeTest')}catch(e){};document.getElementById('start').click()});await p.waitForTimeout(6000);
  for(let i=0;i<20&&!(await p.evaluate(()=>window.__G&&window.__G.walker.P));i++)await p.waitForTimeout(500);
  await p.evaluate(()=>__G.toggleFoot());await p.waitForTimeout(2500);
  if(s.at)await p.evaluate(at=>{const w=__G.walker;if(at==='tsq'){w.x=__G.TSQ.x+3;w.z=__G.TSQ.z}else{w.x=at[0];w.z=at[1]}},s.at);
  if(s.heading!=null)await p.evaluate(h=>{__G.walker.h=h},s.heading);
  await p.waitForTimeout(1500);
  if(s.mh)await p.evaluate(async()=>{const T=THREE,{scene,walker}=__G;
   const M=await (await fetch('/mh/model.json')).json();const g2=new T.Group();g2.scale.setScalar(0.1);let mn=1e9;for(const m of M.meshes)for(const q of m.pos)mn=Math.min(mn,q[1]);const K=new T.Group();g2.position.y=-mn*0.1+0.01;K.add(g2);
   const bones=[],BB={};for(const bd of M.bones){const bn=new T.Bone();bn.name=bd.name;const ph=bd.parent?M.bones.find(x=>x.name===bd.parent).head:[0,0,0];bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);if(bd.parent)BB[bd.parent].add(bn);else g2.add(bn);BB[bd.name]=bn;bones.push(bn)}
   g2.updateWorldMatrix(true,true);const skel=new T.Skeleton(bones);const L=new T.TextureLoader();let pend=0;
   await new Promise(res=>{for(const m of M.meshes){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);g.computeVertexNormals();
    g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
    pend++;const t=L.load('/mh/'+m.tex,()=>{if(--pend==0)res()});t.encoding=T.sRGBEncoding;
    const mat=new T.MeshStandardMaterial({map:t,skinning:true,roughness:m.name=='eyes'?0.2:0.75,side:(m.alpha||['teeth','tongue','shorts','tee','cap'].includes(m.name))?T.DoubleSide:T.FrontSide,transparent:m.alpha,alphaTest:m.alpha?0.35:0,depthWrite:!m.alpha||m.name=='hair'});
    if(m.name=='tee'){mat.emissive=new T.Color(0x2a2a2a);mat.emissiveMap=t}
    if(m.name=='body'){mat.emissive=new T.Color(0x120503);mat.emissiveMap=t}
    if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3));mat.vertexColors=true}
    if(m.name=='hair'){mat.transparent=false;mat.alphaTest=0.55;mat.depthWrite=true}
    const me=new T.SkinnedMesh(g,mat);me.frustumCulled=false;me.renderOrder=m.order||0;g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld)}});
   const qa=(ax,d)=>new T.Quaternion().setFromAxisAngle(ax,d*Math.PI/180),Z=new T.Vector3(0,0,1);
   // 서 있는 자세(2026-12-06 사용자 "조금만": 팔꿈치·손 펴고 다리 조금 모음). gallery.js setPose의 팔 값 raise -31·fwd 4·elbow 6·twist 20과 같은 계산
   {const Y=new T.Vector3(0,1,0),bd=n=>M.bones.find(x=>x.name===n),dir=n=>{const b=bd(n);return new T.Vector3(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2]).normalize()};
    for(const s of ['l','r']){const sg=s=='l'?1:-1,U=dir('upperarm_'+s),E=U.clone().cross(Z);
     const A=s=='l'?{r:-29,f:6,e:14,t:25}:{r:-30,f:5,e:12,t:22};   // 2026-12-06 사용자 승인(케이 11): 다리 6도·발끝 바깥·손 힘 빼기·팔꿈치 살짝·고개 조금 숙이고 턱 당김
     BB['upperarm_'+s].quaternion.copy(qa(Y,-sg*A.f)).multiply(qa(Z,sg*A.r)).multiply(qa(U,sg*A.t));BB['lowerarm_'+s].quaternion.copy(qa(E,A.e-39));
     BB['thigh_'+s].quaternion.copy(qa(Z,-sg*6)).multiply(qa(Y,sg*4));BB['foot_'+s].quaternion.copy(qa(Z,sg*6)).multiply(qa(Y,sg*6))}
    const X=new T.Vector3(1,0,0);BB.neck_01.quaternion.copy(qa(Y,-1.2)).multiply(qa(X,0.2));BB.head.quaternion.copy(qa(Y,-1.8)).multiply(qa(X,2.4))}
   for(const s of ['l','r'])for(const f of ['index','middle','ring','pinky']){const i=['index','middle','ring','pinky'].indexOf(f),c=12+4*i;const bh=nm=>new T.Vector3(...M.bones.find(x=>x.name===nm).head);const kn=bh('pinky_01_'+s).sub(bh('index_01_'+s)).normalize();const sg=s=='l'?1:-1;for(const [j,k] of [['01',.9],['02',1.1],['03',.8]])BB[f+'_'+j+'_'+s].quaternion.copy(qa(kn,sg*c*k))}
   scene.add(K);window.__K=K;walker.P.root.traverse(o=>{if(o.isMesh)o.visible=false});console.log('LOG mh in');});
  await p.evaluate(v=>{const {walker}=__G;const T=THREE;window.__beforeRender=cam=>{if(window.__K){__K.position.set(walker.x,walker.y,walker.z);__K.rotation.y=walker.h;}
    if(v==='close'){const fx=Math.sin(walker.h),fz=Math.cos(walker.h),a=walker.h+0.5;cam.position.set(walker.x+Math.sin(a)*3.6,walker.y+1.35,walker.z+Math.cos(a)*3.6);cam.lookAt(walker.x,walker.y+0.95,walker.z);}}},s.view||'game');
  await p.waitForTimeout(1200);
  await p.screenshot({path:`${OUT}_${String(n++).padStart(2,'0')}.png`});await ctx.close()}
 await b.close()})();
