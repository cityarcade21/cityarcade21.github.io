/* 제네바 전용 코드 (2026-12-09). 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - 건물 모습(사용자 선택: 시안 docs/mockups/geneva_look.html ③ 섞기)
     호숫가(호수 45m 안)·큰 길(OSM 큰길·중간길 30m 안)의 12m 넘는 건물 = 크림 돌벽 + 쇠 발코니 + 회색 망사르드 지붕(지붕창)
     나머지 = 황토·베이지 벽 + 초록 덧창 + 붉은 갈색 기와 지붕(지붕창 없음)
   - 명소 6곳(사용자 선택: 시안 docs/mockups/geneva_landmarks.html 전부): 제도 분수, 생피에르 대성당, 꽃시계, 코르나뱅 역, 몽블랑 다리 깃발, 종교개혁 기념비
     자리는 OSM 실제 자리. 확인용 CITY_X.gv(각 명소 x,z) */
window.CITY_X=(()=>{
const CX={},GV={};CX.gv=GV;
const hs=b=>{const v=Math.sin(b.pts[0][0]*12.9898+b.pts[0][1]*78.233)*43758.5453;return v-Math.floor(v)};
const cen=b=>{let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}return [x/b.pts.length,z/b.pts.length]};
const area=b=>{const P=b.pts;let A=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A+=a[0]*c[1]-c[0]*a[1]}return Math.abs(A)/2};
let XX=null;

// ---------- 큰 길 자리 표(10m 칸) ----------
const BIG=new Set(),GS=10;
function bigInit(X){const T=X.MT,N=T.nodes;
  for(const e of T.edges){if(!e[6]||e[5]>1)continue;const P=[[N[e[0]*2],N[e[0]*2+1]]];for(let i=7;i+1<e.length;i+=2)P.push([e[i],e[i+1]]);P.push([N[e[1]*2],N[e[1]*2+1]]);
    for(let i=0;i+1<P.length;i++){const a=P[i],c=P[i+1],L=Math.hypot(c[0]-a[0],c[1]-a[1])/10,k=Math.max(1,Math.ceil(L/4));
      for(let s=0;s<=k;s++){const x=(a[0]+(c[0]-a[0])*s/k)/10,z=(a[1]+(c[1]-a[1])*s/k)/10;BIG.add(Math.floor(x/GS)+','+Math.floor(z/GS))}}}}
const nearBig=(x,z)=>{const i=Math.floor(x/GS),j=Math.floor(z/GS);for(let a=-3;a<=3;a++)for(let c=-3;c<=3;c++)if(a*a+c*c<=10&&BIG.has((i+a)+','+(j+c)))return true;return false};
const nearLake=(X,x,z)=>{for(let k=0;k<8;k++){const t=k*Math.PI/4;if(X.inWater(x+Math.cos(t)*45,z+Math.sin(t)*45))return true}return false};
const zone=(b,X)=>{if(b.gz)return b.gz;const [x,z]=cen(b);return b.gz=(b.h>=12&&(nearBig(x,z)||nearLake(X,x,z)))?'lake':'old'};

