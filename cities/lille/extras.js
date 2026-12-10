/* 릴 대학가 전용 코드 (2026-12-09). 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - 모습(승인 시안 docs/mockups/lille_look.html ③ 섞기): 캠퍼스(map.js campus 안) = 회색 금속판, 15m 넘는 건물 = 흰 콘크리트 + 파랑·빨강 세로 띠(트리올로),
     나머지 = 붉은 벽돌. 보도는 붉은 벽돌색. 퐁 드 부아 캠퍼스에 여러 갈래 가로등
   - 지하철 1호선 VAL(승인 시안 docs/mockups/lille_metro.html 열차 ③ 옛·새 섞기, 선로 ① 실제처럼): map.js metro(tools/lille/add_metro.py, OSM)
     종류 0 지상·1 고가·2 땅 파인 길(엔진 땅을 팔 수 없어 땅 높이에 두고 양옆 돌 옹벽)·3 지하(안 그림, 입구 벽만). 역 5곳, 2량 열차 4대가 오간다
   - 실제 운영사 로고(흰 네모 빨간 M)는 쓰지 않고 파란 M 표지 */
window.CITY_X=(()=>{
const CX={};
const M=window.CITY_MAP||{};
const CAMP=(M.campus||[]).map(r=>{const P=[];for(let i=0;i<r.length;i+=2)P.push([r[i]/10,r[i+1]/10]);return P});
const inP=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const [xi,zi]=P[i],[xj,zj]=P[j];if((zi>z)!==(zj>z)&&x<(xj-xi)*(z-zi)/(zj-zi)+xi)c=!c}return c};
const inCampus=(x,z)=>CAMP.some(P=>inP(P,x,z));
const hs=b=>{const v=Math.sin(b.pts[0][0]*12.9898+b.pts[0][1]*78.233)*43758.5453;return v-Math.floor(v)};

// ---------- 건물 벽 ----------
let WM=null;
const mats=X=>{if(WM)return WM;const THREE=X.THREE;let sd=11;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const tex=draw=>{const [a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);draw(x,y);
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
    return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})};   // 그림 한 장 = 가로 32m, 세로 48m (층 3m = 24px)
  const glow=(y,x0,y0,w,h)=>{if(r()<.38){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.45+r()*.45;y.fillRect(x0,y0,w,h);y.globalAlpha=1}};
  // 붉은 벽돌: 줄눈, 층마다 흰 테 창 3m 간격
  const brick=wall=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let yy=0;yy<384;yy+=3){x.fillStyle=`rgba(0,0,0,${.05+r()*.05})`;x.fillRect(0,yy,256,1)}
    for(let i=0;i<500;i++){x.fillStyle=`rgba(${r()<.5?'40,10,0':'255,200,170'},.08)`;x.fillRect(r()*256,Math.floor(r()*128)*3,6+r()*6,2)}
    for(let f=0;f<16;f++){const y0=f*24;for(let c=0;c<8;c++){const x0=c*32+9;x.fillStyle='#e9e4da';x.fillRect(x0-1,y0+5,16,15);x.fillStyle='#2d3444';x.fillRect(x0+1,y0+7,12,11);glow(y,x0+1,y0+7,12,11)}
      x.fillStyle='rgba(255,255,255,.12)';x.fillRect(0,y0+22,256,2)}});
  // 흰 콘크리트 아파트: 층마다 발코니 띠, 세로 색 띠 한 줄
  const white=(wall,stripe)=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let f=0;f<16;f++){const y0=f*24;x.fillStyle='#3a4a66';x.fillRect(0,y0+6,256,11);for(let c=0;c<16;c++)glow(y,c*16+2,y0+6,12,11);
      x.fillStyle='#f4f3ef';x.fillRect(0,y0+17,256,5);x.fillStyle='rgba(0,0,0,.1)';x.fillRect(0,y0+22,256,2)}
    for(let c=0;c<8;c++){x.fillStyle=wall;x.fillRect(c*32,0,3,384)}
    if(stripe){x.fillStyle=stripe;x.fillRect(150,0,14,384)}});
  // 캠퍼스 금속판: 세로 이음, 가로 띠 창
  const metal=wall=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let c=0;c<256;c+=12){x.fillStyle='rgba(0,0,0,.16)';x.fillRect(c,0,1,384);x.fillStyle='rgba(255,255,255,.08)';x.fillRect(c+1,0,1,384)}
    for(let f=0;f<12;f++){const y0=f*32;x.fillStyle='#2f3a4a';x.fillRect(0,y0+10,256,12);for(let c=0;c<16;c++)glow(y,c*16,y0+10,14,12);x.fillStyle='rgba(0,0,0,.2)';x.fillRect(0,y0+22,256,2)}});
  WM={brick:['#9c4a36','#8a4232','#a85a40','#94503c'].map(brick),
      white:[['#e7e5df','#3d6fb5'],['#e2e0d8','#c94b3c'],['#ecebe6',null],['#dcdcd6','#3d6fb5']].map(([w,s])=>white(w,s)),
      metal:['#9aa0a7','#a7abb0','#8f959c'].map(metal)};
  const all=[...WM.brick,...WM.white,...WM.metal];CX.tiledMats=(CX.tiledMats||[]).concat(all);
  for(const m of all)m.color.multiplyScalar(.62);   // 한낮에 하얗게 날아가지 않게(파리·호놀룰루와 같은 방법)
  return WM};
CX.wallMat=(b,h,X)=>{if(b.lm&&b.lm.shape)return null;const W=mats(X),q=hs(b);
  let cx=0,cz=0;for(const p of b.pts){cx+=p[0];cz+=p[1]}cx/=b.pts.length;cz/=b.pts.length;
  if(Math.hypot(cx-V2.mall[0],cz-V2.mall[1])<20)return v2Mats(X).mall;    // V2 쇼핑몰 본관(흰 판 + 아래 유리 띠)
  if(Math.hypot(cx-V2.park[0],cz-V2.park[1])<20)return v2Mats(X).park;    // P2/P3 2층 주차빌딩(벽돌 + 층마다 트인 띠)
  if(inCampus(cx,cz))return W.metal[Math.floor(q*3)];
  return h>=15?W.white[Math.floor(q*4)]:W.brick[Math.floor(q*4)]};

// V2 광장의 가느다란 OSM 조각 둘(높이 6.4m·9.6m)은 벽돌 덩어리 대신 기둥 위 얇은 회색 지붕으로(사진처럼 광장이 트여 보이게). 부딪힘은 엔진 그대로
const CANOPY=[[-345.8,-111.7],[-354.2,-105]];
CX.building=(b,X)=>{let cx=0,cz=0;for(const p of b.pts){cx+=p[0];cz+=p[1]}cx/=b.pts.length;cz/=b.pts.length;
  if(!CANOPY.some(([x,z])=>Math.hypot(cx-x,cz-z)<4))return false;const THREE=X.THREE,h=Math.min(b.h||5,5.5),sh=new THREE.Shape();
  b.pts.forEach(([x,z],i)=>i?sh.lineTo(x,-z):sh.moveTo(x,-z));const g=new THREE.ExtrudeGeometry(sh,{depth:.3,bevelEnabled:false});g.rotateX(-Math.PI/2);g.translate(0,h-.3,0);
  const m=new THREE.MeshLambertMaterial({color:0x5a636e});X.CUR.add(new THREE.Mesh(g,m));
  const pg=new THREE.CylinderGeometry(.12,.12,h,6);b.pts.slice(0,8).forEach(([x,z],i)=>{if(i%2)return;const p=new THREE.Mesh(pg,m);p.position.set(x,h/2,z);X.CUR.add(p)});return true};

// 평평한 지붕: 회색 자갈(엔진 기본 보라 지붕 대신)
let RM=null;CX.roofMat=(b,X)=>RM||(RM=new X.THREE.MeshLambertMaterial({color:0x3a3b3e}));

// ---------- 지하철 1호선 ----------
const BX=M.box||[-1e9,-1e9,1e9,1e9];
let S=[],STEP=6,LEN=0,STOPS=[],trains=[],mmSeg=[],winMat=null,lastNight=null,lampMat=null;
CX.metro=null;   // 시험용
function buildPath(){const p=(M.metro&&M.metro.p)||[];const P=[];
  for(let i=0;i<p.length;i+=3){const x=p[i]/10,z=p[i+1]/10;if(x<BX[0]/10+20||x>BX[2]/10-20||z<BX[1]/10+20||z>BX[3]/10-20)break;P.push([x,z,p[i+2]])}
  if(P.length<2)return;
  // 높이: 고가 6.5m, 나머지 0.25m. 기울기 6%로 이어지게(고가 끝이 내려와 땅에 닿음)
  const y=P.map(q=>q[2]===1?6.5:.25),d=[0];for(let i=1;i<P.length;i++)d.push(Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));
  for(let i=1;i<P.length;i++)y[i]=Math.min(y[i],y[i-1]+.06*d[i]);for(let i=P.length-2;i>=0;i--)y[i]=Math.min(y[i],y[i+1]+.06*d[i+1]);
  // 6m마다 다시 찍기
  let acc=0;for(let i=0;i<P.length-1;i++){const L=d[i+1],n=Math.max(1,Math.ceil(L/STEP));for(let k=0;k<n;k++){const t=k/n;
    S.push({x:P[i][0]+(P[i+1][0]-P[i][0])*t,z:P[i][1]+(P[i+1][1]-P[i][1])*t,y:y[i]+(y[i+1]-y[i])*t,k:P[i][2],s:acc+L*t})}acc+=L}
  const e=P[P.length-1];S.push({x:e[0],z:e[1],y:y[y.length-1],k:P[P.length-2][2],s:acc});LEN=acc;
  for(let i=0;i<S.length;i++){const a=S[Math.max(0,i-1)],b=S[Math.min(S.length-1,i+1)],l=Math.hypot(b.x-a.x,b.z-a.z)||1;S[i].tx=(b.x-a.x)/l;S[i].tz=(b.z-a.z)/l}}
const at=s=>{s=Math.max(0,Math.min(LEN,s));let lo=0,hi=S.length-1;while(hi-lo>1){const m=(lo+hi)>>1;if(S[m].s<=s)lo=m;else hi=m}
  const a=S[lo],b=S[hi],t=(s-a.s)/((b.s-a.s)||1);return {x:a.x+(b.x-a.x)*t,z:a.z+(b.z-a.z)*t,y:a.y+(b.y-a.y)*t,k:a.k,tx:a.tx,tz:a.tz}};
const nearS=(x,z)=>{let best=null,bd=1e9;for(const q of S){const d=Math.hypot(q.x-x,q.z-z);if(d<bd){bd=d;best=q}}return [best,bd]};

