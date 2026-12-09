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
  if(inCampus(cx,cz))return W.metal[Math.floor(q*3)];
  return h>=15?W.white[Math.floor(q*4)]:W.brick[Math.floor(q*4)]};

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
    if(night!==lastNight){lastNight=night;winMat.emissive.setHex(night?0x8a7a55:0x000000);if(lampMat)lampMat.emissive.setHex(night?0xffe7b0:0x000000)}}};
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
return CX})();
