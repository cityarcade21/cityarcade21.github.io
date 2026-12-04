/* 방콕 전용 코드. 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 수쿰윗 로드 위 고가철도(상판·T자 기둥·나나역·아속역), 전철 두 대(양방향)
   - tick(dt): 전철 움직이기(역에 서고, 끝까지 가면 잠깐 쉬었다 다시 온다)
   - mini: 미니맵에 고가철도 연두색 선
   승인 시안 docs/mockups/bangkok_1.png(밤, 고가철도 아래). 실제 노선 이름·상표는 쓰지 않는다. 역 이름판만 영어+태국 글자 */
window.CITY_X=(()=>{
const CX={};
// 고가철도 가운데 선(수쿰윗 로드 두 차도 사이, cities/bangkok/map.js에서 계산). 양 끝은 지도 밖으로 150m 늘려 전철이 안개 속에서 나오게
const LINE=[[100.55183,13.74254],[100.55296,13.74213],[100.55398,13.74157],[100.55473,13.74105],[100.56409,13.73441]];
const STATIONS=[{n:'NANA',th:'นานา',lon:100.5552,lat:13.7405},{n:'ASOK',th:'อโศก',lon:100.5604,lat:13.73705}];
const DECK_Y=11,DECK_T=1.5,DECK_W=9.4,TRACK=2.1;   // 상판 밑면 높이, 두께, 폭, 선로 가운데서 떨어진 거리(m)
let path=null,trains=[],mmLine=[],neonM=null,ENVX=null,lastNight=null;
// 선 위 자리: s(m) -> {x,z,dx,dz}
const mkPath=pts=>{const L=[0];for(let i=1;i<pts.length;i++)L.push(L[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));
  const at=s=>{s=Math.max(0,Math.min(L[L.length-1],s));let i=1;while(i<L.length-1&&L[i]<s)i++;const a=pts[i-1],b=pts[i],seg=L[i]-L[i-1],t=(s-L[i-1])/seg,dx=(b[0]-a[0])/seg,dz=(b[1]-a[1])/seg;
    return {x:a[0]+(b[0]-a[0])*t,z:a[1]+(b[1]-a[1])*t,dx,dz}};
  const near=(x,z)=>{let best=1e9,bs=0;for(let s=0;s<=L[L.length-1];s+=2){const p=at(s),d=Math.hypot(p.x-x,p.z-z);if(d<best){best=d;bs=s}}return bs};
  return {L:L[L.length-1],at,near}};
const merge=(THREE,list)=>{const P=[],N=[],U=[];for(let g of list){if(g.index)g=g.toNonIndexed();P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);U.push(...g.attributes.uv.array)}
  const m=new THREE.BufferGeometry();m.setAttribute('position',new THREE.Float32BufferAttribute(P,3));m.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));m.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));m.computeBoundingSphere();return m};


// 노점 골목(소이): 수쿰윗 로드에서 갈라지는 소이 몇 곳의 앞쪽 110m. 시안 3번(파라솔 노점, 전구 줄, 엉킨 전깃줄)
// 유흥가가 있는 소이 4·23은 넣지 않는다(PO 지시)
const SOIS=['Soi Sukhumvit 11','Soi Sukhumvit 13','Soi Sukhumvit 19','Soi Sukhumvit 12','Soi Sukhumvit 8','Soi Sukhumvit 10','Soi Sukhumvit 15','Soi Sukhumvit 5'];
const soiLines=()=>{const M=window.CITY_MAP;if(!M)return [];const N=M.nodes,nm=M.names,si=nm.indexOf('Sukhumvit Road'),sk=new Set(),out=[];
  M.edges.forEach(e=>{if(e[4]===si){sk.add(e[0]);sk.add(e[1])}});
  const pts=e=>{const q=[[N[2*e[0]]/10,N[2*e[0]+1]/10]];for(let i=7;i+1<e.length;i+=2)q.push([e[i]/10,e[i+1]/10]);q.push([N[2*e[1]]/10,N[2*e[1]+1]/10]);return q};
  for(const name of SOIS){const id=nm.indexOf(name);if(id<0)continue;const es=M.edges.filter(e=>e[4]===id);
    for(const e0 of es){const a=sk.has(e0[0]),b=sk.has(e0[1]);if(!a&&!b)continue;
      let line=pts(e0);if(!a)line.reverse();let end=a?e0[1]:e0[0],used=new Set([e0]),len=0;
      for(let i=1;i<line.length;i++)len+=Math.hypot(line[i][0]-line[i-1][0],line[i][1]-line[i-1][1]);
      while(len<110){const nx=es.find(e=>!used.has(e)&&(e[0]===end||e[1]===end));if(!nx)break;used.add(nx);let q=pts(nx);if(nx[1]===end)q.reverse();end=q===null?end:(nx[0]===end?nx[1]:nx[0]);
        for(let i=1;i<q.length;i++){len+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);line.push(q[i])}}
      out.push({name,w:e0[2]/10,line})}}
  return out};