function buildMetro(X){const THREE=X.THREE;buildPath();if(!S.length)return;
  const L=c=>new THREE.MeshLambertMaterial({color:c}),box=new THREE.BoxGeometry(1,1,1),d=new THREE.Object3D();d.rotation.order='YXZ';
  const I={};const inst=(k,c,n)=>{I[k]=new THREE.InstancedMesh(box,L(c),n);I[k].count=0;I[k].receiveShadow=true;return I[k]};
  inst('deck',0x9d9a93,900);inst('run',0x77746f,2400);inst('par',0xaaa69d,900);inst('wall',0x958f82,900);inst('fence',0x3f444b,900);inst('pil',0xa29e95,200);
  inst('brick',0x7d3e2e,60);inst('dark',0x121418,40);inst('roof',0xc9c6bf,40);inst('plat',0x8c8a86,40);
  const put=(k,x,y,z,yaw,pitch,sx,sy,sz)=>{const m=I[k];if(m.count>=m.instanceMatrix.count)return;d.position.set(x,y,z);d.rotation.set(pitch,yaw,0);d.scale.set(sx,sy,sz);d.updateMatrix();m.setMatrixAt(m.count++,d.matrix)};
  const side=(q,o)=>[q.x+q.tz*o,q.z-q.tx*o];   // 진행 방향 오른쪽 o m
  CX.solids=CX.solids||[];let nextPil=0;
  for(let i=0;i<S.length-1;i++){const a=S[i],b=S[i+1];if(a.k===3)continue;
    const dx=b.x-a.x,dz=b.z-a.z,l=Math.hypot(dx,dz);if(l<.01)continue;const yaw=Math.atan2(dx,dz),pitch=-Math.atan2(b.y-a.y,l),mx=(a.x+b.x)/2,mz=(a.z+b.z)/2,my=(a.y+b.y)/2,q={x:mx,z:mz,tx:dx/l,tz:dz/l};
    const up=my>1.6;
    if(up){put('deck',mx,my-.9,mz,yaw,pitch,8.6,1,l+.05);for(const o of [-4.15,4.15]){const [x,z]=side(q,o);put('par',x,my-.4+.45,z,yaw,pitch,.25,.9,l+.05)}}
    else{put('deck',mx,my-.4,mz,yaw,pitch,8,.3,l+.05);
      for(const o of [-4.6,4.6]){const [x,z]=side(q,o);if(a.k===2)put('wall',x,my-.25+.7,z,yaw,pitch,.5,1.4,l+.05);else put('fence',x,my-.25+.6,z,yaw,pitch,.06,1.2,l+.05)}}
    for(const o of [-2.35,-.85,.85,2.35]){const [x,z]=side(q,o);put('run',x,my-.2,z,yaw,pitch,.45,.4,l+.05)}
    if(up&&a.s>=nextPil){nextPil=a.s+24;if(X.roadD(a.x,a.z)<-1.2){const h=a.y-1.4;put('pil',a.x,h/2,a.z,yaw,0,1.4,h,1.7);CX.solids.push([a.x,a.z,1.0])}else nextPil=a.s+3}}
  // 지하 입구(땅 높이 구간과 지하가 만나는 곳)
  for(let i=1;i<S.length;i++){const a=S[i-1],b=S[i];if((a.k===3)===(b.k===3))continue;const q=a.k===3?a:b,o=a.k===3?b:a;
    const yaw=Math.atan2(q.x-o.x,q.z-o.z),ux=Math.sin(yaw),uz=Math.cos(yaw),cx=o.x+ux*2,cz=o.z+uz*2;
    put('brick',cx,3,cz,yaw,0,11,6,4);put('dark',cx-ux*2.05,2,cz-uz*2.05,yaw,0,8,4,.1);put('roof',cx,6.15,cz,yaw,0,11.6,.3,4.6)}
  // 표지: 파란 M, 역 이름판
  const [mc,mx]=X.cnv(128,128);mx.fillStyle='#fff';mx.fillRect(0,0,128,128);mx.fillStyle='#1d5fb4';mx.fillRect(8,8,112,112);mx.fillStyle='#fff';mx.font='bold 92px Arial,sans-serif';mx.textAlign='center';mx.textBaseline='middle';mx.fillText('M',64,70);
  const mSign=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(mc)}),plane=new THREE.PlaneGeometry(1,1),poleM=L(0x3c3f46);
  const nameMat=nm=>{const [c,x]=X.cnv(512,64);x.fillStyle='#14326b';x.fillRect(0,0,512,64);x.fillStyle='#fff';x.font='bold 40px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(nm,256,34);return new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),side:THREE.DoubleSide})};
  const sign=(x,z,yaw)=>{const g=new THREE.Group(),p=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,3.6,6),poleM);p.position.y=1.8;g.add(p);
    for(const r of [0,Math.PI]){const s=new THREE.Mesh(plane,mSign);s.scale.set(1.1,1.1,1);s.position.y=3.9;s.rotation.y=r;g.add(s)}g.position.set(x,0,z);g.rotation.y=yaw;X.scene.add(g);CX.solids.push([x,z,.25])};
  const free=(x,z,r)=>X.roadD(x,z)<-r&&!X.inBuilding(x,z,r);
  const glass=new THREE.MeshLambertMaterial({color:0x9fc4dc,transparent:true,opacity:.55,emissive:0x1a2a33});
  CX.stations=[];
  for(const [nm,sx,sz] of (M.metro&&M.metro.st)||[]){const [q,dd]=nearS(sx/10,sz/10);if(!q||dd>80)continue;const yaw=Math.atan2(q.tx,q.tz),nmM=nameMat(nm);
    STOPS.push(q.s);const stn={nm,k:q.k,s:q.s,x:q.x,z:q.z};CX.stations.push(stn);
    if(nm==='HOTEL DE VILLE'){HDV=[stn,nmM,sign];stn.x=V2.exit[0];stn.z=V2.exit[1];continue}   // 출구는 V2와 함께 칸이 들어온 뒤 만든다(buildV2)   // 사진처럼 비스듬한 유리 지붕 출구(V2 아치 앞)
    if(q.k===3){   // 지하 역: 땅 위 벽돌 입구
      let spot=null;for(let r=10;r<60&&!spot;r+=5)for(let a=0;a<8;a++){const x=sx/10+Math.cos(a*.785)*r,z=sz/10+Math.sin(a*.785)*r;if(free(x,z,4.5)){spot=[x,z];break}}
      if(!spot)continue;const [x,z]=spot;stn.x=x;stn.z=z;   // 미니맵 M은 땅 위 입구 자리put('brick',x,1.8,z,yaw,0,6,3.6,4.2);put('roof',x,3.75,z,yaw,0,6.8,.3,5);put('dark',x+Math.sin(yaw)*2.12,1.3,z+Math.cos(yaw)*2.12,yaw,0,2.6,2.6,.1);
      const n=new THREE.Mesh(plane,nmM);n.scale.set(5.6,.7,1);n.position.set(x+Math.sin(yaw)*2.15,3.1,z+Math.cos(yaw)*2.15);n.rotation.y=yaw;X.scene.add(n);
      sign(x+Math.cos(yaw)*4.5,z-Math.sin(yaw)*4.5,yaw);CX.solids.push([x,z,2.6]);continue}
    const y=q.y,up=y>1.6;
    if(up){put('deck',q.x,y-.9,q.z,yaw,0,15,1,50);
      const h=new THREE.Mesh(box,glass);h.scale.set(13,4,44);h.position.set(q.x,y+2,q.z);h.rotation.y=yaw;X.scene.add(h);
      put('roof',q.x,y+4.2,q.z,yaw,0,15.5,.5,47);
      // 땅에서 올라가는 벽돌 계단탑(차도가 아니면)
      for(const o of [9.5,-9.5]){const [x,z]=side(q,o);if(free(x,z,3.5)){put('brick',x,y/2+1,z,yaw,0,5,y+2,8);sign(x+Math.sin(yaw)*5,z+Math.cos(yaw)*5,yaw);CX.solids.push([x,z,3.2]);break}}}
    else{for(const o of [-4.15,4.15]){const [x,z]=side(q,o);put('plat',x,y+.1,z,yaw,0,2.2,.9,50);put('roof',x,y+3.6,z,yaw,0,3,.2,40)}
      const [x,z]=side(q,9);if(free(x,z,4)){put('brick',x,2,z,yaw,0,6,4,10);sign(x+Math.sin(yaw)*6,z+Math.cos(yaw)*6,yaw);CX.solids.push([x,z,3.2])}}
    for(const o of [-5.4,5.4]){const [x,z]=side(q,o),n=new THREE.Mesh(plane,nmM);n.scale.set(6,.75,1);n.position.set(x,y+2.6,z);n.rotation.y=yaw+Math.PI/2;X.scene.add(n)}}
  STOPS.sort((a,b)=>a-b);
  for(const k in I){I[k].instanceMatrix.needsUpdate=true;if(I[k].count)X.scene.add(I[k])}
  // 미니맵 선(노랑, 지하는 점선)
  let cur=null;for(const q of S){const u=q.k===3;if(!cur||cur.u!==u){if(cur)cur.p.push([q.x,q.z]);cur={u,p:[]};mmSeg.push(cur)}cur.p.push([q.x,q.z])}
  // 열차: 옛(VAL 208, 흰 몸통·짙은 아래·초록·노랑·빨강 줄)과 새(은회색·빨간 테) 섞어 4대
  winMat=new THREE.MeshLambertMaterial({color:0x26303d,emissive:0x000000});
  const car=(old,front)=>{const g=new THREE.Group(),b=(c,w,h,l,y,z=0,m)=>{const o=new THREE.Mesh(box,m||L(c));o.scale.set(w,h,l);o.position.set(0,y,z);g.add(o);return o};
    b(old?0xeeeeea:0xd5d8dc,2.06,2.7,12.6,.45+1.35);
    if(old){b(0x34373c,2.08,.7,12.6,.8);b(0xc9302c,2.09,.07,12.6,1.18);b(0xf2c230,2.09,.07,12.6,1.27);b(0x2f8f4e,2.09,.07,12.6,1.36);b(0,2.1,.85,11.4,2.1,0,winMat)}
    else{b(0x4d5258,2.08,.55,12.6,.72);b(0xe0262b,2.09,.1,12.6,1.04);b(0,2.1,1.05,11.6,2.05,0,winMat)}
    if(front){b(0,1.8,1.2,.06,2.0,6.31,winMat);if(!old){b(0xe0262b,1.95,.12,.08,2.7,6.32);b(0xe0262b,1.95,.12,.08,1.35,6.32)}}
    b(old?0xd8d8d2:0xbfc3c8,1.9,.15,12.2,3.2);return g};
  for(let n=0;n<4;n++){const old=n%2===0,cars=[car(old,true),car(old,true)];cars[1].rotation.order='YXZ';cars[0].rotation.order='YXZ';cars.forEach(c=>X.scene.add(c));
    const dir=n<2?1:-1,st0=STOPS.length?STOPS[Math.floor(n*STOPS.length/4)%STOPS.length]:LEN*n/4,st=Math.max(TL,Math.min(LEN-TL,st0+dir*HALF));trains.push({cars,s:st,dir,v:0,wait:6+n*9})}
  CX.metro={len:LEN,stops:STOPS,trains,S}}
