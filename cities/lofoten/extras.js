/* 로포텐(레이네·함뇌위) 전용 코드 (시험판, 2026-12-03). 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 산(실제 지형 Copernicus GLO-30, map.js terrain), 터널 입구 2곳, 오로라, 계절 땅(눈/풀), 먼 곳까지 보이게(카메라 far)
   - wallMat / building: 나무 집(빨강·황토·흰색 판자 벽, 작은 흰 창틀) + 박공지붕(겨울엔 눈 덮임)
   - skyHour(h): 하늘에 쓸 시각. 레이네의 실제 해 높이로 정한다(12월 한낮은 해가 지평선 근처라 새벽빛, 6월 자정은 해가 떠 있어 아침빛)
   - env(k): 안개를 멀리, 도시 지붕선 그림 지우기, 오로라 켜고 끄기, 산 색(공기 원근)
   - tick: 터널 입구로 들어가면 어두운 화면 뒤 반대쪽 터널 입구로 나온다(남쪽 람스비크 ↔ 북쪽 함뇌위, 길이 한 바퀴로 이어짐)
   시험용 주소: ?city=lofoten&date=2026-06-21&hour=0.5 (날짜·시각 고정), &aurora=1 (오로라 강제), &aurora=0 (끔), &wx=snow
   오로라: 어둡고(해 높이 -8° 아래) 맑거나 조금 흐린 밤에, NOAA 지자기 지수 Kp(무료, 3시간마다)가 클수록 밝게. 9~4월만 */