let bulbM=null;
const buildSois=X=>{const THREE=X.THREE,L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const G={counter:[],top:[],pole:[],umb:[[],[],[],[]],bulb:[],cpole:[]},WIRE=[],R=X.R||Math.random;
  const put=(arr,geo,x,y,z,ry)=>{const o=new THREE.Object3D();o.position.set(x,y,z);if(ry)o.rotation.y=ry;o.updateMatrix();arr.push(geo.clone().applyMatrix4(o.matrix))};
  const cG=new THREE.BoxGeometry(1.8,.95,.9),tG=new THREE.BoxGeometry(1.9,.08,1.0),pG=new THREE.CylinderGeometry(.04,.04,2.3,5),
    uG=new THREE.ConeGeometry(1.45,.55,4,1,true),bG=new THREE.OctahedronGeometry(.1),sbG=new THREE.OctahedronGeometry(.08),cpG=new THREE.CylinderGeometry(.14,.18,8,6);
  const sag=(a,b,y0,y1,dip,n,fn)=>{for(let i=0;i<=n;i++){const t=i/n;fn(a[0]+(b[0]-a[0])*t,y0+(y1-y0)*t-dip*4*t*(1-t),a[1]+(b[1]-a[1])*t,i)}};
  const wire=(a,b,y0,y1,dip)=>{let prev=null;sag(a,b,y0,y1,dip,10,(x,y,z)=>{if(prev)WIRE.push(prev[0],prev[1],prev[2],x,y,z);prev=[x,y,z]})};
  CX.solids=CX.solids||[];
  for(const S of soiLines()){const P=mkPath(S.line),hw=S.w/2,LEN=Math.min(110,P.L);
    // 노점: 양쪽, 15m부터 7~10m 간격
    for(const sd of [-1,1])for(let s=15+R()*4;s<LEN;s+=7+R()*3){const p=P.at(s),off=hw+.9,x=p.x-p.dz*sd*off,z=p.z+p.dx*sd*off;
      if(X.inBuilding(x,z,.8))continue;const ry=Math.atan2(-p.dz,p.dx);
      put(G.counter,cG,x,.48,z,ry);put(G.top,tG,x,1.0,z,ry);put(G.pole,pG,x,1.15,z);
      put(G.umb[Math.floor(R()*4)],uG,x,2.45,z,ry+Math.PI/4);put(G.bulb,bG,x+p.dx*.6,2.05,z+p.dz*.6);
      CX.solids.push([x,z,1.0])}
    // 전봇대와 엉킨 전깃줄: 양쪽 25m마다 기둥, 기둥 사이에 4~6가닥, 가끔 길을 건너는 줄
    const posts={'-1':[],'1':[]};
    for(const sd of [-1,1])for(let s=8;s<LEN+1;s+=25){const p=P.at(s),off=hw+.35,x=p.x-p.dz*sd*off,z=p.z+p.dx*sd*off;put(G.cpole,cpG,x,4,z);posts[sd].push([x,z])}
    for(const sd of [-1,1]){const ps=posts[sd];for(let i=1;i<ps.length;i++){const n=4+Math.floor(R()*3);for(let k=0;k<n;k++)wire(ps[i-1],ps[i],6.2+R()*1.4,6.2+R()*1.4,.4+R()*.9)}}
    for(let i=0;i<posts[-1].length&&i<posts[1].length;i++)if(R()<.6)wire(posts[-1][i],posts[1][Math.min(posts[1].length-1,i+(R()<.5?1:0))],6.5+R(),6.5+R(),.5+R()*.6);
    // 전구 줄: 길을 지그재그로 건너며 10m마다, 1.1m마다 전구
    for(let s=14;s<LEN-6;s+=10){const a=P.at(s),b=P.at(s+10),sd=(Math.round(s/10)%2)?1:-1,off=hw+.3;
      const A=[a.x-a.dz*sd*off,a.z+a.dx*sd*off],B=[b.x+b.dz*sd*off,b.z-b.dx*sd*off],L2=Math.hypot(B[0]-A[0],B[1]-A[1]),n=Math.max(4,Math.round(L2/1.1));
      wire(A,B,5.4,5.4,.9);sag(A,B,5.4,5.4,.9,n,(x,y,z,i)=>{if(i&&i<n)put(G.bulb,sbG,x,y-.12,z)})}}
  const cols=[0xe8452c,0xf2c230,0x2f6fd0,0x2aa35a];
  const add=(arr,m)=>{if(arr.length)X.scene.add(new THREE.Mesh(merge(THREE,arr),m))};
  add(G.counter,L(0xe9e4d6,0x1a1916));add(G.top,L(0x8a5a32,0x120c08));add(G.pole,L(0x555a60));add(G.cpole,L(0x8d8f8c,0x141414));
  G.umb.forEach((a,i)=>add(a,new THREE.MeshLambertMaterial({color:cols[i],emissive:new THREE.Color(cols[i]).multiplyScalar(.25),side:THREE.DoubleSide})));
  bulbM=new THREE.MeshBasicMaterial({color:0xffd27a});add(G.bulb,bulbM);
  if(WIRE.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(WIRE,3));X.scene.add(new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:0x0c0c0e})))}};


// 젖은 길 반사(시안 1·2번): 네온 줄과 간판 불빛이 길에 길게 비친다. 비 오면 진하게, 맑은 밤엔 옅게, 맑은 낮엔 없음
let wetM=[],wetK=null;
const buildWet=X=>{const THREE=X.THREE,R=X.R||Math.random,cols=[0x35e0ff,0xff4fa3,0xffd23f,0xff7a1a,0x7ed957];
  const G=cols.map(()=>[]),flat=(arr,x,z,dx,dz,len,w)=>{const g=new THREE.PlaneGeometry(len,w).rotateX(-Math.PI/2),uv=g.attributes.uv;for(let k=0;k<uv.count;k++){const a=uv.getX(k);uv.setXY(k,uv.getY(k),a)}const o=new THREE.Object3D();o.position.set(x,.09,z);o.rotation.y=Math.atan2(-dz,dx);o.updateMatrix();arr.push(g.applyMatrix4(o.matrix))};
  // 상판 네온 줄 바로 아래 길에 같은 색 줄
  for(let s=0;s<path.L;s+=6){const p=path.at(s+3);for(const sd of [-1,1]){const o=sd*(DECK_W/2-.05);flat(G[sd<0?0:1],p.x-p.dz*o,p.z+p.dx*o,p.dx,p.dz,6,.9)}}
  // 간판 불빛: 수쿰윗 양쪽 인도 가까운 차선과 소이에 짧은 색 줄
  const lines=[{P:path,o:[3.5,11]},...soiLines().map(S=>({P:mkPath(S.line),o:[S.w/2-1.6,S.w/2-.6],lim:110}))];
  for(const {P,o,lim} of lines){const L=Math.min(P.L,lim||1e9);for(let s=4;s<L;s+=1.4+R()*2){const p=P.at(s);for(const sd of [-1,1]){if(R()<.2)continue;const off=sd*(o[0]+R()*(o[1]-o[0]));
    flat(G[Math.floor(R()*cols.length)],p.x-p.dz*off,p.z+p.dx*off,p.dx,p.dz,3+R()*6,.5+R()*.5)}}}
  // 번진 반사 무늬: 폭 방향은 가운데만 밝고, 길이 방향은 끊기며 흔들린다(검정 = 안 보임, 더하기 섞기)
  const [rc,rx]=X.cnv(64,256),img=rx.createImageData(64,256);
  for(let y=0;y<256;y++){const band=.35+.65*Math.abs(Math.sin(y*.11+Math.sin(y*.037)*3))*(R()<.85?1:.3);
    for(let x=0;x<64;x++){const u=(x-31.5)/32,v=Math.max(0,1-u*u*1.3)**2*band*(1-Math.abs(y-128)/140),q=(y*64+x)*4;img.data[q]=img.data[q+1]=img.data[q+2]=Math.round(255*v);img.data[q+3]=255}}
  rx.putImageData(img,0,0);const rTex=new THREE.CanvasTexture(rc);
  cols.forEach((c,i)=>{if(!G[i].length)return;const m=new THREE.MeshBasicMaterial({color:c,map:rTex,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false});
    const mesh=new THREE.Mesh(merge(THREE,G[i]),m);mesh.renderOrder=1;mesh.visible=false;X.scene.add(mesh);wetM.push(mesh)})};