function poseTrain(t){for(let c=0;c<2;c++){const sc=t.s-t.dir*(6.4+c*13.2),a=at(sc-6),b=at(sc+6),q=at(sc),o=t.dir>0?1.6:-1.6,g=t.cars[c];
  g.visible=q.k!==3&&a.k!==3&&b.k!==3;if(!g.visible)continue;
  g.position.set(q.x+q.tz*o,q.y,q.z-q.tx*o);const yaw=Math.atan2(b.x-a.x,b.z-a.z)+(t.dir>0?0:Math.PI);g.rotation.set((t.dir>0?-1:1)*Math.atan2(b.y-a.y,12),yaw,0)}}
const TL=26.4,HALF=13.2;   // 열차 길이: 머리(s)에서 뒤로 2량. 역에서는 열차 가운데가 승강장 가운데에 선다
const nextStop=t=>{if(t.dir>0){for(const s of STOPS)if(s+HALF>t.s+1&&s+HALF<=LEN)return [s+HALF,1];return [LEN,0]}
  for(let i=STOPS.length-1;i>=0;i--)if(STOPS[i]-HALF<t.s-1&&STOPS[i]-HALF>=0)return [STOPS[i]-HALF,1];return [0,0]};
let nightT=0;
CX.tick=(dt,T)=>{if(!S.length)return;dt=Math.min(dt,.1);
  for(const t of trains){if(t.wait>0){t.wait-=dt;poseTrain(t);continue}
    const [tg,isSt]=nextStop(t),dist=(tg-t.s)*t.dir;
    if(dist<=.3){t.s=tg;t.v=0;if(isSt)t.wait=16+Math.random()*6;else{t.wait=30;t.dir=-t.dir;t.s+=t.dir*TL}poseTrain(t);continue}
    t.v=Math.min(16,t.v+1.1*dt,Math.sqrt(2*1.1*dist));t.s+=t.dir*Math.min(t.v*dt,dist);poseTrain(t)}
  if((nightT-=dt)<=0){nightT=2;const h=CX._X&&CX._X.localHour?CX._X.localHour():12,night=h<7||h>=18.5;
    if(night!==lastNight){lastNight=night;winMat.emissive.setHex(night?0x8a7a55:0x000000);if(lampMat)lampMat.emissive.setHex(night?0xffe7b0:0x000000);for(const [m,c] of V2_NIGHT)m.emissive.setHex(night?c:0);for(const o of V2_GLOW)o.visible=night}}};