// ---------- 벽 그림(한 장 = 가로 32m, 세로 48m, 층 3m) ----------
function facade(X,o,seed){const THREE=X.THREE;let r=seed*9301+49297;const R=()=>((r=(r*16807)%2147483647)/2147483647);const W=256,H=384,[a,x]=X.cnv(W,H),[b,y]=X.cnv(W,H);
  x.fillStyle=o.wall;x.fillRect(0,0,W,H);y.fillStyle='#000';y.fillRect(0,0,W,H);
  for(let i=0;i<1400;i++){x.fillStyle=R()<.5?'rgba(0,0,0,.05)':'rgba(255,255,255,.06)';x.fillRect(R()*W,R()*H,2,2)}
  const cols=o.cols,cw=W/cols;
  for(let row=0;row<16;row++){const top=H-(row+1)*24;
    x.fillStyle='rgba(0,0,0,.10)';x.fillRect(0,top+23,W,1);
    if(row===0){x.fillStyle=o.base;x.fillRect(0,top,W,24);x.fillStyle='rgba(0,0,0,.12)';for(let k=0;k<3;k++)x.fillRect(0,top+6+k*7,W,1);
      for(let c=0;c<cols;c+=2){const wx=c*cw+4,ww=cw*2-8;x.fillStyle='#2b3440';x.fillRect(wx,top+6,ww,18);if(o.arch){x.beginPath();x.arc(wx+ww/2,top+6,ww/2,Math.PI,0);x.fill()}
        if(R()<.55){y.fillStyle='#ffd08a';y.globalAlpha=.65;y.fillRect(wx,top+6,ww,18);y.globalAlpha=1}}
      continue}
    for(let c=0;c<cols;c++){const ww=o.ww,wh=17,wx=c*cw+(cw-ww)/2,wy=top+3,lit=R()<.36;
      x.fillStyle=lit?['#ffd59a','#ffe7c2','#fff1d6'][Math.floor(R()*3)]:'#3e4a58';x.fillRect(wx,wy,ww,wh);
      if(lit){y.globalAlpha=.5+R()*.5;y.fillStyle='#ffd59a';y.fillRect(wx,wy,ww,wh);y.globalAlpha=1}else{x.fillStyle='rgba(170,190,220,.14)';x.fillRect(wx,wy,ww,3)}
      x.fillStyle=o.trim;x.fillRect(wx-1,wy-2,ww+2,2);x.fillRect(wx-1,wy+wh,ww+2,2);
      x.fillStyle='rgba(0,0,0,.25)';x.fillRect(wx+ww/2-.5,wy,1,wh);
      if(o.shut){x.fillStyle=o.shut;x.fillRect(wx-5,wy,4,wh);x.fillRect(wx+ww+1,wy,4,wh);x.fillStyle='rgba(0,0,0,.2)';for(let k=2;k<wh;k+=3){x.fillRect(wx-5,wy+k,4,1);x.fillRect(wx+ww+1,wy+k,4,1)}}
      if(o.bal&&!o.bal.includes(row)&&row>1){x.fillStyle='#1d1f26';x.fillRect(wx-1,wy+wh-2,ww+2,1);for(let k=0;k<ww+2;k+=2)x.fillRect(wx-1+k,wy+wh-2,1,3)}}
    if(o.bal&&o.bal.includes(row)){x.fillStyle='#1d1f26';x.fillRect(0,top+19,W,3);for(let k=0;k<W;k+=4)x.fillRect(k,top+14,1,6);x.fillRect(0,top+13,W,1)}}
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
  const m=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});m.color.multiplyScalar(o.dim||.8);return m}

let MS=null;
function matsInit(X){const THREE=X.THREE,L=(c,e)=>{const m=new THREE.MeshLambertMaterial({color:c,emissive:e||0});m.userData.shared=1;return m};
  const lake=['#efe8d8','#e9dfca','#f3efe5','#e5d9c1'].map((w,i)=>facade(X,{wall:w,base:'#d8ccb4',trim:'#fbf8f0',cols:14,ww:9,bal:i%2?[2]:[2,5],arch:i<2,dim:.74},71+i));
  const old=[['#dcc6a2','#3f6b4a'],['#c9a77c','#4a6e52'],['#e2cba8','#5b4632'],['#d0ae8e','#3f6b4a'],['#d8b98a','#38594a'],['#e6d7bd','#6a3a2a']].map(([w,s],i)=>facade(X,{wall:w,base:'#b9a07c',trim:'#efe3c8',cols:10,ww:10,shut:s,dim:.8},81+i));
  const stoneT=facade(X,{wall:'#cdb88e',base:'#b9a27a',trim:'#e5d7b5',cols:8,ww:8,dim:.82},91);
  const station=facade(X,{wall:'#d9c9a3',base:'#c2b28c',trim:'#efe3c8',cols:12,ww:12,arch:true,dim:.8},95);
  const slate=L(0x4b5058),tile=L(0x8e4632),dormer=L(0xd9cfbb),win=L(0x2b3346,0x1a1408),chim=L(0xb3866a),chimO=L(0xa08870);
  MS={lake,old,stoneT,station,slate,tile,
    MSL:{mh:4,ins:2.2,dormer,win,chim,gap:4.2},MSO:{mh:3.4,ins:3.4,chim:chimO}};
  CX.tiledMats=(CX.tiledMats||[]).concat(lake,old,[stoneT,station])}

