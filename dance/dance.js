/* 댄스경연대회 엉덩이 춤(2026-12-13 사용자 요청 "새로운게임 댄스경연대회": 걸3 케이·베스·세리나가 옷을 바꿔 엉덩이 춤을 추고 평가받아 최고값을 찾음).
   Dance.load(인물 id, 모델 파일) → Promise(모델) / Dance.build(모델) → K / Dance.pose(K, t초, P, dt초)
   P = {speed: 1.40~1.70 (초당 흔드는 횟수, Hz), bounce: 0~1 (탄력도: 박자마다 출렁이며 튕기는 정도)}
   탄력도: 엉덩이 움직임(앞뒤 튕김·좌우 기울기·옆 밀기·위아래)을 용수철로 따라가게 한다. 0 = 부드럽게 바로 따라감, 1 = 박자마다 크게 넘쳤다가 출렁이며 돌아옴.
   기본 자세는 게임 베스 기술(index.html kayShake, HIPS 사용자 선택 B: 무릎 굽혀 앉고 상체 숙여 두 손을 무릎에)과 같다. lib/three.min.js가 먼저 있어야 한다 */
(function(){
const T=THREE,D=Math.PI/180,X=new T.Vector3(1,0,0),Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1);
const q1=new T.Quaternion(),q2=new T.Quaternion(),q3=new T.Quaternion(),v1=new T.Vector3(),v2=new T.Vector3();
const qa=(ax,r)=>q1.setFromAxisAngle(ax,r);
// 자세 값: sq 무릎 굽힘·ln 상체 숙임·pt 엉덩이 앞뒤 튕김·rl 좌우 기울기·tw 비틀기(도), sw 옆 밀기·bb 위아래(모델 단위, 케이 키 약 15.5)
const C={sq:36,ln:34,pt:15,rl:9,tw:6,sw:.32,bb:.42,hand:'knee'};
const cache={};
function load(id,file){const key=id+'/'+file;if(cache[key])return cache[key];const dir='../chars/'+id+'/';
  return cache[key]=fetch(dir+file).then(r=>r.json()).then(M=>new Promise((res,rej)=>{const L=new T.TextureLoader(),MC={};let pend=1;const done=()=>{if(--pend===0)res(M)};M.G=[];
    for(const m of M.meshes){if(/_seat$/.test(m.name))continue;if(id==='kay'&&m.name==='earrings'&&!m.tex)continue;
      const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(m.idx);
      if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
      g.setAttribute('skinIndex',new T.Uint16BufferAttribute(m.skinIndex,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(m.skinWeight,4));
      const hair=m.name==='hair',ds=!!m.alpha||['shorts','tee','suit','skirt','gown','longtee','offjk','offpt'].includes(m.name),k=m.tex+(ds?'|2':'');let mat=MC[k];
      if(!mat){pend++;const t=L.load(dir+m.tex,done,undefined,rej);t.encoding=T.sRGBEncoding;t.anisotropy=4;
        mat=MC[k]=new T.MeshLambertMaterial({map:t,skinning:true,side:ds?T.DoubleSide:T.FrontSide,transparent:!!m.alpha&&!hair,alphaTest:hair?.55:m.alpha?.35:0,depthWrite:!m.alpha||hair,emissive:0x262626,emissiveMap:t})}
      M.G.push({g,mat,order:m.order||0})}
    done()}))}
function build(M){const root=new T.Group(),B={},BD={},bones=[];
  for(const bd of M.bones){const bn=new T.Bone();BD[bd.name]=bd;const ph=bd.parent?BD[bd.parent].head:[0,0,0];bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);(bd.parent?B[bd.parent]:root).add(bn);B[bd.name]=bn;bones.push(bn)}
  root.updateMatrixWorld(true);const sk=new T.Skeleton(bones),len=n=>{const b=BD[n];return Math.hypot(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2])};
  for(const o of M.G){const me=new T.SkinnedMesh(o.g,o.mat);me.frustumCulled=false;me.renderOrder=o.order;root.add(me);me.updateMatrixWorld(true);me.bind(sk,me.matrixWorld)}
  let top=-1e9,bot=1e9;for(const m of M.meshes)for(const p of m.pos){if(p[1]>top)top=p[1];if(p[1]<bot)bot=p[1]}
  return {root,B,py:B.pelvis.position.y,px:B.pelvis.position.x,LL:len('thigh_l')+len('calf_l'),top,bot,heel:M.heel||null,s:null}}
// 팔 뼈 bn이 자식 cn 쪽으로 d(몸 기준 방향)를 가리키게(index.html aimBone과 같음)
function aim(K,bn,cn,d,wt){const b=K.B[bn],c=K.B[cn];K.root.updateMatrixWorld(true);b.getWorldPosition(v1);c.getWorldPosition(v2);
  const cur=v2.sub(v1).normalize(),tg=v1.set(d[0],d[1],d[2]).normalize().applyQuaternion(K.root.getWorldQuaternion(q3));
  q1.setFromUnitVectors(cur,tg);b.getWorldQuaternion(q2);q1.multiply(q2);b.parent.getWorldQuaternion(q3).invert();q3.multiply(q1);b.quaternion.slerp(q3,wt)}