CX.mini=(ctx,P2,C,act)=>{if(!mmSeg.length)return;ctx.save();ctx.strokeStyle='rgba(255,207,63,.9)';ctx.lineWidth=3;
  for(const g of mmSeg){ctx.setLineDash(g.u?[5,5]:[]);ctx.beginPath();g.p.forEach((p,i)=>{const [x,y]=P2(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke()}ctx.restore();
  // 역: 파란 M 동그라미(파리 방식, 2026-12-09 사용자 요청). 역이 5곳뿐이라 거리 제한 없이 미니맵 안이면 다 그리고, 300m 보기에서는 이름도
  if(!act||!CX.stations)return;ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';
  const [ox,oy]=P2(act.x,act.z),[qx,qy]=P2(act.x+100,act.z),near=Math.hypot(qx-ox,qy-oy)>30,lab=[];
  for(const m of CX.stations){if(m.x==null)continue;const [x,y]=P2(m.x,m.z);if(Math.hypot(x-C,y-C)>C-14)continue;
    ctx.font='900 15px Arial,sans-serif';ctx.fillStyle='#1d5fb4';ctx.strokeStyle='#fff';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ctx.fillText('M',x,y+.5);
    if(near)lab.push([m.nm,x,y])}
  ctx.font='700 10px Arial,sans-serif';ctx.lineJoin='round';
  for(const [t,x,y] of lab){ctx.strokeStyle='rgba(10,12,30,.9)';ctx.lineWidth=3;ctx.strokeText(t,x,y+19);ctx.fillStyle='#fff';ctx.fillText(t,x,y+19)}ctx.restore()};

// ---------- V2 쇼핑몰 + Auchan 대형마트 + 오텔 드 빌 역 출구 (2026-12-09 사용자 승인 시안 docs/mockups/lille_v2.html ①, 상호는 사용자 선택으로 실제 'Auchan' 글자만, 새 로고는 안 그림) ----------
//   자리(OSM): 본관 가운데 V2.mall, 주차빌딩 P2/P3 V2.park, 아치 입구 'Porte de l'Hôtel de ville' V2.arch, 역 출구 V2.exit. 둘레 지상 주차장 V2_LOTS에 세워 둔 차
let HDV=null;const V2={mall:[-357,53],park:[-499,66],arch:[-379,-98],exit:[-359,-107],sign:[-348,1]},V2_NIGHT=[],V2_GLOW=[];
const V2_LOTS=[[-263,351,-235,325,-239,321,-241,319,-247,313,-264,329,-261,333,-267,338,-270,335,-274,339,-268,345],[-938,-349,-942,-322,-942,-319,-942,-316,-1030,-328,-1029,-333,-1029,-338,-1027,-349,-1026,-354,-1025,-361,-1018,-360,-995,-357,-992,-357,-961,-352],[-468,-100,-460,-100,-455,-94,-454,-88,-458,-79,-467,-69,-517,-22,-560,-64,-569,-76,-578,-79,-585,-80,-590,-84,-590,-89],[-313,460,-311,468,-351,478,-365,437,-339,416,-280,362,-276,358,-250,386,-203,342,-178,357,-160,362,-140,366,-134,366,-126,365,-121,362,-115,358,-112,356,-110,355,-107,356,-104,357,-103,359,-102,362,-101,366,-102,370,-104,378,-107,383,-111,389,-119,397,-130,407],[-770,-341,-704,-338,-697,-337,-691,-337,-658,-299,-673,-280,-675,-277,-683,-277,-688,-277,-698,-278,-698,-292,-724,-321,-742,-322,-743,-291,-745,-291,-765,-291,-764,-326,-771,-326],[-889,528,-892,525,-898,530,-892,537,-906,533,-909,539,-919,538,-923,554,-893,561,-887,558,-869,562,-862,561,-852,549,-848,540,-846,537,-855,531,-874,546],[-1010,526,-1020,516,-996,497,-992,501,-987,499,-953,535,-957,554,-971,566,-982,557,-967,544,-995,516],[-884,512,-883,514,-901,529,-908,523,-894,511,-892,512,-889,509,-888,505,-904,486,-929,505,-929,505,-935,509,-935,512,-932,509,-917,527,-921,531,-923,536,-928,532,-928,531,-935,522,-939,525,-948,515,-944,512,-945,510,-949,509,-951,507,-954,510,-961,502,-920,469,-920,466,-924,468,-945,443,-933,434,-925,443,-928,445,-929,446,-927,449,-923,446,-907,465,-910,468,-904,476,-901,473,-888,488,-875,503],[-912,563,-916,566,-918,565,-927,570,-909,591,-900,581,-896,572,-905,566],[-672,344,-660,356,-694,385,-705,389,-707,384,-709,380],[-456,185,-451,195,-441,204,-429,214,-422,216,-388,217,-384,219,-363,220,-358,216,-341,201,-395,146,-400,144,-407,145,-429,152,-458,180],[-519,277,-515,277,-515,260,-515,249,-516,244,-519,243,-523,243,-526,242,-530,240,-531,239,-532,239,-535,237,-538,234,-540,232,-541,229,-543,227,-544,224,-545,222,-545,221,-545,219,-546,216,-546,213,-547,210,-546,208,-546,205,-548,203,-560,189,-563,192,-570,187,-573,193,-577,204,-577,211,-576,221,-576,227,-573,237,-568,247,-561,255,-552,264,-547,268,-537,272,-536,273],[-675,204,-691,219,-658,255,-641,240],[-636,247,-652,260,-606,312,-591,298],[-575,292,-601,317,-569,352,-565,356,-561,358,-555,360,-549,362,-531,364,-529,352,-549,350,-561,343,-557,333,-557,328,-561,328,-572,310,-575,306,-572,303,-575,299,-572,296],[-498,369,-491,370,-474,371,-440,373,-440,356,-464,356,-464,322,-471,322,-470,314,-477,310,-494,321],[-420,484,-418,493,-417,499,-462,513,-477,509,-489,501,-499,492,-505,476,-499,384,-483,385,-486,427,-489,426,-490,433,-487,433,-489,459,-493,459,-493,465,-489,466,-491,481,-486,492,-468,500,-464,500,-465,496,-440,490,-430,487],[-604,138,-627,159,-623,163,-617,170,-590,171,-582,171,-578,172,-578,166],[-637,148,-615,127,-678,60,-694,48,-720,49,-718,67,-713,73,-709,78,-707,80,-705,78,-704,80,-701,83,-700,84,-701,85,-675,113,-713,148,-712,149,-694,169,-679,185,-671,177,-692,155,-674,137,-675,131,-670,127,-662,119,-656,125,-651,121,-638,134,-645,140,-640,145],[-718,77,-713,82,-710,85,-725,100,-723,102,-741,118,-713,148,-738,169,-716,191,-705,203,-709,207,-783,125,-785,108,-776,100,-761,116],[-769,10,-808,11,-870,69,-846,95,-842,100,-851,108,-884,73,-917,104,-923,103,-929,104,-938,94,-937,90,-937,84,-939,80,-940,78,-942,75,-941,74,-910,45,-932,22,-981,67,-991,77,-1000,67,-828,-88,-771,-30,-770,-20],[-1144,792,-1115,810,-1050,757,-1001,722,-985,695,-1026,667,-1045,660,-1052,669,-1060,662,-1110,699,-1126,713,-1134,736,-1136,761],[-1144,703,-1138,711,-1055,650,-1036,634,-1043,625],[-1067,343,-1097,370,-1066,401,-1038,375],[-1060,307,-1089,322,-1100,318,-1151,267,-1162,279,-1129,314,-1124,308,-1117,315,-1123,321,-1098,346,-1086,336,-1071,334,-1072,327,-1051,316],[-1134,245,-1161,275,-1173,264,-1164,255,-1183,238,-1195,226,-1179,212,-1172,221,-1175,224,-1169,230,-1152,246,-1148,249,-1140,240,-1138,242],[-1235,137,-1241,146,-1237,148,-1247,165,-1251,162,-1260,175,-1282,149,-1294,159,-1268,190,-1264,187,-1257,196,-1249,190,-1221,145],[-1255,-70,-1273,-55,-1241,-11,-1220,-27],[-1222,-391,-1261,-363,-1267,-371,-1257,-378,-1228,-399],[-328,252,-333,246,-339,244,-334,239,-439,238,-444,245,-419,246,-412,246,-412,250,-397,250,-395,253,-330,254],[-269,196,-193,125,-194,132,-188,127,-181,128,-181,132,-231,178,-263,207,-268,207,-269,205,-269,202],[-1210,50,-1187,30,-1182,25,-1187,19,-1193,12,-1221,37],[-1167,96,-1137,68,-1171,34,-1175,37,-1185,45,-1184,55,-1180,74,-1179,84,-1173,90],[-192,-71,-187,-65,-174,-51,-168,-45,-163,-40,-160,-36,-155,-31,-147,-23,-160,-10,-160,-11,-162,-9,-170,-17,-172,-20,-183,-30,-189,-37,-203,-51,-199,-54,-204,-59,-199,-64],[-423,251,-420,254,-415,258,-457,298,-462,299,-464,297,-469,293],[-180,66,-182,66,-184,65,-193,55,-191,53,-190,54,-187,51,-188,50,-185,48,-185,45,-183,45,-177,45,-171,46,-168,44,-165,42,-158,49,-163,54,-166,56,-175,64,-177,65],[-270,-36,-252,-15,-250,-15,-250,-18,-244,-18,-242,-17,-241,-19,-239,-19,-240,-20,-237,-22,-238,-23,-236,-25,-235,-24,-232,-27,-232,-28,-226,-28,-223,-30,-220,-34,-244,-58,-246,-61,-247,-59,-257,-55,-260,-53,-255,-48],[-344,-348,-354,-352,-352,-357,-355,-358,-356,-353,-373,-359,-371,-364,-374,-365,-375,-368,-374,-372,-380,-372,-380,-376,-379,-390,-373,-390,-373,-392,-379,-392,-379,-400,-378,-414,-376,-414,-376,-428,-374,-428,-371,-425,-364,-425,-365,-404,-362,-404,-363,-375,-368,-375,-366,-372,-365,-370,-364,-368,-362,-367,-360,-366,-349,-361,-347,-366,-328,-359,-330,-351,-333,-344,-338,-345,-336,-351,-342,-353],[-145,156,-134,166,-125,176,-123,178,-142,195,-157,209,-177,188],[-257,284,-270,270,-292,290,-279,304],[-1343,-121,-1328,-118,-1332,-103,-1296,-67,-1310,-54,-1262,0,-1272,9,-1286,1,-1305,-22,-1316,-34,-1350,-73,-1337,-84,-1349,-99],[-715,190,-735,169,-712,149,-694,169],[-226,-239,-220,-233,-232,-223,-215,-205,-211,-206,-209,-200,-221,-198,-223,-201,-229,-203,-236,-206,-250,-218],[-248,-314,-245,-294,-254,-286,-243,-275,-247,-271,-241,-265,-238,-245,-258,-226,-311,-276,-308,-308,-299,-315,-293,-308,-286,-313,-276,-309,-266,-298],[-130,-369,-141,-369,-140,-365,-145,-364,-145,-338,-129,-343],[-185,-392,-187,-387,-189,-376,-157,-374,-147,-371,-143,-380,-175,-391],[-208,-325,-242,-326,-242,-336,-237,-341,-239,-343,-222,-360,-211,-359,-211,-347,-213,-341,-213,-337,-213,-335,-208,-330],[-153,-47,-151,-44,-149,-42,-145,-45,-140,-47,-134,-46,-129,-43,-116,-29,-108,-36,-110,-40,-111,-43,-109,-47,-105,-50,-107,-54,-105,-55,-103,-51,-95,-46,-90,-53,-82,-55,-84,-63,-85,-71,-113,-65,-133,-59,-140,-57,-139,-54,-146,-52],[-1085,-10,-1095,-1,-1093,1,-1095,2,-1069,31,-1066,34,-1058,26,-1074,7,-1077,2,-1078,-3],[-1057,115,-1052,111,-1033,97,-979,130,-976,129,-967,139,-928,182,-960,213]];   // tools/lille/v2_parking.py (OSM 지상 주차장, m)
let V2M=null;
function v2Mats(X){if(V2M)return V2M;const THREE=X.THREE;
  const tex=draw=>{const [c,x]=X.cnv(256,384);draw(x);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso;return t};
  // 본관: 아래 3.2m 유리 띠(세로 문틀), 위는 흰 판(가로 이음), 꼭대기 회색 테. 그림 한 장 = 32m × 48m, 층 높이 8px/m
  const mt=tex(x=>{x.fillStyle='#eef0f0';x.fillRect(0,0,256,384);
    for(let y=0;y<384;y+=16){x.fillStyle='rgba(0,0,0,.06)';x.fillRect(0,y,256,1)}
    for(let k=0;k<4;k++){const y0=k*96;x.fillStyle='#55707f';x.fillRect(0,y0+70,256,26);for(let c=0;c<256;c+=20){x.fillStyle='#2f3d47';x.fillRect(c,y0+70,2,26)}x.fillStyle='#c9cdd2';x.fillRect(0,y0,256,6)}});
  const mall=new THREE.MeshLambertMaterial({map:mt});mall.color.multiplyScalar(.8);
  // 주차빌딩: 벽돌 + 층마다 어두운 트인 띠(2.6m 층)
  const pt=tex(x=>{x.fillStyle='#9c4a36';x.fillRect(0,0,256,384);for(let y=0;y<384;y+=3){x.fillStyle='rgba(0,0,0,.07)';x.fillRect(0,y,256,1)}
    for(let y=0;y<384;y+=21){x.fillStyle='#24252b';x.fillRect(0,y+6,256,9);for(let c=0;c<256;c+=32){x.fillStyle='#8a4232';x.fillRect(c,y+6,4,9)}}});
  const park=new THREE.MeshLambertMaterial({map:pt});park.color.multiplyScalar(.75);
  CX.tiledMats=(CX.tiledMats||[]).concat([mall,park]);return V2M={mall,park}}
function buildV2(X){const THREE=X.THREE,L=(c,e)=>{const m=new THREE.MeshLambertMaterial({color:c});if(e)V2_NIGHT.push([m,e]);return m};
  // 아치: 가장 가까운 본관 벽 방향을 찾아 그 벽 앞에 세운다(벽과 나란히)
  const [ax,az]=V2.arch,B=X.inBuilding(V2.sign[0],V2.sign[1],0);let yaw=0,bd=1e9,px=ax,pz=az;
  if(B)for(let i=0,j=B.pts.length-1;i<B.pts.length;j=i++){const a=B.pts[j],c=B.pts[i],dx=c[0]-a[0],dz=c[1]-a[1],L2=dx*dx+dz*dz||1;let t=((ax-a[0])*dx+(az-a[1])*dz)/L2;t=t<0?0:t>1?1:t;
    const qx=a[0]+dx*t,qz=a[1]+dz*t,d=Math.hypot(qx-ax,qz-az);if(d<bd&&L2>16){bd=d;px=qx;pz=qz;yaw=Math.atan2(qx-ax,qz-az)}}   // 가장 가까운 벽(4m 넘는 변)에 수직
  if(!X.inBuilding(ax,az,0))yaw+=Math.PI;   // 아치 점이 건물 안이면 벽으로 가는 방향이 곧 바깥, 밖이면 반대
  const ux=Math.sin(yaw),uz=Math.cos(yaw),cx=px+ux*1.2,cz=pz+uz*1.2;   // ux,uz: 건물 밖(광장) 쪽. 그룹 +z가 바깥
  const g=new THREE.Group();g.position.set(cx,0,cz);g.rotation.y=yaw;X.scene.add(g);
  const white=L(0xf4f4f2),R=5.6,H=4.2;
  for(const s of [-1,1]){const p=new THREE.Mesh(new THREE.BoxGeometry(1.1,H,1.4),white);p.position.set(s*R,H/2,0);g.add(p);CX.solids.push([cx+Math.cos(yaw)*s*R,cz-Math.sin(yaw)*s*R,.8])}
  const arc=new THREE.Mesh(new THREE.TorusGeometry(R,.55,8,28,Math.PI),white);arc.position.y=H;arc.scale.z=1.3;g.add(arc);
  const lampM=L(0xf2f2f2,0xfff1c0),lamp=new THREE.Mesh(new THREE.SphereGeometry(.9,14,10),lampM);lamp.position.set(0,H+1.8,0);g.add(lamp);
  const rod=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,2.6,4),L(0x555555));rod.position.set(0,H+3.9,0);g.add(rod);
  const glassM=L(0x4d6676,0xffd98a),door=new THREE.Mesh(new THREE.BoxGeometry(2*R-1.2,3.4,.3),glassM);door.position.set(0,1.7,-1.0);g.add(door);
  const cap=new THREE.Mesh(new THREE.BoxGeometry(2*R+3,.35,3.2),L(0xd8dadc));cap.position.set(0,3.6,-.6);g.add(cap);
  // Auchan 간판(2026-12-10 사용자 선택 시안 docs/mockups/lille_auchan.html 3번): 지붕 위 회색 철골 받침대 + 두께 있는 큰 빨간 글자 + 밤 네온 번짐. 로고는 안 그림
  const aw=(t,f,bl)=>{const [c,x]=X.cnv(1024,256);x.clearRect(0,0,1024,256);x.font='900 200px "Arial Black",Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';
    if(bl){x.shadowColor=f;x.shadowBlur=bl;for(let k=0;k<3;k++)x.fillText(t,512,140)}x.fillStyle=f;x.fillText(t,512,140);return new THREE.CanvasTexture(c)};
  const SW=17,SH=4.6,SY=8.2+SH/2,SX=R+8.2;   // 글자 판 17m × 4.6m(예전 16×4, 굵은 글꼴이라 글자는 더 큼). 오른쪽 23m부터 29m 고층 건물이라 오른쪽 끝을 22m 안에 둔다(예전엔 'n'이 그 건물에 묻힘). 왼쪽은 광장 벽돌 건물에 가려 안 씀
  const back=new THREE.MeshLambertMaterial({map:aw('Auchan','#8e0010'),transparent:true,alphaTest:.5,side:THREE.DoubleSide});
  for(let k=1;k<=6;k++){const m=new THREE.Mesh(new THREE.PlaneGeometry(SW,SH),back);m.position.set(SX,SY,-1.6-k*.07);g.add(m)}   // 뒤로 겹친 어두운 판 6장 = 글자 두께 0.4m
  const sm=new THREE.MeshLambertMaterial({map:aw('Auchan','#e2001a'),transparent:true,alphaTest:.5,side:THREE.DoubleSide,emissive:0});sm.emissiveMap=sm.map;V2_NIGHT.push([sm,0xffffff]);
  const sg=new THREE.Mesh(new THREE.PlaneGeometry(SW,SH),sm);sg.position.set(SX,SY,-1.6);g.add(sg);
  const glow=new THREE.Mesh(new THREE.PlaneGeometry(SW*1.15,SH*1.5),new THREE.MeshBasicMaterial({map:aw('Auchan','#ff2a40',60),transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,opacity:.9}));
  glow.position.set(SX,SY,-1.5);glow.visible=false;g.add(glow);V2_GLOW.push(glow);   // 밤에만 켜지는 네온 번짐
  {const [tc,tx]=X.cnv(256,64);tx.clearRect(0,0,256,64);tx.strokeStyle='#8b9096';tx.lineWidth=5;tx.strokeRect(0,2,256,60);tx.lineWidth=4;   // 철골 받침대: X자 격자 그림 한 장(투명 바탕)
    for(let x=0;x<256;x+=32){tx.beginPath();tx.moveTo(x,2);tx.lineTo(x+32,62);tx.moveTo(x+32,2);tx.lineTo(x,62);tx.stroke()}
    const tt=new THREE.CanvasTexture(tc);tt.wrapS=THREE.RepeatWrapping;tt.repeat.x=SW*.86/8;
    const tm=new THREE.MeshLambertMaterial({map:tt,transparent:true,alphaTest:.4,side:THREE.DoubleSide});
    for(const dz of [-1.75,-2.5]){const t=new THREE.Mesh(new THREE.PlaneGeometry(SW*.86,1.7),tm);t.position.set(SX,8.2-.85+.05,dz);g.add(t)}
    const beam=new THREE.Mesh(new THREE.BoxGeometry(SW*.86,.18,1),L(0x8b9096));beam.position.set(SX,8.2,-2.1);g.add(beam)}
  // 주차장: 칸(2.6m × 5.2m)을 본관 벽 방향으로 줄 세우고 두 줄마다 통로 6m. 차는 몸통+지붕 두 덩어리(InstancedMesh 2개, 색은 칸마다)
  const ca=Math.cos(yaw),sa=Math.sin(yaw),spots=[];let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const lotG=[];   // 주차장 바닥: 회색 아스팔트 판(모양 그대로, 땅 위 6cm)
  for(const r of V2_LOTS){const P=[];for(let i=0;i<r.length;i+=2)P.push([r[i],r[i+1]]);if(Math.hypot(P[0][0]+430,P[0][1]-40)>330)continue;
    const sh=new THREE.Shape();P.forEach(([x,z],i)=>i?sh.lineTo(x,-z):sh.moveTo(x,-z));const gg=new THREE.ShapeGeometry(sh);gg.rotateX(-Math.PI/2);gg.translate(0,.06,0);lotG.push(gg)}
  if(lotG.length){const am=new THREE.MeshLambertMaterial({color:0x3a3b40,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});for(const gg of lotG){const m=new THREE.Mesh(gg,am);m.receiveShadow=true;X.scene.add(m)}}
  const lines=[],lineK=new Set();   // 주차 칸 흰 줄(2026-12-10 사용자 선택): 빈 칸에도 칸마다 양옆 줄, 같은 줄은 한 번만
  for(const r of V2_LOTS){if(spots.length>=600)break;const P=[];for(let i=0;i<r.length;i+=2)P.push([r[i],r[i+1]]);if(Math.hypot(P[0][0]+430,P[0][1]-40)>330)continue;let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;
    for(const [x,z] of P){const u=x*ca-z*sa,v=x*sa+z*ca;x0=Math.min(x0,u);x1=Math.max(x1,u);z0=Math.min(z0,v);z1=Math.max(z1,v)}
    for(let v=z0+3,row=0;v<z1-2;row++,v+=row%2?5.2:7.2)for(let u=x0+1.5;u<x1-1;u+=2.6){const x=u*ca+v*sa,z=-u*sa+v*ca;
      if(!inP(P,x,z)||X.roadD(x,z)>-1.8||X.inBuilding(x,z,1.5))continue;for(const du of [-1.3,1.3]){const k=Math.round((u+du)*10)+'_'+Math.round(v*10);const U=u+du,E=e=>inP(P,U*ca+(v+e)*sa,-U*sa+(v+e)*ca);if(!lineK.has(k)&&E(-2.3)&&E(2.3)){lineK.add(k);lines.push([U*ca+v*sa,-U*sa+v*ca])}}if(rnd()>.72)continue;spots.push([x,z]);if(spots.length>=600)break}}
  if(lines.length){const lm=new THREE.MeshLambertMaterial({color:0xe9e9e4,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}),lg=new THREE.PlaneGeometry(.13,4.6);lg.rotateX(-Math.PI/2);
    const ln=new THREE.InstancedMesh(lg,lm,lines.length),d=new THREE.Object3D();lines.forEach(([x,z],i)=>{d.position.set(x,.07,z);d.rotation.set(0,yaw,0);d.updateMatrix();ln.setMatrixAt(i,d.matrix)});ln.receiveShadow=true;X.scene.add(ln)}
  if(spots.length){const body=new THREE.InstancedMesh(new THREE.BoxGeometry(1.8,.8,4.3),L(0xffffff),spots.length),top=new THREE.InstancedMesh(new THREE.BoxGeometry(1.6,.6,2.3),L(0xffffff),spots.length),d=new THREE.Object3D(),col=new THREE.Color(),GLS=new THREE.Color(0x232a33);   // 지붕 덩어리는 어두운 유리색 쪽으로
    const CC=[0xb8322a,0xe8e8e6,0x23283a,0x8a8d92,0x2a5fb8,0xf2f2f0,0x3c3e42,0x9a7a3a,0x5a6b4a,0xc9c9c4];
    spots.forEach(([x,z],i)=>{d.position.set(x,.62,z);d.rotation.set(0,yaw+(rnd()<.5?0:Math.PI),0);d.updateMatrix();body.setMatrixAt(i,d.matrix);
      d.position.y=1.3;d.updateMatrix();top.setMatrixAt(i,d.matrix);col.setHex(CC[Math.floor(rnd()*CC.length)]).multiplyScalar(.85);body.setColorAt(i,col);col.lerp(GLS,.65);top.setColorAt(i,col);CX.solids.push([x,z,1.3])});
    X.scene.add(body,top)}
  if(HDV)hdvExit(X,...HDV);lastNight=null;nightT=0;CX.v2={arch:[cx,cz],yaw,cars:spots.length,exit:HDV&&[HDV[0].x,HDV[0].z]}}
// 오텔 드 빌 역 출구: 비스듬한 유리 지붕(옆에서 보면 사다리꼴), 진회색 틀, 이름판, 파란 M 기둥. 출구 입은 V2 아치 쪽을 본다
function hdvExit(X,stn,nmM,sign){const THREE=X.THREE,[ax,az]=V2.arch;let [ex,ez]=V2.exit;
  for(let r=0,ok=false;r<30&&!ok;r+=3)for(let a=0;a<12&&!ok;a++){const x=V2.exit[0]+Math.cos(a*.524)*r,z=V2.exit[1]+Math.sin(a*.524)*r;if(X.roadD(x,z)<-5&&!X.inBuilding(x,z,3)){ex=x;ez=z;ok=true}}
  const yaw=Math.atan2(ax-ex,az-ez);
  const sh=new THREE.Shape();sh.moveTo(-4,0);sh.lineTo(4,0);sh.lineTo(4,3.6);sh.lineTo(-1.5,3.6);sh.lineTo(-4,0);   // 옆모습: 앞(+) 높고 뒤로 비스듬히
  const geo=new THREE.ExtrudeGeometry(sh,{depth:5,bevelEnabled:false});geo.translate(0,0,-2.5);
  const gm=new THREE.MeshLambertMaterial({color:0x9fc4dc,transparent:true,opacity:.55,emissive:0});V2_NIGHT.push([gm,0x8a7440]);
  const g=new THREE.Group();g.position.set(ex,0,ez);g.rotation.y=yaw-Math.PI/2;X.scene.add(g);
  g.add(new THREE.Mesh(geo,gm));const fr=new THREE.LineSegments(new THREE.EdgesGeometry(geo),new THREE.LineBasicMaterial({color:0x3a424c}));g.add(fr);
  const roof=new THREE.Mesh(new THREE.BoxGeometry(6.4,.35,5.8),new THREE.MeshLambertMaterial({color:0x5a636e}));roof.position.set(1.2,3.8,0);g.add(roof);
  const dark=new THREE.Mesh(new THREE.BoxGeometry(.1,2.6,3),new THREE.MeshLambertMaterial({color:0x22303c}));dark.position.set(4.02,1.3,0);g.add(dark);
  const nmF=nmM.clone();nmF.side=THREE.FrontSide;for(const s of [1,-1]){const n=new THREE.Mesh(new THREE.PlaneGeometry(5.2,.7),nmF);n.position.set(1.2+s*3.05,4.4,0);n.rotation.y=s*Math.PI/2;g.add(n)}   // 앞뒤 모두 바로 읽힘
  sign(ex+Math.sin(yaw)*4.5+Math.cos(yaw)*4,ez+Math.cos(yaw)*4.5-Math.sin(yaw)*4,yaw);CX.solids.push([ex,ez,3.2]);stn.x=ex;stn.z=ez}

// ---------- 퐁 드 부아 캠퍼스 여러 갈래 가로등 ----------
function campusLamps(X){const THREE=X.THREE,P=CAMP[0];if(!P)return;let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(const [x,z] of P){x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
  const pts=[];for(let x=x0+12;x<x1;x+=26)for(let z=z0+12;z<z1;z+=26)if(inP(P,x,z)&&X.roadD(x,z)<-4&&!X.inBuilding(x,z,3)&&pts.length<120)pts.push([x,z]);
  const pole=new THREE.InstancedMesh(new THREE.CylinderGeometry(.09,.12,7,6),new THREE.MeshLambertMaterial({color:0x3c3f46}),pts.length),
    arm=new THREE.InstancedMesh(new THREE.BoxGeometry(1.6,.06,.06),new THREE.MeshLambertMaterial({color:0x3c3f46}),pts.length*4);
  lampMat=new THREE.MeshLambertMaterial({color:0xfff3c8,emissive:0});const glob=new THREE.InstancedMesh(new THREE.SphereGeometry(.22,8,6),lampMat,pts.length*4),d=new THREE.Object3D();
  pts.forEach(([x,z],i)=>{d.position.set(x,3.5,z);d.rotation.set(0,0,0);d.scale.set(1,1,1);d.updateMatrix();pole.setMatrixAt(i,d.matrix);
    for(let a=0;a<4;a++){const yy=4.6+a*.7,r=a*1.57+i;d.position.set(x+Math.cos(r)*.8,yy,z-Math.sin(r)*.8);d.rotation.set(0,r,0);d.updateMatrix();arm.setMatrixAt(i*4+a,d.matrix);
      d.position.set(x+Math.cos(r)*1.55,yy-.25,z-Math.sin(r)*1.55);d.rotation.set(0,0,0);d.updateMatrix();glob.setMatrixAt(i*4+a,d.matrix)}
    CX.solids.push([x,z,.25])});
  X.scene.add(pole,arm,glob);CX.lamps=pts.length;CX.lampPts=pts}

// 보도: 붉은 벽돌 포장(가로로 엇갈려 쌓은 줄눈)
CX.walkTex=tileTex=>tileTex(x=>{let sd=5;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;x.fillStyle='#4a2c25';x.fillRect(0,0,256,256);
  for(let j=0;j<16;j++)for(let i=0;i<9;i++){const o=(j%2)*16,v=.85+r()*.3;x.fillStyle=`rgb(${Math.round(92*v)},${Math.round(54*v)},${Math.round(45*v)})`;x.fillRect(i*32-o+1,j*16+1,30,14)}
  x.fillStyle='rgba(0,0,0,.25)';for(let k=0;k<4;k++){x.fillRect(k*64,0,2,256);x.fillRect(0,k*64,256,2)}});
CX.init=X=>{CX._X=X;
  CX.solids=CX.solids||[];buildMetro(X);campusLamps(X)};
// V2는 쇼핑몰·주차빌딩 칸이 들어온 뒤(inBuilding이 잡힐 때) 한 번 만든다
let v2T=0;CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(CX.v2||!CX._X||(v2T-=dt)>0)return;v2T=1;const X=CX._X;if(X.inBuilding(V2.sign[0],V2.sign[1],0)&&X.inBuilding(-520,73,0))buildV2(X)})(CX.tick);
// ---------- 기숙사 (2026-12-10 릴4, 사용자 선택: docs/mockups/lille_dorm.html 4번 섞기 + 둘레, Résidence Galois는 lille_galois.html 1번 사진 모양만) ----------
// DORMS: tools/lille/dorms.py가 만드는 줄. [x*10, z*10, 종류, 높이*10(0=그대로)]. G Galois(흰 판 벽) · C Camus 모양(벽돌+흰 계단실+빨간 금속판) · V Vinci 모양(벽돌+회색 경사 지붕+흰 처마)
const DORMS=[[-553,14454,"C",0],[-315,13929,"C",0],[-92,7565,"C",0],[-71,8172,"C",0],[194,8316,"C",0],[207,7463,"C",0],[485,7048,"C",0],[532,15042,"C",0],[691,6760,"C",0],[5200,5038,"C",0],[5513,5327,"C",0],[5793,5542,"C",0],[5935,6393,"C",0],[5988,5896,"C",0],[5988,5896,"C",0],[6253,6066,"C",0],[8095,9338,"V",0],[8112,8528,"V",0],[8493,9908,"V",0],[8686,8126,"V",0],[8942,11675,"G",156],[9075,9974,"G",156],[9205,11356,"G",156],[9371,7892,"V",0],[9397,10181,"G",156],[9401,7754,"V",0],[9516,8761,"V",0],[9626,7977,"V",0],[9662,7841,"V",0],[9713,10230,"V",0],[10204,10866,"V",0]];
const DMAP=new Map(DORMS.map(d=>[Math.round(d[0]/30)+','+Math.round(d[1]/30),d]));   // 3m 칸으로 찾기
const dormOf=b=>{if(b._dk!==undefined)return b._dk;let cx=0,cz=0;for(const p of b.pts){cx+=p[0];cz+=p[1]}cx/=b.pts.length;cz/=b.pts.length;let f=null;
  for(let i=-1;i<=1&&!f;i++)for(let j=-1;j<=1&&!f;j++){const d=DMAP.get((Math.round(cx/3)+i)+','+(Math.round(cz/3)+j));if(d&&Math.hypot(d[0]/10-cx,d[1]/10-cz)<1.5)f=d}
  return b._dk=f};
