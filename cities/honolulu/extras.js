/* 호놀룰루 전용 코드 (2026-12-05, 승인 시안 docs/mockups/honolulu_look.html ① 흰 리조트 거리). 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - wallMat: 높이 20m 넘는 건물 = 흰·크림 리조트 호텔(층마다 가로 발코니 줄, 밤엔 창 불빛), 낮은 건물 = 밝은 회벽(크림·흰·모래·연회색). 유리 고층·벽돌 없음
   - init: 모래사장(map.js beach, OSM natural=beach)을 모래색 바닥으로 깔고 파라솔을 꽂는다
   - 야자수는 엔진 STY.palms(city.js style.palms), 옥상 물탱크는 STY.tanks:false로 끈다 */
window.CITY_X=(()=>{
const CX={};
const hs=b=>{const v=Math.sin(b.pts[0][0]*12.9898+b.pts[0][1]*78.233)*43758.5453;return v-Math.floor(v)};
let HM=null;
const mats=X=>{if(HM)return HM;const THREE=X.THREE;let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const tex=draw=>{const [a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);draw(x,y);
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
    return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})};   // 그림 한 장 = 가로 32m, 세로 48m
  // 리조트 호텔: 층(3m)마다 발코니 난간 띠 + 그 위 유리문 줄
  const hotel=(wall,rail,glass)=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let f=0;f<16;f++){const y0=f*24;x.fillStyle=glass;x.fillRect(0,y0+4,256,11);x.fillStyle=rail;x.fillRect(0,y0+15,256,6);x.fillStyle='rgba(0,0,0,.07)';x.fillRect(0,y0+21,256,3);
      for(let u=0;u<8;u++)if(r()<.42){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.45+r()*.5;y.fillRect(u*32+4,y0+5,24,9);y.globalAlpha=1}}
    x.fillStyle=wall;for(let u=0;u<8;u++)x.fillRect(u*32,0,4,384)});
  // 낮은 회벽 건물: 창 몇 개와 처마 그림자
  const stucco=wall=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let f=0;f<12;f++){const y0=f*32;for(let c=0;c<6;c++)if(r()<.55){x.fillStyle='#5f7f92';x.fillRect(c*42+10,y0+8,22,16);x.fillStyle='#ffffff';x.fillRect(c*42+8,y0+24,26,3);
      if(r()<.5){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.4;y.fillRect(c*42+10,y0+8,22,16);y.globalAlpha=1}}
      x.fillStyle='rgba(0,0,0,.06)';x.fillRect(0,y0,256,3)}});
  HM={hotel:[hotel('#f6f3ec','#e4dfd3','#8fb7d3'),hotel('#efe7d6','#ddd2bc','#93b9cf'),hotel('#fbfaf7','#e9e6df','#7fa9c8')],
      low:['#efe6d4','#f7f4ee','#e8dcc0','#dfe1dc','#f2e9da'].map(stucco)};
  CX.tiledMats=(CX.tiledMats||[]).concat(HM.hotel,HM.low);
  for(const m of [...HM.hotel,...HM.low])m.color.multiplyScalar(.62);   // 한낮에 하얗게 날아가지 않게(파리와 같은 방법)
  return HM};
CX.wallMat=(b,h,X)=>{if(b.lm&&b.lm.shape)return null;const M=mats(X),q=hs(b);
  return h>=20?M.hotel[Math.floor(q*3)]:M.low[Math.floor(q*5)]};

// ---------- 모래사장과 파라솔 ----------
CX.beachAt=[];   // 시험용: 파라솔 자리
CX.init=X=>{const THREE=X.THREE,B=(window.CITY_MAP&&window.CITY_MAP.beach)||[];if(!B.length)return;
  const sand=new THREE.MeshLambertMaterial({color:0x9c8458}),g=new THREE.Group();
  const polys=[];
  for(const f of B){const P=[];for(let i=0;i<f.length;i+=2)P.push([f[i]/10,f[i+1]/10]);if(P.length<3)continue;polys.push(P);
    const sh=new THREE.Shape(P.map(([x,z])=>new THREE.Vector2(x,-z)));const geo=new THREE.ShapeGeometry(sh);geo.rotateX(-Math.PI/2);
    const m=new THREE.Mesh(geo,sand);m.position.y=.02;m.receiveShadow=true;g.add(m)}   // 물(.03)보다 낮게: 바다와 겹친 곳은 물이 덮는다
  X.scene.add(g);
  // 파라솔: 모래 안, 차도·건물 밖에 몇 m마다. 색 천 + 흰 기둥
  const inP=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const [xi,zi]=P[i],[xj,zj]=P[j];if((zi>z)!==(zj>z)&&x<(xj-xi)*(z-zi)/(zj-zi)+xi)c=!c}return c};
  const COL=[0xf2c230,0xe8573d,0x1a8f8a,0x2a6fb0,0xffffff,0xe8467a];
  const top=new THREE.ConeGeometry(1.7,.7,8),pole=new THREE.CylinderGeometry(.04,.04,2.2,5),poleM=new THREE.MeshLambertMaterial({color:0xeeeeee});
  const tops=COL.map(c=>new THREE.InstancedMesh(top,new THREE.MeshLambertMaterial({color:c}),600)),poles=new THREE.InstancedMesh(pole,poleM,3600),d=new THREE.Object3D();
  const cnt=COL.map(()=>0);let pc=0,sd=3;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(const P of polys){let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(const [x,z] of P){x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
    const n=Math.min(2500,Math.floor((x1-x0)*(z1-z0)/12));
    for(let k=0;k<n&&pc<3600;k++){const x=x0+r()*(x1-x0),z=z0+r()*(z1-z0);if(!inP(P,x,z)||X.inBuilding(x,z,1.5)||X.roadD(x,z)>-2)continue;
      const ci=Math.floor(r()*COL.length);if(cnt[ci]>=600)continue;
      d.position.set(x,1.1,z);d.rotation.set(0,0,0);d.scale.set(1,1,1);d.updateMatrix();poles.setMatrixAt(pc++,d.matrix);
      d.position.set(x,2.3,z);d.rotation.set(r()*.2-.1,r()*6,r()*.2-.1);d.updateMatrix();tops[ci].setMatrixAt(cnt[ci]++,d.matrix);CX.beachAt.push([x,z])}}
  poles.count=pc;X.scene.add(poles);tops.forEach((m,i)=>{m.count=cnt[i];if(cnt[i])X.scene.add(m)})};
return CX})();