window.CITY_X=(()=>{
const CX={},QS=new URLSearchParams(location.search),LAT=67.933,LON=13.089,RAD=Math.PI/180;
const C=window.CITY,MT=window.CITY_MAP;
// ---------- 날짜·해 ----------
const TZ='Europe/Oslo';
function osloParts(t){const o={};for(const p of new Intl.DateTimeFormat('en-US',{timeZone:TZ,year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date(t)))o[p.type]=+p.value;if(o.hour===24)o.hour=0;return o}
const DQ=QS.get('date'),DATE=DQ&&/^\d{4}-\d\d-\d\d$/.test(DQ)?DQ.split('-').map(Number):null;
const MONTH=DATE?DATE[1]:osloParts(Date.now()).month;   // 1~12 (계절: 눈, 덕장 생선)
// 레이네 현지 시각 h(시간)의 실제 순간(UTC ms). 날짜는 ?date 또는 오늘
function instant(h){const n=osloParts(Date.now()),[y,m,d]=DATE||[n.year,n.month,n.day];
  const noon=Date.UTC(y,m-1,d,12),off=osloParts(noon).hour-12;   // 오슬로 시간대(겨울 +1, 여름 +2)
  return Date.UTC(y,m-1,d)+(h-off)*3600e3}
function sun(t){const d=t/864e5-10957.5,g=(357.529+.98560028*d)*RAD,q=280.459+.98564736*d,L=(q+1.915*Math.sin(g)+.02*Math.sin(2*g))*RAD,ec=(23.439-3.6e-7*d)*RAD;
  const ra=Math.atan2(Math.cos(ec)*Math.sin(L),Math.cos(L)),dec=Math.asin(Math.sin(ec)*Math.sin(L));
  const ha=(((18.697374558+24.06570982441908*d)*15+LON)*RAD-ra),la=LAT*RAD;
  const el=Math.asin(Math.sin(la)*Math.sin(dec)+Math.cos(la)*Math.cos(dec)*Math.cos(ha))/RAD;
  const az=(Math.atan2(Math.sin(ha),Math.cos(ha)*Math.sin(la)-Math.tan(dec)*Math.cos(la))/RAD+180+360)%360;   // 방위(북 0, 동 90)
  return {el,az,ha:((ha/RAD)%360+540)%360-180,max:Math.asin(Math.sin(la)*Math.sin(dec)+Math.cos(la)*Math.cos(dec))/RAD,min:Math.asin(Math.sin(la)*Math.sin(dec)-Math.cos(la)*Math.cos(dec))/RAD}}
const lerpK=(e,pts)=>{if(e<=pts[0][0])return pts[0][1];for(let i=1;i<pts.length;i++)if(e<=pts[i][0]){const [a,A]=pts[i-1],[b,B]=pts[i];return A+(B-A)*(e-a)/(b-a)}return pts[pts.length-1][1]};
const MORN=[[-12,2],[-6,5.6],[0,6.2],[6,7.6],[25,12]],EVE=[[-12,22],[-6,19.5],[0,18],[6,16],[25,12]],MSUN=[[0,16.9],[6,16],[25,12]];   // MSUN: 백야 무렵(해가 안 짐) 낮은 해는 오후 금빛으로
CX.sun=null;
CX.skyHour=h=>{const s=CX.sun=sun(instant(h)),m=lerpK(s.el,MORN);
  if(s.max<10)return m;   // 극야 무렵(해가 낮게만 돎): 새벽빛 한 가지로(정오에 색이 튀지 않게)
  if(s.min>-4)return lerpK(s.el,MSUN);   // 백야 무렵: 하루 내내 한 줄(자정에 색이 튀지 않게)
  const e=lerpK(s.el,EVE);
  if(s.ha>-40&&s.ha<40){const u=(s.ha+40)/80,w=u*u*(3-2*u);return m+(e-m)*w}   // 정오 앞뒤 ±2.7시간에 아침빛→저녁빛을 섞는다
  return s.ha>0?e:m};
// ---------- 오로라 세기(Kp) ----------
let KP=null;
(async()=>{try{const r=await fetch('https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json');const j=await r.json(),last=j[j.length-1];KP=+(last.Kp??last[1])}catch(e){KP=2}})();
const AQ=QS.get('aurora');
function auroraLevel(k){if(AQ==='0')return 0;const s=CX.sun;
  const dark=s?Math.min(1,Math.max(0,(-s.el-8)/6)):1-k.day,season=MONTH>=9||MONTH<=4;
  if(AQ==='1')return Math.max(.85,dark);
  const wx=X0&&X0.ENV.wx,sky=wx==='clear'?1:wx==='cloudy'?.35:0;
  return season?dark*sky*Math.min(1,Math.max(.15,((KP??2)-.3)/3.5)):0}
// ---------- 계절 ----------
const SNOWLINE=[0,0,0,0,150,380,620,800,850,700,300,60,0][MONTH];   // 달마다 눈이 남는 높이(m), 대략. 12~3월은 바닷가까지 눈
const WINTER=SNOWLINE<100;
let X0=null;
// ---------- 나무 집 ----------
const HOUSE=[['#8e2a22',.58],['#a2342a',.12],['#d6a23e',.12],['#ece6d8',.12],['#5f7180',.06]];   // 벽 색과 비율(빨강 로르부가 대부분)
let houseMats=null,gableMats=null,roofM=null,roofSnow=null;
const hash=(x,z)=>{const s=Math.sin(x*12.9898+z*78.233)*43758.5453;return s-Math.floor(s)};
function houseMat(X,col,seed){const THREE=X.THREE,[a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);   // 256×384 그림 = 벽 32m×48m (엔진 uv)
  x.fillStyle=col;x.fillRect(0,0,256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);
  for(let i=0;i<256;i+=3){x.fillStyle=i%6?'rgba(0,0,0,.10)':'rgba(255,255,255,.05)';x.fillRect(i,0,1,384)}   // 세로 판자
  let r=seed;const R=()=>(r=(r*9301+49297)%233280)/233280;
  for(let row=0;row<2;row++)for(let c=0;c<8;c++){if(R()<.18)continue;const wx=c*32+12,wy=384-(row?5.1:2.4)*8,ww=9,wh=10;   // 4m마다 창, 1층 1.4~2.6m, 2층 4.1~5.3m
    x.fillStyle='#f4f1ea';x.fillRect(wx-2,wy-2,ww+4,wh+4);const lit=R()<.55;x.fillStyle=lit?'#ffd38a':'#1a2030';x.fillRect(wx,wy,ww,wh);x.fillStyle='#f4f1ea';x.fillRect(wx+4,wy,1,wh);x.fillRect(wx,wy+5,ww,1);
    if(lit){y.fillStyle='#ffc874';y.fillRect(wx,wy,ww,wh)}}
  x.fillStyle='rgba(255,255,255,.75)';x.fillRect(0,384-6.2*8,256,2);   // 처마 아래 흰 띠
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
  return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})}
const pickHouse=b=>{let x=0,z=0;for(const q of b.pts){x+=q[0];z+=q[1]}const u=hash(x/b.pts.length,z/b.pts.length);let s=0;for(let i=0;i<HOUSE.length;i++){s+=HOUSE[i][1];if(u<s)return i}return 0};
CX.wallMat=(b,h,X)=>houseMats[pickHouse(b)];
const RB=new Map();const rbuf=m=>{let b=RB.get(m);if(!b)RB.set(m,b={p:[]});return b};
const tri=(B,a,b,c)=>B.p.push(...a,...b,...c);
CX.building=(b,X)=>{   // 엔진 벽은 그대로 두고(false), 박공지붕만 더 얹는다
  const P=b.pts,n=P.length;if(n<4)return false;
  let best=0,ang=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L>best){best=L;ang=Math.atan2(c[1]-a[1],c[0]-a[0])}}
  const ux=Math.cos(ang),uz=Math.sin(ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9,A=0;
  for(let i=0;i<n;i++){const q=P[i],u=q[0]*ux+q[1]*uz,v=-q[0]*uz+q[1]*ux;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v);const c=P[(i+1)%n];A+=q[0]*c[1]-c[0]*q[1]}
  const L=u1-u0,W=v1-v0;if(Math.abs(A)/2<.72*L*W||W>16||W<2.5)return false;   // 네모난 집만(꺾인 큰 건물은 평지붕)
  const h=b.h,o=.35,rh=W*.42,vm=(v0+v1)/2,pt=(u,v,y)=>[u*ux-v*uz,y,u*uz+v*ux];
  const R=rbuf(WINTER?roofSnow:roofM),G=rbuf(gableMats[pickHouse(b)]);
  const e0=pt(u0-o,v0-o,h-.25),e1=pt(u1+o,v0-o,h-.25),f0=pt(u0-o,v1+o,h-.25),f1=pt(u1+o,v1+o,h-.25),r0=pt(u0-o,vm,h+rh),r1=pt(u1+o,vm,h+rh);
  tri(R,e0,r0,r1);tri(R,e0,r1,e1);tri(R,f0,r1,r0);tri(R,f0,f1,r1);
  for(const u of [u0,u1])tri(G,pt(u,v0,h),pt(u,v1,h),pt(u,vm,h+rh));
  return false};