let DM=null;
const dormMats=X=>{if(DM)return DM;const THREE=X.THREE;let sd=23;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const tex=draw=>{const [a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);draw(x,y);
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
    return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})};   // 가로 32m, 세로 48m, 층 3m = 24px, 아래(384)가 땅
  const glow=(y,x0,y0,w,h,p)=>{if(r()<(p||.42)){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.45;y.fillRect(x0,y0,w,h);y.globalAlpha=1}};
  const bricks=(x,wall,x0,w)=>{x.fillStyle=wall;x.fillRect(x0,0,w,384);for(let yy=0;yy<384;yy+=3){x.fillStyle=`rgba(0,0,0,${.05+r()*.05})`;x.fillRect(x0,yy,w,1)}
    for(let i=0;i<w*2;i++){x.fillStyle=`rgba(${r()<.5?'40,10,0':'255,200,170'},.08)`;x.fillRect(x0+r()*w,Math.floor(r()*128)*3,6+r()*6,2)}};
  const win=(x,y,x0,y0)=>{x.fillStyle='#e9e4da';x.fillRect(x0-1,y0+5,16,15);x.fillStyle='#2d3444';x.fillRect(x0+1,y0+7,12,11);glow(y,x0+1,y0+7,12,11)};
  // Galois(실제 사진): 흰 판 벽, 4m마다 창 2개 묶음과 연하늘 판이 층마다 엇갈림, 1층(맨 아래 3.6m)은 어두운 안쪽 + 흰 기둥
  const galois=tex((x,y)=>{x.fillStyle='#eef0f1';x.fillRect(0,0,256,384);
    for(let f=0;f<15;f++){const y0=384-29-(f+1)*24;for(let c=0;c<8;c++){const x0=c*32;
      if((c+f)%2){x.fillStyle='#b4c9da';x.fillRect(x0+3,y0+4,26,16)}
      else{for(const o of [3,17]){x.fillStyle='#fbfbfa';x.fillRect(x0+o-1,y0+3,14,18);x.fillStyle='#34414f';x.fillRect(x0+o,y0+4,12,16);glow(y,x0+o,y0+4,12,16)}}}
      x.fillStyle='rgba(0,0,0,.07)';x.fillRect(0,y0+23,256,1)}
    x.fillStyle='#7d868e';x.fillRect(0,355,256,29);for(let c=0;c<8;c++){x.fillStyle='#e4e7ea';x.fillRect(c*32,355,4,29);glow(y,c*32+8,362,16,18,.3)}
    x.fillStyle='#cfd3d6';x.fillRect(0,352,256,3)});
  // Camus: 벽돌(창) 15m + 흰 계단실 2.5m(층마다 작은 창) + 빨간 세로 금속판 14.5m
  const camus=tex((x,y)=>{bricks(x,'#9c4a36',0,120);for(let f=0;f<16;f++)for(let c=0;c<4;c++)win(x,y,c*30+8,f*24);
    x.fillStyle='#e3e1da';x.fillRect(120,0,20,384);for(let f=0;f<16;f++){x.fillStyle='#46505c';x.fillRect(127,f*24+8,6,7);glow(y,127,f*24+8,6,7,.25)}
    x.fillStyle='#a8282a';x.fillRect(140,0,116,384);for(let c=140;c<256;c+=6){x.fillStyle='rgba(0,0,0,.22)';x.fillRect(c,0,1,384);x.fillStyle='rgba(255,255,255,.07)';x.fillRect(c+2,0,1,384)}});
  // Vinci: 3층 벽돌(층마다 창) + 위 흰 처마 띠(10m), 그 위는 경사 지붕(엔진 망사르)
  const vinci=tex((x,y)=>{bricks(x,'#a85a40',0,256);for(let f=0;f<16;f++)for(let c=0;c<8;c++)win(x,y,c*32+9,f*24);
    x.fillStyle='#f1f1ee';x.fillRect(0,384-84,256,6)});
  DM={G:galois,C:camus,V:vinci,roof:new THREE.MeshLambertMaterial({color:0x3c434c})};
  const all=[galois,camus,vinci];CX.tiledMats=(CX.tiledMats||[]).concat(all);for(const m of all)m.color.multiplyScalar(.62);
  return DM};
{const w0=CX.wallMat,r0=CX.roofMat,b0=CX.building;
  CX.building=(b,X)=>{const d=dormOf(b);if(d){b.noShop=true;if(d[3])b.h=d[3]/10;else if(d[2]==='V'&&b.h>=10)b.h=13;d.pts=b.pts;return false}return b0(b,X)};
  CX.wallMat=(b,h,X)=>{const d=dormOf(b);return d?dormMats(X)[d[2]]:w0(b,h,X)};
  CX.roofMat=(b,X)=>{const d=dormOf(b);return d&&d[2]==='V'?dormMats(X).roof:r0(b,X)};
  CX.mansard=(b,h,X)=>{const d=dormOf(b);if(!d||d[2]!=='V'||h<6)return null;let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(const p of b.pts){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);z0=Math.min(z0,p[1]);z1=Math.max(z1,p[1])}
    const s=Math.min(x1-x0,z1-z0);return s<6?null:{mh:3,ins:Math.min(3.2,s*.3)}}}