const wetTick=()=>{const E=ENVX&&ENVX.ENV;if(!E||!wetM.length)return;const rain=E.wx==='rain'||E.wx==='storm',k=(rain?(E.night?.8:.3):E.night?.25:0)+'';
  if(k===wetK)return;wetK=k;const a=+k;for(const m of wetM){m.visible=a>0;m.material.opacity=a}};


// 비 올 때 행인 우산(시안 2번, 엔진이 행인을 init 뒤에 만들므로 첫 프레임들에서 만든다): 엔진 XAPI.PED(길 행인 InstancedMesh)의 머리 자리를 읽어 60%에게 우산을 씌운다. 쓰러진 사람(머리 1m 아래)은 뺀다
let UMB=null;
const buildUmb=X=>{const THREE=X.THREE,P=X.PED;if(!P||!P.head)return;const n=P.head.instanceMatrix.count;
  const cone=new THREE.ConeGeometry(.6,.3,8,1,true).translate(0,.15,0),pole=new THREE.CylinderGeometry(.015,.015,.55,4).translate(0,-.27,0),g=merge(THREE,[cone,pole]);
  const m=new THREE.InstancedMesh(g,new THREE.MeshLambertMaterial({color:0xffffff,side:THREE.DoubleSide}),n);m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);m.frustumCulled=false;m.visible=false;
  const cols=[0x1d1f24,0x1d1f24,0xd7262e,0x2a6fb0,0xf2c230,0x14945a,0xe83e8c,0xe8e4d8];
  const use=[];for(let i=0;i<n;i++){use.push(Math.random()<.6);m.setColorAt(i,new THREE.Color(cols[Math.floor(Math.random()*cols.length)]))}
  X.scene.add(m);UMB={m,P,use,n,M:new THREE.Matrix4(),Z:new THREE.Matrix4().makeScale(0,0,0)}};
let umbTry=0;
const umbTick=()=>{if(!UMB){if(umbTry++<300&&ENVX){try{buildUmb(ENVX)}catch(e){}}if(!UMB)return}const E=ENVX.ENV,rain=E&&(E.wx==='rain'||E.wx==='storm');UMB.m.visible=!!rain;if(!rain)return;
  const H=UMB.P.head,a=H.instanceMatrix.array,cnt=H.count;
  for(let i=0;i<UMB.n;i++){const y=a[i*16+13];if(i>=cnt||!UMB.use[i]||y<1){UMB.m.setMatrixAt(i,UMB.Z);continue}
    UMB.M.makeTranslation(a[i*16+12],y+.5,a[i*16+14]);UMB.m.setMatrixAt(i,UMB.M)}
  UMB.m.instanceMatrix.needsUpdate=true};


// 명소(2026-12-04 승인 시안 docs/mockups/bangkok_landmarks.html 1·2·3번)
// 건물 윤곽의 가운데·긴 쪽 방향·폭
const foot=P=>{let x=0,z=0;for(const p of P){x+=p[0];z+=p[1]}x/=P.length;z/=P.length;let best=0,ang=0;
  for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L>best){best=L;ang=Math.atan2(b[1]-a[1],b[0]-a[0])}}
  const c=Math.cos(ang),sn=Math.sin(ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=(p[0]-x)*c+(p[1]-z)*sn,v=-(p[0]-x)*sn+(p[1]-z)*c;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  return {x:x+c*(u0+u1)/2-sn*(v0+v1)/2,z:z+sn*(u0+u1)/2+c*(v0+v1)/2,w:u1-u0,d:v1-v0,ang}};
// 1번 고층 3동: 건물은 엔진 그대로 두고 꼭대기·벽에 덧붙인다
const lmDeco=(lm,b,X)=>{const s=lm.shape;(window.__bkLm=window.__bkLm||[]).push([lm.n,Math.round(b.h)]);if(s!=='crown'&&s!=='led'&&s!=='twin')return;const THREE=X.THREE,f=foot(b.pts),g=new THREE.Group(),w=f.w,d=f.d,
    bxm=(W,H,D,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(W,H,D),m);o.position.set(x,y,z);g.add(o);return o};
  if(s==='crown'){   // 하늘색 층층 왕관
    const a=new THREE.MeshBasicMaterial({color:0x35e0ff}),b2=new THREE.MeshBasicMaterial({color:0x7fefff}),c=new THREE.MeshBasicMaterial({color:0xc8fbff});
    bxm(w*.82,6,d*.82,a,0,3,0);bxm(w*.56,6,d*.56,b2,0,9,0);bxm(w*.3,6,d*.3,c,0,15,0);bxm(.5,10,.5,c,0,23,0)}
  else if(s==='led'){   // 분홍 세로 LED 줄 네 모서리 + 꼭대기 띠
    const m=new THREE.MeshBasicMaterial({color:0xff4fa3});for(const [u,v] of [[1,1],[1,-1],[-1,1],[-1,-1]])bxm(.7,b.h-6,.7,m,u*(w/2+.2),-(b.h-6)/2,v*(d/2+.2));
    bxm(w+.8,2.2,d+.8,new THREE.MeshBasicMaterial({color:0xff7ab8}),0,-1.1,0)}
  else{   // 쌍둥이 지붕: 긴 쪽 둘로 나눈 박공 두 개와 금색 테두리
    const roof=new THREE.MeshLambertMaterial({color:0x1b2a38,emissive:0x0a1016}),gold=new THREE.MeshBasicMaterial({color:0xffd23f});
    for(const k of [-1,1]){const hw=w/4,H=Math.min(14,hw*.9),sh=new THREE.Shape();sh.moveTo(-hw,0);sh.lineTo(0,H);sh.lineTo(hw,0);sh.lineTo(-hw,0);
      const ge=new THREE.ExtrudeGeometry(sh,{depth:d*.9,bevelEnabled:false}).translate(0,0,-d*.45),o=new THREE.Mesh(ge,roof);o.position.x=k*w/4;g.add(o);
      for(const sd of [-1,1]){const L=Math.hypot(hw,H),e=new THREE.Mesh(new THREE.BoxGeometry(L,.6,d*.92),gold);e.position.set(k*w/4+sd*hw/2,H/2,0);e.rotation.z=-sd*Math.atan2(H,hw);g.add(e)}}}
  g.rotation.y=-f.ang;g.position.set(f.x,b.h,f.z);(X.CUR||X.scene).add(g)};
