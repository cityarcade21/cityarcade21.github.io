/* 서울 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 공원 14곳, 강남역 미디어폴(광장 C안), 지하철 출구 29곳
   - wallMat / afterLandmarks: 한국 거리(아파트 동 번호, 업무용 유리 고층과 옥상 이름 상자, 옥상 십자가)
   - building / lmWall / landmark: 명소 모양 4곳(city.js landmarks의 shape: kuk 국기원, wave 물결 탑, hive 구멍 벽, dark 검은 유리 고층)
   - 공원·광장·명소: 2026-12-03 승인 시안 docs/mockups/seoul_park_landmarks.html (A·B·C안 + 명소 4곳)
   - 지하철 출구 (2026-12-03 승인 시안 B안: 회색 낮은 벽으로 둘러싼 열린 계단 + 세운 표지판)
     자리와 번호는 OSM railway=subway_entrance(강남역 12곳, 신논현역 9곳, 역삼역 8곳). 게임 글자는 영어 */
window.CITY_X=(()=>{
const CX={};
// 역: 이름, 노선 번호, 노선 색 (강남·역삼 2호선 초록, 신논현 9호선 금색)
const ST={G:['GANGNAM','2','#00a84d'],S:['SINNONHYEON','9','#bdb092'],Y:['YEOKSAM','2','#00a84d']};
// [경도, 위도, 역, 출구 번호]
const EXITS=[[127.02702,37.49863,'G',10],[127.02741,37.49873,'G',11],[127.02863,37.49805,'G',1],[127.02811,37.49719,'G',2],[127.02690,37.49800,'G',9],[127.02854,37.49842,'G',12],[127.02772,37.49710,'G',7],[127.02707,37.49755,'G',8],
  [127.02848,37.49667,'G',3],[127.02805,37.49653,'G',6],[127.02907,37.49549,'G',4],[127.02862,37.49536,'G',5],
  [127.02463,37.50472,'S',3],[127.02417,37.50465,'S',2],[127.02400,37.50440,'S',1],[127.02489,37.50419,'S',5],[127.02502,37.50295,'S',7],[127.02522,37.50463,'S',4],[127.02398,37.50411,'S',9],[127.02445,37.50404,'S',8],[127.02541,37.50310,'S',6],
  [127.03717,37.50105,'Y',8],[127.03698,37.50111,'Y',7],[127.03660,37.50111,'Y',6],[127.03626,37.50081,'Y',5],[127.03736,37.50033,'Y',1],[127.03646,37.50033,'Y',2],[127.03516,37.50049,'Y',4],[127.03536,37.50012,'Y',3]];
CX.exits=[];   // 시험·미션용: 만든 출구 자리 {x,z,name}

// ---------- 공원 (시안 A·B안) ----------
// OSM leisure=park 14곳, 0.1m 좌표. tools/seoul/park_list.py로 만듦 [이름, 넓이㎡, x0,z0,x1,z1,...]
const PARKS=[
["SSARIGOGAE PARK",17538,6118,10081,6147,9977,6167,9729,6124,9617,6303,9547,6281,9361,6432,9254,6602,9192,6616,9145,6575,9030,6908,8840,7143,8836,7297,8664,7503,8595,7643,8742,7964,8646,8062,8666,8155,8851,8297,9116,8296,9186,7817,9396,7253,9992,6872,9808,6463,9918],
["YEOKSAM PARK",11999,2515,-2371,1897,-2138,1427,-3369,1374,-3508,1544,-3890,1689,-4215,1760,-4376,1796,-4282,2043,-3627],
["MYEONGDAL PARK",11830,-5117,-166,-5345,-815,-5425,-905,-5593,-1368,-6368,-1084,-5951,220,-5487,69,-5274,-110],
["YEOKSAM PARK",5990,2239,-3344,2916,-3609,2845,-3815,3113,-3915,3025,-4193,2983,-4171,2992,-4139,2862,-4087,2826,-4164,2273,-3981,2061,-4456,1973,-4422,1989,-4035],
["YEOKSAM PARK",5342,3017,-4218,2826,-4164,2750,-4143,2286,-3986,2228,-4056,2106,-4086,2013,-3980,2257,-3357,2916,-3609,2845,-3815,3113,-3915,3025,-4193],
["YEOKSAM PARK",4388,2043,-3627,1427,-3369,1359,-3528,1544,-3890,1689,-4215,1738,-4465,1642,-4766,1503,-5119,1597,-5254,1814,-5564,1908,-5483,1658,-5208,1636,-5103,1779,-4531,1796,-4282],
["YONGHEORI PARK",4245,-3701,3859,-4004,3986,-4119,3664,-4516,3798,-4280,4515,-3983,4411,-4005,4346,-3582,4172,-3640,4018,-3653,3986,-3666,3951],
["NURISUP PARK",4028,-5316,-4793,-6271,-4462,-6338,-4439,-6223,-4091,-5189,-4440],
["GAENARI PARK",1564,7268,108,7570,-11,7762,451,7422,520],
["PARK",1374,3402,-8492,3512,-8306,3350,-8046,2894,-8297],
["PARK",1305,-5322,4497,-5143,4450,-4960,5130,-5139,5177],
["PARK",1272,4322,4476,4171,4072,3889,4192,4038,4572],
["PARK",1248,7870,-7748,7693,-7676,7942,-7069,8119,-7141],
["YEOKSAM PINE TREE PARK",1066,5205,7598,5314,7922,5617,7814,5501,7503]
];
CX.parks=[];   // 시험용: {name,x,z,big,trees}
CX.solids=[];  // 걸을 때 막히는 둥근 기둥 [x,z,반지름] (엔진 걷기 충돌. 차는 원래 차도 밖으로 못 나감)
const inPoly=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
function parksInit(X){const THREE=X.THREE;let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  const [c,x]=X.cnv(256,256);x.fillStyle='#2e5424';x.fillRect(0,0,256,256);
  for(let i=0;i<7000;i++){x.fillStyle=rnd()<.5?'rgba(20,50,10,.22)':'rgba(170,230,120,.12)';x.fillRect(rnd()*256,rnd()*256,1.5,3)}
  const gt=new THREE.CanvasTexture(c);gt.wrapS=gt.wrapT=THREE.RepeatWrapping;gt.anisotropy=X.aniso;
  const grassM=new THREE.MeshLambertMaterial({map:gt,color:0xa8b8a0,emissive:0x040802,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1});
  const [kx,kz]=X.LL(127.03016,37.502),pos=[],uv=[],trees=[],props=[];
  const exitNear=(px,pz,r)=>CX.exits.some(e=>Math.hypot(e.x-px,e.z-pz)<r);
  for(const [name,area,...f] of PARKS){const P=[];for(let i=0;i<f.length;i+=2)P.push([f[i]/10,f[i+1]/10]);
    let cx=0,cz=0,x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(const q of P){cx+=q[0];cz+=q[1];x0=Math.min(x0,q[0]);x1=Math.max(x1,q[0]);z0=Math.min(z0,q[1]);z1=Math.max(z1,q[1])}cx/=P.length;cz/=P.length;
    const big=Math.hypot(cx-kx,cz-kz)<170;   // 역삼공원·국기원 언덕: 숲처럼 빽빽하게, 돌담과 가로등
    let tri;try{tri=THREE.ShapeUtils.triangulateShape(P.map(q=>new THREE.Vector2(q[0],q[1])),[])}catch(e){continue}
    for(const t of tri){let [a,b,d]=t.map(k=>P[k]);if((b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])>0)[b,d]=[d,b];for(const q of [a,b,d]){pos.push(q[0],.012,q[1]);uv.push(q[0]/8,-q[1]/8)}}
    const ok=(px,pz,rd,rb)=>inPoly(P,px,pz)&&X.roadD(px,pz)<-rd&&!X.inBuilding(px,pz,rb)&&!exitNear(px,pz,3);
    const want=Math.round(area/(big?30:75));let nt=0;for(let k=0;k<want*6&&nt<want;k++){const px=x0+rnd()*(x1-x0),pz=z0+rnd()*(z1-z0);if(!ok(px,pz,2.4,1.6))continue;trees.push([px,pz,.8+rnd()*.6,rnd()]);nt++}
    // 돌담: 큰 공원의 차도 쪽 가장자리, 30m마다 3m 입구(돌기둥)
    if(big)for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<4)continue;const dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L;
      for(let s=0;s<L;s+=6){const e=Math.min(L,s+6),m=(s+e)/2,mx=a[0]+dx*m,mz=a[1]+dz*m,rdm=X.roadD(mx,mz);if(rdm>-.8||rdm<-9||X.inBuilding(mx,mz,.5)||exitNear(mx,mz,3.5))continue;
        if(Math.floor(m/30)!==Math.floor((m+6)/30)){props.push(['gate',mx,mz,Math.atan2(dx,dz)]);continue}
        props.push(['wall',mx,mz,Math.atan2(dx,dz),e-s]);if(Math.floor(m/18)!==Math.floor((m+6)/18))props.push(['lamp',mx-dz*1.2,mz+dx*1.2])}}
    // 작은 공원: 벤치, 미끄럼틀, 운동기구
    if(!big){let n=0;for(const kind of ['bench','slide','gym','bench']){for(let k=0;k<40;k++){const px=x0+rnd()*(x1-x0),pz=z0+rnd()*(z1-z0);if(!ok(px,pz,3,2.2))continue;props.push([kind,px,pz,rnd()*6.283]);n++;break}}}
    CX.parks.push({name,x:cx,z:cz,big,trees:nt})}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
  const nn=new Float32Array(pos.length);for(let i=1;i<nn.length;i+=3)nn[i]=1;g.setAttribute('normal',new THREE.BufferAttribute(nn,3));
  const gm=new THREE.Mesh(g,grassM);gm.renderOrder=2;X.scene.add(gm);
  // 나무: 줄기 + 잎 두 덩어리. 160m 칸마다 따로 묶어 화면 밖 칸은 안 그리고(칸 경계 구), 먼 칸은 잎을 단순하게·더 먼 칸은 숨긴다(CX.tick) — 2026-12-04 성능
  const tG=new THREE.CylinderGeometry(.16,.24,2.6,6).translate(0,1.3,0),aG=new THREE.IcosahedronGeometry(1.9,1),bG=new THREE.IcosahedronGeometry(1.3,1),aG0=new THREE.IcosahedronGeometry(1.9,0),bG0=new THREE.IcosahedronGeometry(1.3,0),
    tM=new THREE.MeshLambertMaterial({color:0x5a3d26}),aM=new THREE.MeshLambertMaterial({color:0x2a5e2c,emissive:0x040c06,flatShading:true}),bM=new THREE.MeshLambertMaterial({color:0x36703a,emissive:0x040c06,flatShading:true});
  const cells=new Map();for(const t of trees){const k=Math.floor(t[0]/160)+','+Math.floor(t[1]/160);(cells.get(k)||cells.set(k,[]).get(k)).push(t)}
  const o=new THREE.Object3D();TREE_CH.length=0;
  for(const list of cells.values()){let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(const [px,pz] of list){x0=Math.min(x0,px);x1=Math.max(x1,px);z0=Math.min(z0,pz);z1=Math.max(z1,pz)}
    const cx=(x0+x1)/2,cz=(z0+z1)/2,sph=new THREE.Sphere(new THREE.Vector3(cx,6,cz),Math.hypot(x1-x0,z1-z0)/2+12),n=list.length;
    const mk=(geo,mat)=>{const gg=geo.clone();gg.boundingSphere=sph;const m=new THREE.InstancedMesh(gg,mat,n);return m};
    const trunk=mk(tG,tM),leafA=mk(aG,aM),leafB=mk(bG,bM),farA=mk(aG0,aM),farB=mk(bG0,bM);
    list.forEach(([px,pz,s,r],i)=>{CX.solids.push([px,pz,.3*s]);o.position.set(px,0,pz);o.rotation.set(0,r*6.283,0);o.scale.set(s,s,s);o.updateMatrix();trunk.setMatrixAt(i,o.matrix);
      o.position.set(px,(2.6+1.5)*s,pz);o.scale.set(s,s*.9,s);o.updateMatrix();leafA.setMatrixAt(i,o.matrix);farA.setMatrixAt(i,o.matrix);o.position.set(px+.6*s,(2.6+2.9)*s,pz-.4*s);o.scale.set(s,s,s);o.updateMatrix();leafB.setMatrixAt(i,o.matrix);farB.setMatrixAt(i,o.matrix)});
    const grp=new THREE.Group(),near=new THREE.Group();near.add(leafA,leafB);grp.add(trunk,near,farA,farB);farA.visible=farB.visible=false;X.scene.add(grp);TREE_CH.push([cx,cz,grp,near,farA,farB,sph.radius])}
  TREE_CAM=X;CX.cam=()=>X.camera;   // CX.cam: 시험용
  // 소품
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),stone=L(0x8f887a,0x100e0c),wood=L(0x8a5a32),yel=L(0xffcf2e,0x2a2000),red=L(0xe74c3c,0x200806),blue=L(0x2d7fd0,0x061428),iron=L(0x3c4250),glow=new THREE.MeshBasicMaterial({color:0xfff3c0});
  const G={wall:new THREE.BoxGeometry(.45,.7,1),pil:new THREE.BoxGeometry(.6,1.1,.6),post:new THREE.CylinderGeometry(.06,.08,4,6),bulb:new THREE.SphereGeometry(.22,8,6),seat:new THREE.BoxGeometry(1.6,.08,.45),back:new THREE.BoxGeometry(1.6,.4,.06),leg:new THREE.BoxGeometry(.08,.45,.4),
    tower:new THREE.BoxGeometry(1.2,.12,1.2),slide:new THREE.BoxGeometry(.7,.06,3),roof:new THREE.ConeGeometry(.95,.7,4),bar:new THREE.CylinderGeometry(.06,.06,2.2,6),hbar:new THREE.CylinderGeometry(.05,.05,1.6,6)};
  for(const [k,px,pz,ang,len] of props){const grp=new THREE.Group();grp.position.set(px,0,pz);grp.rotation.y=ang;const add=(geo,m,a,b,c)=>{const q=new THREE.Mesh(geo,m);q.position.set(a,b,c);grp.add(q);return q};
    if(k==='wall'){add(G.wall,stone,0,.35,0).scale.z=len}
    else if(k==='gate'){add(G.pil,stone,0,.55,-1.8);add(G.pil,stone,0,.55,1.8)}
    else if(k==='lamp'){add(G.post,iron,0,2,0);add(G.bulb,glow,0,4.05,0)}
    else if(k==='bench'){add(G.seat,wood,0,.45,0);add(G.back,wood,0,.75,-.2);add(G.leg,iron,-.7,.22,0);add(G.leg,iron,.7,.22,0)}
    else if(k==='slide'){for(const [a,c] of [[-.55,-.55],[.55,-.55],[-.55,.55],[.55,.55]])add(G.bar,blue,a,1.1,c);add(G.tower,yel,0,1.9,0);add(G.roof,red,0,2.9,0).rotation.y=Math.PI/4;const sl=add(G.slide,yel,0,1.05,2);sl.rotation.x=-.62}
    else if(k==='gym'){add(G.bar,blue,-.8,1.1,0);add(G.bar,blue,.8,1.1,0);add(G.hbar,blue,0,2.1,0).rotation.z=Math.PI/2;add(G.hbar,yel,0,1.2,0).rotation.z=Math.PI/2}
    X.scene.add(grp)}
  window.__parks=CX.parks}