// 둘레(C·V만): 소나무, 세워 둔 차, 흰 말뚝, 가로등. 건물이 칸과 함께 들어오면(dormOf가 pts를 남기면) 한 번 놓는다
let DI=null,dormT=0;
function dormDeco(X,d){const THREE=X.THREE;if(!DI){const L=c=>new THREE.MeshLambertMaterial({color:c}),I=(g,m,n)=>{const k=new THREE.InstancedMesh(g,m,n);k.count=0;k.instanceColor=new THREE.InstancedBufferAttribute(new Float32Array(n*3).fill(1),3);k.frustumCulled=false;X.scene.add(k);return k};
    const cone=new THREE.ConeGeometry(2.4,6,7);cone.translate(0,6.5,0);const cone2=new THREE.ConeGeometry(1.8,4,7);cone2.translate(0,9.5,0);
    const trunk=new THREE.CylinderGeometry(.22,.3,5,6);trunk.translate(0,2.5,0);
    DI={trunk:I(trunk,L(0x6b4a33),300),c1:I(cone,L(0x2f4a2c),300),c2:I(cone2,L(0x355330),300),body:I(new THREE.BoxGeometry(1.8,.8,4.3),L(0xffffff),200),top:I(new THREE.BoxGeometry(1.6,.6,2.3),L(0xffffff),200),
      bol:I(new THREE.CylinderGeometry(.1,.1,.9,6),L(0xe8e8e4),300),pole:I(new THREE.CylinderGeometry(.08,.11,5,6),L(0x9aa0a6),60),lamp:I(new THREE.BoxGeometry(.5,.18,.3),(lampMat2=new THREE.MeshLambertMaterial({color:0xfff3c8,emissive:0})),60),o:new THREE.Object3D(),col:new THREE.Color()}}
  const o=DI.o,put=(k,x,y,z,yaw,sc)=>{const m=DI[k];if(m.count>=m.instanceMatrix.count)return -1;o.position.set(x,y,z);o.rotation.set(0,yaw||0,0);o.scale.setScalar(sc||1);o.updateMatrix();m.setMatrixAt(m.count,o.matrix);m.instanceMatrix.needsUpdate=true;return m.count++};
  const free=(x,z,r)=>X.roadD(x,z)<-r&&!X.inBuilding(x,z,r)&&!CX.solids.some(s=>Math.hypot(s[0]-x,s[1]-z)<s[2]+r);
  let sd=Math.abs(d[0]*7+d[1]*13)%2147483646+1;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const P=d.pts,n=P.length;let A=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n];A+=a[0]*c[1]-c[0]*a[1]}const sg=A>0?1:-1;
  const CC=[0xb8322a,0xe8e8e6,0x23283a,0x8a8d92,0x2a5fb8,0xf2f2f0,0x3c3e42,0x9a7a3a];let cars=0,lamp=0;
  for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<8)continue;const ux=(c[0]-a[0])/L,uz=(c[1]-a[1])/L,nx=sg*uz,nz=-sg*ux,yaw=Math.atan2(ux,uz);
    for(let t=4;t<L-3;t+=9+rnd()*5){const off=5+rnd()*6,x=a[0]+ux*t+nx*off,z=a[1]+uz*t+nz*off;   // 소나무
      if(rnd()<.6&&free(x,z,1.2)){const s=.8+rnd()*.45;put('trunk',x,0,z,0,s);put('c1',x,0,z,rnd()*3,s);put('c2',x,0,z,rnd()*3,s);CX.solids.push([x,z,.5])}}
    if(L>=14&&cars<8&&rnd()<.55){for(let t=4;t<L-3&&cars<8;t+=2.6){const x=a[0]+ux*t+nx*7.5,z=a[1]+uz*t+nz*7.5;if(rnd()<.3||!free(x,z,1.6))continue;   // 앞마당 차(벽과 직각)
      const k=put('body',x,.62,z,yaw+Math.PI/2+(rnd()<.5?0:Math.PI));if(k<0)break;put('top',x,1.3,z,yaw+Math.PI/2);DI.col.setHex(CC[Math.floor(rnd()*CC.length)]).multiplyScalar(.85);DI.body.setColorAt(k,DI.col);DI.col.lerp(new THREE.Color(0x232a33),.65);DI.top.setColorAt(k,DI.col);
      CX.solids.push([x,z,1.3]);cars++}
      for(let t=3;t<L-2;t+=1.8){const x=a[0]+ux*t+nx*10.6,z=a[1]+uz*t+nz*10.6;if(free(x,z,.3)){put('bol',x,.45,z);}}}   // 흰 말뚝 줄
    if(!lamp&&L>=12){const x=a[0]+ux*L/2+nx*3.5,z=a[1]+uz*L/2+nz*3.5;if(free(x,z,.5)){put('pole',x,2.5,z);put('lamp',x+nx*.25,5.05,z+nz*.25,yaw);CX.solids.push([x,z,.25]);lamp=1}}}
  for(const k of ['body','top'])if(DI[k].instanceColor)DI[k].instanceColor.needsUpdate=true}