// 지도가 칸(tiles)으로 나중에 불려 엔진의 명소-건물 연결(시작 때 한 번)이 안 되므로, 건물을 만들 때 윤곽 안에 명소 자리가 있으면 꾸민다
const inPoly=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
let LMXZ=null;
CX.building=(b,X)=>{if(!LMXZ)LMXZ=(window.CITY.landmarks||[]).filter(l=>l.shape&&l.shape!=='teak').map(l=>{const [x,z]=X.LL(l.lon,l.lat);return {l,x,z,done:false}});
  for(const o of LMXZ)if(inPoly(b.pts,o.x,o.z))lmDeco(o.l,b,X);return false};   // 칸이 다시 불리면 장식도 다시(칸과 함께 지워진다)
// 2번 티크 가옥: 실제 자리 근처 빈 땅(정원)에 기둥 위 집, 가파른 지붕, 금색 지붕 끝 장식, 둘레 나무
const buildTeak=X=>{const lm=(window.CITY.landmarks||[]).find(l=>l.shape==='teak');if(!lm)return;const THREE=X.THREE,R=Math.random;
  let [x,z]=X.LL(lm.lon,lm.lat),ok=(a,c)=>!X.inBuilding(a,c,7)&&X.roadD(a,c)<-6;
  if(!ok(x,z)){let f=false;for(let r=4;r<=40&&!f;r+=4)for(let k=0;k<16&&!f;k++){const a=x+Math.cos(k/16*6.283)*r,c=z+Math.sin(k/16*6.283)*r;if(ok(a,c)){x=a;z=c;f=true}}}
  const g=new THREE.Group(),L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),wood=L(0x7a4a28,0x140a04),dk=L(0x5a3418,0x0c0602),roofM=L(0x3a2418,0x0a0604),gold=new THREE.MeshBasicMaterial({color:0xe0b040}),win=new THREE.MeshBasicMaterial({color:0xffd27a}),
    bx=(W,H,D,m,px,py,pz)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(W,H,D),m);o.position.set(px,py,pz);g.add(o);return o};
  for(const px of [-4.5,0,4.5])for(const pz of [-2.6,2.6])bx(.35,2.4,.35,dk,px,1.2,pz);
  bx(10,.3,6,dk,0,2.45,0);bx(9.6,2.6,5.6,wood,0,3.9,0);
  for(const px of [-3,3])for(const pz of [-2.81,2.81])bx(1,1.2,.05,win,px,4,pz);
  for(let i=-4;i<=4;i+=2)for(const pz of [-2.82,2.82])bx(.12,2.6,.04,dk,i,3.9,pz);
  // 가파른 박공 지붕(긴 쪽이 x)
  const sh=new THREE.Shape();sh.moveTo(-4,0);sh.lineTo(0,5.2);sh.lineTo(4,0);sh.lineTo(-4,0);
  const rg=new THREE.ExtrudeGeometry(sh,{depth:11,bevelEnabled:false}).translate(0,0,-5.5).rotateY(Math.PI/2),ro=new THREE.Mesh(rg,roofM);ro.position.y=5.15;g.add(ro);
  for(const sd of [-1,1]){const e=new THREE.Mesh(new THREE.BoxGeometry(11.2,.25,.25),gold);e.position.set(0,5.15+2.6,sd*2);e.rotation.x=sd*Math.atan2(5.2,4)*0+0;e.position.y=5.15+2.6;e.position.z=sd*2;g.add(e)}
  for(const px of [-5.6,5.6]){const pole=bx(.22,.22,.22,gold,px,10.6,0);const horn=new THREE.Mesh(new THREE.ConeGeometry(.18,1.4,5),gold);horn.position.set(px+(px>0?.4:-.4),11.1,0);horn.rotation.z=px>0?-.5:.5;g.add(horn)}
  bx(3,.15,1.2,L(0x9a8a6a),0,.08,4.2);   // 계단 앞 길
  // 정원 나무
  const tm=L(0x2f6b3a,0x081a0c),trk=L(0x4a3424);for(let i=0;i<6;i++){const a=i/6*6.283+R()*.5,r=9+R()*3,t=new THREE.Mesh(new THREE.SphereGeometry(2.2+R(),8,6),tm);t.position.set(Math.cos(a)*r,3.4,Math.sin(a)*r);g.add(t);bx(.35,2.4,.35,trk,Math.cos(a)*r,1.2,Math.sin(a)*r)}
  g.position.set(x,0,z);g.rotation.y=R()*.4;X.scene.add(g);CX.solids=CX.solids||[];for(const px of [-4.5,0,4.5])for(const pz of [-2.6,2.6])CX.solids.push([x+px,z+pz,.3])};