// ---------- 강남역 미디어폴 (시안 C안): 강남대로 보도, 역에서 260m 안 ----------
function mediaInit(X){const THREE=X.THREE,M=X.MT,id=M.names.indexOf('Gangnam-daero');if(id<0)return;const [sx,sz]=X.LL(127.0276,37.4979);
  const ads=[['K-POP','#ff3d7f','#2a0b2a'],['SALE 50%','#ffd23f','#3a1a00'],['BEAUTY','#ff8ad8','#2a1030'],['GAME','#2ad0ff','#061a3a'],['COFFEE','#f4e2c8','#4a2a18'],['MUSIC','#8a5cff','#140a30'],['SEOUL','#33e07a','#06240e'],['NEW','#ffffff','#d7262e']];
  const [c,x]=X.cnv(1024,256);ads.forEach(([t,fg,bg],i)=>{const ox=i*128;const gr=x.createLinearGradient(0,0,0,256);gr.addColorStop(0,bg);gr.addColorStop(1,'#000');x.fillStyle=gr;x.fillRect(ox,0,128,256);
    x.fillStyle=fg;x.fillRect(ox+10,14,108,6);x.fillRect(ox+10,236,108,6);x.save();x.translate(ox+64,128);x.rotate(-Math.PI/2);x.font='900 38px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(t,0,0,200);x.restore()});
  const mk=()=>{const t=new THREE.CanvasTexture(c);t.wrapS=THREE.RepeatWrapping;t.repeat.x=1/8;t.anisotropy=X.aniso;return new THREE.MeshBasicMaterial({map:t})};
  const scr=[mk(),mk(),mk()];scr.forEach((m,i)=>m.map.offset.x=i*3/8);setInterval(()=>scr.forEach(m=>m.map.offset.x=(m.map.offset.x+1/8)%1),3500);   // 3.5초마다 광고가 바뀐다
  const body=new THREE.MeshLambertMaterial({color:0x22252c,emissive:0x050608}),bodyG=new THREE.BoxGeometry(.7,4.4,.5).translate(0,2.2,0),scrG=new THREE.PlaneGeometry(.62,2.6);
  const N=i=>[M.nodes[i*2]/10,M.nodes[i*2+1]/10],at=[];let k=0;
  for(const e of M.edges){if(e[4]!==id||!e[6])continue;const pts=[N(e[0])];for(let i=7;i+1<e.length;i+=2)pts.push([e[i]/10,e[i+1]/10]);pts.push(N(e[1]));
    for(let i=1;i<pts.length;i++){const a=pts[i-1],b=pts[i],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<1)continue;const dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L;
      for(let s=8;s<L;s+=40){const px=a[0]+dx*s,pz=a[1]+dz*s;if(Math.hypot(px-sx,pz-sz)>260)continue;
        for(const sd of [-1,1]){let t=3;while(t<30&&X.roadD(px-dz*sd*t,pz+dx*sd*t)>-1.4)t+=.5;const qx=px-dz*sd*(t+.4),qz=pz+dx*sd*(t+.4);
          if(t>=30||X.inBuilding(qx,qz,1)||CX.exits.some(o=>Math.hypot(o.x-qx,o.z-qz)<4)||at.some(o=>Math.hypot(o[0]-qx,o[1]-qz)<20))continue;
          const g=new THREE.Group();g.position.set(qx,0,qz);g.rotation.y=Math.atan2(dx,dz);g.add(new THREE.Mesh(bodyG,body));
          for(const f of [-1,1]){const q=new THREE.Mesh(scrG,scr[k%3]);q.position.set(0,2.75,f*.26);if(f<0)q.rotation.y=Math.PI;g.add(q)}k++;X.scene.add(g);at.push([qx,qz]);CX.solids.push([qx,qz,.45])}}}}
  window.__media=at}


// ---------- 한국 거리 (2026-12-04 승인 시안 docs/mockups/seoul_korean_look.html) ----------
// 건물 종류(map.js bcode): 1 아파트 → 흰 동·베란다 줄·옆벽 동 번호·옥상 테두리 단지 이름, 40m 넘는 그 밖의 건물 → 푸른 유리·옥상 회사 이름 상자,
// 교회(3)와 중간 높이 건물 일부 → 옥상 빨간 네온 십자가. 이름은 모두 지어낸 것(실제 브랜드 아님)
const KF='"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif';
const APT_NAMES=['새솔마을','푸른숲','한빛','늘봄','다온','해오름','가람','미르'],CO_NAMES=['다온타워','한결빌딩','누리파이낸스','미래센터','하늘타워','바른빌딩','새빛타워','온누리센터'];
const APT=[],OFFICE=[],CROSS=[];let KM=null;
const hs=b=>{const v=Math.sin(b.pts[0][0]*12.9898+b.pts[0][1]*78.233)*43758.5453;return v-Math.floor(v)};
const krMats=X=>{if(KM)return KM;const THREE=X.THREE;let sd=11;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const tex=(draw)=>{const [a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);draw(x,y);
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
    return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})};   // 벽 무늬 한 장 = 가로 32m, 세로 48m (엔진 벽 좌표)
  const apt=(wall,glass)=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let f=0;f<16;f++){const y0=f*24;x.fillStyle=glass;x.fillRect(0,y0+6,256,13);x.fillStyle='rgba(255,255,255,.25)';x.fillRect(0,y0+6,256,3);   // 층마다 베란다 유리 띠
      x.fillStyle='#d4d7d3';x.fillRect(0,y0+14,256,2);x.fillStyle='rgba(0,0,0,.08)';x.fillRect(0,y0+21,256,2);                                      // 난간, 슬래브
      for(let u=0;u<4;u++){if(r()<.45){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.5;y.fillRect(u*64+10,y0+7,44,11);y.globalAlpha=1}}}
    x.fillStyle=wall;for(let u=0;u<4;u++)x.fillRect(u*64,0,7,384)});                                                                                  // 세대 사이 벽
  const off=(g0,g1)=>tex((x,y)=>{for(let f=0;f<12;f++){const y0=f*32,g=x.createLinearGradient(0,y0,0,y0+32);g.addColorStop(0,g0);g.addColorStop(1,g1);x.fillStyle=g;x.fillRect(0,y0,256,32);
      x.fillStyle='#8ea6b8';x.fillRect(0,y0+27,256,5);
      for(let c=0;c<21;c++){if(r()<.5){y.fillStyle=r()<.7?'#eef6ff':'#ffe7c2';y.globalAlpha=.4+r()*.5;y.fillRect(c*12+2,y0+3,9,22);y.globalAlpha=1}}}
    x.fillStyle='rgba(190,210,230,.4)';for(let c=0;c<=21;c++)x.fillRect(c*12,0,1.5,384)});
  const steel=tex((x,y)=>{x.fillStyle='#2c3646';x.fillRect(0,0,256,384);   // 스틸타워: 어두운 유리 + 큰 X자 철골(그림 한 장 = 32m×48m에 X 하나)
    for(let f=0;f<12;f++)for(let c=0;c<16;c++)if(r()<.45){y.fillStyle=r()<.7?'#eef6ff':'#ffe7c2';y.globalAlpha=.35+r()*.5;y.fillRect(c*16+3,f*32+6,10,18);y.globalAlpha=1}
    x.strokeStyle='#c8d0d8';x.lineWidth=16;y.strokeStyle='rgba(150,170,190,.45)';y.lineWidth=14;y.beginPath();y.moveTo(0,0);y.lineTo(256,384);y.moveTo(256,0);y.lineTo(0,384);y.stroke();x.beginPath();x.moveTo(0,0);x.lineTo(256,384);x.moveTo(256,0);x.lineTo(0,384);x.stroke();x.fillStyle='#b9c2cc';x.fillRect(0,0,256,6);x.fillRect(0,0,5,384)});
  KM={apt:[apt('#bfc3c0','#6f8596'),apt('#c4beb4','#72889a')],off:[off('#2e5a80','#203f5e'),off('#35668c','#244a6a'),off('#284f72','#1a3650')],steel};
  CX.tiledMats=(CX.tiledMats||[]).concat(KM.apt,KM.off,[steel]);return KM};