let lampMat2=null,dormNight=null;
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(!CX._X||(dormT-=dt)>0)return;dormT=1;const X=CX._X;
  for(const d of DORMS)if(d.pts&&!d.done&&d[2]!=='G'){d.done=1;dormDeco(X,d)}
  if(lampMat2){const h=X.localHour?X.localHour():12,nt=h<7||h>=18.5;if(nt!==dormNight){dormNight=nt;lampMat2.emissive.setHex(nt?0xffe7b0:0)}}})(CX.tick);
CX.dorms=()=>({n:DORMS.length,built:DORMS.filter(d=>d.pts).length,deco:DORMS.filter(d=>d.done).length,trees:DI?DI.c1.count:0,cars:DI?DI.body.count:0,bol:DI?DI.bol.count:0});   // 시험용
// ---------- 옛 학생식당 RU Pariselle = Resto24 (2026-12-10 릴4, 사용자 선택: docs/mockups/lille_resto24_old2.html 2번 + 사용자가 보낸 모퉁이 사진 lille_ref/ru_pariselle_user.jpg) ----------
// OSM 자리는 지금의 (S)pace Pariselle(높이를 36m로 잘못 짐작한 큰 덩어리). 8m 2층으로 낮추고 옛 모습 벽, 지붕 'R-U' 상자·이름판·환기구, 모퉁이 'Presto24'·세로 'RESTAURANT'·'PAST'RIA' 간판, 앞 주차장
const RU={c:[838.2,1046.7],pts:null,done:false};
let RUM=null;
const ruMat=X=>{if(RUM)return RUM;const THREE=X.THREE,[a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);let sd=41;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const Y=m=>384-m*8;   // 땅에서 m미터 높이의 그림 y(가로 32m = 256px)
  x.fillStyle='#6e7478';x.fillRect(0,0,256,384);
  // 1층(0~3.4m): 앞 0~14m 흰 벽 + 어두운 창·문, 14~32m 기둥 사이로 들어간 어두운 안쪽(필로티) + 분홍 기둥
  x.fillStyle='#e6e3dc';x.fillRect(0,Y(3.4),112,27);for(const o of [8,40,72]){x.fillStyle='#2f3740';x.fillRect(o,Y(2.6),22,17);y.fillStyle='#ffcf80';if(r()<.6){y.globalAlpha=.7;y.fillRect(o,Y(2.6),22,17);y.globalAlpha=1}}
  x.fillStyle='#3b4148';x.fillRect(112,Y(3.4),144,27);x.fillStyle='rgba(255,255,255,.08)';x.fillRect(112,Y(1.2),144,10);
  // 분홍 띠(3.4~4.2), 위층 벽돌(4.2~7.2), 위 띠창 줄(6.0~7.2, 12m부터), 분홍 머리(7.2~8)
  x.fillStyle='#d49a86';x.fillRect(0,Y(4.4),256,8);
  x.fillStyle='#7b4a3c';x.fillRect(0,Y(7.2),256,24);for(let yy=Y(7.2);yy<Y(4.2);yy+=3){x.fillStyle=`rgba(0,0,0,${.07+r()*.06})`;x.fillRect(0,yy,256,1)}
  for(let i=0;i<300;i++){x.fillStyle=`rgba(${r()<.5?'40,10,0':'255,190,160'},.1)`;x.fillRect(r()*256,Y(7.2)+Math.floor(r()*8)*3,5+r()*5,2)}
  x.fillStyle='#e8b4a0';x.fillRect(96,Y(7.2),160,10);for(let wx=100;wx<252;wx+=13){x.fillStyle='#f4efe8';x.fillRect(wx-1,Y(7.0),11,7);x.fillStyle='#3a4654';x.fillRect(wx,Y(6.9),9,5);if(r()<.5){y.fillStyle='#ffd27a';y.globalAlpha=.8;y.fillRect(wx,Y(6.9),9,5);y.globalAlpha=1}}
  x.fillStyle='#d49a86';x.fillRect(0,Y(8.1),256,8);x.fillStyle='rgba(0,0,0,.12)';x.fillRect(0,Y(7.25),256,1);
  x.fillStyle='#d49a86';x.fillRect(0,0,256,Y(8.1));   // 8m 위(쓰지 않음)
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
  RUM=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});RUM.color.multiplyScalar(.7);CX.tiledMats=(CX.tiledMats||[]).concat([RUM]);return RUM};
const isRU=b=>{if(b._ru!==undefined)return b._ru;let cx=0,cz=0;for(const p of b.pts){cx+=p[0];cz+=p[1]}cx/=b.pts.length;cz/=b.pts.length;return b._ru=Math.hypot(cx-RU.c[0],cz-RU.c[1])<3};
{const w0=CX.wallMat,b0=CX.building;
  CX.building=(b,X)=>{if(isRU(b)){b.h=8;b.noShop=true;RU.pts=b.pts;return false}return b0(b,X)};
  CX.wallMat=(b,h,X)=>isRU(b)?ruMat(X):w0(b,h,X)}