// 3번 작은 사당(산프라품): 수쿰윗 양쪽 인도와 소이 입구, 건물 앞 빈자리에 20곳쯤
const buildShrines=X=>{const THREE=X.THREE,R=Math.random,G={post:[],house:[],roof:[],spire:[],flower:[],light:[]},put=(arr,geo,x,y,z,ry)=>{const o=new THREE.Object3D();o.position.set(x,y,z);if(ry)o.rotation.y=ry;o.updateMatrix();arr.push(geo.clone().applyMatrix4(o.matrix))};
  const postG=new THREE.CylinderGeometry(.12,.14,1.3,8),houseG=new THREE.BoxGeometry(.8,.5,.6),roofG=new THREE.ConeGeometry(.62,.55,4),spG=new THREE.ConeGeometry(.06,.45,5),flG=new THREE.OctahedronGeometry(.06),liG=new THREE.BoxGeometry(.3,.2,.04),baseG=new THREE.BoxGeometry(1.1,.1,.9);
  const spots=[],ok=(x,z)=>!X.inBuilding(x,z,.9)&&X.roadD(x,z)<-1.2&&X.roadD(x,z)>-4.5&&spots.every(p=>Math.hypot(p[0]-x,p[1]-z)>40);
  const tryLine=(P,offs,step)=>{for(let s=20;s<P.L-20&&spots.length<22;s+=step){const p=P.at(s);for(const sd of [-1,1])for(const o of offs){const x=p.x-p.dz*sd*o,z=p.z+p.dx*sd*o;if(ok(x,z)){spots.push([x,z,Math.atan2(-p.dz*sd,p.dx*sd)]);break}}}};
  tryLine(path,[13.5,14.5,15.5,16.5],23);for(const S of soiLines())tryLine(mkPath(S.line),[S.w/2+1.6,S.w/2+2.4,S.w/2+3.2],37);
  CX.solids=CX.solids||[];
  for(const [x,z,ry] of spots){put(G.post,baseG,x,.05,z,ry);put(G.post,postG,x,.75,z);put(G.house,houseG,x,1.65,z,ry);put(G.roof,roofG,x,2.17,z,ry+Math.PI/4);put(G.spire,spG,x,2.6,z);
    put(G.light,liG,x+Math.sin(ry)*.31,1.62,z+Math.cos(ry)*.31,ry);
    for(let k=0;k<7;k++){const t=(k/6-.5)*.7,c=Math.cos(ry),sn=Math.sin(ry);put(G.flower,flG,x+c*t+sn*.33,1.38-Math.cos(t*4)*.08,z-sn*t+c*.33)}
    CX.solids.push([x,z,.6])}
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),add=(a,m)=>{if(a.length)X.scene.add(new THREE.Mesh(merge(THREE,a),m))};
  add(G.post,L(0xc9c2b4,0x141210));add(G.house,L(0xefe6cf,0x2a2620));add(G.roof,L(0xd9a82a,0x3a2a08));add(G.spire,L(0xf2c230,0x3a2a08));add(G.flower,L(0xff8a1a,0x401a00));
  shrineM=new THREE.MeshBasicMaterial({color:0xffd27a});add(G.light,shrineM);window.__shrines=spots.length};
let shrineM=null;