function flushRoofs(X){const THREE=X.THREE;for(const [m,B] of RB){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(B.p,3));g.computeVertexNormals();X.scene.add(new THREE.Mesh(g,m))}RB.clear()}
// ---------- 지형(산) ----------
let terrM=null,TH=null;const HZ={c:null,L:null,max:null};
// 지형 칸 높이(m): 바다 -3, 평지 0. 덕장·보트 자리 고르기에 쓴다
const hAt=(x,z)=>{const T=MT.terrain;if(!TH)return 0;const i=Math.round((x-T.x0)/T.step),j=Math.round((z-T.z0)/T.step);if(i<0||j<0||i>=T.nx||j>=T.nz)return -3;return TH[j*T.nx+i]};
function terrainBuild(X){const THREE=X.THREE,T=MT.terrain;if(!T)return;
  const raw=atob(T.h),nx=T.nx,nz=T.nz,H=TH=new Float32Array(nx*nz);for(let i=0;i<nx*nz;i++){const q=raw.charCodeAt(i*2)|raw.charCodeAt(i*2+1)<<8;H[i]=q?(q-1)/4:-3}
  const pos=new Float32Array(nx*nz*3),col=new Float32Array(nx*nz*3),c=new THREE.Color();
  const rock=new THREE.Color(0x5b5c5e),dark=new THREE.Color(0x3a3d3c),grass=new THREE.Color(WINTER?0xdfe6f0:MONTH>=9?0x7a6a45:0x5c7a3e),snow=new THREE.Color(0xe9eef6),wet=new THREE.Color(0x2e3a40);
  for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const k=j*nx+i,h=H[k];pos[k*3]=T.x0+i*T.step;pos[k*3+1]=h>0?h:h<0?-3:-.25;pos[k*3+2]=T.z0+j*T.step;
    const hx=H[k+(i<nx-1?1:-1)],hz=H[k+(j<nz-1?nx:-nx)],sl=Math.hypot(hx-h,hz-h)/T.step,n=hash(i,j);   // 경사(1 = 45도)
    if(h<0)c.copy(wet);
    else{c.copy(grass).lerp(rock,Math.min(1,Math.max(0,(sl-.55)/.5)));if(h>SNOWLINE&&sl<1.25)c.lerp(snow,Math.min(1,(h-SNOWLINE)/60)*(sl<.9?1:.55));if(sl>1.3)c.lerp(dark,.5)}
    c.multiplyScalar(.9+n*.18);col[k*3]=c.r;col[k*3+1]=c.g;col[k*3+2]=c.b}
  const idx=[];for(let j=0;j<nz-1;j++)for(let i=0;i<nx-1;i++){const a=j*nx+i,b=a+1,d=a+nx,e=d+1;if(H[a]<0&&H[b]<0&&H[d]<0&&H[e]<0)continue;idx.push(a,d,b,b,d,e)}   // 모두 바다인 칸은 안 그린다
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('color',new THREE.BufferAttribute(col,3));g.setIndex(idx);g.computeVertexNormals();
  terrM=new THREE.MeshLambertMaterial({vertexColors:true,fog:false});
  HZ.c={value:new THREE.Color(0x9aaec8)};HZ.L={value:2200};HZ.max={value:.85};
  terrM.onBeforeCompile=s=>{s.uniforms.uHaze=HZ.c;s.uniforms.uHazeL=HZ.L;s.uniforms.uHazeMax=HZ.max;   // 공기 원근: 멀수록 하늘(안개) 색으로. 엔진 안개(수백 m에서 끝남)를 쓰면 산이 안 보여서 따로
    s.vertexShader='varying float vHz;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvHz=-mvPosition.z;');
    s.fragmentShader='uniform vec3 uHaze;uniform float uHazeL;uniform float uHazeMax;varying float vHz;\n'+s.fragmentShader.replace('#include <fog_fragment>','gl_FragColor.rgb=mix(gl_FragColor.rgb,uHaze,clamp(1.0-exp(-vHz/uHazeL),0.0,uHazeMax));\n#include <fog_fragment>')};
  const m=new THREE.Mesh(g,terrM);m.frustumCulled=false;X.scene.add(m);CX.terrain=m}