// ---------- 특별한 건물: 생피에르 대성당, 코르나뱅 역 ----------
const SPEC=[];   // [이름, x, z, 반경]
CX.building=(b,X)=>{if(!MS)return false;if(b.gv===undefined){b.gv=null;const [x,z]=cen(b);for(const s of SPEC)if(Math.hypot(x-s[1],z-s[2])<s[3]&&area(b)>600){b.gv=s[0];break}}
  if(b.gv==='cath'){b.h=21;b.noShop=1;try{cathedral(b,X)}catch(e){console.error('cath',e)}}
  else if(b.gv==='gare'){b.h=19;b.noShop=1;try{gareClock(b,X)}catch(e){console.error('gare',e)}}
  return false};
CX.wallMat=(b,h,X)=>{if(!MS)return null;const q=hs(b);if(b.gv==='cath')return MS.stoneT;if(b.gv==='gare')return MS.station;
  return zone(b,X)==='lake'?MS.lake[Math.floor(q*MS.lake.length)]:MS.old[Math.floor(q*MS.old.length)]};
CX.roofMat=(b,X)=>!MS||b.gv?X.roofMat:zone(b,X)==='lake'?MS.slate:MS.tile;
CX.mansard=(b,h,X)=>{if(!MS||b.gv)return null;const z=zone(b,X);return z==='lake'?MS.MSL:h>=7?MS.MSO:null};

const LMM={};
function lmMats(X){if(LMM.ok)return LMM;const THREE=X.THREE,L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  Object.assign(LMM,{ok:1,sand:L(0xa8894e),sand2:L(0xbfa266),dark:L(0x5a2a18),tower:L(0x7a6e5c),copper:L(0x4f8a76),slate:L(0x4a4c52),
    white:L(0xe6e3dc),iron:L(0x2d3a33),stone:L(0xb3ab98),stone2:L(0x9c9482)});
  for(const k in LMM)if(LMM[k].isMaterial)LMM[k].userData.shared=1;return LMM}
// 대성당: 지도 윤곽(높이 21m)은 엔진이 돌벽으로 세우고, 서쪽에 기둥 6개 현관, 가운데 녹색 첨탑, 남북 사각 탑 2개
function cathedral(b,X){const THREE=X.THREE,M=lmMats(X),G=new THREE.Group(),[x0,z0,x1,z1]=b.bb,cx=(x0+x1)/2,cz=(z0+z1)/2,H=b.h;
  const add=(g,m,x,y,z)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);G.add(o);return o};
  for(const s of [-1,1]){add(new THREE.BoxGeometry(11,40,11),M.tower,cx-4,20,cz+s*((z1-z0)/2-6));add(new THREE.ConeGeometry(7.6,5,4),M.slate,cx-4,42.5,cz+s*((z1-z0)/2-6)).rotation.y=Math.PI/4}
  add(new THREE.CylinderGeometry(.4,4.2,24,8),M.copper,cx+6,H+12,cz);add(new THREE.CylinderGeometry(9,10,4,12),M.copper,cx-14,H+1,cz);
  add(new THREE.SphereGeometry(9,14,8,0,Math.PI*2,0,Math.PI/2),M.copper,cx-14,H+3,cz);
  // 현관(서쪽 = 작은 x): 기둥 6개, 처마, 세모 지붕
  const px=x0-4.5,pw=22;add(new THREE.BoxGeometry(10,1.2,pw+4),M.sand,px,.6,cz);
  for(let i=0;i<6;i++)add(new THREE.CylinderGeometry(.9,1,15,12),M.sand2,px-3.2,8.2,cz-pw/2+1.5+i*(pw-3)/5);
  add(new THREE.BoxGeometry(9,2.2,pw+1),M.sand,px-.5,16.8,cz);
  const tri=new THREE.Shape();tri.moveTo(-pw/2-.5,0);tri.lineTo(pw/2+.5,0);tri.lineTo(0,6.5);tri.lineTo(-pw/2-.5,0);
  const pd=add(new THREE.ExtrudeGeometry(tri,{depth:9,bevelEnabled:false}),M.sand2,px-5,17.9,cz);pd.rotation.y=Math.PI/2;
  add(new THREE.BoxGeometry(.4,8,4),M.dark,x0-.2,4,cz);
  X.CUR.add(G);GV.cath=[cx,cz]}