const TOWER={crown:1,step:1,steel:1};   // 2026-12-04 승인 시안 docs/mockups/seoul_towers_signs.html: 벽은 업무 빌딩 유리, 꼭대기만 따로
CX.wallMat=(b,h,X)=>{const s=b.lm&&b.lm.shape;if(s&&!TOWER[s])return null;   // 다른 모양 명소는 빼고, 이름만 있는 명소는 한국 거리 재질 그대로
  const M=krMats(X),q=hs(b);if(s)return s==='steel'?M.steel:M.off[Math.floor(q*3)];
  if(b.code===1){APT.push(b);return M.apt[q<.7?0:1]}
  if(b.code===3||(h>=12&&h<=40&&q<.035))CROSS.push(b);
  if(h>=40){OFFICE.push(b);return M.off[Math.floor(q*3)]}
  return null};
CX.afterLandmarks=X=>{const THREE=X.THREE;
  const atlas=(w,h,cols,cw,ch,list,draw)=>{const [c,x]=X.cnv(w,h);list.forEach((it,i)=>{x.save();x.translate((i%cols)*cw,Math.floor(i/cols)*ch);draw(x,it,i);x.restore()});const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const cell=(g,i,cols,rows)=>{const uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)/rows;for(let k=0;k<uv.count;k++)uv.setXY(k,u0+(.01+uv.getX(k)*.98)/cols,v1-1/rows+(.01+uv.getY(k)*.98)/rows);return g};
  const put=(geo,m,x,y,z,nx,nz)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.rotation.y=Math.atan2(nx,nz);X.CUR.add(o);return o};
  // 아파트: 옆벽(짧은 면) 동 번호 = 이름 8 × 번호 101~116, 128×128칸
  const numT=atlas(2048,1024,16,128,128,[...Array(128).keys()],(x,i)=>{x.fillStyle='#bfc3c0';x.fillRect(0,0,128,128);x.fillStyle='#2f5f9f';x.textAlign='center';x.textBaseline='middle';
    x.font='bold 22px '+KF;x.fillText(APT_NAMES[i>>4],64,26,118);x.font='900 62px '+KF;x.fillText(String(101+(i&15)),64,82,120)});
  const nameT=atlas(1024,256,2,512,64,APT_NAMES,(x,n)=>{x.fillStyle='#bfc3c0';x.fillRect(0,0,512,64);x.fillStyle='#2f5f9f';x.textAlign='center';x.textBaseline='middle';x.font='900 46px '+KF;x.fillText(n,256,34,490)});
  const numM=new THREE.MeshLambertMaterial({map:numT}),nameM=new THREE.MeshLambertMaterial({map:nameT}),cnt=new Map();
  for(const b of APT){const f=footAxis(b.pts),h=b.h;if(h<18||f.d<6||f.w<f.d*1.3)continue;
    const key=Math.floor(f.x/220)+','+Math.floor(f.z/220);let c=cnt.get(key);if(!c){const v=Math.sin(f.x*.013+f.z*.029)*9999;c={name:Math.floor((v-Math.floor(v))*8),n:0};cnt.set(key,c)}
    const num=c.n++%16,ux=Math.cos(f.ang),uz=Math.sin(f.ang),px=-uz,pz=ux,sz=Math.min(f.d*.75,12);
    for(const sg of [1,-1]){if(!X.inBuilding(f.x+ux*sg*(f.w/2-1),f.z+uz*sg*(f.w/2-1),.2))continue;
      put(cell(new THREE.PlaneGeometry(sz,sz),c.name*16+num,16,8),numM,f.x+ux*sg*(f.w/2+.12),h-sz/2-1.2,f.z+uz*sg*(f.w/2+.12),ux*sg,uz*sg)}
    for(const sg of [1,-1]){if(!X.inBuilding(f.x+px*sg*(f.d/2-1),f.z+pz*sg*(f.d/2-1),.2))continue;const L=Math.min(f.w*.5,22);
      put(cell(new THREE.PlaneGeometry(L,L/8),c.name,2,4),nameM,f.x+px*sg*(f.d/2+.12),h-L/16-.6,f.z+pz*sg*(f.d/2+.12),px*sg,pz*sg)}}
  // 업무용 고층: 옥상 회사 이름 상자 (512×128칸 8개)
  const coT=atlas(1024,512,2,512,128,CO_NAMES,(x,n)=>{x.fillStyle='#1b2633';x.fillRect(0,0,512,128);x.fillStyle='#ffffff';x.textAlign='center';x.textBaseline='middle';x.font='900 78px '+KF;x.fillText(n,256,68,480)});
  const coM=new THREE.MeshBasicMaterial({map:coT}),boxM=new THREE.MeshLambertMaterial({color:0x1b2633});
  for(const b of OFFICE){const f=footAxis(b.pts);if(f.w<12||!X.inBuilding(f.x,f.z,0))continue;const L=Math.min(f.w*.55,24),H=L/4,q=hs(b),k=Math.floor(q*8),px=-Math.sin(f.ang),pz=Math.cos(f.ang);
    const bx=new THREE.Mesh(new THREE.BoxGeometry(L,H,1.2),boxM);bx.position.set(f.x,b.h+H/2+.4,f.z);bx.rotation.y=-f.ang;X.CUR.add(bx);
    for(const sg of [1,-1])put(cell(new THREE.PlaneGeometry(L*.96,H*.9),k,2,4),coM,f.x+px*sg*.62,b.h+H/2+.4,f.z+pz*sg*.62,px*sg,pz*sg)}
  // 옥상 빨간 네온 십자가
  const red=new THREE.MeshBasicMaterial({color:0xff2a3a}),vG=new THREE.BoxGeometry(.5,8,.5),hG=new THREE.BoxGeometry(3.6,.5,.5),pG=new THREE.BoxGeometry(.18,1.2,.18),pM=new THREE.MeshLambertMaterial({color:0x555a60});
  window.__kr={apt:APT.length,office:OFFICE.length,cross:0,at:[]};const cr=[];
  for(const b of CROSS){let cx=0,cz=0;for(const p of b.pts){cx+=p[0];cz+=p[1]}cx/=b.pts.length;cz/=b.pts.length;if(!X.inBuilding(cx,cz,0))continue;cr.push([cx,cz,b.h,hs(b)*6.283]);window.__kr.at.push([Math.round(cx),Math.round(cz),Math.round(b.h)]);
    window.__kr.cross++}
  // 멀리서도 보이게 인스턴스로 한 번에 (묶기·먼 곳 숨기기 대상이 아님)
  const o=new THREE.Object3D();const glow=new THREE.MeshBasicMaterial({color:0xff2a3a,transparent:true,opacity:.28,blending:THREE.AdditiveBlending,depthWrite:false}),vH=new THREE.BoxGeometry(1.6,9.2,1.6),hH=new THREE.BoxGeometry(4.8,1.6,1.6);   // 빛 번짐
  for(const [geo,mm,y] of [[pG,pM,.6],[vG,red,5.2],[hG,red,7.2],[vH,glow,5.2],[hH,glow,7.2]]){const im=new THREE.InstancedMesh(geo,mm,cr.length);cr.forEach(([x,z,h,a],i)=>{o.position.set(x,h+y,z);o.rotation.set(0,a,0);o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.frustumCulled=false;X.CUR.add(im)}
};

// ---------- 명소 모양 (city.js landmarks의 shape) ----------
const footAxis=P=>{let best=0,ang=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l>best){best=l;ang=Math.atan2(c[1]-a[1],c[0]-a[0])}}
  const ca=Math.cos(-ang),sa=Math.sin(-ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=p[0]*ca-p[1]*sa,v=p[0]*sa+p[1]*ca;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  const cu=(u0+u1)/2,cv=(v0+v1)/2,cc=Math.cos(ang),ss=Math.sin(ang);return {ang,w:u1-u0,d:v1-v0,x:cu*cc-cv*ss,z:cu*ss+cv*cc}};