// ---------- 터널 입구 ----------
let TUN=[],tunT=0,tunGo=null,tunFx=null,tunCD=0;const TUN_FX=1.6;
function tunnelBuild(X){const THREE=X.THREE,L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const conc=L(0x9a968e),rock=L(0x4c4f52),hole=new THREE.MeshBasicMaterial({color:0x050507}),lamp=new THREE.MeshBasicMaterial({color:0xffb050}),snowM=L(0xe6ebf2);
  for(const t of MT.tunnels||[]){const [x,z,dx,dz,name]=t,h=Math.atan2(dx,dz),G=new THREE.Group();G.position.set(x+dx*2,0,z+dz*2);G.rotation.y=h;
    // 아치 틀(콘크리트), 안쪽 검은 굴, 굴 안 주황 등, 위를 덮는 바위 언덕
    const arch=new THREE.Shape();arch.moveTo(-7,0);arch.lineTo(-7,5);arch.absarc(0,5,7,Math.PI,0,true);arch.lineTo(7,0);arch.lineTo(8.6,0);arch.lineTo(8.6,5);arch.absarc(0,5,8.6,0,Math.PI,false);arch.lineTo(-8.6,0);
    const fr=new THREE.Mesh(new THREE.ExtrudeGeometry(arch,{depth:1.2,bevelEnabled:false}),conc);fr.position.z=-1.2;G.add(fr);
    const op=new THREE.Shape();op.moveTo(-7,0);op.lineTo(-7,5);op.absarc(0,5,7,Math.PI,0,true);op.lineTo(7,0);op.lineTo(-7,0);   // 굴 입구(검게): 안쪽 깊이는 그리지 않고 검은 면 + 멀어지는 주황 등 두 줄
    const mouth=new THREE.Mesh(new THREE.ShapeGeometry(op),hole);mouth.rotation.y=Math.PI;mouth.position.z=.3;G.add(mouth);
    for(let i=0;i<7;i++){const sc=1/(1+i*.45),l=new THREE.Mesh(new THREE.PlaneGeometry(.7*sc,.25*sc),lamp);l.rotation.y=Math.PI;l.position.set(-4.2*sc,5+5.5*sc,.2);G.add(l);const l2=l.clone();l2.position.x=4.2*sc;G.add(l2)}
    // 입구 뒤를 덮는 바위 언덕(앞쪽 끝이 입구 틀 바로 뒤에 오게)
    const hill=new THREE.Mesh(new THREE.SphereGeometry(1,18,10,0,Math.PI*2,0,Math.PI/2),WINTER?snowM:rock);hill.scale.set(46,36,60);hill.position.set(0,-2,61);G.add(hill);
    for(const s of [-1,1]){const side=new THREE.Mesh(new THREE.SphereGeometry(1,12,8,0,Math.PI*2,0,Math.PI/2),rock);side.scale.set(20,20,28);side.position.set(s*30,-1,30);G.add(side)}
    // 이름판(파란 바탕 흰 글씨, 노르웨이 터널 표지)
    const [c,cx]=X.cnv(512,96);cx.fillStyle='#1d4fa0';cx.fillRect(0,0,512,96);cx.strokeStyle='#fff';cx.lineWidth=5;cx.strokeRect(6,6,500,84);cx.fillStyle='#fff';cx.font='bold 46px Arial,sans-serif';cx.textAlign='center';cx.textBaseline='middle';cx.fillText(name,256,50,480);
    const sg=new THREE.Mesh(new THREE.PlaneGeometry(9,1.7),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c)}));sg.position.set(0,14.1,-1.3);sg.rotation.y=Math.PI;G.add(sg);
    X.scene.add(G);TUN.push({x,z,dx,dz,name})}
  CX.solids=TUN.map(t=>[t.x+t.dx*30,t.z+t.dz*30,22]);   // 걸어서 언덕 안으로 못 들어가게
  tunFx=document.createElement('div');tunFx.style.cssText='position:fixed;inset:0;background:radial-gradient(ellipse at 50% 55%,#2a1c10 0%,#050505 60%);opacity:0;pointer-events:none;z-index:40;display:flex;align-items:center;justify-content:center;font:700 15px "Chakra Petch",sans-serif;color:#ffb050;letter-spacing:.12em';document.body.appendChild(tunFx);
  window.__tunnels=TUN}