// 코르나뱅 역: 남동쪽(호수 쪽 Rue du Mont-Blanc) 벽 가운데 위에 큰 시계 + 글자판
function gareClock(b,X){const THREE=X.THREE,P=b.pts,n=P.length,T=GV.gareT;let best=null;
  let A=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n];A+=a[0]*c[1]-c[0]*a[1]}const sg=A>0?1:-1;
  for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<10)continue;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2,nx=sg*(c[1]-a[1])/L,nz=-sg*(c[0]-a[0])/L;
    const toT=Math.hypot(T[0]-mx,T[1]-mz),sc=toT-L*.6;if((nx*(T[0]-mx)+nz*(T[1]-mz))>0&&(!best||sc<best.sc))best={mx,mz,nx,nz,sc}}
  if(!best)return;const ry=Math.atan2(best.nx,best.nz),G=new THREE.Group();
  const [c,x]=X.cnv(256,256);x.fillStyle='#f4f1ea';x.beginPath();x.arc(128,128,124,0,7);x.fill();x.lineWidth=10;x.strokeStyle='#222';x.stroke();
  x.fillStyle='#111';for(let k=0;k<12;k++){const t=k*Math.PI/6;x.save();x.translate(128+Math.sin(t)*100,128-Math.cos(t)*100);x.rotate(t);x.fillRect(-4,-12,8,24);x.restore()}
  const cm=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c),transparent:true,emissive:0xfff2d0,emissiveIntensity:.25});CX.tiledMats.push(cm);
  const face=new THREE.Mesh(new THREE.CircleGeometry(3.6,32),cm);face.position.set(0,0,0);G.add(face);
  const hm=new THREE.MeshBasicMaterial({color:0x111111});const hh=new THREE.Mesh(new THREE.PlaneGeometry(.4,2.1),hm),mm=new THREE.Mesh(new THREE.PlaneGeometry(.3,3.1),hm);
  hh.geometry.translate(0,1.05,0);mm.geometry.translate(0,1.55,0);hh.position.z=mm.position.z=.03;G.add(hh,mm);GV.gareHands=[hh,mm];
  const [c2,y]=X.cnv(512,64);y.fillStyle='#e9dcbc';y.fillRect(0,0,512,64);y.fillStyle='#2a2a2a';y.font='bold 40px Georgia,serif';y.textAlign='center';y.textBaseline='middle';y.fillText('GARE CORNAVIN',256,34);
  const tm=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c2)});const tx=new THREE.Mesh(new THREE.PlaneGeometry(22,2.75),tm);tx.position.set(0,-5.6,0);G.add(tx);
  G.position.set(best.mx+best.nx*.25,b.h-4,best.mz+best.nz*.25);G.rotation.y=ry;X.CUR.add(G);GV.gare=[best.mx,best.mz]}

// ---------- 제도 분수: 호수 위 140m 물기둥(바람에 살짝 기움), 방파제와 작은 등대 ----------
function jetBuild(X){const THREE=X.THREE,M=lmMats(X),[jx,jz]=X.LL(6.15589,46.20738),[sx,sz]=X.LL(6.15480,46.20595);GV.jet=[jx,jz];
  const core=new THREE.MeshLambertMaterial({color:0xffffff,emissive:0xd8ecff,emissiveIntensity:.35,transparent:true,opacity:.95}),
        mist=new THREE.MeshLambertMaterial({color:0xffffff,emissive:0xd8ecff,emissiveIntensity:.12,transparent:true,opacity:.42,depthWrite:false});
  CX.tiledMats.push(core,mist);
  const G=new THREE.Group();G.position.set(jx,0,jz);
  core.fog=mist.fog=false;const c1=new THREE.Mesh(new THREE.CylinderGeometry(1.6,2.6,140,12,1,true),core);c1.position.y=70;G.add(c1);
  const c2=new THREE.Mesh(new THREE.CylinderGeometry(5,6.5,134,12,1,true),mist);c2.position.y=66;G.add(c2);
  const top=new THREE.Mesh(new THREE.SphereGeometry(9,12,10),mist);top.scale.set(1.4,3,1.1);top.position.set(7,126,0);G.add(top);   // 꼭대기 물보라(동쪽으로 날림)
  const fall=new THREE.Mesh(new THREE.ConeGeometry(14,120,14,1,true),mist);fall.position.set(9,62,0);fall.rotation.z=-.06;G.add(fall);
  const foot=new THREE.Mesh(new THREE.CylinderGeometry(10,13,3,16,1,true),mist);foot.position.y=1.2;G.add(foot);
  G.rotation.z=-.04;X.scene.add(G);GV.jetG=G;
  // 방파제(호숫가 → 분수 옆)
  const dx=jx-6-sx,dz=jz-sz,L=Math.hypot(dx,dz);const pier=new THREE.Mesh(new THREE.BoxGeometry(5,1,L),M.stone2);pier.position.set((sx+jx-6)/2,.4,(sz+jz)/2);pier.rotation.y=Math.atan2(dx,dz);X.scene.add(pier);
  const lh=new THREE.Mesh(new THREE.CylinderGeometry(1,1.2,7,12),M.white);lh.position.set(jx-6-dx/L*3,4,jz-dz/L*3);X.scene.add(lh);
  const lt=new THREE.Mesh(new THREE.ConeGeometry(1.3,2,12),new THREE.MeshLambertMaterial({color:0xc0302a}));lt.position.set(lh.position.x,8.5,lh.position.z);X.scene.add(lt)}