const footShape=(THREE,P,ox,oz)=>new THREE.Shape(P.map(q=>new THREE.Vector2(q[0]-ox,-(q[1]-oz))));
const extrude=(THREE,P,ox,oz,h)=>new THREE.ExtrudeGeometry(footShape(THREE,P,ox,oz),{depth:h,bevelEnabled:false}).rotateX(-Math.PI/2);   // 바닥 0~h, 중심 (ox,oz)
let LM_MAT=null;
const lmMats=X=>{if(LM_MAT)return LM_MAT;const THREE=X.THREE,tex=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso;return t};
  // 엔진 벽 무늬 좌표: 가로 32m, 세로 48m가 그림 한 장
  const hive=tex(256,384,(x,w,h)=>{x.fillStyle='#ece9e2';x.fillRect(0,0,w,h);x.fillStyle='#2b2f36';for(let r=0;r<15;r++)for(let c=0;c<10;c++){x.beginPath();x.arc(12.8+c*25.6,12.8+r*25.6,8.5,0,7);x.fill()}});
  const hiveE=tex(256,384,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);for(let r=0;r<15;r++)for(let c=0;c<10;c++){x.fillStyle=(r*7+c*3)%5<2?'#ffd88a':'#2a2a2a';x.beginPath();x.arc(12.8+c*25.6,12.8+r*25.6,7,0,7);x.fill()}});
  const dark=tex(256,256,(x,w,h)=>{x.fillStyle='#1f2a36';x.fillRect(0,0,w,h);for(let i=0;i<13;i++){x.fillStyle='#4a6a88';x.fillRect(0,i*19.7,w,2.5)}for(let i=0;i<8;i++){x.fillStyle='rgba(120,160,200,.15)';x.fillRect(i*32,0,1.5,h)}});
  const darkE=tex(256,256,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);for(let i=0;i<13;i++)for(let j=0;j<16;j++)if((i*5+j*3)%7<2){x.fillStyle='#9ec4ff';x.fillRect(j*16+2,i*19.7+5,12,10)}});
  return LM_MAT={hive:new THREE.MeshLambertMaterial({map:hive,emissiveMap:hiveE,emissive:0xffffff,emissiveIntensity:.45}),dark:new THREE.MeshLambertMaterial({map:dark,emissiveMap:darkE,emissive:0xffffff,emissiveIntensity:.5}),
    glass:new THREE.MeshLambertMaterial({color:0x6fa3c8,emissive:0x16283a}),band:new THREE.MeshLambertMaterial({color:0xa9c4d6,emissive:0x1a2228}),white:new THREE.MeshLambertMaterial({color:0xe4ebf0,emissive:0x30343a}),
    cream:new THREE.MeshLambertMaterial({color:0xe6dfd0,emissive:0x141210}),col:new THREE.MeshLambertMaterial({color:0x8a2f2a,emissive:0x140606}),tile:new THREE.MeshLambertMaterial({color:0x3c4a55,emissive:0x080a0c}),stone:new THREE.MeshLambertMaterial({color:0xb8b1a2,emissive:0x141210})}};