CX.init=X=>{const THREE=X.THREE,L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),B=c=>new THREE.MeshBasicMaterial({color:c});
  let pts=LINE.map(([lon,lat])=>X.LL(lon,lat));
  {const ext=(a,b)=>{const d=Math.hypot(a[0]-b[0],a[1]-b[1]);return [a[0]+(a[0]-b[0])/d*150,a[1]+(a[1]-b[1])/d*150]};pts=[ext(pts[0],pts[1]),...pts,ext(pts[pts.length-1],pts[pts.length-2])]}
  path=mkPath(pts);mmLine=pts;
  const conc=L(0x8e8f8a,0x1c1d1f),under=L(0x6d6f70,0x101113),dark=L(0x2a2d33,0x08090b);
  const P={conc:[],under:[],dark:[],glow:[],roof:[]};
  // 상자 하나를 선 방향(dx,dz)으로 돌려 놓기
  const box=(arr,w,h,d,x,y,z,dx,dz,off)=>{const g=new THREE.BoxGeometry(d,h,w),o=new THREE.Object3D();o.position.set(x-dz*(off||0),y,z+dx*(off||0));o.rotation.y=Math.atan2(-dz,dx);o.updateMatrix();arr.push(g.applyMatrix4(o.matrix))};
  // 상판: 8m 조각으로(굽은 곳도 따라가게). 위에 낮은 난간 두 줄
  for(let s=0;s<path.L;s+=8){const p=path.at(s+4);
    box(P.conc,DECK_W,DECK_T,8.05,p.x,DECK_Y+DECK_T/2,p.z,p.dx,p.dz);
    box(P.under,DECK_W-1.2,.3,8.05,p.x,DECK_Y-.15,p.z,p.dx,p.dz);
    for(const sd of [-1,1])box(P.conc,.25,1.1,8.05,p.x,DECK_Y+DECK_T+.55,p.z,p.dx,p.dz,sd*(DECK_W/2-.15))}
  // T자 기둥: 30m마다, 두 차도 사이 빈 땅에만(차도 위면 건너뜀)
  const colG=new THREE.CylinderGeometry(.75,.85,DECK_Y-1.2,12);
  CX.solids=CX.solids||[];
  for(let s=10;s<path.L-10;s+=30){const p=path.at(s);if(X.roadD(p.x,p.z)>-.8)continue;
    const g=colG.clone(),o=new THREE.Object3D();o.position.set(p.x,(DECK_Y-1.2)/2,p.z);o.updateMatrix();P.conc.push(g.applyMatrix4(o.matrix));
    box(P.conc,DECK_W-1,1.2,2.2,p.x,DECK_Y-.6,p.z,p.dx,p.dz);CX.solids.push([p.x,p.z,.9])}
  // 역: 넓은 승강장 층(선로 양옆 승강장, 불 켜진 유리 벽), 둥근 지붕 대신 얕은 지붕 두 장, 아래 대합실 층(길 위를 가로지르는 상자)
  const [sc,sx]=X.cnv(512,256);
  STATIONS.forEach((st,i)=>{const oy=i*128;sx.fillStyle='#0f3d2a';sx.fillRect(0,oy,512,128);sx.fillStyle='#7ed957';sx.fillRect(0,oy,512,10);sx.fillRect(0,oy+118,512,10);
    sx.fillStyle='#fff';sx.textAlign='center';sx.textBaseline='middle';sx.font='900 50px Arial,sans-serif';sx.fillText(st.n,256,oy+46,480);
    sx.font='bold 38px "Noto Sans Thai","Thonburi","Leelawadee UI","Tahoma","Loma",sans-serif';sx.fillText(st.th,256,oy+92,480)});
  const signTex=new THREE.CanvasTexture(sc);signTex.anisotropy=X.aniso;const signM=new THREE.MeshBasicMaterial({map:signTex});
  // 유리 벽: 밤에 따뜻하게 빛나는 창 줄(세로 기둥 사이)
  const [gc,gx]=X.cnv(256,64);gx.fillStyle='#1c2128';gx.fillRect(0,0,256,64);for(let k=0;k<8;k++){gx.fillStyle=k%3?'#ffe2a8':'#fff3d6';gx.fillRect(k*32+3,8,26,48)}
  const glowTex=new THREE.CanvasTexture(gc);glowTex.wrapS=THREE.RepeatWrapping;glowTex.repeat.set(1,1);
  const glowM=new THREE.MeshBasicMaterial({map:glowTex}),roofM=L(0x8f969c,0x1c1e22),SIGNS=[];
  const ST_LEN=110,ST_W=21;
  for(let i=0;i<STATIONS.length;i++){const st=STATIONS[i],[sx0,sz0]=X.LL(st.lon,st.lat),s0=path.near(sx0,sz0),c=path.at(s0);
    st.s=s0;st.x=c.x;st.z=c.z;
    // 승강장 층 바닥(상판보다 넓게)
    box(P.conc,ST_W,DECK_T,ST_LEN,c.x,DECK_Y+DECK_T/2,c.z,c.dx,c.dz);
    box(P.under,ST_W-1,.3,ST_LEN,c.x,DECK_Y-.15,c.z,c.dx,c.dz);
    // 승강장 양옆 유리 벽(빛나는 띠)과 지붕
    for(const sd of [-1,1]){const g=new THREE.PlaneGeometry(ST_LEN,3.2),uv=g.attributes.uv;for(let k=0;k<uv.count;k++)uv.setX(k,uv.getX(k)*ST_LEN/12);
      const o=new THREE.Object3D();o.position.set(c.x-c.dz*sd*ST_W/2,DECK_Y+DECK_T+1.7,c.z+c.dx*sd*ST_W/2);o.rotation.y=Math.atan2(-c.dz,c.dx)+(sd>0?0:Math.PI);o.updateMatrix();P.glow.push(g.applyMatrix4(o.matrix));
      box(P.roof,ST_W/2+1.2,.35,ST_LEN+4,c.x,DECK_Y+DECK_T+4.4+.0,c.z,c.dx,c.dz,sd*(ST_W/4+.3));
      box(P.dark,.3,3.6,ST_LEN,c.x,DECK_Y+DECK_T+1.7,c.z,c.dx,c.dz,sd*(ST_W/2-.3));   // 유리 뒤 벽(낮에 보이는 면)
      // 이름판: 승강장 벽 바깥 양 끝
      for(const e of [-1,1]){const pg=new THREE.PlaneGeometry(9,2.25),uv2=pg.attributes.uv;for(let k=0;k<uv2.count;k++)uv2.setY(k,(1-i*.5)-.5+uv2.getY(k)*.5);
        const po=new THREE.Object3D();po.position.set(c.x+c.dx*e*ST_LEN*.32-c.dz*sd*(ST_W/2+.45),DECK_Y-1.5,c.z+c.dz*e*ST_LEN*.32+c.dx*sd*(ST_W/2+.45));po.rotation.y=Math.atan2(-c.dz,c.dx)+(sd>0?0:Math.PI);po.updateMatrix();SIGNS.push(pg.applyMatrix4(po.matrix))}}
    box(P.roof,1.2,.6,ST_LEN+4,c.x,DECK_Y+DECK_T+4.6,c.z,c.dx,c.dz);   // 지붕 등마루
    // 승강장 층 아래 벽(이름판 붙는 곳): 상판 밑으로 3m 내려온 띠
    for(const sd of [-1,1])box(P.dark,.4,3.4,ST_LEN,c.x,DECK_Y-1.5,c.z,c.dx,c.dz,sd*(ST_W/2+.2));
    // 대합실 층: 길 위를 가로지르는 낮은 상자(가운데 길이 70m, 폭 30m), 아래는 트여 있다
    box(P.conc,30,3,70,c.x,DECK_Y-4.6,c.z,c.dx,c.dz);
    for(const sd of [-1,1]){const g=new THREE.PlaneGeometry(70,1.6),uv=g.attributes.uv;for(let k=0;k<uv.count;k++)uv.setX(k,uv.getX(k)*70/12);
      const o=new THREE.Object3D();o.position.set(c.x-c.dz*sd*15.05,DECK_Y-4.4,c.z+c.dx*sd*15.05);o.rotation.y=Math.atan2(-c.dz,c.dx)+(sd>0?0:Math.PI);o.updateMatrix();P.glow.push(g.applyMatrix4(o.matrix))}}
  // 상판 아래 양쪽 모서리 네온 줄(시안 1번: 한쪽 하늘색, 한쪽 분홍). 밤에만 밝게(tick에서 색을 바꾼다)
  const NE={c:[],p:[]};
  for(let s=0;s<path.L;s+=8){const p=path.at(s+4);for(const sd of [-1,1])box(sd<0?NE.c:NE.p,.18,.18,8.05,p.x,DECK_Y-.05,p.z,p.dx,p.dz,sd*(DECK_W/2-.05))}
  neonM=[new THREE.MeshBasicMaterial({color:0x35e0ff}),new THREE.MeshBasicMaterial({color:0xff4fa3})];
  X.scene.add(new THREE.Mesh(merge(THREE,NE.c),neonM[0]));X.scene.add(new THREE.Mesh(merge(THREE,NE.p),neonM[1]));ENVX=X;
  for(const [k,m] of [['conc',conc],['under',under],['dark',dark],['glow',glowM],['roof',roofM]])if(P[k].length)X.scene.add(new THREE.Mesh(merge(THREE,P[k]),m));
  if(SIGNS.length)X.scene.add(new THREE.Mesh(merge(THREE,SIGNS),signM));
  // 전철: 4량, 은색 몸통에 연두·파랑 띠, 밤에 빛나는 창. 차 하나 20m
  const [tc,tx]=X.cnv(512,128);tx.fillStyle='#d9dcdf';tx.fillRect(0,0,512,128);tx.fillStyle='#1e2a3a';tx.fillRect(0,22,512,52);
  for(let k=0;k<8;k++){tx.fillStyle='#fff1cf';tx.fillRect(k*64+8,28,46,40)}
  tx.fillStyle='#7ed957';tx.fillRect(0,84,512,14);tx.fillStyle='#1f5fbf';tx.fillRect(0,98,512,8);
  const trTex=new THREE.CanvasTexture(tc);trTex.anisotropy=X.aniso;
  const carM=[L(0xc9ccd0,0x202326),L(0xc9ccd0,0x202326),new THREE.MeshBasicMaterial({color:0x2a3a4a}),L(0x3a3d42),new THREE.MeshBasicMaterial({map:trTex}),new THREE.MeshBasicMaterial({map:trTex})];
  const carG=new THREE.BoxGeometry(19.6,3.5,3.0);
  const mkTrain=(side,dir)=>{const cars=[];for(let k=0;k<4;k++){const m=new THREE.Mesh(carG,carM);X.scene.add(m);cars.push(m)}
    return {cars,side,dir,s:dir>0?0:path.L,v:0,state:'wait',t:8+Math.random()*20,stopAt:null}};
  trains=[mkTrain(-1,1),mkTrain(1,-1)];
  trains.forEach(t=>place(t));
  buildSois(X);buildWet(X);buildTeak(X);buildShrines(X);
  window.__bts={sois:soiLines().map(o=>mkPath(o.line)),soiNames:soiLines().map(o=>o.name),path,trains,STATIONS,scene:X.scene,LL:X.LL,roadD:X.roadD};   // 시험용
};
const VMAX=17,ACC=1.1;   // 최고 속도(m/s, 약 60km/h), 가감속
function place(t){const hide=t.state==='wait';
  for(let k=0;k<t.cars.length;k++){const m=t.cars[k];m.visible=!hide;if(hide)continue;
    const s=t.s-t.dir*(k*20+10),p=path.at(s),ox=-p.dz*t.side*TRACK,oz=p.dx*t.side*TRACK;
    m.position.set(p.x+ox,DECK_Y+DECK_T+1.95,p.z+oz);m.rotation.y=Math.atan2(-p.dz,p.dx)}}