// ---------- 꽃시계(영국 공원): 지름 8m 비스듬한 꽃밭, 바늘은 제네바 시각 ----------
function clockBuild(X){const THREE=X.THREE,[cx,cz]=X.LL(6.15098,46.20418),[sx,sz]=X.LL(6.15120,46.20395);GV.clock=[cx,cz];
  const [c,x]=X.cnv(512,512);x.fillStyle='#3f7a3a';x.fillRect(0,0,512,512);
  const ring=(r,col)=>{x.fillStyle=col;x.beginPath();x.arc(256,256,r,0,7);x.fill()};
  ring(250,'#4f8f3e');ring(226,'#7a3fb0');ring(186,'#f2c230');ring(146,'#e34a2a');ring(104,'#f6f0e0');ring(60,'#4f8f3e');
  for(let i=0;i<900;i++){const t=Math.random()*7,r=60+Math.random()*190;x.fillStyle=['rgba(255,255,255,.35)','rgba(0,0,0,.18)','rgba(255,120,180,.4)'][i%3];x.fillRect(256+Math.cos(t)*r,256+Math.sin(t)*r,3,3)}
  x.fillStyle='#222';for(let k=0;k<12;k++){const t=k*Math.PI/6;x.save();x.translate(256+Math.sin(t)*206,256-Math.cos(t)*206);x.rotate(t);x.fillRect(-6,-16,12,32);x.restore()}
  const m=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c)});
  const G=new THREE.Group();G.position.set(cx,1.4,cz);G.rotation.y=Math.atan2(sx-cx,sz-cz);   // 길(남동쪽)을 바라봄
  const tilt=new THREE.Group();tilt.rotation.x=-Math.PI/2+.3;G.add(tilt);
  const mound=new THREE.Mesh(new THREE.CylinderGeometry(6.4,7,3.2,40),new THREE.MeshLambertMaterial({color:0x3f7a3a}));mound.rotation.x=Math.PI/2;mound.position.z=-1.62;tilt.add(mound);
  const disc=new THREE.Mesh(new THREE.CircleGeometry(6,40),m);disc.position.z=.02;tilt.add(disc);
  const hm=new THREE.MeshLambertMaterial({color:0x111111}),hh=new THREE.Mesh(new THREE.BoxGeometry(.4,3.3,.1),hm),mm=new THREE.Mesh(new THREE.BoxGeometry(.3,5,.1),hm);
  hh.geometry.translate(0,1.65,0);mm.geometry.translate(0,2.5,0);hh.position.z=mm.position.z=.12;tilt.add(hh,mm);GV.clockHands=[hh,mm];
  X.scene.add(G)}

// ---------- 몽블랑 다리 깃발: 양쪽 난간에 14m마다 스위스·제네바 깃발 ----------
function flagMat(X,kind){const THREE=X.THREE,[c,x]=X.cnv(128,128);
  if(kind){x.fillStyle='#d52b1e';x.fillRect(0,0,128,128);x.fillStyle='#fff';x.fillRect(52,24,24,80);x.fillRect(24,52,80,24)}
  else{x.fillStyle='#f2c62e';x.fillRect(0,0,64,128);x.fillStyle='#c8102e';x.fillRect(64,0,64,128);
    x.fillStyle='#1a1a1a';x.beginPath();x.moveTo(64,30);x.lineTo(30,22);x.lineTo(40,50);x.lineTo(22,60);x.lineTo(44,72);x.lineTo(34,104);x.lineTo(64,88);x.fill();   // 반쪽 독수리(단순)
    x.fillStyle='#f2c62e';x.fillRect(84,24,10,70);x.fillRect(84,84,24,8);x.fillRect(84,70,18,7);x.beginPath();x.arc(89,28,12,0,7);x.fill()}   // 열쇠
  return new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c),side:THREE.DoubleSide,emissive:0xffffff,emissiveIntensity:.08})}
