/* 호놀룰루 전용 코드 (2026-12-05, 승인 시안 docs/mockups/honolulu_look.html ① 흰 리조트 거리). 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - wallMat: 높이 20m 넘는 건물 = 흰·크림 리조트 호텔(층마다 가로 발코니 줄, 밤엔 창 불빛), 낮은 건물 = 밝은 회벽(크림·흰·모래·연회색). 유리 고층·벽돌 없음
   - init: 모래사장(map.js beach, OSM natural=beach)을 모래색 바닥으로 깔고 파라솔을 꽂는다
   - 분화구(다이아몬드 헤드): map.js terrain(실제 지형 Copernicus GLO-30 높이 1.5배, tools/honolulu/add_terrain.py). 로포텐 terrainBuild 방식, 멀리 보이게 카메라 far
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

// ---------- 분화구 언덕(다이아몬드 헤드, 2026-12-05 승인 시안 docs/mockups/honolulu_crater.html ②) ----------
const HZ={c:null,L:null};let TH=null;
CX.hAt=(x,z)=>{const T=window.CITY_MAP.terrain;if(!TH)return 0;const i=Math.round((x-T.x0)/T.step),j=Math.round((z-T.z0)/T.step);if(i<0||j<0||i>=T.nx||j>=T.nz)return 0;return TH[j*T.nx+i]};   // 시험용: 지형 높이(m), 바다 -3
function craterBuild(X){const THREE=X.THREE,T=window.CITY_MAP&&window.CITY_MAP.terrain;if(!T)return;
  const raw=atob(T.h),nx=T.nx,nz=T.nz,H=TH=new Float32Array(nx*nz);for(let i=0;i<nx*nz;i++){const q=raw.charCodeAt(i*2)|raw.charCodeAt(i*2+1)<<8;H[i]=q?(q-1)/4:-3}
  const pos=new Float32Array(nx*nz*3),col=new Float32Array(nx*nz*3),c=new THREE.Color();
  const scrub=new THREE.Color(0x6f7d45),dry=new THREE.Color(0x9a8a5c),rock=new THREE.Color(0x7d6a50),dark=new THREE.Color(0x4f5a34);   // 마른 풀·키아웨 덤불 + 갈색 응회암 비탈
  for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const k=j*nx+i,h=H[k];pos[k*3]=T.x0+i*T.step;pos[k*3+1]=h>0?h:h<0?-3:-.3;pos[k*3+2]=T.z0+j*T.step;
    const hx=H[k+(i<nx-1?1:-1)],hz=H[k+(j<nz-1?nx:-nx)],sl=Math.hypot(hx-h,hz-h)/T.step,n=Math.sin(i*12.9898+j*78.233)*43758.5453%1;
    c.copy(scrub).lerp(dry,Math.min(1,Math.max(0,h/260)));c.lerp(rock,Math.min(1,Math.max(0,(sl-.45)/.6)));if(sl<.25&&h>40)c.lerp(dark,.35);   // 분화구 바닥은 짙은 덤불
    c.multiplyScalar(.62*(.9+Math.abs(n)*.18));col[k*3]=c.r;col[k*3+1]=c.g;col[k*3+2]=c.b}
  const idx=[];for(let j=0;j<nz-1;j++)for(let i=0;i<nx-1;i++){const a=j*nx+i,b=a+1,d=a+nx,e=d+1;if(Math.max(H[a],H[b],H[d],H[e])<=0)continue;idx.push(a,d,b,b,d,e)}   // 평지·바다 칸은 안 그린다(엔진 땅이 있음)
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('color',new THREE.BufferAttribute(col,3));g.setIndex(idx);g.computeVertexNormals();
  const M=new THREE.MeshLambertMaterial({vertexColors:true,fog:false});HZ.c={value:new THREE.Color(0xbfd8ea)};HZ.L={value:3500};
  M.onBeforeCompile=s=>{s.uniforms.uHaze=HZ.c;s.uniforms.uHazeL=HZ.L;   // 공기 원근(엔진 안개는 수백 m에서 끝나 언덕이 안 보이므로 따로)
    s.vertexShader='varying float vHz;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvHz=-mvPosition.z;');
    s.fragmentShader='uniform vec3 uHaze;uniform float uHazeL;varying float vHz;\n'+s.fragmentShader.replace('#include <fog_fragment>','gl_FragColor.rgb=mix(gl_FragColor.rgb,uHaze,clamp(1.0-exp(-vHz/uHazeL),0.0,0.6));\n#include <fog_fragment>')};
  const m=new THREE.Mesh(g,M);m.frustumCulled=false;m.receiveShadow=true;X.scene.add(m);CX.crater=m;
  X.camera.far=Math.max(X.camera.far,6000);X.camera.updateProjectionMatrix()}
CX.env=(k,h)=>{if(HZ.c)HZ.c.value.setHex(k.fog)};

// ---------- 모래사장과 파라솔 ----------
CX.beachAt=[];   // 시험용: 파라솔 자리
CX.init=X=>{craterBuild(X);const THREE=X.THREE,B=(window.CITY_MAP&&window.CITY_MAP.beach)||[];if(!B.length)return;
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
    for(let k=0;k<n&&pc<3600;k++){const x=x0+r()*(x1-x0),z=z0+r()*(z1-z0);if(!inP(P,x,z)||X.inBuilding(x,z,1.5)||X.roadD(x,z)>-2||r()>.36)continue;   // .36: 예전(398개)의 약 3배(2026-12-05 사용자 선택)
      const ci=Math.floor(r()*COL.length);if(cnt[ci]>=600)continue;
      d.position.set(x,1.1,z);d.rotation.set(0,0,0);d.scale.set(1,1,1);d.updateMatrix();poles.setMatrixAt(pc++,d.matrix);
      d.position.set(x,2.3,z);d.rotation.set(r()*.2-.1,r()*6,r()*.2-.1);d.updateMatrix();tops[ci].setMatrixAt(cnt[ci]++,d.matrix);CX.beachAt.push([x,z])}}
  poles.count=pc;X.scene.add(poles);tops.forEach((m,i)=>{m.count=cnt[i];if(cnt[i])X.scene.add(m)})
  // 구조대 망루(약 250m마다, 바다 쪽 = 차도에서 35m 넘게 먼 가장자리)와 서핑보드 거치대(약 120m마다, 길가 쪽 = 차도에서 30m 안)
  // 2026-12-05 승인 시안 docs/mockups/honolulu_beach_props.html. 글자 없음
  const L=c=>new THREE.MeshLambertMaterial({color:c}),yel=L(0xf2c230),blue=L(0x2a6fb0),dark=L(0x24313f),wood=L(0x7a5a3a);
  const legG=new THREE.CylinderGeometry(.07,.07,2.4,5),cabG=new THREE.BoxGeometry(2.2,1.5,2),roofG=new THREE.ConeGeometry(1.9,.9,4),winG=new THREE.BoxGeometry(1.4,.55,.06);
  const BOARD=[0xff7a1a,0xfbfaf6,0x0aa5b8,0xf2c230,0xe8467a,0x14945a],boardG=new THREE.SphereGeometry(1,10,6).scale(.27,1.05,.05),
    boards=new THREE.InstancedMesh(boardG,L(0xffffff),600),postG=new THREE.BoxGeometry(.12,1.4,.12),barG=new THREE.BoxGeometry(2.2,.12,.3),
    posts=new THREE.InstancedMesh(postG,wood,300),bars=new THREE.InstancedMesh(barG,wood,150);let bi=0,pi=0,ri=0;
  CX.towerAt=[];CX.rackAt=[];
  const inward=(P,x,z,nx,nz,k)=>{for(const sg of [1,-1]){const ix=x+nx*k*sg,iz=z+nz*k*sg;if(inP(P,ix,iz))return [ix,iz,nx*sg,nz*sg]}return null};
  for(const P of polys){let acc=0,lastT=-1e9,lastR=-1e9;
    for(let i=0;i<P.length;i++){const [ax,az]=P[i],[bx,bz]=P[(i+1)%P.length],len=Math.hypot(bx-ax,bz-az);if(len<.5)continue;const tx=(bx-ax)/len,tz=(bz-az)/len;
      for(let t=0;t<len;t+=10){const x=ax+tx*t,z=az+tz*t,s0=acc+t;if(Math.abs(x)>1950||Math.abs(z)>1980)continue;const rd=X.roadD(x,z),far=(A,k)=>A.every(([u,v])=>Math.hypot(u-x,v-z)>k);   // 게임 범위 안만, 다른 해변 것과도 간격
        if(rd<-35&&s0-lastT>250&&far(CX.towerAt,250)){const q=inward(P,x,z,-tz,tx,7);if(q&&!X.inBuilding(q[0],q[1],2)){lastT=s0;const [qx,qz,nx,nz]=q,o=new THREE.Group();
          for(const [u,v] of [[-.9,-.8],[.9,-.8],[-.9,.8],[.9,.8]]){const m=new THREE.Mesh(legG,yel);m.position.set(u,1.2,v);o.add(m)}
          const cab=new THREE.Mesh(cabG,yel);cab.position.y=3.1;o.add(cab);const rf=new THREE.Mesh(roofG,blue);rf.position.y=4.3;rf.rotation.y=Math.PI/4;o.add(rf);
          const w=new THREE.Mesh(winG,dark);w.position.set(0,3.25,1.01);o.add(w);
          o.position.set(qx,0,qz);o.rotation.y=Math.atan2(-nx,-nz);X.scene.add(o);CX.towerAt.push([qx,qz])}}   // 창은 바다 쪽(안쪽 반대)
        if(rd>-30&&rd<-3&&s0-lastR>120&&far(CX.rackAt,120)&&ri<150){const q=inward(P,x,z,-tz,tx,4);if(q&&!X.inBuilding(q[0],q[1],1.5)&&X.roadD(q[0],q[1])<-2.5){lastR=s0;const [qx,qz]=q,ry=Math.atan2(tz,tx);
          const c=Math.cos(ry),sn=Math.sin(ry),at=u=>[qx+c*u,qz-sn*u];
          for(const u of [-1.05,1.05]){const [px,pz]=at(u);d.position.set(px,.7,pz);d.rotation.set(0,ry,0);d.scale.set(1,1,1);d.updateMatrix();posts.setMatrixAt(pi++,d.matrix)}
          d.position.set(qx,1.3,qz);d.rotation.set(0,ry,0);d.updateMatrix();bars.setMatrixAt(ri++,d.matrix);
          const nb=4+Math.floor(r()*3);for(let k=0;k<nb&&bi<600;k++){const [px,pz]=at(-.8+1.6*k/(nb-1));d.position.set(px,1.1,pz);d.rotation.set(-.12,ry,0);d.updateMatrix();
            boards.setMatrixAt(bi,d.matrix);boards.setColorAt(bi++,new THREE.Color(BOARD[Math.floor(r()*BOARD.length)]))}
          CX.rackAt.push([qx,qz])}}}
      acc+=len}}
  boards.count=bi;posts.count=pi;bars.count=ri;if(bi)X.scene.add(boards,posts,bars)};
return CX})();
