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
  window.__bts={path,trains,STATIONS,scene:X.scene,LL:X.LL,roadD:X.roadD};   // 시험용
};
const VMAX=17,ACC=1.1;   // 최고 속도(m/s, 약 60km/h), 가감속
function place(t){const hide=t.state==='wait';
  for(let k=0;k<t.cars.length;k++){const m=t.cars[k];m.visible=!hide;if(hide)continue;
    const s=t.s-t.dir*(k*20+10),p=path.at(s),ox=-p.dz*t.side*TRACK,oz=p.dx*t.side*TRACK;
    m.position.set(p.x+ox,DECK_Y+DECK_T+1.95,p.z+oz);m.rotation.y=Math.atan2(-p.dz,p.dx)}}
CX.tick=dt=>{if(!path)return;dt=Math.min(dt,.1);
  const night=!!(ENVX&&ENVX.ENV&&ENVX.ENV.night);if(night!==lastNight&&neonM){lastNight=night;neonM[0].color.setHex(night?0x35e0ff:0x5f8f99);neonM[1].color.setHex(night?0xff4fa3:0x9a6a80)}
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
// 미니맵: 고가철도 연두색 선
CX.mini=(ctx,P2,C,act)=>{if(mmLine.length<2)return;ctx.save();ctx.strokeStyle='rgba(126,217,87,.85)';ctx.lineWidth=3;ctx.setLineDash([7,5]);ctx.beginPath();
  mmLine.forEach((p,i)=>{const [x,y]=P2(p[0],p[1]);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke();ctx.restore()};
return CX})();