// 용수철: 목표 x를 따라가는 값. 고유 박자 w(라디안/초), 감쇠비 z. 1/240초 간격으로 나눠 계산
function spring(S,k,x,w,z,dt){const s=S[k]||(S[k]={p:x,v:0});const n=Math.max(1,Math.round(dt*240)),h=dt/n;
  for(let i=0;i<n;i++){const a=w*w*(x-s.p)-2*z*w*s.v;s.v+=a*h;s.p+=s.v*h}return s.p}
const hit=(x,k)=>Math.tanh(k*x)/Math.tanh(k);   // 사인을 각지게(박자마다 탁 치고 머묾)
function pose(K,t,P,dt){const B=K.B,c=Object.assign({},C,P.c||{}),f=P.speed||1.55,e=Math.max(0,Math.min(1,P.bounce==null?.5:P.bounce)),in1=Math.min(1,t/0.8),ein=in1*in1*(3-2*in1);
  const S=K.s||(K.s={}),ph=t*f*2*Math.PI,w=2*Math.PI*f*2.4,z=1-.86*e;   // 용수철 박자는 춤 박자의 2.4배, 탄력도가 클수록 덜 멈춤
  const sh=1.6+3.4*(1-e);   // 탄력도가 낮으면 목표도 부드럽게, 높으면 각지게 쳐서 튕김이 보이게
  const pt=spring(S,'pt',hit(Math.sin(ph),sh),w,z,dt),rl=spring(S,'rl',hit(Math.sin(ph/2),sh*.6),w*.8,z,dt),
        sw=spring(S,'sw',Math.sin(ph/2),w*.7,Math.min(1,z+.2),dt),bb=spring(S,'bb',Math.abs(Math.sin(ph)),w,z,dt);
  const sq=c.sq*D*ein,ln=c.ln*D*ein,PT=c.pt*D*pt*ein,RL=c.rl*D*rl*ein,TW=c.tw*D*Math.sin(ph/2)*ein,SW=c.sw*sw*ein,BB=c.bb*bb*ein,LL=K.LL;
  B.pelvis.position.y=K.py-LL*(1-Math.cos(sq))-BB;B.pelvis.position.x=K.px+SW;
  B.pelvis.quaternion.setFromAxisAngle(Y,TW).multiply(qa(Z,RL)).multiply(q2.setFromAxisAngle(X,-PT));   // -PT: 엉덩이를 뒤로 내밂
  const la=Math.asin(Math.max(-.5,Math.min(.5,SW/LL)));
  for(const sd of ['l','r']){const sg=sd==='l'?1:-1;
    B['thigh_'+sd].quaternion.setFromAxisAngle(Z,-RL-la).multiply(qa(X,-sq+PT)).multiply(q2.setFromAxisAngle(Z,-sg*3*D));
    B['calf_'+sd].quaternion.setFromAxisAngle(X,2*sq);B['foot_'+sd].quaternion.setFromAxisAngle(X,-sq).multiply(qa(Z,la));
    if(K.heel)B['foot_'+sd].quaternion.multiply(qa(X,K.heel.foot*D))}
  B.spine_01.quaternion.setFromAxisAngle(Z,-RL*.7).multiply(qa(X,ln*.6+PT*.8)).multiply(q2.setFromAxisAngle(Y,-TW*.6));
  B.spine_02.quaternion.setFromAxisAngle(Z,-RL*.3).multiply(qa(X,ln*.4));
  B.head.quaternion.setFromAxisAngle(Z,RL*.3).multiply(qa(X,-ln*.5));
  if(c.hand==='knee'){aim(K,'upperarm_r','lowerarm_r',[-.12,-.75,.65],ein);aim(K,'lowerarm_r','hand_r',[.05,-.95,.3],ein);aim(K,'upperarm_l','lowerarm_l',[.12,-.75,.65],ein);aim(K,'lowerarm_l','hand_l',[-.05,-.95,.3],ein)}
  // 가슴 출렁임: 몸통 흔들림을 용수철로 늦게 따라감(게임 kayJig보다 단순)
  if(B.breast_l){const j=spring(S,'bj',bb,w*1.3,.18+.3*(1-e),dt)-bb;for(const sd of ['l','r']){const bn=B['breast_'+sd];if(!bn.r0)bn.r0=bn.position.clone();bn.position.copy(bn.r0);bn.position.y+=j*.25*ein}}
  K.root.updateMatrixWorld(true)}
window.Dance={load,build,pose,C};
})();