CX.lmWall=(lm,X)=>lm.shape==='hive'?lmMats(X).hive:lm.shape==='dark'?lmMats(X).dark:null;
let BLINK=null;
const TREE_CH=[];let TREE_CAM=null,TREE_T=0;
CX.tick=(dt,T)=>{if(BLINK)BLINK.visible=(performance.now()%1600)<800;
  if(TREE_CAM&&(TREE_T-=dt)<=0){TREE_T=.3;const c=TREE_CAM.camera.position;for(const [x,z,g,nr,fa,fb,r] of TREE_CH){const d=Math.hypot(x-c.x,z-c.z)-r;g.visible=d<300;const n=d<90;nr.visible=n;fa.visible=fb.visible=!n}}};   // 먼 나무 칸은 잎 모양을 단순하게(90m 넘게), 아주 먼 칸(300m 넘게)은 숨김   // 랜드마크타워 안테나 빨간 불 깜빡임
CX.landmark=(lm,b,X)=>{(window.__lmT=window.__lmT||[]).push([lm.n,Math.round(b.h)]);if(lm.shape==='crown'||lm.shape==='step'){towerTop(lm.shape,b,X);return}
  if(lm.shape!=='dark')return;const THREE=X.THREE,M=lmMats(X),f=footAxis(b.pts);   // 꼭대기 흰 띠
  const g=extrude(THREE,b.pts,f.x,f.z,4);const m=new THREE.Mesh(g,M.white);m.position.set(f.x,b.h-5,f.z);m.scale.set(1.012,1,1.012);X.scene.add(m)};