CX.tick=(dt,T)=>{
  if(BOATS.length){const t=performance.now()/1000;for(const b of BOATS){b.g.rotation.z=Math.sin(t*.9+b.ph)*.04;b.g.rotation.x=Math.sin(t*.7+b.ph*1.3)*.03;b.g.position.y=.15+Math.sin(t*1.1+b.ph)*.06}}
  if(AUR.m){const p=T.player;AUR.m.position.set(p.x,0,p.z);AUR.u.value+=dt}
  if(!TUN.length)return;const P=T.player;window.__lofP=[Math.round(P.x),Math.round(P.z)];
  if(tunT>0){tunT-=dt;const u=1-tunT/TUN_FX;if(tunGo&&u>=.35){const o=tunGo;tunGo=null;T.warp(o.x,o.z,o.h)}
    tunFx.style.opacity=String(Math.min(1,u/.12,tunT/.5));if(tunT<=0){tunT=0;tunFx.style.opacity='0'}return}
  if(tunCD>0){tunCD-=dt;return}   // 나온 뒤 3초는 다시 안 들어감(후진으로 두 터널을 오가지 않게)
  if(T.onFoot||TUN.length<2)return;
  for(let i=0;i<TUN.length;i++){const m=TUN[i],ex=P.x-m.x,ez=P.z-m.z,d=ex*m.dx+ez*m.dz,lat=Math.abs(-ex*m.dz+ez*m.dx);
    if(d>-3&&d<10&&lat<6&&P.vx*m.dx+P.vz*m.dz>2){const o=TUN[(i+1)%TUN.length];   // 입구에 닿아 안쪽으로 달리는 중 -> 반대쪽 입구에서 바깥으로
      tunGo={x:o.x-o.dx*7,z:o.z-o.dz*7,h:Math.atan2(-o.dx,-o.dz)};tunT=TUN_FX;tunCD=3+TUN_FX;tunFx.textContent=m.name.toUpperCase();window.__tunN=(window.__tunN||0)+1;break}}};
// ---------- 오로라 ----------
const AUR={m:null,u:null,I:null};
function auroraBuild(X){const THREE=X.THREE,G=new THREE.Group();AUR.u={value:0};AUR.I={value:0};
  const mat=new THREE.ShaderMaterial({uniforms:{uT:AUR.u,uI:AUR.I},transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,fog:false,
    vertexShader:'uniform float uT;varying vec2 vUv;attribute float seed;varying float vS;void main(){vUv=uv;vS=seed;vec3 p=position;float w=sin(uv.x*9.0+uT*.23+seed*7.0)*0.035+sin(uv.x*23.0-uT*.4+seed)*0.012;p.xz*=1.0+w;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.0);}',
    fragmentShader:'uniform float uT;uniform float uI;varying vec2 vUv;varying float vS;void main(){float x=vUv.x,v=vUv.y;'+
      'float ray=.55+.45*sin(x*260.0+sin(x*31.0+uT*.6+vS*5.0)*5.0+uT*.9);ray*=.6+.4*sin(x*67.0-uT*.35+vS*3.0);'+
      'float edge=smoothstep(0.0,.12,x)*smoothstep(1.0,.88,x);float prof=smoothstep(0.0,.08,v)*pow(1.0-v,1.6);'+
      'float pulse=.75+.25*sin(uT*.5+x*6.0+vS*9.0);vec3 c=mix(vec3(.2,1.0,.55),vec3(.55,.35,1.0),smoothstep(.45,1.0,v));c=mix(vec3(.9,.3,.6),c,smoothstep(0.0,.06,v));'+
      'gl_FragColor=vec4(c*ray*prof*edge*pulse*uI*1.25,1.0);}'});
  // 커튼 다섯 겹: 하늘을 동서로 가로지르는 띠(로포텐은 오로라 띠 바로 아래라 머리 위·북쪽·남쪽 하늘에 다 뜬다). 반지름 2~4.4km, 올려본 각도 약 15~50°
  for(const [a0,a1,R,y0,y1,s] of [[-2.2,-.2,3600,1000,3400,.1],[-1.0,1.1,4400,1200,3800,.5],[.4,2.6,3000,900,3000,.8],[2.2,4.4,3400,1000,3200,.3],[3.6,5.6,2400,800,2400,.65]]){
    const N=90,pos=[],uv=[],sd=[],idx=[];
    for(let i=0;i<=N;i++){const t=i/N,a=a0+(a1-a0)*t,r=R*(1+.08*Math.sin(t*5+s*9));for(const [y,v] of [[y0,0],[y1,1]]){pos.push(Math.sin(a)*r,y,-Math.cos(a)*r*.9);uv.push(t,v);sd.push(s)}
      if(i<N){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2)}}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setAttribute('seed',new THREE.Float32BufferAttribute(sd,1));g.setIndex(idx);
    const m=new THREE.Mesh(g,mat);m.frustumCulled=false;m.renderOrder=1;G.add(m)}
  G.visible=false;X.scene.add(G);AUR.m=G}