function flagsBuild(X){const THREE=X.THREE,T=X.MT,N=T.nodes,ni=T.names.indexOf('Pont du Mont-Blanc');if(ni<0)return;
  const spots=[];for(const e of T.edges){if(e[4]!==ni)continue;const P=[[N[e[0]*2]/10,N[e[0]*2+1]/10]];for(let i=7;i+1<e.length;i+=2)P.push([e[i]/10,e[i+1]/10]);P.push([N[e[1]*2]/10,N[e[1]*2+1]/10]);
    const off=e[2]/20+2.2;let acc=7;
    for(let i=0;i+1<P.length;i++){const a=P[i],c=P[i+1],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<1)continue;const ux=(c[0]-a[0])/L,uz=(c[1]-a[1])/L;
      for(let s=acc;s<L;s+=14){for(const sd of [-1,1]){const x=a[0]+ux*s-uz*off*sd,z=a[1]+uz*s+ux*off*sd;if(X.inWater(x,z)||X.inWater(x-uz*sd*4,z+ux*sd*4))spots.push([x,z,ux,uz,sd])}acc=s+14-L}
      acc=Math.max(0,acc)}}
  if(!spots.length)return;
  const sw=flagMat(X,1),ge=flagMat(X,0),pole=new THREE.InstancedMesh(new THREE.CylinderGeometry(.07,.09,8,6),lmMats(X).white,spots.length),
    fs=new THREE.InstancedMesh(new THREE.PlaneGeometry(1.6,1.6),sw,spots.length),fg=new THREE.InstancedMesh(new THREE.PlaneGeometry(1.4,2),ge,spots.length),d=new THREE.Object3D();
  let a=0,g=0;spots.forEach(([x,z,ux,uz],k)=>{d.position.set(x,4,z);d.rotation.set(0,0,0);d.updateMatrix();pole.setMatrixAt(k,d.matrix);
    d.position.set(x+ux*.85,7,z+uz*.85);d.rotation.set(0,Math.atan2(ux,uz)+Math.PI/2,0);d.updateMatrix();if(Math.floor(k/2)%2)fg.setMatrixAt(g++,d.matrix);else fs.setMatrixAt(a++,d.matrix)});
  fs.count=a;fg.count=g;GV.bridge=[spots[Math.floor(spots.length/2)][0],spots[Math.floor(spots.length/2)][1]];X.scene.add(pole,fs,fg);GV.flags=spots.length}

// ---------- 종교개혁 기념비(바스티옹 공원): 긴 돌벽 + 가운데 큰 석상 4개 + 글자 ----------
function wallBuild(X){const THREE=X.THREE,M=lmMats(X),A=X.LL(6.145272,46.200533),B=X.LL(6.146568,46.199985),P=X.LL(6.1446,46.1998);
  let dx=B[0]-A[0],dz=B[1]-A[1];const L=Math.hypot(dx,dz);dx/=L;dz/=L;let nx=-dz,nz=dx;const mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2;if(nx*(P[0]-mx)+nz*(P[1]-mz)<0){nx=-nx;nz=-nz}
  const G=new THREE.Group();G.position.set(mx,0,mz);G.rotation.y=Math.atan2(nx,nz);GV.wall=[mx,mz];   // G의 +z = 공원 쪽
  const add=(g,m,x,y,z)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);G.add(o);return o};
  const len=Math.min(100,L);add(new THREE.BoxGeometry(len,7,2.4),M.stone,0,3.5,0);add(new THREE.BoxGeometry(len+1,.6,3),M.stone2,0,7.3,0);
  const [c,x]=X.cnv(1024,64);x.fillStyle='#b3ab98';x.fillRect(0,0,1024,64);x.fillStyle='#4e4738';x.font='bold 44px Georgia,serif';x.textBaseline='middle';x.fillText('POST',30,34);x.textAlign='right';x.fillText('LUX',994,34);
  x.textAlign='center';x.fillText('TENEBRAS',512,34);const tm=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c)});
  const t=new THREE.Mesh(new THREE.PlaneGeometry(len*.96,len*.06),tm);t.position.set(0,6.2,1.22);G.add(t);
  const sm=new THREE.MeshLambertMaterial({color:0xa49c88});
  [[-6.3,6],[-2.1,6.6],[2.1,6.6],[6.3,6]].forEach(([u,h])=>{add(new THREE.CylinderGeometry(1.1,1.7,h,10),sm,u,1.8+h/2,2.4);add(new THREE.SphereGeometry(.85,10,8),sm,u,1.8+h+.7,2.4)});
  add(new THREE.BoxGeometry(17,1.8,3.6),M.stone2,0,.9,2.4);
  for(const u of [-30,-22,22,30]){add(new THREE.CylinderGeometry(.7,.95,3.4,8),sm,u,3.3,1.6);add(new THREE.SphereGeometry(.5,8,6),sm,u,5.4,1.6);add(new THREE.BoxGeometry(2,1.6,2),M.stone2,u,.8,1.6)}
  X.scene.add(G);CX.solids=CX.solids||[];for(let u=-len/2;u<=len/2;u+=2.5)CX.solids.push([mx+dx*u,mz+dz*u,1.6])}