const towerTop=(s,b,X)=>{const THREE=X.THREE,f=footAxis(b.pts),g=new THREE.Group(),w=f.w,d=f.d;
  if(s==='crown'){   // 스카이게이트: 옥상 윤곽을 따라 도는 테두리와 가운데 꼭짓점으로 모이는 빛나는 왕관
    const gold=new THREE.MeshBasicMaterial({color:0xffe08a}),H=Math.min(w,d)*.6,P=b.pts.length>10?null:b.pts;
    const pts=P?P.map(p=>new THREE.Vector3(p[0]-f.x,.65,p[1]-f.z)):[[1,1],[1,-1],[-1,-1],[-1,1]].map(([a,c])=>new THREE.Vector3(a*w/2,.65,c*d/2).applyAxisAngle(new THREE.Vector3(0,1,0),-f.ang)),apex=new THREE.Vector3(0,H,0);
    const beam=(a,c,t)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(t,t,a.distanceTo(c)),gold);m.position.copy(a).add(c).multiplyScalar(.5);m.lookAt(c);g.add(m)};
    pts.forEach((a,k)=>{beam(a,pts[(k+1)%pts.length],1.3);beam(a,apex,1.1)});g.position.set(f.x,b.h,f.z);X.scene.add(g);return}
  {   // 랜드마크타워: 3단으로 좁아지는 꼭대기 + 빨간 불 안테나
    const gl=new THREE.MeshLambertMaterial({color:0x3a6a85,emissive:0x1a3040}),ir=new THREE.MeshLambertMaterial({color:0x9aa0aa,emissive:0x141418});
    const m1=new THREE.Mesh(new THREE.BoxGeometry(w*.78,7,d*.78),gl);m1.position.y=3.5;g.add(m1);const m2=new THREE.Mesh(new THREE.BoxGeometry(w*.56,6,d*.56),gl);m2.position.y=10;g.add(m2);
    const an=new THREE.Mesh(new THREE.CylinderGeometry(.22,.3,16,6),ir);an.position.y=21;g.add(an);
    BLINK=new THREE.Mesh(new THREE.SphereGeometry(.9,10,8),new THREE.MeshBasicMaterial({color:0xff3344}));BLINK.position.y=29.4;g.add(BLINK)}
  g.rotation.y=-f.ang;g.position.set(f.x,b.h,f.z);X.scene.add(g)};