CX.tick=dt=>{if(!path)return;dt=Math.min(dt,.1);
  const night=!!(ENVX&&ENVX.ENV&&ENVX.ENV.night);if(night!==lastNight&&neonM){lastNight=night;neonM[0].color.setHex(night?0x35e0ff:0x5f8f99);neonM[1].color.setHex(night?0xff4fa3:0x9a6a80);if(bulbM)bulbM.color.setHex(night?0xffd27a:0xb8a888);if(shrineM)shrineM.color.setHex(night?0xffd27a:0xc8b890)}
  wetTick();umbTick();
  for(const t of trains){
    if(t.state==='wait'){t.t-=dt;if(t.t<=0){t.state='run';t.s=t.dir>0?0:path.L;t.v=VMAX;t.stops=STATIONS.map(s=>s.s).filter(s=>t.dir>0).sort((a,b)=>a-b);if(t.dir<0)t.stops=STATIONS.map(s=>s.s).sort((a,b)=>b-a)}place(t);continue}
    if(t.state==='dwell'){t.t-=dt;if(t.t<=0){t.state='run';t.stops.shift()}place(t);continue}
    // 다음 역 앞에서 서기(앞 차가 승강장 가운데 오도록 역 자리 + 40m에 앞머리)
    const nx=t.stops.length?t.stops[0]+t.dir*40:null,rem=nx==null?1e9:(nx-t.s)*t.dir;
    if(nx!=null&&rem<=t.v*t.v/(2*ACC)+.5){t.v=Math.max(1.2,t.v-ACC*dt*1.2);if(rem<=.6){t.v=0;t.state='dwell';t.t=14}}
    else t.v=Math.min(VMAX,t.v+ACC*dt);
    t.s+=t.dir*t.v*dt;
    if((t.dir>0&&t.s-80>path.L)||(t.dir<0&&t.s+80<0)){t.state='wait';t.t=25+Math.random()*35}
    place(t)}};

// 교통 차량(엔진 훅 CX.spawnTraffic, docs/engine.md): 툭툭, 위아래 두 색 택시, 오토바이 무리, 나머지는 보통 차. 통행은 오른쪽(엔진 그대로)
const TAXI2=[[0xf6c21c,0x2aa35a],[0xf6c21c,0x2aa35a],[0xe8452c,0x2f5fbf],[0xff5fa8,0xff5fa8],[0xff8a1a,0xff8a1a],[0x3b7fd6,0x3b7fd6]];   // [아래, 위]. 노랑·초록이 가장 흔하다
const CAR_COLS=[0xf4f1ea,0xd7d2c8,0x3a3f55,0x8a9099,0x1d1f24,0xb8bec6,0x7a1f2b];
const TUK_COLS=[[0x1f5fbf,0xf2c230],[0x2aa35a,0xf4f1ea],[0xd7262e,0xf2c230],[0x101014,0xff5fa8],[0x0aa5b8,0xf4f1ea]];   // [지붕, 몸통 띠]
const SHIRTS=[0xff7a1a,0xff7a1a,0xf4f1ea,0x2a6fb0,0x14945a,0x3a3f55,0xe83e8c,0xf2c230];   // 주황 조끼는 오토바이 택시
let VM=null;
const vMats=T=>{if(VM)return VM;const L=(c,e)=>new T.MeshLambertMaterial({color:c,emissive:e||0});
  VM={dark:L(0x1b1c20),seat:L(0x5a2a2a),metal:L(0x8d9096),tire:L(0x111114),skin:L(0xc98b62),head:new T.MeshBasicMaterial({color:0xfff4c8}),tail:new T.MeshBasicMaterial({color:0xff2a3a}),col:{}};
  VM.c=c=>VM.col[c]||(VM.col[c]=L(c,new T.Color(c).multiplyScalar(.12)));
  VM.wheel=new T.CylinderGeometry(.3,.3,.18,10).rotateZ(Math.PI/2);VM.bwheel=new T.CylinderGeometry(.32,.32,.1,10).rotateZ(Math.PI/2);return VM};
const bx=(T,par,w,h,d,m,x,y,z)=>{const o=new T.Mesh(new T.BoxGeometry(w,h,d),m);o.position.set(x,y,z);par.add(o);return o};
// 툭툭: 앞바퀴 하나, 뒷바퀴 둘, 천 지붕, 뒤 의자. 앞이 +z
function makeTuk(A){const T=A.THREE,M=vMats(T),[rc,bc]=TUK_COLS[Math.floor(Math.random()*TUK_COLS.length)];
  const g=new T.Group(),inner=new T.Group();g.add(inner);
  bx(T,inner,1.3,.28,2.7,M.c(bc),0,.5,-.1);                     // 바닥
  bx(T,inner,.62,.95,.55,M.c(rc),0,.9,1.05);                    // 앞 덮개
  bx(T,inner,1.32,.5,.9,M.c(rc),0,.9,-1.0);                     // 뒤 몸통
  bx(T,inner,1.2,.12,.6,M.seat,0,.98,-.9);bx(T,inner,1.2,.6,.12,M.seat,0,1.3,-1.25);   // 뒤 의자
  bx(T,inner,.5,.1,.45,M.seat,0,1.0,.25);                        // 운전석
  bx(T,inner,1.5,.14,2.5,M.c(rc),0,1.95,-.15);                  // 지붕
  bx(T,inner,1.52,.1,2.52,M.c(bc),0,1.85,-.15);                 // 지붕 띠
  for(const [x,z] of [[-.6,.85],[.6,.85],[-.6,-1.25],[.6,-1.25]])bx(T,inner,.06,1.0,.06,M.metal,x,1.35,z);
  bx(T,inner,.9,.55,.05,M.dark,0,1.55,.85);                     // 앞 유리 틀
  bx(T,inner,.22,.14,.06,M.head,0,1.15,1.34);
  for(const x of [-.55,.55])bx(T,inner,.16,.1,.04,M.tail,x,.75,-1.47);
  const wf=new T.Group(),wr=new T.Group();wf.position.set(0,.3,1.0);wr.position.set(0,.3,-1.0);inner.add(wf,wr);
  wf.add(new T.Mesh(M.wheel,M.tire));for(const x of [-.58,.58]){const w=new T.Mesh(M.wheel,M.tire);w.position.x=x;wr.add(w)}
  A.scene.add(g);return {g,parts:{inner,wf,wr}}}