// ---------- 다리: 난간·가장자리 보(map.js bridges) ----------
// 길은 엔진대로 평평하게 두고, 차도 가장자리에 콘크리트 보(물 위로 0.8m)와 쇠 난간(기둥 2m마다)만 세운다. 다리 끝 3m는 비워 둑과 이어 보이게
function bridgeBuild(X){const THREE=X.THREE,conc=new THREE.MeshLambertMaterial({color:0x8e8c86}),rail=new THREE.MeshLambertMaterial({color:0xc9ccd0,emissive:0x101214});
  const beams=[],posts=[],rails=[];
  for(const b of MT.bridges||[]){const hw=b[0],P=[];for(let i=1;i<b.length;i+=2)P.push([b[i],b[i+1]]);
    let tot=0;const cum=[0];for(let i=1;i<P.length;i++){tot+=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);cum.push(tot)}
    if(tot<8)continue;
    for(let i=1;i<P.length;i++){const a=P[i-1],c=P[i],L=cum[i]-cum[i-1];if(L<.1)continue;const dx=(c[0]-a[0])/L,dz=(c[1]-a[1])/L,h=Math.atan2(dx,dz);
      const s0=Math.max(cum[i-1],3),s1=Math.min(cum[i],tot-3);if(s1-s0<.5)continue;
      for(const sd of [-1,1]){const o=hw+.35,mx=(s0+s1)/2-cum[i-1],x=a[0]+dx*mx-dz*o*sd,z=a[1]+dz*mx+dx*o*sd;
        beams.push([x,z,h,s1-s0]);rails.push([x,z,h,s1-s0]);
        for(let t=s0;t<=s1;t+=2){const u=t-cum[i-1];posts.push([a[0]+dx*u-dz*o*sd,a[1]+dz*u+dx*o*sd])}}}}
  const inst=(geo,mat,list,f)=>{if(!list.length)return;const m=new THREE.InstancedMesh(geo,mat,list.length),o=new THREE.Object3D();list.forEach((v,i)=>{f(o,v);o.updateMatrix();m.setMatrixAt(i,o.matrix)});X.scene.add(m)};
  inst(new THREE.BoxGeometry(.6,.9,1),conc,beams,(o,[x,z,h,L])=>{o.position.set(x,.3,z);o.rotation.set(0,h,0);o.scale.set(1,1,L)});
  inst(new THREE.BoxGeometry(.08,1.1,.08),rail,posts,(o,[x,z])=>{o.position.set(x,1.3,z);o.rotation.set(0,0,0);o.scale.set(1,1,1)});
  inst(new THREE.BoxGeometry(.1,.12,1),rail,rails,(o,[x,z,h,L])=>{o.position.set(x,1.8,z);o.rotation.set(0,h,0);o.scale.set(1,1,L)});
  inst(new THREE.BoxGeometry(.06,.08,1),rail,rails,(o,[x,z,h,L])=>{o.position.set(x,1.3,z);o.rotation.set(0,h,0);o.scale.set(1,1,L)});
  window.__bridges=(MT.bridges||[]).length}
// ---------- 덕장(대구 말리는 나무틀) ----------
// 실제로는 2~6월에만 생선(tørrfisk)이 걸린다. 그 밖엔 빈 나무틀. 자리: 레이네·사크리쇠위·함뇌위 둘레 평지, 차도에서 12~70m, 집에서 4m 넘게 떨어진 곳
const FISH=MONTH>=2&&MONTH<=6;
function racksBuild(X){const THREE=X.THREE,wood=new THREE.MeshLambertMaterial({color:0x5a4430}),fishM=new THREE.MeshLambertMaterial({color:0xc9b48e,emissive:0x1a140c});
  const CEN=[[13.0888,67.9325],[13.1160,67.9420],[13.1326,67.9461]].map(([lo,la])=>X.LL(lo,la));
  let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;const spots=[];
  for(let tries=0;tries<4000&&spots.length<16;tries++){const c=CEN[tries%3],a=rnd()*6.283,r=60+rnd()*520,x=c[0]+Math.cos(a)*r,z=c[1]+Math.sin(a)*r;
    if(hAt(x,z)!==0||hAt(x+8,z)!==0||hAt(x-8,z)!==0)continue;const d=-X.roadD(x,z);if(!(d>12&&d<70))continue;   // roadD: 차도 안쪽 깊이(밖이면 음수)if(X.inBuilding(x,z,4)||X.inBuilding(x+7,z,3)||X.inBuilding(x-7,z,3))continue;
    if(spots.some(s=>Math.hypot(s[0]-x,s[1]-z)<22))continue;spots.push([x,z,rnd()*3.14])}
  const posts=[],beams=[],fish=[];
  for(const [x,z,h] of spots){const L=14,cs=Math.cos(h),sn=Math.sin(h);   // 4m마다 A자 다리, 위에 가로대 두 줄
    for(let u=-L/2;u<=L/2+.01;u+=3.5)for(const sd of [-1,1])posts.push([x+cs*u,z-sn*u,h,sd]);
    for(const y of [2.6,1.9])beams.push([x,z,h,y,L]);
    if(FISH)for(let u=-L/2+.4;u<L/2;u+=.42)for(const y of [2.6,1.9])fish.push([x+cs*u,z-sn*u,y,h])}
  const inst=(geo,mat,list,f)=>{if(!list.length)return;const m=new THREE.InstancedMesh(geo,mat,list.length),o=new THREE.Object3D();list.forEach((v,i)=>{o.rotation.set(0,0,0);o.scale.set(1,1,1);f(o,v);o.updateMatrix();m.setMatrixAt(i,o.matrix)});X.scene.add(m)};
  inst(new THREE.BoxGeometry(.14,3,.14),wood,posts,(o,[x,z,h,sd])=>{o.position.set(x,1.4,z);o.rotation.set(0,h,sd*.28,'YXZ')});
  inst(new THREE.BoxGeometry(1,.12,.12),wood,beams,(o,[x,z,h,y,L])=>{o.position.set(x,y,z);o.rotation.set(0,h,0);o.scale.set(L,1,1)});
  inst(new THREE.ConeGeometry(.09,.75,5),fishM,fish,(o,[x,z,y,h])=>{o.position.set(x,y-.42,z);o.rotation.set(Math.PI,h,0)});
  window.__racks=spots.length;window.__rackSpots=spots}