CX.building=(b,X)=>{const s=b.lm&&b.lm.shape;if(s!=='wave'&&s!=='kuk')return false;const THREE=X.THREE,M=lmMats(X),f=footAxis(b.pts),P=b.pts;
  if(s==='wave'){   // 층마다 긴 쪽으로 물결치듯 밀린 유리 층
    const n=Math.max(8,Math.round(b.h/3.8)),st=b.h/n,amp=Math.min(5,f.w*.12),slab=extrude(THREE,P,f.x,f.z,st*.92),band=extrude(THREE,P,f.x,f.z,st*.08),ca=Math.cos(f.ang),sa=Math.sin(f.ang);
    for(let i=0;i<n;i++){const o=Math.sin(i/n*Math.PI*2)*amp,px=f.x+ca*o,pz=f.z+sa*o;
      const a=new THREE.Mesh(slab,M.glass);a.position.set(px,i*st,pz);X.CUR.add(a);const c=new THREE.Mesh(band,M.band);c.position.set(px,i*st+st*.92,pz);X.CUR.add(c)}
    return true}
  // 국기원: 돌 기단, 붉은 기둥의 크림색 몸체, 두 겹 기와지붕
  const g=new THREE.Group(),w=Math.max(f.w,10),d=Math.max(f.d,8),bx=(geo,m,px,py,pz)=>{const o=new THREE.Mesh(geo,m);o.position.set(px,py,pz);g.add(o);return o};
  const hip=(ww,dd,hh,top)=>{const q=new THREE.CylinderGeometry(top,1,hh,4,1).rotateY(Math.PI/4);q.scale(ww/Math.SQRT2,1,dd/Math.SQRT2);return q};
  const k=Math.max(w,d),r1=k*.1,b2=k*.06,r2=k*.09,cs=Math.max(3,w/14);   // 지붕 높이는 건물 크기에 맞춘다
  bx(new THREE.BoxGeometry(w*1.06,1.4,d*1.08),M.stone,0,.7,0);bx(new THREE.BoxGeometry(w,8,d),M.cream,0,5.4,0);
  const colG=new THREE.CylinderGeometry(.45,.5,8,8);for(let u=-w/2+cs/2;u<=w/2-cs/2+.01;u+=cs)for(const v of[-1,1])bx(colG,M.col,u,5.4,v*(d/2+.35));
  bx(hip(w*1.22,d*1.25,r1,.6),M.tile,0,9.4+r1/2,0);bx(new THREE.BoxGeometry(w*.55,b2,d*.6),M.cream,0,9.4+r1+b2/2-.3,0);bx(hip(w*.75,d*.8,r2,.15),M.tile,0,9.4+r1+b2-.3+r2/2,0);
  g.position.set(f.x,0,f.z);g.rotation.y=-f.ang;X.CUR.add(g);return true};