// 오토바이와 사람(가끔 뒤에 한 명 더)
function makeBike(A){const T=A.THREE,M=vMats(T),g=new T.Group(),inner=new T.Group();g.add(inner);
  const bc=[0xd7262e,0x1d1f24,0xf4f1ea,0x2a6fb0,0x8a9099][Math.floor(Math.random()*5)];
  bx(T,inner,.28,.42,1.35,M.c(bc),0,.6,0);bx(T,inner,.3,.14,.6,M.seat,0,.88,-.2);bx(T,inner,.62,.05,.05,M.metal,0,1.12,.55);
  bx(T,inner,.14,.1,.05,M.head,0,.85,.72);bx(T,inner,.12,.08,.04,M.tail,0,.72,-.7);
  const rider=(z,sc)=>{const sh=M.c(sc);bx(T,inner,.42,.58,.28,sh,0,1.25,z);bx(T,inner,.36,.18,.5,M.dark,0,.98,z+.1);
    const hd=new T.Mesh(new T.SphereGeometry(.15,8,6),M.c([0xf4f1ea,0x1d1f24,0xd7262e,0x2a6fb0,0xf2c230][Math.floor(Math.random()*5)]));hd.position.set(0,1.68,z);inner.add(hd)};
  rider(-.12,SHIRTS[Math.floor(Math.random()*SHIRTS.length)]);if(Math.random()<.3)rider(-.5,SHIRTS[2+Math.floor(Math.random()*6)]);
  bx(T,inner,.1,.08,.5,M.skin,-.22,1.3,.2);bx(T,inner,.1,.08,.5,M.skin,.22,1.3,.2);
  const wf=new T.Group(),wr=new T.Group();wf.position.set(0,.32,.62);wr.position.set(0,.32,-.6);inner.add(wf,wr);
  wf.add(new T.Mesh(M.bwheel,M.tire));wr.add(new T.Mesh(M.bwheel,M.tire));
  A.scene.add(g);return {g,parts:{inner,wf,wr}}}
const mk=(A,c,half,cruise)=>{const t=A.body(c.g,c.parts);t.k=Math.floor(Math.random()*6);t.cruise=cruise;t.v=cruise;t.stop=0;t.half=half;return t};
CX.spawnTraffic=A=>{const r=Math.random(),T=A.THREE;
  if(r<.18){const t=mk(A,makeTuk(A),.95,A.rf(8,11));A.placeTraffic(t,true);A.traffic.push(t);return true}
  if(r<.32){   // 오토바이 무리: 3~5대가 한 차선에서 좌우로 비켜 달린다
    const n=3+Math.floor(Math.random()*3),lead=mk(A,makeBike(A),.55,A.rf(11,14));lead.lo=A.rf(-.6,.6);A.placeTraffic(lead,true);A.traffic.push(lead);
    for(let i=1;i<n;i++){const t=mk(A,makeBike(A),.55,lead.cruise*A.rf(.97,1.04));t.k=lead.k;t.e=lead.e;t.dir=lead.dir;t.s=Math.max(0,lead.s-i*A.rf(2.6,4));t.lo=A.rf(-.75,.75);
      t.x=lead.x;t.z=lead.z;t.h=lead.h;t.vx=t.vz=0;A.traffic.push(t)}
    return true}
  if(r<.64){   // 두 색 택시: 보통 세단에 위쪽(지붕) 색을 덮고 지붕 등을 단다
    const [lo,hi]=TAXI2[Math.floor(Math.random()*TAXI2.length)],c=A.makeCar(lo,'traffic','sedan'),M=vMats(T);
    const bb=new T.Box3().setFromObject(c.parts.inner),w=(bb.max.x-bb.min.x)*.66,top=bb.max.y;
    bx(T,c.parts.inner,w,.07,1.7,M.c(hi),0,top+.01,-.25);if(hi!==lo){bx(T,c.parts.inner,w+.1,.3,1.75,M.c(hi),0,top-.2,-.25)}
    bx(T,c.parts.inner,.55,.18,.24,new T.MeshBasicMaterial({color:0xfff2b0}),0,top+.13,-.2);
    if(c.parts.proxy)c.parts.proxy.children.forEach((o,i)=>{if(i===1)o.material=M.c(hi)});
    const t=mk(A,c,undefined,A.rf(9,13));A.placeTraffic(t,true);A.traffic.push(t);return true}
  const c=A.makeCar(CAR_COLS[Math.floor(Math.random()*CAR_COLS.length)],'traffic',['sedan','hatch','suv','pickup','suv'][Math.floor(Math.random()*5)]);
  const t=mk(A,c,undefined,A.rf(9,14));A.placeTraffic(t,true);A.traffic.push(t);return true};
// 거리 이름: 개발 사업 이름이 들어간 길은 일반 이름으로
CX.stName=n=>(n||'').replace('One Bangkok Underpass','Rama IV Underpass');
// 미니맵: 고가철도 연두색 선
CX.mini=(ctx,P2,C,act)=>{if(mmLine.length<2)return;ctx.save();ctx.strokeStyle='rgba(126,217,87,.85)';ctx.lineWidth=3;ctx.setLineDash([7,5]);ctx.beginPath();
  mmLine.forEach((p,i)=>{const [x,y]=P2(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke();ctx.restore()};
return CX})();