function buildRU(X){const THREE=X.THREE,P=RU.pts,n=P.length,L=c=>new THREE.MeshLambertMaterial({color:c}),g=new THREE.Group();X.scene.add(g);RU.done=true;
  let A=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n];A+=a[0]*c[1]-c[0]*a[1]}const sg=A>0?1:-1;
  const txt=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return new THREE.MeshBasicMaterial({map:t,transparent:true})};
  const plane=(m,w,h,px,py,pz,yaw)=>{const s=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);s.position.set(px,py,pz);s.rotation.y=yaw;g.add(s);return s};
  // 앞면 = 가장 긴 변(남쪽 56m, Galois·Parking Galois 쪽)
  let best=null,bs=-1e9;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n],len=Math.hypot(c[0]-a[0],c[1]-a[1]);if(len<12)continue;const ux=(c[0]-a[0])/len,uz=(c[1]-a[1])/len,nx=sg*uz,nz=-sg*ux;
    if(len>bs){bs=len;best={a,c,len,ux,uz,nx,nz}}}
  if(!best)return;const {a,c,len,ux,uz,nx,nz}=best,yaw=Math.atan2(nx,nz),at=(t,o)=>[a[0]+ux*t+nx*o,a[1]+uz*t+nz*o];
  // 모퉁이 간판(사용자 사진): 'Presto24' 색 판(분홍 띠 높이), 세로 'RESTAURANT ↓', 'PAST'RIA'
  const presto=txt(512,128,(x,w,h)=>{x.fillStyle='#eeeeea';x.fillRect(0,0,w,h);const L0=124;
    x.fillStyle='#2f5fb8';x.beginPath();x.moveTo(L0,4);x.lineTo(w-4,4);x.lineTo(w-4,h*.35);x.lineTo(L0,h*.62);x.fill();
    x.fillStyle='#d8283a';x.beginPath();x.moveTo(L0,h*.62);x.lineTo(w-4,h*.35);x.lineTo(w-4,h-4);x.lineTo(L0,h-4);x.fill();
    x.fillStyle='#e8742a';x.beginPath();x.moveTo(150,22);x.lineTo(250,64);x.lineTo(180,72);x.fill();
    x.fillStyle='#7cc242';x.fillRect(4,4,L0-4,h-8);x.textBaseline='alphabetic';
    x.font='900 128px Arial Black,Arial,sans-serif';x.fillStyle='#f6f6f2';x.fillText('P',16,h-10);
    x.font='bold 74px Arial,sans-serif';x.fillStyle='#fff';x.fillText('resto',128,h-18);
    x.font='900 104px Arial Black,Arial,sans-serif';x.fillStyle='#f2d230';x.fillText('24',338,h-22);
    x.fillStyle='#fff';for(const o of [0,14]){x.beginPath();x.moveTo(460+o,h-30);x.lineTo(472+o,h-21);x.lineTo(460+o,h-12);x.fill()}});
  const vert=txt(64,320,(x,w,h)=>{x.fillStyle='#f3ead2';x.fillRect(0,0,w,h);x.strokeStyle='#8a6a3a';x.lineWidth=4;x.strokeRect(2,2,w-4,h-4);x.fillStyle='#3a2a1a';x.font='bold 30px Georgia,serif';x.textAlign='center';
    [...'RESTAURANT'].forEach((ch,i)=>x.fillText(ch,w/2,30+i*27))});
  const pastria=txt(256,64,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.strokeStyle='#c0262c';x.lineWidth=6;x.strokeRect(3,3,w-6,h-6);x.fillStyle='#c0262c';x.font='bold 38px Arial,sans-serif';x.textAlign='center';x.fillText("PAST'RIA",w/2,46)});
  const red=txt(64,96,(x,w,h)=>{x.fillStyle='#a8161c';x.fillRect(0,0,w,h);x.fillStyle='#111';x.fillRect(0,h*.62,w,h*.38);x.fillStyle='#fff';x.font='bold 11px Arial';x.textAlign='center';x.fillText('BANQUE',w/2,h*.55)});
  // 사용자 선택 2안(lille_resto24_pillars): 위층 벽돌을 2m 앞으로 내밀고 1층은 안으로 든 모양, 끝에 분홍 기둥 4.5m 간격, 분홍 띠 1m
  const D=2;{const PX=16,cw=Math.round(len*PX),[c,x]=X.cnv(cw,Math.round(4.6*PX)),[c2,y2]=X.cnv(cw,Math.round(4.6*PX)),H=4.6*PX,YY=m=>H-(m-3.4)*PX,TX=t=>sg>0?cw-t*PX:t*PX;
    y2.fillStyle='#000';y2.fillRect(0,0,cw,H);let sd=53;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
    x.fillStyle='#7b4a3c';x.fillRect(0,0,cw,H);for(let yy=YY(7.2);yy<YY(4.4);yy+=6){x.fillStyle=`rgba(0,0,0,${.07+r()*.06})`;x.fillRect(0,yy,cw,2)}
    for(let i=0;i<cw*1.2;i++){x.fillStyle=`rgba(${r()<.5?'40,10,0':'255,190,160'},.1)`;x.fillRect(r()*cw,YY(7.2)+Math.floor(r()*16)*6,10+r()*10,4)}
    const w0=Math.min(TX(12),TX(len-1)),w1=Math.max(TX(12),TX(len-1));x.fillStyle='#e8b4a0';x.fillRect(w0,YY(7.2),w1-w0,YY(6.0)-YY(7.2));
    for(let wx=w0+8;wx<w1-20;wx+=26){x.fillStyle='#f4efe8';x.fillRect(wx-2,YY(7.0),22,13);x.fillStyle='#3a4654';x.fillRect(wx,YY(6.9),18,10);if(r()<.5){y2.fillStyle='#ffd27a';y2.globalAlpha=.8;y2.fillRect(wx,YY(6.9),18,10);y2.globalAlpha=1}}
    x.fillStyle='#d49a86';x.fillRect(0,YY(4.4),cw,PX);x.fillRect(0,0,cw,YY(7.2));x.fillStyle='rgba(0,0,0,.15)';x.fillRect(0,YY(4.4)-1,cw,2);x.fillRect(0,YY(7.2),cw,2);
    const t1=new THREE.CanvasTexture(c),t2=new THREE.CanvasTexture(c2);t1.anisotropy=X.aniso;
    const fm=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});fm.color.multiplyScalar(.7);CX.tiledMats=(CX.tiledMats||[]).concat([fm]);
    const sm=L(0x6b3e32),top=L(0x8f9398),soff=L(0xd8d2c6);
    const [bx,bz]=at(len/2,D/2),blk=new THREE.Mesh(new THREE.BoxGeometry(len,4.6,D),[sm,sm,top,soff,fm,sm]);blk.position.set(bx,5.7,bz);blk.rotation.y=yaw;blk.castShadow=blk.receiveShadow=true;g.add(blk)}
  {const pg=new THREE.BoxGeometry(.5,3.4,.5),pm=L(0xd9907b);for(let t=2.25;t<len-1;t+=4.5){const [x,z]=at(t,D-.3),m=new THREE.Mesh(pg,pm);m.position.set(x,1.7,z);m.rotation.y=yaw;m.castShadow=true;g.add(m);CX.solids.push([x,z,.4])}}
  // 간판: 분홍 띠 바로 위 벽돌에, 위 조명 2개
  const t0=Math.min(9,len*.2),F=D+.03;let [px,pz]=at(t0,F);plane(presto,5,1.25,px,5.1,pz,yaw);
  {const lm=L(0x222222);for(const k of [-1.4,1.4]){const [lx,lz]=at(t0+k,F+.35),l=new THREE.Mesh(new THREE.BoxGeometry(.3,.22,.3),lm);l.position.set(lx,6.0,lz);l.rotation.y=yaw;g.add(l)}}
  [px,pz]=at(t0+4.6,F+.4);plane(vert,.8,3,px,6.95,pz,yaw);[px,pz]=at(t0+4.6,F);plane(pastria,2.2,.55,px,5.1,pz,yaw);
  [px,pz]=at(t0-3,F);plane(red,.75,1.1,px,5.0,pz,yaw);[px,pz]=at(t0+7,F);plane(red,.75,1.1,px,5.0,pz,yaw);
  const pipe=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,8,6),L(0x9aa0a6));[px,pz]=at(t0+2.8,F+.12);pipe.position.set(px,4,pz);g.add(pipe);
  // 지붕: 'R-U' 분홍 상자, 'RESTAURANT PARISELLE' 흰 판, 흰 둥근 환기구, 배기관
  const ru=txt(256,192,(x,w,h)=>{x.fillStyle='#d49a86';x.fillRect(0,0,w,h);x.fillStyle='#e3c235';x.font='900 120px Arial Black,Arial';x.textAlign='center';x.textBaseline='middle';x.fillText('R-U',w/2,h/2+6)});
  [px,pz]=at(len*.72,-3);const box=new THREE.Mesh(new THREE.BoxGeometry(3.6,2.7,2.2),L(0xc98f7c));box.position.set(px,9.35,pz);box.rotation.y=yaw;g.add(box);
  const [qx,qz]=at(len*.72,-1.89);const ruS=plane(ru,3.6,2.7,qx,9.35,qz,yaw);ruS.userData.night=1;
  const nm=txt(512,64,(x,w,h)=>{x.fillStyle='#f4f2ec';x.fillRect(0,0,w,h);x.fillStyle='#222';x.font='36px Georgia,serif';x.textAlign='center';x.fillText('RESTAURANT PARISELLE',w/2,45)});
  [px,pz]=at(len*.42,-.6);const pl=plane(nm,5.6,.7,px,8.5,pz,yaw);const pb=new THREE.Mesh(new THREE.BoxGeometry(.08,.5,.08),L(0x777777));pb.position.set(px-nx*.05,8.1,pz-nz*.05);g.add(pb);
  const vent=new THREE.SphereGeometry(.9,10,6,0,Math.PI*2,0,Math.PI/2),vm=L(0xf0f0ec);for(let k=0;k<4;k++){[px,pz]=at(len*.3+k*2.6,-5);const v=new THREE.Mesh(vent,vm);v.position.set(px,8.05,pz);g.add(v)}
  [px,pz]=at(len*.38,D+.3);const ex=new THREE.Mesh(new THREE.CylinderGeometry(.25,.25,10.5,8),L(0xa7adb2));ex.position.set(px,5.25,pz);g.add(ex);
  // 앞 주차장(2006 사진): 길 쪽에 세워 둔 차 줄, 흰 말뚝, 낙서 있는 벽돌 배전함, 화단 돌
  const free=(x,z,r)=>X.roadD(x,z)<-r&&!X.inBuilding(x,z,r)&&!CX.solids.some(s=>Math.hypot(s[0]-x,s[1]-z)<s[2]+r);
  let sd=77;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;const spots=[];
  for(let t=3;t<len-3;t+=2.6){const [x,z]=at(t,6.5);if(rnd()<.8&&free(x,z,1.5))spots.push([x,z])}
  {const [ax,az]=at(len/2,6.5),asp=new THREE.Mesh(new THREE.PlaneGeometry(len-3,6.4),new THREE.MeshLambertMaterial({color:0x2e3034,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));asp.rotation.order='YXZ';asp.rotation.set(-Math.PI/2,yaw,0);asp.position.set(ax,.22,az);asp.receiveShadow=true;g.add(asp)}   // 주차장 아스팔트
  if(spots.length){const body=new THREE.InstancedMesh(new THREE.BoxGeometry(1.8,.8,4.3),L(0xffffff),spots.length),top=new THREE.InstancedMesh(new THREE.BoxGeometry(1.6,.6,2.3),L(0xffffff),spots.length),d=new THREE.Object3D(),col=new THREE.Color();
    const CC=[0xe8e8e4,0xd9d9d5,0x2b2f36,0x7d8590,0x9aa1a8,0x5d6168,0x2e5aa0,0xb9bec4];
    spots.forEach(([x,z],i)=>{d.position.set(x,.62,z);d.rotation.set(0,yaw+(rnd()<.85?0:Math.PI),0);d.updateMatrix();body.setMatrixAt(i,d.matrix);d.position.y=1.3;d.updateMatrix();top.setMatrixAt(i,d.matrix);
      col.setHex(CC[Math.floor(rnd()*CC.length)]).multiplyScalar(.85);body.setColorAt(i,col);col.lerp(new THREE.Color(0x232a33),.6);top.setColorAt(i,col);CX.solids.push([x,z,1.3])});g.add(body,top)}
  const bol=L(0xdcdcd8),bg=new THREE.CylinderGeometry(.1,.1,.9,6);for(let t=1;t<len;t+=3.2){const [x,z]=at(t,10.5);if(free(x,z,.3)){const m=new THREE.Mesh(bg,bol);m.position.set(x,.45,z);g.add(m)}}
  [px,pz]=at(len*.55,10);if(free(px,pz,1)){const bx=new THREE.Mesh(new THREE.BoxGeometry(1.2,1.6,.7),L(0x8a4a36));bx.position.set(px,.8,pz);bx.rotation.y=yaw;g.add(bx);
    const gr=txt(128,128,(x,w,h)=>{x.fillStyle='#d8d2c6';x.fillRect(0,0,w,h);x.strokeStyle='#333';x.lineWidth=4;x.beginPath();for(let k=0;k<5;k++){x.moveTo(15+k*20,80);x.bezierCurveTo(25+k*20,30,35+k*20,110,40+k*20,60)}x.stroke()});
    plane(gr,1,1.3,px+nx*.36,.85,pz+nz*.36,yaw);CX.solids.push([px,pz,.8])}
  const rock=new THREE.DodecahedronGeometry(.6,0),rm=L(0xcfc8bd);for(let k=0;k<5;k++){const [x,z]=at(len*.7+k*2,11.5);if(free(x,z,.6)){const m=new THREE.Mesh(rock,rm);m.position.set(x,.3,z);m.scale.y=.6;g.add(m)}}
  CX.ru={len:Math.round(len),cars:spots.length,yaw,pillars:Math.ceil((len-3.25)/4.5)}}
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(RU.done||!RU.pts||!CX._X)return;buildRU(CX._X)})(CX.tick);
return CX})();