// ---------- 바닷가 보트 ----------
// 집(로르부) 가까운 바다에 작은 어선·보트. 물결에 살짝 흔들린다(tick)
const BOATS=[];
function boatsBuild(X){const THREE=X.THREE,L=(c)=>new THREE.MeshLambertMaterial({color:c});
  const hullC=[0xeeeeea,0xb8302a,0x2a4f7a,0xe8e2d0,0x3a6a4a],white=L(0xf2f2ee),dark=L(0x222428),glass=new THREE.MeshLambertMaterial({color:0x223040,emissive:0x0a1218});
  const hs=new THREE.Shape();hs.moveTo(-1,-2.6);hs.lineTo(1,-2.6);hs.lineTo(1.1,1.2);hs.quadraticCurveTo(.9,2.4,0,3.1);hs.quadraticCurveTo(-.9,2.4,-1.1,1.2);hs.lineTo(-1,-2.6);
  const hullG=new THREE.ExtrudeGeometry(hs,{depth:1.1,bevelEnabled:false});hullG.rotateX(-Math.PI/2);hullG.translate(0,-.35,0);   // 길이 5.7m, 폭 2.2m, 물 위 0.75m
  let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  const B=MT.bld||[];
  for(let k=0;k<B.length&&BOATS.length<28;k+=3){const b=B[k];let cx=0,cz=0,n=0;for(let i=1;i<b.length;i+=2){cx+=b[i]/10;cz+=b[i+1]/10;n++}cx/=n;cz/=n;
    for(let t=0;t<10;t++){const a=rnd()*6.283,r=12+rnd()*22,x=cx+Math.cos(a)*r,z=cz+Math.sin(a)*r;
      if(hAt(x,z)>=0||hAt(x+4,z)>=0||hAt(x-4,z)>=0||hAt(x,z+4)>=0||hAt(x,z-4)>=0)continue;if(X.roadD(x,z)>-8)continue;if(BOATS.some(o=>Math.hypot(o.x-x,o.z-z)<9))continue;
      const g=new THREE.Group(),big=rnd()<.4;g.add(new THREE.Mesh(hullG,L(hullC[Math.floor(rnd()*hullC.length)])));
      const rim=new THREE.Mesh(new THREE.BoxGeometry(2.3,.12,5.6),dark);rim.position.set(0,.78,.1);g.add(rim);
      if(big){const cab=new THREE.Mesh(new THREE.BoxGeometry(1.5,1.3,1.6),white);cab.position.set(0,1.4,-.9);g.add(cab);const w=new THREE.Mesh(new THREE.BoxGeometry(1.52,.45,1.62),glass);w.position.set(0,1.75,-.9);g.add(w);
        const mast=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,3.2,6),dark);mast.position.set(0,2.6,-.4);g.add(mast)}
      g.position.set(x,.15,z);g.rotation.y=rnd()*6.283;if(big)g.scale.setScalar(1.35);X.scene.add(g);BOATS.push({g,x,z,ph:rnd()*6});break}}
  window.__boats=BOATS.length;window.__boatSpots=BOATS.map(b=>[Math.round(b.x),Math.round(b.z)])}
