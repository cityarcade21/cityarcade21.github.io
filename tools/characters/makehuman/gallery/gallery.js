// Gallery renderer (based on dance.js): poses, hands, faces, lighting. Procedural K-pop style dance (original choreography) for the MakeHuman heroine. Renders frames.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,REPO,MH,OUT,MODEL,SPEC]=process.argv;const VW=+(process.env.VW||720),VH=+(process.env.VH||1280);
const types={'.html':'text/html','.js':'application/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg'};
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:VW,height:VH}});
 p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>{if(m.text().startsWith('LOG'))console.log(m.text())});
 await p.route('http://local/**',r=>{let u=new URL(r.request().url()).pathname;let f=u.startsWith('/mh/')?path.join(MH,u.slice(4)):(u==='/'||u==='/index.html')?path.join(__dirname,'page.html'):path.join(REPO,u);
   if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)})});
 await p.goto('http://local/index.html');await p.waitForTimeout(1500);
 await p.evaluate(async({MODEL,VW,VH})=>{
  const T=THREE,W=VW,H=VH;document.body.innerHTML='';const cv=document.createElement('canvas');cv.style.cssText='position:fixed;left:0;top:0;z-index:99999';document.body.appendChild(cv);
  const r=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.outputEncoding=T.sRGBEncoding;
  const sc=new T.Scene();sc.background=new T.Color(0x14131f);sc.fog=new T.Fog(0x14131f,6,16);
  sc.add(new T.HemisphereLight(0xffffff,0x443344,0.7));const k=new T.DirectionalLight(0xfff2e6,0.85);k.position.set(3,6,8);sc.add(k);
  const pk=new T.PointLight(0xff4fa8,1.3,8);pk.position.set(-1.6,2.4,1.2);sc.add(pk);const cy=new T.PointLight(0x40d0ff,1.1,8);cy.position.set(2.8,2.0,-0.8);sc.add(cy);
  const floor=new T.Mesh(new T.PlaneGeometry(30,30),new T.MeshStandardMaterial({color:0x1c1b28,roughness:0.35,metalness:0.3}));floor.rotation.x=-Math.PI/2;sc.add(floor);
  const pan=[];for(let i=0;i<7;i++){const s=new T.Mesh(new T.PlaneGeometry(0.35,2.6),new T.MeshBasicMaterial({color:[0xff2f8f,0x29c9ff,0xb05cff][i%3]}));s.position.set(-3.4+i*1.3,1.9,-5);sc.add(s);pan.push(s)}
  const M=await (await fetch('/mh/'+MODEL)).json();const g2=new T.Group();g2.scale.setScalar(0.1);g2.position.x=0.55;{let mn=1e9;for(const m of M.meshes)for(const p of m.pos)mn=Math.min(mn,p[1]);g2.position.y=-mn*0.1+0.01;}sc.add(g2);
  const bones=[],BB={};for(const bd of M.bones){const bn=new T.Bone();bn.name=bd.name;const ph=bd.parent?M.bones.find(x=>x.name===bd.parent).head:[0,0,0];
    bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);if(bd.parent)BB[bd.parent].add(bn);else g2.add(bn);BB[bd.name]=bn;bones.push(bn)}
  g2.updateWorldMatrix(true,true);const skel=new T.Skeleton(bones);const morphMeshes=[];
  const L=new T.TextureLoader();let pend=0;
  await new Promise(res=>{for(const m of M.meshes){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
   const mk=m.morph?Object.keys(m.morph):[];if(mk.length){g.morphAttributes.position=mk.map(k=>{const a=new Float32Array(m.pos.length*3);const M2=m.morph[k];M2.i.forEach((vi,j)=>{a[vi*3]=M2.d[j*3];a[vi*3+1]=M2.d[j*3+1];a[vi*3+2]=M2.d[j*3+2]});return new T.Float32BufferAttribute(a,3)});g.morphTargetsRelative=true}
   g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
   pend++;const t=L.load('/mh/'+m.tex,()=>{if(--pend==0)res()});t.encoding=T.sRGBEncoding;t.anisotropy=8;
   const mat=new T.MeshStandardMaterial({map:t,skinning:true,morphTargets:mk.length>0,roughness:m.name=='eyes'?0.2:0.75,side:(m.alpha||m.double||['teeth','tongue','shorts','tee','cap'].includes(m.name))?T.DoubleSide:T.FrontSide,transparent:m.alpha,alphaTest:m.alpha?0.35:0,depthWrite:!m.alpha||m.name=='hair'});
   if(m.name=='tee'){mat.emissive=new T.Color(0x3a3a3a);mat.emissiveMap=t}
   if(m.mat){if(m.mat.roughness!=null)mat.roughness=m.mat.roughness;if(m.mat.metalness!=null)mat.metalness=m.mat.metalness;if(m.mat.emissive!=null)mat.emissive=new T.Color(m.mat.emissive);if(m.mat.double)mat.side=T.DoubleSide}   // 조각마다 재질 값(공주 티아라·드레스, 2026-12-11)
   if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3));mat.vertexColors=true}
   if(m.nrm){pend++;mat.normalMap=L.load('/mh/'+m.nrm,()=>{if(--pend==0)res()});mat.normalScale.set(0.8,0.8)}
   const add=(mt,ord)=>{const me=new T.SkinnedMesh(g,mt);me.name=m.name;if(m.mat&&m.mat.roughness!=null)me.userData.rough=m.mat.roughness;me.frustumCulled=false;me.renderOrder=ord;g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld);if(mk.length){me.morphTargetInfluences=mk.map(()=>0);morphMeshes.push([me,mk])}};
   if(m.name=='hair'){mat.roughness=0.42;mat.transparent=false;mat.alphaTest=0.55;mat.depthWrite=true;const soft=mat.clone();soft.transparent=true;soft.alphaTest=0.04;soft.depthWrite=false;add(soft,5)}
   add(mat,m.order)}});
  // ---- pose helpers (all rest local rotations are identity, frames world-aligned at rest)
  const D2R=Math.PI/180,V=(x,y,z)=>new T.Vector3(x,y,z),qa=(ax,deg)=>new T.Quaternion().setFromAxisAngle(ax.clone().normalize(),deg*D2R);
  const X=V(1,0,0),Y=V(0,1,0),Z=V(0,0,1);const bd=n=>M.bones.find(x=>x.name===n);
  const dir=n=>{const b=bd(n);return V(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2]).normalize()};
  const len=n=>{const b=bd(n);return V(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2]).length()};
  const U={l:dir('upperarm_l'),r:dir('upperarm_r')},FA={l:dir('lowerarm_l'),r:dir('lowerarm_r')};
  const ELB={l:U.l.clone().cross(Z),r:U.r.clone().cross(Z)};const LEG=len('thigh_l')+len('calf_l');const pel0=BB.pelvis.position.clone();
  const sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
  window.setPose=(P)=>{ // P: {dx,knee,abd,spine:[x,y,z],head:[x,y,z],arms:{l:{raise,fwd,twist,elbow,wrist},r:{...}},face:{}}
    for(const n in BB)BB[n].quaternion.identity();
    const k=P.knee||0,dx=P.dx||0,ab=Math.atan2(-dx,LEG)/D2R;const kl=k+(P.kneeL||0),kr=k+(P.kneeR||0);
    const drop=LEG*(1-Math.cos(Math.max(kl,kr)*D2R))/1.0*0.5+LEG*(1-Math.cos(Math.min(kl,kr)*D2R))*0.5;
    BB.pelvis.position.set(pel0.x+dx,pel0.y-drop,pel0.z);
    BB.pelvis.quaternion.copy(qa(Y,P.hipTwist||0)).multiply(qa(Z,P.hipRoll||0));
    const pinv=BB.pelvis.quaternion.clone().invert();
    for(const [s,kk] of [['l',kl],['r',kr]]){BB['thigh_'+s].quaternion.copy(pinv).multiply(qa(Z,ab)).multiply(qa(X,-kk));BB['calf_'+s].quaternion.copy(qa(X,2*kk));BB['foot_'+s].quaternion.copy(qa(X,-kk)).multiply(qa(Z,-ab))}
    const sp=P.spine||[0,0,0];for(const n of ['spine_01','spine_02','spine_03'])BB[n].quaternion.copy(qa(Y,sp[1]/3)).multiply(qa(Z,sp[2]/3)).multiply(qa(X,sp[0]/3));
    const hd=P.head||[0,0,0];BB.neck_01.quaternion.copy(qa(Y,hd[1]*0.4)).multiply(qa(Z,hd[2]*0.4)).multiply(qa(X,hd[0]*0.4));BB.head.quaternion.copy(qa(Y,hd[1]*0.6)).multiply(qa(Z,hd[2]*0.6)).multiply(qa(X,hd[0]*0.6));
    for(const s of ['l','r']){const a=(P.arms||{})[s]||{};const sg=s=='l'?1:-1;
      BB['upperarm_'+s].quaternion.copy(qa(Y,-sg*(a.fwd||0))).multiply(qa(Z,sg*(a.raise||0))).multiply(qa(U[s],sg*(a.twist||0)));
      BB['lowerarm_'+s].quaternion.copy(qa(ELB[s],(a.elbow||39)-39)).multiply(qa(FA[s],sg*(a.fore||0)));
      BB['hand_'+s].quaternion.copy(qa(Z,sg*(a.wrist||0)))}
    g2.updateWorldMatrix(true,true);
    const F=P.face||{};for(const [me,mk] of morphMeshes)me.morphTargetInfluences=mk.map(k=>F[k]||0)};
  // ---- choreography: 120 BPM, 12 beats in 6 s
  const lerpP=(A,B,w)=>{if(typeof A==='number')return A+(B-A)*w;if(Array.isArray(A))return A.map((v,i)=>lerpP(v,B[i],w));const o={};for(const kk of new Set([...Object.keys(A),...Object.keys(B)]))o[kk]=lerpP(A[kk]??(typeof B[kk]==='object'?(Array.isArray(B[kk])?B[kk].map(()=>0):{}):0),B[kk]??(typeof A[kk]==='object'?(Array.isArray(A[kk])?A[kk].map(()=>0):{}):0),w);return o};
  const smile={'mouth-corner-puller':0.5,'mouth-elevation':0.1};
  window.pose=(t)=>{const bt=t*2,ph=bt%1,bounce=Math.pow(Math.cos(Math.PI*ph),2);let P;
    if(bt<4){ // A: step-touch sway + alternating chest pumps
      const s=Math.sin(Math.PI*bt/2),q=Math.sin(Math.PI*bt);
      P={dx:0.7*s,knee:6+10*bounce,spine:[4,12*s,-5*s],head:[-4*bounce,-8*s,6*s],hipRoll:7*s,
        arms:{l:{raise:5,fwd:35+25*Math.max(0,q),elbow:100-15*Math.max(0,q),twist:-30,wrist:10},r:{raise:5,fwd:35+25*Math.max(0,-q),elbow:100-15*Math.max(0,-q),twist:-30,wrist:10}},face:smile};
    }else if(bt<8){ // B: diagonal points, other hand on hip
      const side=bt<6?1:-1,hit=sm((bt%2)/0.35);const pt={raise:135*hit+10,fwd:20,elbow:39-30*hit,twist:0,wrist:-10},hip={raise:30,fwd:-30,elbow:100,twist:110,wrist:0};
      P={dx:-0.35*side,knee:8+8*bounce,kneeL:side>0?8:0,kneeR:side<0?8:0,spine:[2,18*side,8*side],head:[-6,14*side,-6*side],hipRoll:-5*side,
        arms:side>0?{r:pt,l:hip}:{l:pt,r:hip},face:{...smile,'mouth-corner-puller':0.6}};
    }else if(bt<11){ // C: arm wave at shoulder height + hip roll
      const w=bt-8,wl=Math.sin(Math.PI*w*1.5),wr=Math.sin(Math.PI*w*1.5-1.2);
      P={dx:0.3*Math.sin(Math.PI*w),knee:7+9*bounce,spine:[0,6*Math.sin(Math.PI*w),6*Math.cos(Math.PI*w)],head:[0,0,-8*Math.sin(Math.PI*w)],hipRoll:7*Math.sin(Math.PI*w),
        arms:{l:{raise:55+15*wl,fwd:5,elbow:45+35*Math.max(0,-wl),twist:-10,wrist:-30*wl},r:{raise:55+15*wr,fwd:5,elbow:45+35*Math.max(0,-wr),twist:-10,wrist:-30*wr}},face:smile};
    }else{ // D: ending pose - hand by cheek, hand on hip, head tilt, wink
      const w=sm((bt-11)/0.4);
      P={dx:-0.2,knee:10,kneeR:10,spine:[3,-12,-6],head:[-5,-10,14],hipRoll:6,
        arms:{r:{raise:72,fwd:68,elbow:158,twist:-40,wrist:30},l:{raise:30,fwd:-30,elbow:100,twist:110,wrist:0}},face:{'mouth-corner-puller':0.75,'mouth-elevation':0.2,'eye-left-closure':w>0.5?0.9:0}};
    }
    return P};
  // blend across section boundaries
  window.frameAt=(t)=>{const bt=t*2;let P=pose(t);for(const e of [4,8,11]){const d=bt-e;if(d>=0&&d<0.3){P=lerpP(pose((e-0.001)/2),P,sm(d/0.3))}}setPose(P)};
  window.__S={sc,r,g2,pan,floor,k,pk,cy,T,W,H,BB,qa,X,Y,Z,D2R,M,morphMeshes};const cam=new T.PerspectiveCamera(30,W/H,.05,100);window.__S.cam=cam;
  window.shot2=()=>{cam.fov=22;cam.aspect=W/H;cam.updateProjectionMatrix();cam.position.set(0.55,1.1,3.6);cam.lookAt(0.55,1.1,0);r.render(sc,cam)};
  window.shot=(t,cx,cy,cz,tx,ty,tz,fov)=>{frameAt(t);{const pb=0.45+0.55*Math.pow(Math.cos(Math.PI*((t*2)%1)),8);pan.forEach((m,i)=>m.material.color.setHex([0xff2f8f,0x29c9ff,0xb05cff][i%3]).multiplyScalar(pb))}cam.fov=fov;cam.aspect=W/H;cam.updateProjectionMatrix();cam.position.set(cx,cy,cz);cam.lookAt(tx,ty,tz);r.render(sc,cam)};
 },{MODEL,VW,VH});
 await p.waitForTimeout(1500);
 const spec=JSON.parse(SPEC[0]=='@'?require('fs').readFileSync(SPEC.slice(1),'utf8'):SPEC);let i=0;
 for(const s of spec){await p.evaluate(s);await p.screenshot({path:OUT+'_'+String(i++).padStart(4,'0')+'.png'})}
 await b.close()})();