CX.init=X=>{XX=X;bigInit(X);matsInit(X);
  SPEC.push(['cath',...X.LL(6.14855,46.20108),18],['gare',...X.LL(6.14287,46.21037),20]);GV.gareT=X.LL(6.14420,46.20880);
  for(const f of [jetBuild,clockBuild,flagsBuild,wallBuild])try{f(X)}catch(e){console.error('geneva',f.name,e)}};

// ---------- 지평선 산(맨해튼식 빌딩 실루엣 대신): 북서 쥐라, 남동 살레브, 그 뒤 알프스(몽블랑, 눈), 동쪽 부아롱 ----------
const RG=[...Array(1024)].map((_,i)=>.5+.25*Math.sin(i*.051)+.15*Math.sin(i*.137+1)+.1*Math.sin(i*.31+2));
const bump=(b,c,w)=>{const d=Math.abs(((b-c+540)%360)-180);return d>=w?0:.5+.5*Math.cos(Math.PI*d/w)};
CX.skyPaint=(x,k)=>{const C=window.THREE?new THREE.Color():null,mix=(a,b,t)=>C?'#'+C.set(a).lerp(new THREE.Color(b),t).getHexString():a;
  const day=k.day,far=mix(k.s[4],'#3a4250',.35-day*.1),near=mix(k.s[5],'#1a2018',.5-day*.2),snow=mix(k.s[3],'#f6f8fb',.2+day*.7);
  const bear=px=>((768-px)/1024*360+360)%360,A=[],S=[],N=[];
  for(let px=0;px<1024;px+=2){const b=bear(px),r=RG[px];
    const alps=(bump(b,128,40)*14+bump(b,135,6)*10)*(.8+.4*r), jura=bump(b,315,70)*9*(.7+.5*r), sal=bump(b,165,28)*22*(.85+.25*RG[(px*3)%1024]), voi=bump(b,85,30)*9*(.7+.5*r);
    A.push([px,Math.max(alps,jura)]);S.push([px,alps>=jura?Math.max(0,alps-9)*.8:0]);N.push([px,Math.max(sal,voi)])}
  x.fillStyle=far;x.beginPath();x.moveTo(0,260);for(const [px,h] of A)x.lineTo(px,256-h);x.lineTo(1024,260);x.closePath();x.fill();
  x.fillStyle=snow;x.beginPath();x.moveTo(0,256);for(const [px,h] of A)x.lineTo(px,256-h);for(let i=S.length-1;i>=0;i--)x.lineTo(S[i][0],256-A[i][1]+S[i][1]);x.closePath();x.fill();
  x.fillStyle=near;x.beginPath();x.moveTo(0,262);for(const [px,h] of N)x.lineTo(px,256-h);x.lineTo(1024,262);x.closePath();x.fill()};

// 바늘: 제네바 현지 시각(꽃시계, 역 시계)
CX.tick=()=>{if(!XX)return;const h=XX.localHour();if(h==null||isNaN(h))return;const hr=(h%12)/12*Math.PI*2,mi=(h%1)*Math.PI*2;
  for(const H of [GV.clockHands,GV.gareHands])if(H){H[0].rotation.z=-hr;H[1].rotation.z=-mi}};
return CX})();