// ---------- 하늘·빛 ----------
CX.env=(k,h)=>{skySun(k,h);   // 해 자리(엔진 표준은 sky:'sun'이지만 로포텐은 ?date·백야·극야용 자체 해 계산을 쓴다. 하늘 시각은 CX.skyHour)
  k.far=Math.max(k.far*2.2,k.far+300);   // 작은 마을이라 멀리까지 그린다(산과 바다가 보이게)
  const a=auroraLevel(k);if(AUR.m){AUR.m.visible=a>.02;AUR.I.value=a;if(a>.02){k.hs=lerpHex(k.hs,0x3a8a6a,.35*a);k.hi+=.12*a}}
  if(HZ.c){HZ.c.value.setHex(k.fog);const wx=X0?X0.ENV.wx:'clear';HZ.L.value=wx==='fog'?500:wx==='snow'?700:wx==='rain'||wx==='storm'?900:wx==='cloudy'?1700:2600;HZ.max.value=wx==='clear'?.8:.95}
  if(SEA.m){SEA.m.color.setHex(lerpHex(0x1a3346,k.fog,.14));SEA.m.specular.setHex(0x3a4a58);SEA.m.emissive.setHex(a>.02?lerpHex(0x050c14,0x0c4a2a,a*.28):0x050c14)}   // 오로라가 뜨면 바다에 초록빛
  CX.aurora=a};
const SEA={m:null};
// 해를 하늘 그림의 실제 방위·높이 자리에(엔진 sky:'sun'과 같은 식, CX.env에서 부름. NATURE_PLAN 2로 skyTweak 없앰). 6월 자정의 해는 북쪽 바다 위에
const skySun=(k,h)=>{const s=CX.sun||sun(instant(h));k.sunX=((768-s.az/360*1024)%1024+1024)%1024;k.sunY=256-s.el*2.84;if(s.el<-1)k.sunA=0};
const lerpHex=(a,b,t)=>{const ar=a>>16&255,ag=a>>8&255,ab=a&255,br=b>>16&255,bg=b>>8&255,bb=b&255;return Math.round(ar+(br-ar)*t)<<16|Math.round(ag+(bg-ag)*t)<<8|Math.round(ab+(bb-ab)*t)};
// ---------- 시작 ----------
CX.init=X=>{const THREE=X.THREE;X0=X;
  X.camera.far=9000;X.camera.updateProjectionMatrix();
  if(!houseMats)houseMats=HOUSE.map((c,i)=>houseMat(X,c[0],i*37+5));CX.tiledMats=houseMats;
  terrainBuild(X);tunnelBuild(X);auroraBuild(X);flushRoofs(X);bridgeBuild(X);racksBuild(X);boatsBuild(X);
  // 바다: 엔진 연못 재질(밝은 파랑)을 북쪽 바다 색으로. env에서 하늘색을 조금 섞는다
  X.scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.color&&o.material.color.getHex()===0x2c5a9a&&!SEA.m){SEA.m=o.material}});
  if(SEA.m){SEA.m.color.setHex(0x1f3a4e);SEA.m.emissive.setHex(0x050c14);SEA.m.shininess=60}
  // 땅: 겨울엔 눈, 여름엔 풀·자갈 (엔진 보도 바닥을 바꾼다)
  const [c,x]=X.cnv(256,256);x.fillStyle=WINTER?'#d9e0ea':'#5d6e48';x.fillRect(0,0,256,256);
  for(let i=0;i<5000;i++){x.fillStyle=WINTER?(Math.random()<.5?'rgba(160,175,200,.25)':'rgba(255,255,255,.5)'):(Math.random()<.5?'rgba(40,50,30,.3)':'rgba(150,160,110,.22)');x.fillRect(Math.random()*256,Math.random()*256,2,2)}
  const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso;
  if(X.GROUND.walk){X.GROUND.walk.map=t;X.GROUND.walk.needsUpdate=true}
  {const cam=X.camera,lk=cam.lookAt.bind(cam);cam.lookAt=function(...a){const o=window.__lofCam;if(o){cam.position.set(o[0],o[1],o[2]);return lk(o[3],o[4],o[5])}return lk(...a)}}   // 시험용: window.__lofCam=[x,y,z,보는x,y,z]로 카메라 고정
  window.__lof={sun:()=>CX.sun,aurora:()=>CX.aurora,kp:()=>KP,month:MONTH,snowline:SNOWLINE}};
// 엔진이 집 벽을 만들기 전에 재질이 있어야 해서, 첫 wallMat 때 만든다
{const wm=CX.wallMat;CX.wallMat=(b,h,X)=>{if(!houseMats){houseMats=HOUSE.map((c,i)=>houseMat(X,c[0],i*37+5));CX.tiledMats=houseMats}
  if(!gableMats){const THREE=X.THREE;gableMats=HOUSE.map(c=>new THREE.MeshLambertMaterial({color:c[0]}));roofM=new THREE.MeshLambertMaterial({color:0x2b2a2e,side:THREE.DoubleSide});roofSnow=new THREE.MeshLambertMaterial({color:0xe8edf4,side:THREE.DoubleSide})}
  return wm(b,h,X)}}
{const bd=CX.building;CX.building=(b,X)=>{if(!gableMats)CX.wallMat(b,b.h,X);return bd(b,X)}}
return CX;
})();
