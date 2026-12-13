// 여러 모델을 한 장면에(사진 전용, 스크래치). node group.js <REPO> <OUT> <spec.json>
// env: MHDIRS=dir0,dir1,...  MODELS=m0.json,m1.json,...  VW VH
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const [,,REPO,OUT,SPEC]=process.argv;const VW=+(process.env.VW||720),VH=+(process.env.VH||1080);
const DIRS=process.env.MHDIRS.split(','),MODELS=process.env.MODELS.split(',');const GD=process.env.GD;
const types={'.html':'text/html','.js':'application/javascript','.json':'application/json','.png':'image/png','.jpg':'image/jpeg'};
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:VW,height:VH}});
 p.on('pageerror',e=>console.log('E',e.message));p.on('console',m=>{if(m.text().startsWith('LOG'))console.log(m.text())});
 await p.route('http://local/**',r=>{let u=new URL(r.request().url()).pathname;let f;const mm=u.match(/^\/mh(\d+)\/(.*)$/);
   if(mm)f=path.join(DIRS[+mm[1]],mm[2]);else if(u==='/'||u==='/index.html')f=path.join(GD,'page.html');else f=path.join(REPO,u);
   if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)})});
 await p.goto('http://local/index.html');await p.waitForTimeout(1000);
 await p.evaluate(async({MODELS,VW,VH,process_env_GSOFT,process_env_GNOSELF,process_env_GHAIR2,process_env_GHAIRR})=>{
  const T=THREE,W=VW,H=VH;document.body.innerHTML='';const cv=document.createElement('canvas');cv.style.cssText='position:fixed;left:0;top:0;z-index:99999';document.body.appendChild(cv);
  const r=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.outputEncoding=T.sRGBEncoding;
  r.shadowMap.enabled=true;r.shadowMap.type=process_env_GSOFT?T.PCFShadowMap:T.PCFSoftShadowMap;
  const sc=new T.Scene();sc.background=new T.Color(0xbcd4ea);sc.fog=new T.Fog(0xbcd4ea,10,26);
  const hemi=new T.HemisphereLight(0xffffff,0x443344,0.45);sc.add(hemi);
  const k=new T.DirectionalLight(0xfff2e6,0.28);k.position.set(3,6,8);sc.add(k);
  const sideL=new T.DirectionalLight(0xffffff,0.75);sideL.position.set(-7,4,4);sc.add(sideL,sideL.target);
  sideL.castShadow=true;sideL.shadow.mapSize.set(4096,4096);Object.assign(sideL.shadow.camera,{left:-3,right:3,top:3,bottom:-3,near:0.5,far:25});sideL.shadow.camera.updateProjectionMatrix();sideL.shadow.bias=-0.0004;sideL.shadow.normalBias=0.03;if(process_env_GSOFT)sideL.shadow.radius=+process_env_GSOFT;
  const rim=new T.DirectionalLight(0xe8f0ff,0.45);rim.position.set(2,3.5,-6);sc.add(rim);
  const fill=new T.DirectionalLight(0xfff4ea,0.35);fill.position.set(6,3,-2);sc.add(fill);
  const floor=new T.Mesh(new T.PlaneGeometry(40,40),new T.MeshStandardMaterial({color:0x84868f,roughness:0.9,metalness:0}));floor.rotation.x=-Math.PI/2;floor.receiveShadow=true;sc.add(floor);
  const D2R=Math.PI/180,V=(x,y,z)=>new T.Vector3(x,y,z),qa=(ax,deg)=>new T.Quaternion().setFromAxisAngle(ax.clone().normalize(),deg*D2R);
  const X=V(1,0,0),Y=V(0,1,0),Z=V(0,0,1);
  const L=new T.TextureLoader();
  const load=async(i,MODEL)=>{
   const M=await (await fetch('/mh'+i+'/'+MODEL)).json();const g2=new T.Group();g2.scale.setScalar(0.1);{let mn=1e9;for(const m of M.meshes)if(m.name=='body')for(const p of m.pos)mn=Math.min(mn,p[1]);g2.userData.y0=-mn*0.1+0.003;g2.position.y=g2.userData.y0}sc.add(g2);
   const bones=[],BB={};for(const bd of M.bones){const bn=new T.Bone();bn.name=bd.name;const ph=bd.parent?M.bones.find(x=>x.name===bd.parent).head:[0,0,0];
    bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);if(bd.parent)BB[bd.parent].add(bn);else g2.add(bn);BB[bd.name]=bn;bones.push(bn)}
   g2.updateWorldMatrix(true,true);const skel=new T.Skeleton(bones);const morphMeshes=[];const fixes=[];let pend=0;
   await new Promise(res=>{for(const m of M.meshes){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
    const mk=m.morph?Object.keys(m.morph):[];if(mk.length){g.morphAttributes.position=mk.map(k=>{const a=new Float32Array(m.pos.length*3);const M2=m.morph[k];M2.i.forEach((vi,j)=>{a[vi*3]=M2.d[j*3];a[vi*3+1]=M2.d[j*3+1];a[vi*3+2]=M2.d[j*3+2]});return new T.Float32BufferAttribute(a,3)});g.morphTargetsRelative=true}
    if(m.fix){g.userData.fix=m.fix;g.userData.p0=Float32Array.from(m.pos.flat());fixes.push(g)}
    g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
    pend++;const t=L.load('/mh'+i+'/'+m.tex,()=>{if(--pend==0)res()},undefined,()=>{console.log('LOG notex '+i+' '+m.tex);if(--pend==0)res()});t.encoding=T.sRGBEncoding;t.anisotropy=8;
    const mat=new T.MeshStandardMaterial({map:t,skinning:true,morphTargets:mk.length>0,roughness:m.name=='eyes'?0.2:0.75,side:(m.alpha||['teeth','tongue'].includes(m.name))?T.DoubleSide:T.FrontSide,transparent:m.alpha,alphaTest:m.alpha?0.35:0,depthWrite:!m.alpha||m.name=='hair'});
    if(m.col){const c=[];for(const v of m.col)c.push(v,v,v);g.setAttribute('color',new T.Float32BufferAttribute(c,3));mat.vertexColors=true}
    if(m.nrm){pend++;mat.normalMap=L.load('/mh'+i+'/'+m.nrm,()=>{if(--pend==0)res()});mat.normalScale.set(0.8,0.8)}
    if(m.name=='body'){mat.roughness=0.52;mat.emissive=new T.Color(0x120503);mat.emissiveMap=t}
    if(['tiara','gear','earrings'].includes(m.name)){mat.metalness=0.4;mat.roughness=0.3}
    const add=(mt,ord)=>{const me=new T.SkinnedMesh(g,mt);me.name=m.name;me.frustumCulled=false;me.renderOrder=ord;me.castShadow=!['hair','lashes','brows','eyes','teeth','tongue'].includes(m.name);me.receiveShadow=m.name!='eyes'&&!process_env_GNOSELF;g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld);if(mk.length){me.morphTargetInfluences=mk.map(()=>0);morphMeshes.push([me,mk])}};
    /* 머리카락 밑면 그늘(2026-12-13 어려운 일 17): 겹 끝이 들린 곳의 밑면이 법선이 뒤집혀 어둡게 찍혀 조각처럼 보였다.
       앞면·뒷면을 따로 그리고 뒷면은 법선을 미리 뒤집어 앞면과 같은 밝기로 칠한다. GHAIR2=0이면 예전(양면 한 번에) */
    if(m.name=='hair'){mat.roughness=process_env_GHAIRR;   /* 머리카락 윤기: GHAIRR(기본 0.82 = 2026-12-13 사용자 선택 C "윤기 아주 약하게", 예전 0.42, 클수록 윤기 없음) */
     mat.transparent=false;mat.alphaTest=0.55;mat.depthWrite=true;const soft=mat.clone();soft.transparent=true;soft.alphaTest=0.04;soft.depthWrite=false;
     if(process_env_GHAIR2){const gb=g.clone();const na=gb.attributes.normal.array;for(let q=0;q<na.length;q++)na[q]=-na[q];
      const g0=g;for(const [mt,ord] of [[soft,5],[mat,m.order]]){mt.side=T.FrontSide;const bk=mt.clone();bk.side=T.BackSide;
       const me=new T.SkinnedMesh(gb,bk);me.name=m.name;me.frustumCulled=false;me.renderOrder=ord;me.castShadow=false;me.receiveShadow=false;g2.add(me);me.updateMatrixWorld(true);me.bind(skel,me.matrixWorld)}}
     add(soft,5)}
    add(mat,m.order)}});
   const bd=n=>M.bones.find(x=>x.name===n);
   const dir=n=>{const b=bd(n);return V(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2]).normalize()};
   const len=n=>{const b=bd(n);return V(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2]).length()};
   const U={l:dir('upperarm_l'),r:dir('upperarm_r')},FA={l:dir('lowerarm_l'),r:dir('lowerarm_r')};
   const ELB={l:U.l.clone().cross(Z),r:U.r.clone().cross(Z)};const LEG=len('thigh_l')+len('calf_l');const pel0=BB.pelvis.position.clone();
   const setPose=(P)=>{
    for(const n in BB)BB[n].quaternion.identity();
    const k=P.knee||0,dx=P.dx||0,ab=Math.atan2(-dx,LEG)/D2R;const kl=k+(P.kneeL||0),kr=k+(P.kneeR||0);
    const drop=LEG*(1-Math.cos(Math.max(kl,kr)*D2R))*0.5+LEG*(1-Math.cos(Math.min(kl,kr)*D2R))*0.5;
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
   return {g2,BB,M,morphMeshes,setPose,fixes};
  };
  const MS=[];for(let i=0;i<MODELS.length;i++)MS.push(await load(i,MODELS[i]));
  const cam=new T.PerspectiveCamera(30,W/H,.05,100);
  window.__S={sc,r,T,W,H,qa,X,Y,Z,D2R,cam,MS,sideL,k,floor};
  /* 표정 법선(2026-12-13 신체오류수정1): 표정(morph)은 모양만 바꾸고 법선은 그대로라 감은 눈꺼풀이 안쪽 면 그늘(붉고 어둡게)로 보였다.
     그리기 직전에 표정이 바뀐 조각만 '표정 넣은 모양의 법선 - 처음 모양의 법선'을 원래 법선에 더한다. FACEN=0이면 끔 */
  const fnorm=(g,pos)=>{const t=new T.BufferGeometry();t.setAttribute('position',new T.BufferAttribute(pos,3));t.setIndex(g.index);t.computeVertexNormals();return t.attributes.normal.array};
  const MN=()=>{if(window.FACEN===0)return;for(const m of MS)for(const [me,mk] of m.morphMeshes){const g=me.geometry,inf=me.morphTargetInfluences,key=inf.map(v=>v.toFixed(3)).join(',');
    if(g.userData.fk===key)continue;g.userData.fk=key;const P0=g.attributes.position.array,N=g.attributes.normal;
    if(!g.userData.n0){g.userData.n0=N.array.slice();g.userData.c0=fnorm(g,g.userData.p0||P0)}
    const n0=g.userData.n0,c0=g.userData.c0,out=N.array;if(!inf.some(v=>Math.abs(v)>1e-4)&&!g.userData.fa){out.set(n0);N.needsUpdate=true;continue}
    const P=P0.slice(),MA=g.morphAttributes.position;inf.forEach((w,j)=>{if(Math.abs(w)<1e-4)return;const d=MA[j].array;for(let q=0;q<P.length;q++)P[q]+=d[q]*w});
    const c=fnorm(g,P);for(let q=0;q<out.length;q+=3){let x=n0[q]+c[q]-c0[q],y=n0[q+1]+c[q+1]-c0[q+1],z=n0[q+2]+c[q+2]-c0[q+2];const l=Math.hypot(x,y,z)||1;out[q]=x/l;out[q+1]=y/l;out[q+2]=z/l}
    N.needsUpdate=true}};
  /* 겨드랑이 앞 주름 펴기(2026-12-13 어려운 일 17, armpit_fix.py가 만든 m.fix): 위팔을 든 각도(수평 기준)에 맞춰 보정 모양을 섞는다.
     ARMFIX_EL0(기본 -10도)부터 섞기 시작해 보정을 만든 각도(fix.el)에서 다 섞는다. 팔을 내리면 기본 모양 그대로. ARMFIX=0이면 끔 */
  const AFIX=()=>{const v=new T.Vector3(),q=new T.Quaternion(),gq=new T.Quaternion();for(const m of MS)for(const g of m.fixes){const fx=g.userData.fix,ks=Object.keys(fx);m.g2.getWorldQuaternion(gq).invert();
    const ws=ks.map(k=>{if(window.ARMFIX===0)return 0;const f=fx[k],b=m.BB[f.bone];b.updateWorldMatrix(true,false);b.getWorldQuaternion(q);v.fromArray(f.dir).applyQuaternion(q).applyQuaternion(gq);
     const el=Math.asin(Math.max(-1,Math.min(1,v.y)))*180/Math.PI,e0=window.ARMFIX_EL0??-10,u=Math.max(0,Math.min(1,(el-e0)/Math.max(f.el-e0,1)));return +(u*u*(3-2*u)).toFixed(3)});
    const key=ws.join(',');if(g.userData.fxk===key)continue;g.userData.fxk=key;const P=g.attributes.position,out=P.array;out.set(g.userData.p0);
    ks.forEach((k,j)=>{const w=ws[j];if(!w)return;const f=fx[k];for(let n=0;n<f.i.length;n++){const o=f.i[n]*3;out[o]+=f.d[n*3]*w;out[o+1]+=f.d[n*3+1]*w;out[o+2]+=f.d[n*3+2]*w}});
    P.needsUpdate=true;g.userData.fa=ws.some(w=>w>0);g.userData.fk=null}};
  /* 고리 귀걸이가 늘 아래로 늘어지게(2026-12-13 신체오류수정1): 머리에 딱 붙어 있어 눕거나 숙이면 머리 위에 떠 보였다.
     좌우 고리마다 맨 위 점(귀 구멍)을 축으로, 머리가 돈 만큼 반대로 돌려 바닥 쪽을 향하게 한다. EARG=0이면 끔 */
  const EG=()=>{if(window.EARG===0)return;for(const m of MS){const me=m.g2.children.find(o=>o.isMesh&&o.name==='earrings');if(!me)continue;
    const g=me.geometry,A=g.attributes.position;if(!g.userData.p0){const p0=A.array.slice(),cl=[[],[]];for(let i=0;i<p0.length/3;i++)cl[p0[3*i]>0?0:1].push(i);
      g.userData.p0=p0;g.userData.cl=cl.filter(ix=>ix.length).map(ix=>{let t=ix[0];for(const i of ix)if(p0[3*i+1]>p0[3*t+1])t=i;return {ix,pv:new T.Vector3(p0[3*t],p0[3*t+1],p0[3*t+2])}})}
    const hb=m.BB.head;hb.updateWorldMatrix(true,false);const q=hb.getWorldQuaternion(new T.Quaternion());
    const dl=new T.Vector3(0,-1,0).applyQuaternion(q.clone().invert());const R=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,-1,0),dl);
    const p0=g.userData.p0,out=A.array,v=new T.Vector3();
    /* 눕히기(2026-12-13 신체오류수정2, 사용자 선택): 머리가 많이 기울면(EARLAY 기본 [60,80]도) 고리를 바닥에 눕힘 — 고리 면이 바닥과 나란하게,
       고리가 머리 바깥쪽으로 펼쳐지게. 바로 누워 위에서 찍을 때 옆면만 보여 금색 판처럼 보이던 것. EARLAY=0이면 끔 */
    const tl=Math.acos(Math.max(-1,Math.min(1,-dl.y)))*180/Math.PI,EL=window.EARLAY===0?null:(window.EARLAY||[60,80]);
    let wl=EL?Math.max(0,Math.min(1,(tl-EL[0])/Math.max(EL[1]-EL[0],1))):0;wl=wl*wl*(3-2*wl);
    for(const c of g.userData.cl){
     if(!c.n0){let a=null,da=-1;for(const i of c.ix){v.set(p0[3*i],p0[3*i+1],p0[3*i+2]).sub(c.pv);if(v.length()>da){da=v.length();a=v.clone()}}
      const an=a.clone().normalize(),b=new T.Vector3(),u=new T.Vector3();let db=-1;for(const i of c.ix){u.set(p0[3*i],p0[3*i+1],p0[3*i+2]).sub(c.pv);u.addScaledVector(an,-u.dot(an));if(u.length()>db){db=u.length();b.copy(u)}}
      c.n0=new T.Vector3().crossVectors(an,b).normalize();c.hc0=a.multiplyScalar(0.5)}
     /* 위쪽 귀(옆으로 누웠을 때 하늘 쪽 귀)는 눕히지 않음: 두 귀 가운데보다 하늘 쪽으로 0.2~0.45(모델 단위) 넘게 있으면 줄임. 아니면 고리가 머리 위에 후광처럼 뜸 */
     const mid=new T.Vector3();for(const cc of g.userData.cl)mid.add(cc.pv);mid.multiplyScalar(1/g.userData.cl.length);
     let eu=1-Math.max(0,Math.min(1,(-v.copy(c.pv).sub(mid).dot(dl)-0.2)/0.25));eu=eu*eu*(3-2*eu);const wl2=wl*eu;
     let RR=R;if(wl2>0){const n1=c.n0.clone().applyQuaternion(R),h1=c.hc0.clone().applyQuaternion(R),sg=Math.sign(c.pv.x)||1;let best=null,bx=-1e9;
      for(const tg of [dl,dl.clone().negate()]){const Q=new T.Quaternion().setFromUnitVectors(n1,tg),x=h1.clone().applyQuaternion(Q).x*sg;if(x>bx){bx=x;best=Q}}
      RR=new T.Quaternion().slerp(best,wl2).multiply(R)}
     for(const i of c.ix){v.set(p0[3*i],p0[3*i+1],p0[3*i+2]).sub(c.pv).applyQuaternion(RR).add(c.pv);out[3*i]=v.x;out[3*i+1]=v.y;out[3*i+2]=v.z}}
    A.needsUpdate=true}};
  /* 누우면 아래쪽 머리카락 끝 집어넣기(2026-12-13 신체오류수정2): 머리카락은 굳은 껍질(hair_rigid.py)이라 옆으로 누우면 아래쪽 단발 끝이
     팔·바닥을 뚫고 나와 가는 띠(날개)처럼 보였다. 머리가 기운 만큼(HTUCK_A 기본 [35,60]도) 아래쪽(땅 방향)으로 머리 살갗이 닿는 자리보다
     더 나간 머리카락 점을 머리 가운데 쪽으로 부드럽게 당겨 얼굴·머리 안으로 숨긴다. HTUCK=0이면 끔, HTUCK_M(기본 0.25 모델 단위≈2.5cm, 케이 단발 끝이 0.18에서도 조금 남음), HTDBG=1이면 값 LOG.
     아래쪽 끝 늘어뜨리기: 머리가 기울면 머리카락 아래쪽(선 자세 기준 귀 아래 단발 끝)일수록 땅 쪽으로 옮김(HDROOP 기본 0=끔, 해 보니 겹 가장자리가 드러나 나빠짐).
     아래쪽 끝 붙이기: 머리가 기울면 귀 아래 단발 끝일수록 머리 가운데 세로축 쪽으로 오므림(HHUG 기본 0=끔. 0.12는 바로 누운 얼굴에서 조금 낫지만 옆으로 누우면 위쪽 귀걸이가 머리카락 밖으로 드러나 끔) 닿는 자리에서 남기는 여유 */
  const HTS=new Map();const HT=()=>{if(window.HTUCK===0)return;const up=new T.Vector3(),d=new T.Vector3(),M4=new T.Matrix4(),v=new T.Vector3();
   for(const m of MS){const hs=m.g2.children.filter(o=>o.isSkinnedMesh&&o.name==='hair');if(!hs.length)continue;const body=m.g2.children.find(o=>o.isSkinnedMesh&&o.name==='body');
    const hb=m.BB.head;hb.updateWorldMatrix(true,false);const me=hs[0],hi=me.skeleton.bones.indexOf(hb);if(hi<0)continue;
    M4.copy(hb.matrixWorld).multiply(me.skeleton.boneInverses[hi]).multiply(me.bindMatrix);const inv=M4.clone().invert();
    up.set(0,1,0).transformDirection(M4);const [a0,a1]=window.HTUCK_A||[35,60];const tilt=Math.acos(Math.max(-1,Math.min(1,up.y)))*180/Math.PI;
    let w=Math.max(0,Math.min(1,(tilt-a0)/Math.max(a1-a0,1)));w=w*w*(3-2*w);d.set(0,-1,0).transformDirection(inv);
    for(const g of new Set(hs.map(o=>o.geometry))){const A=g.attributes.position;
     /* 조각마다 상태는 Map에(앞면·뒷면 조각이 userData를 같이 씀). 다른 도구(haircol.js HAIRCOL, PLACE 되돌림)가 점을 바꿨으면 그것을 새 바탕으로 삼는다 */
     let st=HTS.get(g);const out=A.array;
     if(!st){const c=new T.Vector3();let ym=1e9;for(let i=0;i<out.length;i+=3){c.x+=out[i];c.y+=out[i+1];c.z+=out[i+2];ym=Math.min(ym,out[i+1])}st={c:c.divideScalar(out.length/3),ym,base:null,last:null};HTS.set(g,st)}
     let ch=!st.last;if(st.last)for(let i=0;i<out.length;i++)if(out[i]!==st.last[i]){ch=true;break}
     if(ch)st.base=out.slice();
     if(w<=0){if(st.last){out.set(st.base);A.needsUpdate=true;st.last=null}continue}
     const p0=st.base,c=st.c;
     if(!body.userData.hsk){const bg=body.geometry,SI=bg.attributes.skinIndex,SW=bg.attributes.skinWeight,BP=bg.attributes.position.array,bi=body.skeleton.bones.indexOf(hb),ix=[];
      for(let i=0;i<SI.array.length/4;i++){let s=0;for(let k=0;k<4;k++)if(SI.array[4*i+k]===bi)s+=SW.array[4*i+k];if(s>0.9)ix.push(BP[3*i],BP[3*i+1],BP[3*i+2])}body.userData.hsk=ix}
     const hk=body.userData.hsk;let s0=-1e9;for(let i=0;i<hk.length;i+=3){const s=(hk[i]-c.x)*d.x+(hk[i+1]-c.y)*d.y+(hk[i+2]-c.z)*d.z;if(s>s0)s0=s}
     const L=s0-(window.HTUCK_M??0.25),Wd=0.08;
     if(window.HTDBG){let mn=1e9,mx=-1e9;for(let i=0;i<p0.length;i+=3){const t=(p0[i]-c.x)*d.x+(p0[i+1]-c.y)*d.y+(p0[i+2]-c.z)*d.z;mn=Math.min(mn,t);mx=Math.max(mx,t)}console.log('LOG ht tilt '+tilt.toFixed(0)+' w '+w.toFixed(2)+' s0 '+s0.toFixed(3)+' hair '+mn.toFixed(3)+'..'+mx.toFixed(3)+' n '+hk.length/3)}
     const G=(window.HDROOP??0)*w,H=(window.HHUG??0)*w,dx=d.x,dz=d.z,yr=Math.max(c.y-st.ym,1e-3);
     for(let i=0;i<p0.length;i+=3){let t=Math.max(0,Math.min(1,(c.y-p0[i+1])/yr));const t2=t*Math.sqrt(t),hg=1-H*t2,dg=t2*G;
      v.set((p0[i]-c.x)*hg+dx*dg,p0[i+1]-c.y,(p0[i+2]-c.z)*hg+dz*dg);const s=v.dot(d),k0=L-Wd;let f=1;
      if(s>k0){const s2=k0+Wd*(1-Math.exp(-(s-k0)/Wd));f=1+(s2/s-1)*w}out[i]=c.x+v.x*f;out[i+1]=c.y+v.y*f;out[i+2]=c.z+v.z*f}
     A.needsUpdate=true;st.last=out.slice()}}};
  {const _rr=r.render.bind(r);r.render=(a,b)=>{AFIX();MN();EG();HT();_rr(a,b)}}
  window.use=i=>{const m=MS[i];Object.assign(__S,{g2:m.g2,BB:m.BB,M:m.M,morphMeshes:m.morphMeshes});window.setPose=m.setPose};
 },{MODELS,VW,VH,process_env_GSOFT:+(process.env.GSOFT||0),process_env_GNOSELF:process.env.GNOSELF==="1",process_env_GHAIR2:process.env.GHAIR2!=="0",process_env_GHAIRR:+(process.env.GHAIRR||0.82)});   // GSOFT=그림자 번짐 반지름(0: 예전 PCFSoft), GNOSELF=1: 사람 몸에 그림자 안 받음
 const spec=JSON.parse(fs.readFileSync(SPEC,'utf8'));
 await p.evaluate(spec.helpers);
 for(let i=0;i<spec.shots.length;i++){const lg=await p.evaluate(spec.shots[i]);if(lg)console.log(lg);await p.screenshot({path:OUT+'_'+i+'.png'})}
 await b.close()})();