CX.init=X=>{const THREE=X.THREE,L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const wall=L(0x6f6878,0x121016),hole=L(0x15121a),step=L(0x3a3442),pole=L(0x3c4250,0x0c0e12);
  const wallL=new THREE.BoxGeometry(.18,1.1,4.2),wallB=new THREE.BoxGeometry(2.3,1.1,.18),holeG=new THREE.BoxGeometry(1.95,.02,4),stepG=new THREE.BoxGeometry(1.95,.05,.12),poleG=new THREE.CylinderGeometry(.06,.07,2.7,8),boxG=new THREE.BoxGeometry(1.7,.6,.1);
  // 표지판 그림 한 장: 출구마다 256×96 칸 (노선 동그라미, 역 이름, 노란 EXIT 번호)
  const N=EXITS.length,cols=4,rows=Math.ceil(N/cols),[c,x]=X.cnv(1024,1024),cellH=96;
  EXITS.forEach(([,,s,n],i)=>{const [nm,ln,col]=ST[s],ox=(i%cols)*256,oy=Math.floor(i/cols)*cellH;
    x.fillStyle='#24313f';x.fillRect(ox,oy,256,cellH);x.fillStyle=col;x.beginPath();x.arc(ox+48,oy+48,32,0,7);x.fill();
    x.fillStyle='#fff';x.font='900 40px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(ln,ox+48,oy+50);
    x.textAlign='left';x.font='bold 22px Arial,sans-serif';x.fillText(nm,ox+92,oy+30,156);x.fillStyle='#ffd23f';x.font='900 32px Arial,sans-serif';x.fillText('EXIT '+n,ox+92,oy+66,156)});
  const tex=new THREE.CanvasTexture(c);tex.anisotropy=X.aniso;const signM=new THREE.MeshBasicMaterial({map:tex});
  const signG=i=>{const g=new THREE.PlaneGeometry(1.62,.56),uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)*cellH/1024,v0=v1-cellH/1024;
    for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/cols,v0+uv.getY(k)*(v1-v0));return g};
  const ok=(px,pz)=>X.roadD(px,pz)<-1.4&&!X.inBuilding(px,pz,1.6);
  EXITS.forEach(([lon,lat,s,n],i)=>{let [ex,ez]=X.LL(lon,lat),found=ok(ex,ez);
    for(let r=1.5;r<=9&&!found;r+=1.5)for(let a=0;a<12&&!found;a++){const qx=ex+Math.cos(a/12*6.283)*r,qz=ez+Math.sin(a/12*6.283)*r;if(ok(qx,qz)){ex=qx;ez=qz;found=true}}
    if(!found)return;
    // 가장 가까운 차도 쪽(nx,nz)을 찾고, 계단은 차도와 나란히 놓는다
    let best=1e9,nx=0,nz=1;for(let a=0;a<16;a++){const dx=Math.cos(a/16*6.283),dz=Math.sin(a/16*6.283);for(let r=1;r<=14;r++){if(X.roadD(ex+dx*r,ez+dz*r)>0){if(r<best){best=r;nx=dx;nz=dz}break}}}
    const g=new THREE.Group();g.position.set(ex,0,ez);g.rotation.y=Math.atan2(nx,nz)+Math.PI/2;   // 그룹의 z축이 차도와 나란히
    const add=(geo,m,px,py,pz)=>{const o=new THREE.Mesh(geo,m);o.position.set(px,py,pz);g.add(o);return o};
    for(const sx of[-1.06,1.06])add(wallL,wall,sx,.5,0);add(wallB,wall,0,.5,-2.1);add(holeG,hole,0,.2,0);   // 보도 바닥보다 위에
    for(let k=0;k<5;k++)add(stepG,step,0,.23,1.6-k*.8);
    add(poleG,pole,0,1.35,-2.5);add(boxG,pole,0,2.55,-2.5);   // 표지판은 계단 뒤쪽 벽 너머에 세운다
    add(signG(i),signM,0,2.55,-2.44);add(signG(i),signM,0,2.55,-2.56).rotation.y=Math.PI;
    X.scene.add(g);CX.exits.push({x:ex,z:ez,name:ST[s][0]+' Exit '+n})});
  window.__exits=CX.exits;window.__scene=X.scene;
  parksInit(X);mediaInit(X)};   // 시험용(출구 스크린샷)
return CX})();
