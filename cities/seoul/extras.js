/* 서울 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 지하철 출구 기둥 29곳 (공원·미디어폴·출구 계단은 2026-12-04 사용자 요청으로 뺐다: 가볍게)
   - wallMat / afterLandmarks: 한국 거리(아파트 동 번호, 업무용 유리 고층과 옥상 이름 상자, 옥상 십자가)
   - building / lmWall / landmark: 명소 모양 4곳(city.js landmarks의 shape: kuk 국기원, wave 물결 탑, hive 구멍 벽, dark 검은 유리 고층)
   - 공원·광장·명소: 2026-12-03 승인 시안 docs/mockups/seoul_park_landmarks.html (A·B·C안 + 명소 4곳)
   - 지하철 출구 (2026-12-03 승인 시안 B안: 회색 낮은 벽으로 둘러싼 열린 계단 + 세운 표지판)
     자리와 번호는 OSM railway=subway_entrance(강남역 12곳, 신논현역 9곳, 역삼역 8곳). 게임 글자는 영어 */
window.CITY_X=(()=>{
const CX={};
// 역: 이름, 노선 번호, 노선 색 (강남·역삼 2호선 초록, 신논현 9호선 금색)
const ST={G:['GANGNAM','2','#00a84d'],S:['SINNONHYEON','9','#bdb092'],Y:['YEOKSAM','2','#00a84d'],
  // 2026-12-04 넓힌 곳(D안): 3호선 주황, 7호선 올리브, 9호선 금색. 자리는 OSM railway=subway_entrance
  N:['NONHYEON','7','#747f00'],SS:['SINSA','3','#ef7c1c'],H:['HAKDONG','7','#747f00'],A:['APGUJEONG','3','#ef7c1c'],O:['OKSU','3','#ef7c1c'],E:['EONJU','9','#bdb092']};
// [경도, 위도, 역, 출구 번호]
const EXITS=[[127.02702,37.49863,'G',10],[127.02741,37.49873,'G',11],[127.02863,37.49805,'G',1],[127.02811,37.49719,'G',2],[127.02690,37.49800,'G',9],[127.02854,37.49842,'G',12],[127.02772,37.49710,'G',7],[127.02707,37.49755,'G',8],
  [127.02848,37.49667,'G',3],[127.02805,37.49653,'G',6],[127.02907,37.49549,'G',4],[127.02862,37.49536,'G',5],
  [127.02463,37.50472,'S',3],[127.02417,37.50465,'S',2],[127.02400,37.50440,'S',1],[127.02489,37.50419,'S',5],[127.02502,37.50295,'S',7],[127.02522,37.50463,'S',4],[127.02398,37.50411,'S',9],[127.02445,37.50404,'S',8],[127.02541,37.50310,'S',6],
  [127.03717,37.50105,'Y',8],[127.03698,37.50111,'Y',7],[127.03660,37.50111,'Y',6],[127.03626,37.50081,'Y',5],[127.03736,37.50033,'Y',1],[127.03646,37.50033,'Y',2],[127.03516,37.50049,'Y',4],[127.03536,37.50012,'Y',3],
[127.02886,37.52758,'A',1],[127.02871,37.527,'A',2],[127.02886,37.52588,'A',3],[127.02825,37.52557,'A',4],[127.02794,37.52678,'A',5],[127.02769,37.527,'A',6],
[127.03304,37.51448,'H',1],[127.03289,37.51477,'H',10],[127.0324,37.51429,'H',2],[127.03102,37.51368,'H',3],[127.03076,37.51358,'H',4],[127.03046,37.5137,'H',5],[127.03032,37.51401,'H',6],[127.03047,37.5142,'H',7],[127.03078,37.51429,'H',8],[127.03219,37.51457,'H',9],
[127.02166,37.51104,'N',1],[127.02145,37.51129,'N',10],[127.02172,37.51071,'N',2],[127.02217,37.50985,'N',3],[127.0218,37.50962,'N',4],[127.02128,37.51057,'N',5],[127.02108,37.51086,'N',6],[127.02101,37.51115,'N',7],[127.02084,37.51159,'N',8],[127.02128,37.51165,'N',9],
[127.01744,37.54209,'O',1],[127.01751,37.54171,'O',2],[127.01759,37.54121,'O',3],[127.01742,37.54146,'O',4],[127.0172,37.54151,'O',5],[127.01697,37.54179,'O',6],[127.01705,37.54242,'O',7],
[127.02099,37.51636,'SS',1],[127.0201,37.51612,'SS',2],[127.01987,37.51578,'SS',3],[127.01936,37.51568,'SS',4],[127.01914,37.51649,'SS',5],[127.01971,37.51662,'SS',6],[127.0199,37.51656,'SS',7],[127.0207,37.51679,'SS',8],
[127.03293,37.50714,'E',1],[127.03358,37.50763,'E',2],[127.03378,37.50789,'E',3],[127.03423,37.5075,'E',4],[127.03431,37.50733,'E',5],[127.03437,37.50661,'E',6],[127.03394,37.5069,'E',7],[127.03342,37.50706,'E',8]];
CX.exits=[];   // 시험·미션용: 만든 출구 자리 {x,z,name}

CX.solids=[];  // 걸을 때 막히는 둥근 기둥 [x,z,반지름] (엔진 걷기 충돌. 차는 원래 차도 밖으로 못 나감)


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
CX.tick=(dt,T)=>{if(BLINK)BLINK.visible=(performance.now()%1600)<800};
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
  const pole=L(0x3c4250,0x0c0e12),poleG=new THREE.CylinderGeometry(.06,.07,2.7,8),boxG=new THREE.BoxGeometry(1.7,.6,.1);
  // 표지판 그림 한 장: 출구마다 256×96 칸 (노선 동그라미, 역 이름, 노란 EXIT 번호)
  const N=EXITS.length,cols=4,rows=Math.ceil(N/cols),cellH=96,CH=rows*cellH>1024?2048:1024,[c,x]=X.cnv(1024,CH);   // 출구 40개 넘으면 세로 2048
  EXITS.forEach(([,,s,n],i)=>{const [nm,ln,col]=ST[s],ox=(i%cols)*256,oy=Math.floor(i/cols)*cellH;
    x.fillStyle='#24313f';x.fillRect(ox,oy,256,cellH);x.fillStyle=col;x.beginPath();x.arc(ox+48,oy+48,32,0,7);x.fill();
    x.fillStyle='#fff';x.font='900 40px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(ln,ox+48,oy+50);
    x.textAlign='left';x.font='bold 22px Arial,sans-serif';x.fillText(nm,ox+92,oy+30,156);x.fillStyle='#ffd23f';x.font='900 32px Arial,sans-serif';x.fillText('EXIT '+n,ox+92,oy+66,156)});
  const tex=new THREE.CanvasTexture(c);tex.anisotropy=X.aniso;const signM=new THREE.MeshBasicMaterial({map:tex});
  const signG=i=>{const g=new THREE.PlaneGeometry(1.62,.56),uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)*cellH/CH,v0=v1-cellH/CH;
    for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/cols,v0+uv.getY(k)*(v1-v0));return g};
  const ok=(px,pz)=>X.roadD(px,pz)<-1.4&&!X.inBuilding(px,pz,1.6),POLES=[],SIGNS=[];
  EXITS.forEach(([lon,lat,s,n],i)=>{let [ex,ez]=X.LL(lon,lat),found=ok(ex,ez);
    for(let r=1.5;r<=9&&!found;r+=1.5)for(let a=0;a<12&&!found;a++){const qx=ex+Math.cos(a/12*6.283)*r,qz=ez+Math.sin(a/12*6.283)*r;if(ok(qx,qz)){ex=qx;ez=qz;found=true}}
    if(!found)return;
    // 가장 가까운 차도 쪽(nx,nz)을 찾고, 계단은 차도와 나란히 놓는다
    let best=1e9,nx=0,nz=1;for(let a=0;a<16;a++){const dx=Math.cos(a/16*6.283),dz=Math.sin(a/16*6.283);for(let r=1;r<=14;r++){if(X.roadD(ex+dx*r,ez+dz*r)>0){if(r<best){best=r;nx=dx;nz=dz}break}}}
    // 2026-12-04 사용자 요청: 계단·벽은 빼고 출구 기둥(표지판)만. 모든 출구를 기둥 덩어리 하나·표지판 덩어리 하나로 합쳐 그리는 횟수를 줄인다
    const g=new THREE.Group();g.position.set(ex,0,ez);g.rotation.y=Math.atan2(nx,nz)+Math.PI/2;   // 그룹의 z축이 차도와 나란히(표지판이 차도 쪽을 본다)
    const add=(geo,arr,px,py,pz,ry)=>{const o=new THREE.Object3D();o.position.set(px,py,pz);if(ry)o.rotation.y=ry;g.add(o);g.updateMatrixWorld(true);arr.push(geo.clone().applyMatrix4(o.matrixWorld))};
    add(poleG,POLES,0,1.35,0);add(boxG,POLES,0,2.55,0);add(signG(i),SIGNS,0,2.55,.06);add(signG(i),SIGNS,0,2.55,-.06,Math.PI);CX.solids.push([ex,ez,.25]);
    CX.exits.push({x:ex,z:ez,name:ST[s][0]+' Exit '+n})});
  for(const [list,m] of [[POLES,pole],[SIGNS,signM]])if(list.length)X.scene.add(new THREE.Mesh(merge(THREE,list),m));
  // 한강 다리(2026-12-04 시안 ② 승인): 양쪽 낮은 콘크리트 난간 + 가운데 분리대(두 방향 차도 사이 틈이 있을 때). 자리는 map.js bridges(build_osm_map.py)
  // [tx,tz, c0,c1(난간 가로 위치), cm(분리대, 없으면 null), s0,s1(세로 범위)], 단위 0.1m. 가로 방향 n=(-tz,tx). 차는 원래 차도 밖으로 못 나가므로 보이기만 한다
  const BR=(window.CITY_MAP||{}).bridges||[],RAIL=[];
  for(const [tx,tz,c0,c1,cm,s0,s1] of BR){const nx=-tz,nz=tx,L=(s1-s0)/10,sm=(s0+s1)/20,ry=Math.atan2(-tz,tx);
    const bar=(c,w,h)=>{const g=new THREE.BoxGeometry(L,h,w),o=new THREE.Object3D();o.position.set(nx*c/10+tx*sm,h/2,nz*c/10+tz*sm);o.rotation.y=ry;o.updateMatrix();RAIL.push(g.applyMatrix4(o.matrix))};
    bar(c0,.35,1.0);bar(c1,.35,1.0);if(cm!=null)bar(cm,.6,.8)}
  if(RAIL.length)X.scene.add(new THREE.Mesh(merge(THREE,RAIL),L(0x8a8f99,0x1a1c22)));
  // 길 위 초록 방향 표지판(2026-12-04 시안 seoul_direction_signs.html ① 한글+영어 승인): 큰 교차로 6곳 앞 약 90m. 그림 한 장 1024×512(판 12개, 256×170 칸)
  // [서 있는 곳 경위도, 향하는 교차로 경위도, 왼쪽 판, 오른쪽 판], 판 = [화살표(u 곧장·l 왼쪽·r 오른쪽), 한글, 영어, 한글2, 영어2]
  const GAN=[
    [[127.02781,37.49728],[127.02768,37.49805],['u','신사','Sinsa','한남대교','Hannam Br.'],['r','역삼','Yeoksam','테헤란로','Teheran-ro']],
    [[127.01963,37.51537],[127.01963,37.51615],['u','한남대교','Hannam Br.','한남','Hannam'],['r','압구정','Apgujeong','도산대로','Dosan-daero']],
    [[127.02854,37.52630],[127.02853,37.52719],['u','동호대교','Dongho Br.','옥수','Oksu'],['r','청담','Cheongdam','압구정로','Apgujeong-ro']],
    [[127.00961,37.53095],[127.00996,37.53021],['l','옥수','Oksu','동호대교','Dongho Br.'],['u','한남대교','Hannam Br.','강남','Gangnam']],
    [[127.01764,37.54144],[127.01780,37.54069],['u','동호대교','Dongho Br.','압구정','Apgujeong'],['r','한남대교','Hannam Br.','서빙고로','Seobinggo-ro']],
    [[127.03600,37.50063],[127.03691,37.50090],['l','논현','Nonhyeon','압구정','Apgujeong'],['u','선릉','Seolleung','삼성','Samseong']]];
  const [gc,gx]=X.cnv(1024,512),PW=5.4,PH=3.6,GS=[],GB=[],GP=[];
  GAN.forEach((G,gi)=>[G[2],G[3]].forEach((p,k)=>{const i=gi*2+k,ox=(i%4)*256,oy=Math.floor(i/4)*170,[ar,k1,e1,k2,e2]=p;
    gx.fillStyle='#e8f5ec';gx.fillRect(ox,oy,256,170);gx.fillStyle='#0e7a44';gx.fillRect(ox+4,oy+4,248,162);
    const tx=ar==='l'?ox+150:ar==='r'?ox+106:ox+106,ax=ar==='l'?ox+34:ox+222;gx.fillStyle='#fff';gx.textAlign='center';gx.textBaseline='middle';
    gx.font='800 34px '+KF;gx.fillText(k1,tx,oy+32,180);gx.font='bold 19px Arial,sans-serif';gx.fillText(e1,tx,oy+62,180);
    gx.font='800 28px '+KF;gx.fillText(k2,tx,oy+100,180);gx.font='bold 19px Arial,sans-serif';gx.fillText(e2,tx,oy+130,180);
    gx.save();gx.translate(ax,oy+85);gx.rotate(ar==='l'?-Math.PI/2:ar==='r'?Math.PI/2:0);gx.beginPath();gx.moveTo(0,-28);gx.lineTo(-18,-6);gx.lineTo(-7,-6);gx.lineTo(-7,28);gx.lineTo(7,28);gx.lineTo(7,-6);gx.lineTo(18,-6);gx.closePath();gx.fill();gx.restore()}));
  const gtex=new THREE.CanvasTexture(gc);gtex.anisotropy=X.aniso;
  const panelG=i=>{const g=new THREE.PlaneGeometry(PW,PH),uv=g.attributes.uv,u0=(i%4)/4,v1=1-Math.floor(i/4)*170/512,v0=v1-170/512;
    for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/4,v0+uv.getY(k)*(v1-v0));return g};
  window.__gantries=[];
  GAN.forEach((G,gi)=>{const [ax,az]=X.LL(...G[0]),[bx,bz]=X.LL(...G[1]);let dx=bx-ax,dz=bz-az;const dl=Math.hypot(dx,dz);dx/=dl;dz/=dl;
    const rx=-dz,rz=dx,ry=Math.atan2(-dx,-dz);   // 판 앞면이 다가오는 차를 본다. rx,rz = 달리는 쪽에서 오른쪽
    const edge=sg=>{let last=0,off=0;for(let r=.5;r<=45;r+=.5){if(X.roadD(ax+rx*r*sg,az+rz*r*sg)>0){last=r;off=0}else if((off+=.5)>7)break}return last};   // 가운데 분리대(7m 안)는 건너서 반대 차도까지
    const R=edge(1),Lf=-edge(-1),cm=(R+Lf)/2,cp=R-Lf>18?(cm+R)/2:cm;   // 넓은 길은 오른쪽(가는 방향) 차도 위에 판 두 개
    const put=(geo,arr,c,y,back,rot)=>{const o=new THREE.Object3D();o.position.set(ax+rx*c+dx*back,y,az+rz*c+dz*back);o.rotation.y=ry+(rot||0);o.updateMatrix();arr.push(geo.applyMatrix4(o.matrix))};
    for(const c of [Lf-1.2,R+1.2]){put(new THREE.CylinderGeometry(.22,.26,9.2,10),GP,c,4.6,.25);CX.solids.push([ax+rx*c,az+rz*c,.3])}
    const span=R-Lf+2.4;put(new THREE.BoxGeometry(span,.3,.3),GP,cm,8.9,.25);put(new THREE.BoxGeometry(span,.3,.3),GP,cm,6.0,.25);
    [-1,1].forEach((s,k)=>{const c=cp+s*(PW/2+.2);put(panelG(gi*2+k),GS,c,7.45,0);put(new THREE.PlaneGeometry(PW,PH),GB,c,7.45,.02,Math.PI)});
    window.__gantries.push({x:ax,z:az,w:+(R-Lf).toFixed(1)})});
  for(const [list,m] of [[GS,new THREE.MeshBasicMaterial({map:gtex})],[GB,L(0x5b616b,0x101216)],[GP,L(0x8b9099,0x15171c)]])if(list.length)X.scene.add(new THREE.Mesh(merge(THREE,list),m));
  // 강남대로 중앙 버스정류장(2026-12-05 시안 seoul_bus_stop.html A안 승인, 버스·정류장 이름판 빼고): 역 사거리에서 70m 넘게 떨어진 길 가운데에 섬(3.5×40m) + 유리 지붕·파란 띠 + 앞 끝 파란 기둥 + 기다리는 사람
  // 자리 찾기: 역 좌표에서 강남대로를 따라 40m부터 8m씩 앞뒤로 옮겨 가며, 섬 앞뒤 14m까지 길 폭이 고르고(옆길·횡단보도 없음) 방향 표지판과 겹치지 않는 첫 자리. 차가 부딪히는 상자는 CX.carBoxes [x,z,반길이,반폭,각도]
  CX.carBoxes=[];window.__busStops=[];
  const CLR=[0xd8d2c8,0x2a2a32,0xb02a3a,0x24418f,0x1f6b4a,0xd08a1f,0x7a2a8a,0xe85fb5,0x8fd3ff,0xf4f1ea],PNT=[0x23283a,0x2c3a5a,0x1a1a20,0x5a4a3a,0x6a6a70],SKN=[0xf1c9a8,0xd9a07a,0xa8704a,0xe8b896];   // 엔진 행인 색(CLOTH·PANTS·SKIN)에서
  {const CM=window.CITY_MAP,NN=CM.nodes,nd=i=>[NN[2*i]/10,NN[2*i+1]/10],GS2=[];
   CM.edges.forEach(e=>{if(!e[6]||CM.names[e[4]]!=='Gangnam-daero')return;const p=[nd(e[0])];for(let i=7;i<e.length;i+=2)p.push([e[i]/10,e[i+1]/10]);p.push(nd(e[1]));for(let i=0;i<p.length-1;i++)GS2.push([p[i],p[i+1]])});
   const tanAt=(x,z)=>{let b=1e9,t=[0,-1];for(const [a,c] of GS2){const dx=c[0]-a[0],dz=c[1]-a[1],L=dx*dx+dz*dz||1,u=Math.max(0,Math.min(1,((x-a[0])*dx+(z-a[1])*dz)/L)),d=Math.hypot(a[0]+dx*u-x,a[1]+dz*u-z);if(d<b){b=d;const l=Math.sqrt(L);t=dz>0?[-dx/l,-dz/l]:[dx/l,dz/l]}}return t};   // 북쪽(-z)을 향하게
   const across=(x,z,rx,rz)=>{const ext=sg=>{let last=0,off=0;for(let r=.5;r<=45;r+=.5){if(X.roadD(x+rx*r*sg,z+rz*r*sg)>0){last=r;off=0}else if((off+=.5)>14)break}return last};const R=ext(1),Lf=ext(-1);return [R,Lf]};
   const DEG={};CM.edges.forEach(e=>{DEG[e[0]]=(DEG[e[0]]||0)+1;DEG[e[1]]=(DEG[e[1]]||0)+1});const JN=Object.keys(DEG).filter(k=>DEG[k]>=3).map(k=>nd(+k));   // 갈림길(횡단보도가 생기는 곳)
   const STOPS=[[127.02768,37.49805],[127.02460,37.50450],[127.02143,37.51108],[127.01963,37.51615]],IL=40,IW=3.5;
   const SLAB=[],CURB=[],MET=[],GLASS=[],BLUE=[],PPL=[];
   const put=(geo,arr,cx,cz,ry,lx,y,lz)=>{const o=new THREE.Object3D();o.position.set(cx+Math.cos(ry)*lx+Math.sin(ry)*lz,y,cz-Math.sin(ry)*lx+Math.cos(ry)*lz);o.rotation.y=ry;o.updateMatrix();arr.push(geo.applyMatrix4(o.matrix))};
   for(const [lon,lat] of STOPS){const [sx,sz]=X.LL(lon,lat);let spot=null;
    const GXZ=GAN.map(G=>X.LL(...G[0]));for(let j=0;j<44;j++){const off=(j%2?-1:1)*(40+Math.floor(j/2)*8);const [tx,tz]=tanAt(sx,sz);let cx=sx+tx*off,cz=sz+tz*off;const [dx,dz]=tanAt(cx,cz),rx=-dz,rz=dx;
     let [R,Lf]=across(cx,cz,rx,rz);if(!R&&!Lf)continue;const sh=(R-Lf)/2;cx+=rx*sh;cz+=rz*sh;   // 길 폭 가운데로
     let ok=!GXZ.some(([gx,gz])=>Math.hypot(gx-cx,gz-cz)<IL/2+8)&&!JN.some(([jx,jz])=>{const u=(jx-cx)*dx+(jz-cz)*dz,v=(jx-cx)*rx+(jz-cz)*rz;return Math.abs(u)<IL/2+12&&Math.abs(v)<32});for(let s=-IL/2-14;s<=IL/2+14&&ok;s+=2){const [a,b]=across(cx+dx*s,cz+dz*s,rx,rz);const w=a+b;if(w>60||w<14||Math.abs(a-b)>4)ok=false}   // 앞뒤 14m(횡단보도·옆길)까지 길 폭이 고른 곳만
     if(ok){spot=[cx,cz,dx,dz];break}}
    if(!spot)continue;const [cx,cz,dx,dz]=spot,ry=Math.atan2(dx,dz);   // 로컬 z = 길 방향, x = 가로
    put(new THREE.BoxGeometry(IW,.2,IL),SLAB,cx,cz,ry,0,.1,0);
    for(const s of [-1,1])put(new THREE.BoxGeometry(IW+.02,.22,.35),CURB,cx,cz,ry,0,.11,s*(IL/2-.17));   // 양 끝 노란 연석
    for(let z=-IL/2+5;z<=IL/2-5;z+=7.5)for(const x of [-.9,.9])put(new THREE.CylinderGeometry(.06,.06,2.9,6),MET,cx,cz,ry,x,1.65,z);
    put(new THREE.BoxGeometry(3.8,.06,IL-4),GLASS,cx,cz,ry,0,3.12,0);for(let z=-IL/2+2;z<=IL/2-2;z+=3)put(new THREE.BoxGeometry(3.8,.08,.08),MET,cx,cz,ry,0,3.07,z);   // 지붕 살(3m마다)
    for(const s of [-1,1]){put(new THREE.BoxGeometry(.08,.3,IL-4),BLUE,cx,cz,ry,s*1.9,2.98,0);put(new THREE.BoxGeometry(3.8,.3,.08),BLUE,cx,cz,ry,0,2.98,s*(IL/2-2))}
    for(const s of [-1,1]){put(new THREE.CylinderGeometry(.05,.05,2.2,6),MET,cx,cz,ry,-1.2,1.3,s*(IL/2-.8));put(new THREE.BoxGeometry(.5,.6,.04),BLUE,cx,cz,ry,-1.2,2.15,s*(IL/2-.8))}   // 앞뒤 끝 파란 정류장 기둥
    for(let k=0;k<6;k++){const r=rr(),lx=(k%2?.55:-.55)+(r-.5)*.3,lz=-IL/2+6+k*5.2+r*2,face=ry+(k%2?-1:1)*Math.PI/2+(r-.5)*.8;   // 기다리는 사람: 엔진 행인과 같은 모양·비율(상자 몸통·공 머리·다리·팔), 서 있는 자세, 차도 쪽을 봄
     const cl=CLR[(k*5+Math.floor(r*7))%CLR.length],pa=PNT[(k+Math.floor(r*3))%PNT.length],sk=SKN[(k*3+Math.floor(r*5))%SKN.length],[px,pz]=[cx+Math.cos(ry)*lx+Math.sin(ry)*lz,cz-Math.sin(ry)*lx+Math.cos(ry)*lz];
     const part=(g,col,x,y)=>{const o=new THREE.Object3D();o.position.set(px+Math.cos(face)*x,.2+y,pz-Math.sin(face)*x);o.rotation.y=face;o.updateMatrix();g.applyMatrix4(o.matrix);const n=g.index?g.toNonIndexed():g,c=new THREE.Color(col),A=new Float32Array(n.attributes.position.count*3);for(let i=0;i<A.length;i+=3){A[i]=c.r;A[i+1]=c.g;A[i+2]=c.b}n.setAttribute('color',new THREE.BufferAttribute(A,3));PPL.push(n)};
     part(new THREE.BoxGeometry(.15,.84,.17),pa,-.1,.42);part(new THREE.BoxGeometry(.15,.84,.17),pa,.1,.42);part(new THREE.BoxGeometry(.44,.62,.26),cl,0,1.15);
     part(new THREE.BoxGeometry(.11,.6,.11),cl,-.28,1.16);part(new THREE.BoxGeometry(.11,.6,.11),cl,.28,1.16);part(new THREE.SphereGeometry(.13,10,8),sk,0,1.6)}
    CX.carBoxes.push([+cx.toFixed(2),+cz.toFixed(2),IL/2,IW/2,+ry.toFixed(4)]);window.__busStops.push({x:+cx.toFixed(1),z:+cz.toFixed(1)})}
   const LM=(c,e,o)=>Object.assign(L(c,e),o||{});
   for(const [list,m] of [[SLAB,L(0x8d8f98,0x16171b)],[CURB,L(0xe2c84a,0x2a2410)],[MET,L(0xc9ced8,0x202228)],[GLASS,LM(0x8ccaf0,0x2c5578,{transparent:true,opacity:.72,depthWrite:false})],[BLUE,L(0x1f6fe0,0x0c2a66)]])
    if(list.length)X.scene.add(new THREE.Mesh(merge(THREE,list),m));
   if(PPL.length){const g=merge(THREE,PPL),C=[];for(const p of PPL)C.push(...p.attributes.color.array);g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));X.scene.add(new THREE.Mesh(g,new THREE.MeshLambertMaterial({vertexColors:true,emissive:0x15151a})))}}
  function rr(){return (rr.s=(rr.s||7)*16807%2147483647)/2147483647}
  window.__exits=CX.exits;window.__scene=X.scene;CX.cam=()=>X.camera};   // 시험용(출구 스크린샷, CX.cam은 perf.js·weight.js가 쓴다)
// 같은 재질 조각들을 덩어리 하나로 (위치·법선·uv만)
const merge=(THREE,list)=>{const P=[],N=[],U=[];for(let g of list){if(g.index)g=g.toNonIndexed();P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);U.push(...g.attributes.uv.array)}
  const m=new THREE.BufferGeometry();m.setAttribute('position',new THREE.Float32BufferAttribute(P,3));m.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));m.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));m.computeBoundingSphere();return m};
// ---------- 강남대로 명소 3곳(2026-12-08 사용자 승인 시안 docs/mockups/seoul_gangnam4.html ①②③ A안) ----------
// 건물 자리: map.js bcode 4 서초사옥 유리 탑, 5 붉은 벽돌 탑, 6 벽돌 탑 사이 유리(tools/seoul/add_lm_blds.py가 넣음)
let GM=null;
const gMats=X=>{if(GM)return GM;const THREE=X.THREE,tex=(w,h,draw,rx,ry)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry);t.anisotropy=X.aniso;return t};
  // 서초사옥 벽: 짙은 파란 유리, 4m마다 흰 세로 핀, 층(4m)마다 옅은 가로 줄. 그림 한 장 = 8m×8m
  const sam=tex(128,128,(x,w,h)=>{const g=x.createLinearGradient(0,0,w,0);g.addColorStop(0,'#2c5a82');g.addColorStop(.5,'#4f86b2');g.addColorStop(1,'#2c5a82');x.fillStyle=g;x.fillRect(0,0,w,h);
    x.fillStyle='rgba(190,215,235,.35)';x.fillRect(0,62,w,4);x.fillRect(0,126,w,2);x.fillStyle='#dfeaf3';x.fillRect(0,0,5,h);x.fillRect(64,0,5,h)},1/8,1/8);
  const samE=tex(128,128,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);x.fillStyle='#bcd8f0';x.fillRect(8,8,52,46);x.fillStyle='#3a5a78';x.fillRect(72,72,52,46);x.fillStyle='#5a7c9a';x.fillRect(0,0,5,h);x.fillRect(64,0,5,h)},1/8,1/8);
  // 붉은 벽돌: 그림 한 장 = 4m×4m, 가운데 좁은 창 한 줄
  const brick=tex(128,128,(x,w,h)=>{x.fillStyle='#8c3a2c';x.fillRect(0,0,w,h);x.fillStyle='#6e2a20';for(let r=0;r<16;r++){x.fillRect(0,r*8,w,1.4);for(let c=0;c<8;c++)x.fillRect(c*16+(r%2?8:0),r*8,1.4,8)}
    x.fillStyle='rgba(255,255,255,.05)';for(let i=0;i<40;i++)x.fillRect((i*37)%w,(i*53)%h,16,7);x.fillStyle='#2a2430';x.fillRect(56,10,16,44);x.fillRect(56,74,16,44)},1/4,1/4);
  const brickE=tex(128,128,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);x.fillStyle='#ffd9a0';x.fillRect(58,12,12,40);x.fillStyle='#6a5030';x.fillRect(58,76,12,40)},1/4,1/4);
  // 어반하이브 안쪽 유리: 3m 칸 4×4 = 12m 그림, 몇 칸만 노란 불
  const hw=tex(128,128,(x,w,h)=>{x.fillStyle='#2b2f3a';x.fillRect(0,0,w,h);x.fillStyle='#3a4250';for(let i=0;i<4;i++)x.fillRect(0,i*32,w,3)},1/12,1/12);
  const hwE=tex(128,128,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);for(let i=0;i<16;i++)if((i*7)%5<2){x.fillStyle='#ffd88a';x.fillRect((i%4)*32+6,Math.floor(i/4)*32+8,20,20)}},1/12,1/12);
  // 강남역 검은 유리 탑(STEP TOWER, 시안 seoul_step_tower.html 1번): 검은 유리에 2.5m마다 가는 흰 세로줄. 그림 한 장 = 10m×8m
  const blk=tex(128,128,(x,w,h)=>{x.fillStyle='#141a26';x.fillRect(0,0,w,h);x.fillStyle='rgba(90,120,150,.35)';x.fillRect(0,62,w,2);x.fillRect(0,126,w,2);x.fillStyle='#dfe9f3';for(let i=0;i<4;i++)x.fillRect(i*32,0,2.5,h)},1/10,1/8);
  const blkE=tex(128,128,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);x.fillStyle='#5a6878';for(let i=0;i<4;i++)x.fillRect(i*32,0,2.5,h);x.fillStyle='#8a7450';x.fillRect(40,10,20,40);x.fillStyle='#3a3020';x.fillRect(72,74,20,40)},1/10,1/8);
  const L=(o)=>new THREE.MeshLambertMaterial(o);
  return GM={sam:L({map:sam,emissiveMap:samE,emissive:0xffffff,emissiveIntensity:.35}),lobby:L({color:0xd6e8f4,emissive:0x8aa8c0}),line:new THREE.MeshBasicMaterial({color:0xf2f8ff}),
    brick:L({map:brick,emissiveMap:brickE,emissive:0xffffff,emissiveIntensity:.4}),cap:L({color:0x6a6a74,emissive:0x16161a}),kglass:L({color:0x8fc0e0,emissive:0x2a4a66}),
    gold:new THREE.MeshBasicMaterial({color:0xffd88a}),glow:new THREE.MeshBasicMaterial({color:0xffe2a8}),
    monaco:L({color:0xece8e0,emissive:0x2a2824}),warm:L({color:0x6a5a48,emissive:0xb08850}),tree:L({color:0x2f8f4e,emissive:0x0c2414}),
    black:L({map:blk,emissiveMap:blkE,emissive:0xffffff,emissiveIntensity:.7}),
    hshell:L({color:0xefece6,emissive:0x2c2a28}),hcore:L({color:0x2b2f3a,map:hw,emissiveMap:hwE,emissive:0xffffff,emissiveIntensity:.6})}};
const lmBuild=(b,X)=>{const THREE=X.THREE,M=gMats(X),f=footAxis(b.pts),P=b.pts,ca=Math.cos(f.ang),sa=Math.sin(f.ang);
  const add=(g,m,y)=>{const o=new THREE.Mesh(g,m);o.position.set(f.x,y||0,f.z);X.CUR.add(o);return o};
  const beam=(a,c,t,m)=>{const v=new THREE.Vector3(c[0]-a[0],c[1]-a[1],c[2]-a[2]),o=new THREE.Mesh(new THREE.BoxGeometry(t,t,v.length()+t),m);o.position.set((a[0]+c[0])/2,(a[1]+c[1])/2,(a[2]+c[2])/2);o.lookAt(c[0],c[1],c[2]);X.CUR.add(o)};
  if(b.code===4){   // 서초사옥: 밝은 1층 로비 + 파란 유리 몸통, 꼭대기는 긴 쪽으로 비스듬히 잘리고 그 테두리에 흰 빛 선
    const lob=6,top=Math.min(26,b.h*.13),H=b.h-lob,g=extrude(THREE,P,f.x,f.z,H),pa=g.attributes.position;let u0=1e9,u1=-1e9;
    for(const p of P){const u=(p[0]-f.x)*ca+(p[1]-f.z)*sa;u0=Math.min(u0,u);u1=Math.max(u1,u)}
    const yAt=(x,z)=>H-top+top*(((x*ca+z*sa)-u0)/(u1-u0));   // 몸통 기준(가운데 원점) 높이
    for(let i=0;i<pa.count;i++)if(pa.getY(i)>H-.01)pa.setY(i,yAt(pa.getX(i),pa.getZ(i)));g.computeVertexNormals();
    add(g,M.sam,lob);add(extrude(THREE,P,f.x,f.z,lob),M.lobby,0);
    for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];beam([a[0],lob+yAt(a[0]-f.x,a[1]-f.z)+.3,a[1]],[c[0],lob+yAt(c[0]-f.x,c[1]-f.z)+.3,c[1]],.7,M.line)}
    return true}
  if(b.code===5){   // 붉은 벽돌 탑 + 회색 지붕 띠 + 긴 두 면 가운데 세로 빛 띠
    add(extrude(THREE,P,f.x,f.z,b.h-3),M.brick,0);const cp=add(extrude(THREE,P,f.x,f.z,3),M.cap,b.h-3);cp.scale.set(1.02,1,1.02);
    const px=-sa,pz=ca;for(const s of [1,-1]){const cx=f.x+px*s*(f.d/2+.3),cz=f.z+pz*s*(f.d/2+.3);if(!X.inBuilding(f.x+px*s*(f.d/2-1.5),f.z+pz*s*(f.d/2-1.5),0))continue;
      const o=new THREE.Mesh(new THREE.BoxGeometry(1.6,b.h-16,.5),M.glow);o.position.set(cx,8+(b.h-16)/2,cz);o.rotation.y=-f.ang;X.CUR.add(o)}
    return true}
  if(b.code===7){   // 정원 구멍 탑(부띠크모나코 자리, 시안 seoul_gangnam4 ④ A안): 흰 겉벽(깊이 5m)에 여러 층 높이 네모 구멍을 뚫고 구멍 바닥에 나무, 안쪽은 따뜻한 빛 유리
    const w=f.w,d=f.d,h=b.h,D=5,FH=4,nv=Math.floor(h/FH),SH=[],CO=[],TR=[],o=new THREE.Object3D();o.position.set(f.x,0,f.z);o.rotation.y=-f.ang;o.updateMatrix();
    let sd=b.pts.length*977+Math.round(h);const rnd=()=>(sd=sd*16807%2147483647)/2147483647;
    const box=(arr,sx,sy,sz,x,y,z)=>arr.push(new THREE.BoxGeometry(sx,sy,sz).translate(x,y,z).applyMatrix4(o.matrix));
    box(CO,w-2*D+.4,h-.5,d-2*D+.4,0,h/2,0);
    const faces=[[w,0,(d-D)/2,1],[w,0,-(d-D)/2,1],[d-2*D,(w-D)/2,0,0],[d-2*D,-(w-D)/2,0,0]];   // [길이, 가운데 x, 가운데 z, 긴 쪽(x 방향)인지]
    for(const [len,cx,cz,alongX] of faces){const nc=Math.max(2,Math.round(len/8)),cw=len/nc,hole=[...Array(nv)].map(()=>Array(nc).fill(false)),voids=[];
      for(let k=0;k<(nc>3?3:2);k++){const c0=Math.floor(rnd()*(nc-1)),cn=nc>3&&rnd()<.6?2:1,f0=3+Math.floor(rnd()*(nv-10)),fn=3+Math.floor(rnd()*3);voids.push([c0,cn,f0]);
        for(let fy=f0;fy<Math.min(nv-2,f0+fn);fy++)for(let c=c0;c<c0+cn;c++)hole[fy][c]=true}
      for(let fy=0;fy<nv;fy++){let c=0;while(c<nc){if(hole[fy][c]){c++;continue}let e=c;while(e<nc&&!hole[fy][e])e++;const L=(e-c)*cw,m=-len/2+(c+e)/2*cw,top=fy===nv-1?h-fy*FH:FH;
          if(alongX)box(SH,L,top,D,cx+m,fy*FH+top/2,cz);else box(SH,D,top,L,cx,fy*FH+top/2,cz+m);c=e}}
      for(const [c0,cn,f0] of voids){const m=-len/2+(c0+cn/2)*cw;for(const s of cn>1?[-.25,.25]:[0]){const r=1.3+rnd()*.5,a=m+s*cw*cn;
        const g=new THREE.SphereGeometry(r,8,6).translate(alongX?cx+a:cx,f0*FH+r*.9,alongX?cz:cz+a);TR.push(g.applyMatrix4(o.matrix))}}}
    X.CUR.add(new THREE.Mesh(merge(THREE,SH),M.monaco));X.CUR.add(new THREE.Mesh(merge(THREE,CO),M.warm));X.CUR.add(new THREE.Mesh(merge(THREE,TR),M.tree));return true}
  // 6: 두 탑 사이 유리 + 꼭대기 금빛 띠
  add(extrude(THREE,P,f.x,f.z,b.h-2),M.kglass,0);add(extrude(THREE,P,f.x,f.z,2),M.gold,b.h-2);
  for(let y=8;y<b.h-4;y+=8){const o=add(extrude(THREE,P,f.x,f.z,.35),M.cap,y);o.scale.set(1.01,1,1.01)}
  return true};
// 어반하이브(시안 seoul_hive2.html A안): 안쪽 어두운 유리 몸통 + 0.8m 밖에 두께 0.6m 흰 겉벽, 동그란 구멍을 실제로 뚫음. 모서리는 둥근 기둥, 꼭대기 흰 테
const hiveBuild=(b,X)=>{const THREE=X.THREE,M=gMats(X),P=b.pts,n=P.length,h=b.h,f=footAxis(P),SH=[];let A=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n];A+=a[0]*c[1]-c[0]*a[1]}const sg=A>0?1:-1;
  const m=new THREE.Mesh(extrude(THREE,P,f.x,f.z,h),M.hcore);m.position.set(f.x,0,f.z);X.CUR.add(m);const G=.8,S=2.8,R=1.05;
  const sq=new THREE.Shape([new THREE.Vector2(-S/2,-S/2),new THREE.Vector2(S/2,-S/2),new THREE.Vector2(S/2,S/2),new THREE.Vector2(-S/2,S/2)]),hp=new THREE.Path();hp.absarc(0,0,R,0,Math.PI*2,true);sq.holes.push(hp);
  const TILE=new THREE.ExtrudeGeometry(sq,{depth:.6,bevelEnabled:false,curveSegments:8}).toNonIndexed();
  for(let i=0;i<n;i++){let a=P[i],c=P[(i+1)%n];if(sg>0)[a,c]=[c,a];const dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<4)continue;const ux=dx/L,uz=dz/L,nx=-uz,nz=ux;
    const nc=Math.floor((L-1)/S),nr=Math.floor((h-3)/S),x0=(L-(nc-1)*S)/2,y0=2.2,mt=new THREE.Matrix4().makeBasis(new THREE.Vector3(ux,0,uz),new THREE.Vector3(0,1,0),new THREE.Vector3(nx,0,nz));
    mt.setPosition(a[0]+nx*G,0,a[1]+nz*G);const pc=(g,x,y)=>SH.push(g.clone().translate(x,y,0).applyMatrix4(mt));   // 구멍 하나짜리 조각을 줄줄이 + 가장자리 띠
    for(let r=0;r<nr;r++)for(let k=0;k<nc;k++)pc(TILE,x0+k*S,y0+r*S);
    const xl=x0-S/2,xr=x0+(nc-.5)*S,yb=y0-S/2,yt=y0+(nr-.5)*S;
    if(xl>.05)pc(new THREE.BoxGeometry(xl,h,.6),xl/2,h/2,0);if(L-xr>.05)pc(new THREE.BoxGeometry(L-xr,h,.6),(L+xr)/2,h/2,0);
    pc(new THREE.BoxGeometry(xr-xl,yb,.6),(xl+xr)/2,yb/2,0);if(h-yt>.05)pc(new THREE.BoxGeometry(xr-xl,h-yt,.6),(xl+xr)/2,(h+yt)/2,0)}
  for(let i=0;i<n;i++){const p=P[i],q=P[(i+n-1)%n],r=P[(i+1)%n],v1=[p[0]-q[0],p[1]-q[1]],v2=[r[0]-p[0],r[1]-p[1]],l1=Math.hypot(...v1),l2=Math.hypot(...v2);if(l1<.1||l2<.1)continue;
    let bx=sg*v1[1]/l1+sg*v2[1]/l2,bz=-sg*v1[0]/l1-sg*v2[0]/l2;const bl=Math.hypot(bx,bz)||1;SH.push(new THREE.CylinderGeometry(1,1,h,10).translate(p[0]+bx/bl*G,h/2,p[1]+bz/bl*G))}
  const cap=new THREE.Mesh(extrude(THREE,P,f.x,f.z,1.2),M.hshell);cap.position.set(f.x,h,f.z);cap.scale.set(1.1,1,1.1);X.CUR.add(cap);
  X.CUR.add(new THREE.Mesh(merge(THREE,SH),M.hshell));return true};
const blackBuild=(b,X)=>{const THREE=X.THREE,M=gMats(X),f=footAxis(b.pts),P=b.pts,add=(g,m,y)=>{const o=new THREE.Mesh(g,m);o.position.set(f.x,y,f.z);X.CUR.add(o);return o};
  add(extrude(THREE,P,f.x,f.z,6),M.lobby,0);add(extrude(THREE,P,f.x,f.z,b.h-7.5),M.black,6);add(extrude(THREE,P,f.x,f.z,1.5),M.line,b.h-1.5).scale.set(1.02,1,1.02);return true};
{const cb=CX.building;CX.building=(b,X)=>b.code>=4&&b.code<=7?lmBuild(b,X):b.lm&&b.lm.shape==='hive'?hiveBuild(b,X):b.lm&&b.lm.shape==='black'?blackBuild(b,X):cb(b,X)}
// ① 강남역 사거리: 모퉁이 건물 3곳 벽에 큰 전광판(4초마다 바뀜) + 강남역 출구에 둥근 유리 지붕
const GN_B=[];let GN_SCR=[],GN_T=0,GN_K=0;
{const wm=CX.wallMat;CX.wallMat=(b,h,X)=>{if(h>=28){let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;const [gx,gz]=X.LL(127.0276,37.4979);if(Math.hypot(x-gx,z-gz)<150)GN_B.push(b)}return wm(b,h,X)}}
{const al=CX.afterLandmarks;CX.afterLandmarks=X=>{al(X);const THREE=X.THREE,[gx,gz]=X.LL(127.0276,37.4979);
  // 전광판 그림: 2×2칸(칸 256×512), 광고 4개. 판마다 다른 칸에서 시작해 4초마다 다음 칸
  const AD=[['#ff3b8a','K-POP','LIVE 21:00','#fff'],['#22c4ff','카페','NEW MENU','#fff'],['#ffd23f','SALE','50%','#1a1a1a'],['#7b2fbf','SEOUL','NIGHT','#ffe08a']];
  const [c,x]=X.cnv(512,1024);AD.forEach(([bg,t1,t2,fg],i)=>{const ox=(i%2)*256,oy=Math.floor(i/2)*512,g=x.createLinearGradient(0,oy,0,oy+512);g.addColorStop(0,bg);g.addColorStop(1,'#140f24');x.fillStyle=g;x.fillRect(ox,oy,256,512);
    x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.font='900 64px '+KF;x.fillText(t1,ox+128,oy+210,236);x.font='bold 34px '+KF;x.fillText(t2,ox+128,oy+290,236);
    x.fillStyle='rgba(255,255,255,.18)';for(let k=0;k<6;k++)x.fillRect(ox+20+k*40,oy+400,24,24)});
  const tex=new THREE.CanvasTexture(c);tex.anisotropy=X.aniso;const scrM=new THREE.MeshBasicMaterial({map:tex}),frM=new THREE.MeshLambertMaterial({color:0x15151a});
  const cand=[];for(const b of GN_B){const P=b.pts,n=P.length;let A=0;for(let i=0;i<n;i++){const a=P[i],q=P[(i+1)%n];A+=a[0]*q[1]-q[0]*a[1]}const sg=A>0?1:-1;
    for(let i=0;i<n;i++){const a=P[i],q=P[(i+1)%n],dx=q[0]-a[0],dz=q[1]-a[1],Lf=Math.hypot(dx,dz);if(Lf<12)continue;const nx=sg*dz/Lf,nz=-sg*dx/Lf,mx=(a[0]+q[0])/2,mz=(a[1]+q[1])/2,tx=gx-mx,tz=gz-mz,d=Math.hypot(tx,tz);
      if(d<25||d>120||(nx*tx+nz*tz)/d<.72)continue;cand.push({b,mx,mz,nx,nz,Lf,d,q:(mx>gx?1:0)+(mz>gz?2:0)})}}
  const best=[0,1,2,3].map(q=>cand.filter(o=>o.q===q).sort((a,b)=>a.d-b.d)[0]).filter(Boolean).sort((a,b)=>a.d-b.d).slice(0,3);
  best.forEach((o,k)=>{const w=Math.min(o.Lf*.75,16),hh=Math.min(w*1.3,o.b.h-14);if(hh<8)return;const y=o.b.h-4-hh/2,ry=Math.atan2(o.nx,o.nz);
    const fr=new THREE.Mesh(new THREE.BoxGeometry(w+.8,hh+.8,.3),frM);fr.position.set(o.mx+o.nx*.2,y,o.mz+o.nz*.2);fr.rotation.y=ry;X.scene.add(fr);
    const g=new THREE.PlaneGeometry(w,hh),m=new THREE.Mesh(g,scrM);m.position.set(o.mx+o.nx*.4,y,o.mz+o.nz*.4);m.rotation.y=ry;X.scene.add(m);GN_SCR.push({g,k})});
  const setCells=()=>{for(const s of GN_SCR){const i=(s.k+GN_K)%4,u0=(i%2)/2,v1=1-Math.floor(i/2)/2,uv=s.g.attributes.uv;uv.setXY(0,u0,v1);uv.setXY(1,u0+.5,v1);uv.setXY(2,u0,v1-.5);uv.setXY(3,u0+.5,v1-.5);uv.needsUpdate=true}};setCells();CX._gnCells=setCells;
  window.__gnScreens=best.map(o=>[Math.round(o.mx),Math.round(o.mz),Math.round(o.d)]);
  }}
// 출구 유리 지붕은 출구(CX.init)가 생긴 뒤에
{const ini=CX.init;CX.init=X=>{ini(X);const THREE=X.THREE;
  // 출구 유리 지붕: 강남역 출구 기둥 옆(차도 반대쪽)에 길이 3.6m 반원 유리 + 금속 갈비 3개 + 기둥 4개
  const GL=[],FR=[];
  for(const e of CX.exits){if(!/^GANGNAM /.test(e.name))continue;let best=1e9,nx=0,nz=1;
    for(let a=0;a<16;a++){const dx=Math.cos(a/16*6.283),dz=Math.sin(a/16*6.283);for(let r=1;r<=14;r++){if(X.roadD(e.x+dx*r,e.z+dz*r)>0){if(r<best){best=r;nx=dx;nz=dz}break}}}
    const ry=Math.atan2(nx,nz)+Math.PI/2,tx=-nz,tz=nx;let ox=0,oz=0,ok=false;   // 기둥 뒤(차도 반대) → 길 따라 앞뒤 순서로 빈 보도를 찾는다
    for(const [a,t] of [[1.9,0],[.4,2.6],[.4,-2.6],[1.2,2.6],[1.2,-2.6]]){ox=e.x-nx*a+tx*t;oz=e.z-nz*a+tz*t;if(!X.inBuilding(ox,oz,1.3)&&X.roadD(ox,oz)<-1.2){ok=true;break}}if(!ok)continue;
    const g=new THREE.Group();g.position.set(ox,0,oz);g.rotation.y=ry;g.updateMatrixWorld(true);
    const put=(geo,arr,px,py,pz)=>{const o=new THREE.Object3D();o.position.set(px,py,pz);g.add(o);g.updateMatrixWorld(true);arr.push(geo.applyMatrix4(o.matrixWorld))};
    put(new THREE.CylinderGeometry(1.5,1.5,3.6,12,1,true,Math.PI/2,Math.PI).rotateX(Math.PI/2),GL,0,1.1,0);
    for(const z of [-1.8,0,1.8])put(new THREE.TorusGeometry(1.5,.05,4,12,Math.PI),FR,0,1.1,z);
    for(const xx of [-1.5,1.5])for(const z of [-1.8,1.8])put(new THREE.CylinderGeometry(.05,.05,1.1,6),FR,xx,.55,z);CX.solids.push([ox,oz,1.6])}
  if(GL.length){X.scene.add(new THREE.Mesh(merge(THREE,GL),new THREE.MeshLambertMaterial({color:0x9fd8f5,emissive:0x2a5a78,transparent:true,opacity:.45,side:THREE.DoubleSide,depthWrite:false})));
    X.scene.add(new THREE.Mesh(merge(THREE,FR),new THREE.MeshLambertMaterial({color:0xc9ced8,emissive:0x202228})))}
  window.__gnCanopy=GL.length}}
{const tk=CX.tick;CX.tick=(dt,T)=>{tk(dt,T);if(GN_SCR.length&&(GN_T+=dt)>4){GN_T=0;GN_K++;CX._gnCells()}}}
// ---------- 강남역 5번 출구 뒤 도넛 가게 (2026-12-08 사용자 승인 시안 docs/mockups/seoul_dunkin.html 2번) ----------
// 출구 기둥에서 차도 반대쪽으로 가다 처음 닿는 건물 벽 1층에: 흰 띠 간판(주황 DUNKIN + 분홍 따옴표), 도넛 진열 유리창, 주황·분홍 줄무늬 차양, 2층 높이 큰 분홍 도넛
{let DK=null;const ini=CX.init;CX.init=X=>{ini(X);DK=X};   // 건물 찾기 칸(inBuilding)은 init 뒤에 채워져서 첫 프레임에 만든다
const tk=CX.tick;CX.tick=(dt,T0)=>{tk(dt,T0);if(DK){const X=DK;DK=null;dunkin(X)}};
function dunkin(X){const THREE=X.THREE,e=CX.exits.find(v=>v.name==='GANGNAM Exit 5');if(!e)return;
  // 출구에서 가장 가까운 건물 벽(지도 bld: [높이, x,z,...] 0.1m 단위)을 찾아 그 벽 가운데쯤에 바깥을 보게 붙인다
  let bd=1e9,wx=0,wz=0,nx=0,nz=1;for(const b of window.CITY_MAP.bld){const L=(b.length-1)/2;for(let i=0;i<L;i++){const j=(i+1)%L,ax=b[1+2*i]/10,az=b[2+2*i]/10,cx=b[1+2*j]/10,cz=b[2+2*j]/10,dx=cx-ax,dz=cz-az,len=Math.hypot(dx,dz);
    if(len<9)continue;let t=((e.x-ax)*dx+(e.z-az)*dz)/(len*len);t=Math.max(4.5/len,Math.min(1-4.5/len,t));const px=ax+dx*t,pz=az+dz*t,d=Math.hypot(px-e.x,pz-e.z);
    if(d<bd){bd=d;wx=px;wz=pz;nx=-dz/len;nz=dx/len;if(nx*(e.x-px)+nz*(e.z-pz)<0){nx=-nx;nz=-nz}}}}
  if(bd>30)return;wx+=nx*.12;wz+=nz*.12;
  const tex=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const B=(map,extra)=>new THREE.MeshBasicMaterial(Object.assign({map},extra||{}));
  const sign=tex(512,64,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.font='900 50px "Arial Rounded MT Bold",Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';
    const a=x.measureText('DUNKIN').width,b=x.measureText("'").width,s0=w/2-(a+b)/2;x.textAlign='left';x.fillStyle='#ff671f';x.fillText('DUNKIN',s0,h/2+3);x.fillStyle='#e11383';x.fillText("'",s0+a,h/2+3)});
  const win=tex(256,96,(x,w,h)=>{x.fillStyle='#ffd9a0';x.fillRect(0,0,w,h);x.fillStyle='rgba(150,120,90,.45)';x.fillRect(112,6,30,h-6);
    x.fillStyle='#e8cfa6';x.fillRect(6,62,w-12,6);const C=['#ff6fa8','#8a4a2a','#ffb02e','#ff6fa8','#f4f1ea','#8a4a2a','#ffb02e','#ff6fa8'];
    C.forEach((c,i)=>{const cx=18+i*31,cy=52;x.fillStyle=c;x.beginPath();x.arc(cx,cy,10,0,7);x.fill();x.fillStyle='#ffd9a0';x.beginPath();x.arc(cx,cy,3.5,0,7);x.fill()})});
  const awn=tex(256,32,(x,w,h)=>{for(let i=0;i<16;i++){x.fillStyle=i%2?'#e11383':'#ff671f';x.fillRect(i*16,0,16,h)}});
  const g=new THREE.Group();g.position.set(wx,0,wz);g.rotation.y=Math.atan2(nx,nz);   // 앞(+z)이 차도 쪽
  const W=8,pl=(w,h,m,y,z)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(0,y,z);g.add(o);return o};
  pl(W+.6,1.9,new THREE.MeshBasicMaterial({color:0xcfc6b8}),4.55,.02);   // 유리 위 벽
  pl(W,1.1,B(sign),4.8,.1);   // 간판은 엔진 1층 선반(4m 높이) 위
  walkIn(X,X.scene,{name:'dunkin',x:wx-nx*.12,z:wz-nz*.12,nx,nz,w:W,d:6,gh:3.6,k:{wall:0xfff0e0,wallE:0x40302a,floor:0xe8d8c8,floorE:0x241a14,counter:0xff671f,top:0xf4f0ea,table:0xffffff,chair:0xe11383,frame:0x555560,board:'#e11383',boardInk:'#fff'}});   // 2026-12-11 사용자 선택: 걸어 들어가는 가게
  const aw=pl(W,1.1,B(awn,{side:THREE.DoubleSide}),3.0,.55);aw.rotation.x=.75;
  const d=new THREE.Mesh(new THREE.TorusGeometry(1.1,.48,12,24),new THREE.MeshLambertMaterial({color:0xff7ab4,emissive:0xa83a70}));d.position.set(W/2-.4,7,.7);g.add(d);
  const sp=new THREE.MeshBasicMaterial({color:0xffffff});for(let i=0;i<10;i++){const a=i/10*6.283,q=new THREE.Mesh(new THREE.BoxGeometry(.28,.07,.07),sp);q.position.set(W/2-.4+Math.cos(a)*1.1,7+Math.sin(a)*1.1,.7+.46);q.rotation.z=a*2.3;g.add(q)}
  const arm=new THREE.Mesh(new THREE.BoxGeometry(.12,.12,.7),new THREE.MeshLambertMaterial({color:0x555560}));arm.position.set(W/2-.4,5.8,.35);g.add(arm);
  X.scene.add(g);window.__dunkin={x:wx,z:wz,nx,nz}}}
// ---------- 강남대로 가게 3곳 (2026-12-08 사용자 승인: 지오다노 시안 seoul_cgv_giordano 2번, CGV 2번, 파이브가이즈 시안 seoul_fiveguys 2번) ----------
// 자리(OSM 건물): 지오다노 = 강남대로65길 1 효봉빌딩 1층, 파이브가이즈 = 강남대로 435 주류성빌딩 1층, CGV = 강남대로 438 스타플렉스
// 건물은 지도 bld에서 주소 좌표에 가장 가까운 것, 붙일 벽은 그 건물에서 강남대로(이름 번호)에 가장 가까운 벽
{let SX=null;const ini=CX.init;CX.init=X=>{ini(X);SX=X};
let NEON=null;const tk=CX.tick;CX.tick=(dt,T0)=>{tk(dt,T0);if(SX){const X=SX;SX=null;try{shops3(X)}catch(err){console.warn('shops3',err)}try{NEON=shops4(X)}catch(err){console.warn('shops4',err)}}
  if(NEON&&(NEON.k-=dt)<=0){NEON.k=1;const n=!!(NEON.X.ENV&&NEON.X.ENV.night);for(const o of NEON.day)o.visible=!n;for(const o of NEON.night)o.visible=n}};   // 낮·밤(엔진 ENV.night, 실제 현지 시각) 따라 간판 바꿈
const W2=(lon,lat)=>[(lon-127.0276)*88316,-(lat-37.49795)*110574];
function roadEdge(px,pz,road){const M=window.CITY_MAP,N=M.nodes,rid=M.names.indexOf(road),RS=[];
  for(const e of M.edges)if(e[4]===rid){const ax=N[2*e[0]]/10,az=N[2*e[0]+1]/10,bx=N[2*e[1]]/10,bz=N[2*e[1]+1]/10;if(Math.hypot(ax-px,az-pz)<400)RS.push([ax,az,bx,bz])}
  const dSeg=(x,z,[ax,az,bx,bz])=>{const dx=bx-ax,dz=bz-az,L2=dx*dx+dz*dz||1;let t=((x-ax)*dx+(z-az)*dz)/L2;t=t<0?0:t>1?1:t;return Math.hypot(ax+dx*t-x,az+dz*t-z)};
  const dRoad=(x,z)=>Math.min(...RS.map(r=>dSeg(x,z,r)));
  const edgeOf=bb=>{const L=(bb.length-1)/2;let best=null;
    for(let i=0;i<L;i++){const j=(i+1)%L,ax=bb[1+2*i]/10,az=bb[2+2*i]/10,bx=bb[1+2*j]/10,bz=bb[2+2*j]/10,dx=bx-ax,dz=bz-az,len=Math.hypot(dx,dz);if(len<7)continue;
      const mx=(ax+bx)/2,mz=(az+bz)/2,d=dRoad(mx,mz);if(!best||d<best.d){let nx=-dz/len,nz=dx/len;if(dRoad(mx+nx*3,mz+nz*3)>d){nx=-nx;nz=-nz}best={d,x:mx+nx*.12,z:mz+nz*.12,nx,nz,len,h:bb[0]/10}}}return best};
  if(!RS.length)return null;const C=[];for(const b of M.bld){const L=(b.length-1)/2;let cx=0,cz=0;for(let i=0;i<L;i++){cx+=b[1+2*i]/10;cz+=b[2+2*i]/10}const d=Math.hypot(cx/L-px,cz/L-pz);if(d<45)C.push([d,b])}
  C.sort((a,b)=>a[0]-b[0]);if(!C.length)return null;let best=edgeOf(C[0][1]);
  if(!best||best.d>32)for(const [,b] of C){const e=edgeOf(b);if(e&&(!best||e.d<best.d))best=e}   // 가장 가까운 건물이 큰길에서 멀면(지도에 빠진 건물) 근처에서 큰길에 가장 가까운 벽
  return best}
// 걸어 들어가는 가게(2026-12-11 사용자 요청 "스타벅스 치킨집 바나프레소 다 들어갈 수 있게", CU와 같은 방식: 통유리 + 가운데 열린 문 + 가게 안)
// 엔진 건물 벽은 뚫을 수 없어서, 가게 안을 먼저 그리고(renderOrder -0.8) 벽 바로 앞 투명 판(-0.7, 색 없이 깊이만 씀)이 그 자리의 벽을 가린다. 안에서는 그 판이 뒷면이라 안 그려져 밖이 보임.
// 부딪힘: 처음 가까이 오면 그 건물(b)에 open을 붙여 가게 자리를 건물에서 빼고, CX.walkBlock이 유리·벽·가구를 막아 문으로만 드나듦. o: {x,z 벽 위 가운데, nx,nz 바깥 방향, w 폭, d 깊이, gh 유리 높이, k 꾸밈}
const WI=[];
// 걸어 들어가는 가게가 엔진 건물 벽에 있으면 엔진 기본 1층 상점·차양(벽 앞 0.07m)이 유리를 가려서 그 건물은 기본 상점을 뺀다. 점 = 가게 문에서 건물 안쪽 1m(시험 창 __wi로 잰 값)
{const NS=[[82.2,306.3],[-145.1,-282.9],[-169.3,-359.6],[-115.7,-399]],inP=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c}return c};   // 던킨·지오다노·파이브가이즈·CGV
 const cb=CX.building;CX.building=(b,X)=>{for(const q of NS)if(inP(b.pts,q[0],q[1]))b.noShop=true;return cb?cb(b,X):false}}
function walkIn(X,par,o){const THREE=X.THREE,K=o.k,w=o.w,d=o.d,gh=o.gh||3.6,DH=o.dh||1.1,g=new THREE.Group();g.position.set(o.x,0,o.z);g.rotation.y=Math.atan2(o.nx,o.nz);par.add(g);
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e==null?0x000000:e,side:THREE.DoubleSide}),rects=[];
  const add=(geo,m,ro)=>{const me=new THREE.Mesh(geo,m);me.renderOrder=ro==null?-.8:ro;g.add(me);return me};
  const bx=(u,y,s,a,b,c,m,blk)=>{add(new THREE.BoxGeometry(a,b,c).translate(u,y,-s),m);if(blk)rects.push([u-a/2,u+a/2,s-c/2,s+c/2])};
  const wm=L(K.wall,K.wallE),fm=L(K.floor,K.floorE),cm=L(0xfffbea,0xe0d8bc);
  add(new THREE.PlaneGeometry(w,d).rotateX(-Math.PI/2).translate(0,.03,-d/2),fm);add(new THREE.PlaneGeometry(w,d).rotateX(Math.PI/2).translate(0,gh,-d/2),cm);
  for(const u of [-w/2,w/2])add(new THREE.PlaneGeometry(d,gh).rotateY(Math.PI/2).translate(u,gh/2,-d/2),wm);
  add(new THREE.PlaneGeometry(w,gh).translate(0,gh/2,-d),wm);
  for(let u=-w/2+1.5;u<w/2-1;u+=2.6)bx(u,gh-.06,d/2,.4,.08,d*.6,L(0xffffff,0xfff4d0));   // 천장 등
  // 안쪽 벽: 계산대 + 메뉴판
  const cw=Math.min(w*.55,6);bx(w/4-cw/4,.55,d-1,cw,1.1,.7,L(K.counter,K.counterE),1);bx(w/4-cw/4,1.12,d-1,cw+.06,.06,.76,L(K.top||0xe8e4dc));
  for(let i=0;i<3;i++)bx(w/4-cw/4-cw/2+.5+i*.7,1.4,d-1.1,.4,.5,.4,L(i?0x888888:0x333333));   // 커피 기계·포스기
  {const [c,x]=X.cnv(256,64);x.fillStyle=K.board||'#222';x.fillRect(0,0,256,64);x.fillStyle=K.boardInk||'#eee';for(let r=0;r<3;r++)for(let k=0;k<3;k++)x.fillRect(12+k*82,12+r*16,60-((r*7+k*5)%22),6);
   const t=new THREE.CanvasTexture(c);add(new THREE.PlaneGeometry(cw,1).translate(w/4-cw/4,2.4,-d+.03),new THREE.MeshLambertMaterial({map:t,emissive:0xffffff,emissiveMap:t}))}
  // 탁자 + 의자(문 앞 통로는 비움)
  const tm=L(K.table,K.tableE),sm=L(K.chair);let rkM=null;
  if(K.rack){const [c,x]=X.cnv(128,64);x.fillStyle='#ddd';x.fillRect(0,0,128,64);const C=['#d7262e','#f4f1ea','#1f5fbf','#222','#8fb8de','#e8d8b0'];for(let i=0;i<16;i++){x.fillStyle=C[i%6];x.fillRect(i*8,8,7,52)}x.fillStyle='#888';x.fillRect(0,4,128,4);const t=new THREE.CanvasTexture(c);rkM=new THREE.MeshLambertMaterial({map:t,emissive:0x404040})}
  const nc=Math.max(1,Math.floor((w-1.2)/2.2));   // 2026-12-11 사용자 "커피집도 테이블과 의자": 가운데 맞춘 줄, 문 앞(첫 줄 가운데)만 비움
  for(let s=1.6;s<d-2;s+=1.8)for(let k=0;k<nc;k++){const u=(k-(nc-1)/2)*2.2;if(Math.abs(u)<DH+.8&&s<3)continue;
    if(K.empty)continue;if(K.rack){bx(u,1,s,1.7,1.5,.45,rkM,1);continue}   // rack: 옷 가게 옷걸이(알록달록 옷), empty: 가구 없음(영화관 로비)
    bx(u,.72,s,.75,.05,.75,tm,1);bx(u,.36,s,.1,.7,.1,tm);for(const q of [-.65,.65])bx(u+q,.23,s,.4,.46,.4,sm,1)}
  // 통유리 + 창틀 + 열린 문(양옆으로 밀린 유리문 두 장)
  const glM=new THREE.MeshLambertMaterial({color:0xcfe0e6,transparent:true,opacity:.2,depthWrite:false,side:THREE.DoubleSide}),frM=L(K.frame||0x3a3c40);
  for(const [u0,u1] of [[-w/2,-DH],[DH,w/2]]){add(new THREE.PlaneGeometry(u1-u0,gh).translate((u0+u1)/2,gh/2,.05),glM,0);
    const n=Math.max(1,Math.round((u1-u0)/1.6));for(let k=0;k<=n;k++)add(new THREE.BoxGeometry(.07,gh,.08).translate(u0+(u1-u0)*k/n,gh/2,.05),frM,0)}
  add(new THREE.BoxGeometry(w,.08,.1).translate(0,.04,.05),frM,0);add(new THREE.BoxGeometry(w,.1,.1).translate(0,gh-.05,.05),frM,0);add(new THREE.BoxGeometry(2*DH+.1,.22,.16).translate(0,2.55,.05),frM,0);
  {const pw=Math.min(1.05,w/2-DH-.05);for(const sg of [-1,1])add(new THREE.PlaneGeometry(pw,2.4).translate(sg*(DH+pw/2),1.22,-.08),glM,0)}
  add(new THREE.PlaneGeometry(2*DH,1).rotateX(-Math.PI/2).translate(0,.025,.6),L(0x262626),0);
  // 벽 가림 판: 색은 안 쓰고 깊이만 → 그 자리 벽이 안 그려져 가게 안이 보인다(앞면만: 안에서는 안 그려짐)
  add(new THREE.PlaneGeometry(w,gh).translate(0,gh/2,.02),new THREE.MeshBasicMaterial({colorWrite:false}),-.7);
  {const i=WI.findIndex(q=>q.name===o.name);if(i>=0)WI.splice(i,1)}   // 길 조각을 다시 만들 때 겹치지 않게
  WI.push({X,x:o.x,z:o.z,nx:o.nx,nz:o.nz,w,d,DH,rects,b:null,name:o.name});return g}
const wiLocal=(e,x,z)=>{const dx=x-e.x,dz=z-e.z;return {u:dx*e.nz-dz*e.nx,s:-(dx*e.nx+dz*e.nz)}};
{const wb0=CX.walkBlock;CX.walkBlock=(x,z,y)=>{for(const e of WI){const q=wiLocal(e,x,z);if(q.u<-e.w/2-6||q.u>e.w/2+6||q.s<-6||q.s>e.d+6)continue;
    if(!e.b){const c=wiLocal(e,0,0);const ix=e.x-e.nx*e.d/2,iz=e.z-e.nz*e.d/2,b=e.X.inBuilding(ix,iz,0);
      if(b){e.b=b;const o0=b.open,E=e;b.open=(x,z)=>{const q=wiLocal(E,x,z);return (q.u>-E.w/2-1&&q.u<E.w/2+1&&q.s>-1&&q.s<E.d+1)||(o0?o0(x,z):false)}}}
    if(q.u>-e.w/2-1&&q.u<e.w/2+1&&q.s>.04&&q.s<e.d+1){const R=.36;
      const inRoom=q.u>-e.w/2+R&&q.u<e.w/2-R&&q.s>.3+R&&q.s<e.d-R,inDoor=Math.abs(q.u)<e.DH-R&&q.s<1.2;
      if(!inRoom&&!inDoor)return true;
      for(const r of e.rects)if(q.u>r[0]-R&&q.u<r[1]+R&&q.s>r[2]-R&&q.s<r[3]+R)return true;
      return false}}
  return wb0?wb0(x,z,y):undefined};window.__wi=WI}
// 청류벽·스타벅스(서초대로74길 29 건물 서쪽 골목 벽, 나란히)·바나프레소(처음엔 강남대로 359, 2026-12-10 서초대로78길 26 삼성타운점으로 옮김) (2026-12-09 사용자 승인 시안 docs/mockups/seoul_cafe3.html 3번, 실제 사진 참조)
// 청류벽: 흰 간판·남색 굵은 글자, 초록 천 차양, 검은 메뉴 포스터, 파란 플라스틱 의자 3개, 흰 동그라미 돌출 간판 / 스타벅스: 검은 띠·흰 글자·초록 동그라미, 나무 천장·의자 /
// 바나프레소: 짙은 갈색 띠·흰 소문자(밤엔 분홍 네온), 분홍 안쪽·분홍 컵 진열
function shops4(X){const THREE=X.THREE,KF='"Arial","Helvetica",sans-serif',KR='"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif',R={day:[],night:[],k:0,X},done={};
  const tex=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const B=(map,o)=>new THREE.MeshBasicMaterial(Object.assign({map},o||{})),C=c=>new THREE.MeshBasicMaterial({color:c});
  const mk=(E,off)=>{const g=new THREE.Group(),tx=E.nz,tz=-E.nx;g.position.set(E.x+tx*off,0,E.z+tz*off);g.rotation.y=Math.atan2(E.nx,E.nz);X.scene.add(g);
    const pl=(w,h,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(x,y,z);g.add(o);return o};
    const bx=(w,h,d,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);g.add(o);return o};return {g,pl,bx}};
  const txt=(x,w,h,s,font,col)=>{x.font=font;x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';x.fillText(s,w/2,h/2+2)};
  const W=8;
  let E=roadEdge(-13,331,'Seocho-daero 74-gil');
  if(E){{const {g,pl,bx}=mk(E,-4.3);   // 청류벽
      pl(W+.4,1.9,C(0xd8d6d0),0,4.55,.02);   // 유리 위 벽(아래는 걸어 들어가는 가게, 2026-12-11)
      pl(W,1.1,B(tex(512,64,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);txt(x,w,h,'청류벽','900 50px '+KR,'#1c2f6e')})),0,4.8,.1);
      const aw=pl(W,1,C(0x1d6b3a),0,3.9,.5);aw.rotation.x=.9;aw.material.side=THREE.DoubleSide;
      pl(W-.6,3.2,B(tex(256,100,(x,w,h)=>{x.fillStyle='#ffd9a0';x.fillRect(0,0,w,h);x.fillStyle='#e9c48e';x.fillRect(0,70,w,30);x.fillStyle='#555';for(const xx of [85,170])x.fillRect(xx,0,3,h)})),0,1.75,.08);{const o=g.children[g.children.length-1];g.remove(o)}
      walkIn(X,X.scene,{name:'cheongryu',x:E.x-E.nz*4.3-E.nx*.12,z:E.z+E.nx*4.3-E.nz*.12,nx:E.nx,nz:E.nz,w:W,d:6,gh:3.6,k:{wall:0xf4f2ee,wallE:0x3a3a38,floor:0x9a9890,floorE:0x1c1c1a,counter:0x1c2f6e,top:0xeeeeee,table:0xd9d4c8,chair:0x2a6fd6,board:'#fff',boardInk:'#1c2f6e'}});
      pl(1.3,1.9,B(tex(64,96,(x,w,h)=>{x.fillStyle='#111';x.fillRect(0,0,w,h);x.fillStyle='#d0503a';x.fillRect(6,8,52,30);x.fillStyle='#f4e8d0';x.beginPath();x.arc(20,23,9,0,7);x.fill();x.fillStyle='#ddd';for(let i=0;i<5;i++)x.fillRect(8,46+i*9,40-i*3,3)})),2.6,1.2,.14);
      for(let i=0;i<3;i++){bx(.42,.45,.42,C(0x2a6fd6),-3.2+i*.6,.23,.6)}
      const sg=new THREE.Mesh(new THREE.CylinderGeometry(.45,.45,.1,20),B(tex(96,96,(x,w,h)=>{x.fillStyle='#fff';x.beginPath();x.arc(48,48,46,0,7);x.fill();x.strokeStyle='#1c2f6e';x.lineWidth=4;x.stroke();txt(x,w,h,'청류벽','900 24px '+KR,'#1c2f6e')})));
      sg.rotation.z=Math.PI/2;sg.position.set(W/2+.2,4.8,.6);g.add(sg);   // 벽에서 튀어나온 동그라미, 길 따라 양쪽에서 보임
      }
    {const {g,pl}=mk(E,4.3);   // 스타벅스 (바로 옆)
      pl(W+.4,1.9,C(0x3b3a38),0,4.55,.02);   // 유리 위 검은 벽(아래는 걸어 들어가는 가게)
      // 간판 글자: 실제 사진처럼 아주 굵은 대문자가 띠를 꽉 채움(2026-12-09 사용자 선택 시안 seoul_starbucks_font 2번: Montserrat 900, 글자 사이 좁게). 글꼴은 서울에서만 받아 오고, 받기 전엔 Arial
      const sbDraw=(x,w,h)=>{x.clearRect(0,0,w,h);x.fillStyle='#111';x.fillRect(0,0,w,h);x.font='900 56px Montserrat,"Arial Black",Arial,sans-serif';x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';if('letterSpacing' in x)x.letterSpacing='1px';x.fillText('STARBUCKS',w/2,h/2+3)};
      const sbT=tex(512,64,sbDraw);pl(W,1.1,B(sbT),0,4.8,.1);
      const sbRe=()=>document.fonts.load('900 50px Montserrat','STARBUCKS').then(f=>{if(f.length){sbDraw(sbT.image.getContext('2d'),512,64);sbT.needsUpdate=true}}).catch(()=>{});
      try{let l=document.getElementById('mont900');if(l)sbRe();else{l=document.createElement('link');l.id='mont900';l.rel='stylesheet';l.onload=sbRe;l.href='https://fonts.googleapis.com/css2?family=Montserrat:wght@900&text=STARBUCKS&display=swap';document.head.appendChild(l)}}catch(e){}
      pl(W-.6,3.2,B(tex(256,100,(x,w,h)=>{x.fillStyle='#ffe0a8';x.fillRect(0,0,w,h);x.fillStyle='#7a5233';x.fillRect(0,0,w,14);for(let i=0;i<5;i++){x.fillStyle='#fff6d0';x.beginPath();x.arc(26+i*50,24,5,0,7);x.fill();x.fillStyle='#7a5233';x.fillRect(16+i*50,72,22,4);x.fillRect(25+i*50,76,4,24)}})),0,1.75,.08);{const o=g.children[g.children.length-1];g.remove(o)}
      walkIn(X,X.scene,{name:'starbucks',x:E.x+E.nz*4.3-E.nx*.12,z:E.z-E.nx*4.3-E.nz*.12,nx:E.nx,nz:E.nz,w:W,d:6,gh:3.6,k:{wall:0xe9dcc4,wallE:0x3a3226,floor:0x7a5534,floorE:0x221508,counter:0x3e2a1c,top:0xd8d0c0,table:0x8a6440,chair:0x00704a,board:'#1e3932',boardInk:'#e8e0cc'}});done.starbucks=E}
    done.cheongryu=E}
  // 바나프레소 삼성타운점(서초대로78길 26 강남선인빌딩, 지도 bld 2812). 2026-12-10 사용자 선택 시안 seoul_banapresso_samsungtown 2번:
  // 앞문(78길 쪽 면)은 정식 가게, 후문(강남대로55길 쪽 면 남쪽, 오벨리스크 CU 뒤와 마주 봄)은 작은 유리문 + 세로 돌출 간판. 강남대로 359 지점은 사용자 선택으로 없앰
  const bnSign=(col,fs)=>B(tex(512,64,(x,w,h)=>{x.fillStyle='#3a2620';x.fillRect(0,0,w,h);if(col!=='#fff'){x.shadowColor='#ff4f8a';x.shadowBlur=14}txt(x,w,h,'banapresso','bold '+(fs||44)+'px '+KF,col)}));
  E=roadEdge(29.8,279.7,'Seocho-daero 78-gil');
  if(E){const {g,pl}=mk(E,0);   // 앞문
    pl(W+.4,1.9,C(0x2b1d18),0,4.55,.02);
    R.day.push(pl(W,1.1,bnSign('#fff'),0,4.8,.1));const nt=pl(W,1.1,bnSign('#ffa6c4'),0,4.8,.11);nt.visible=false;R.night.push(nt);
    pl(W-.6,3.2,B(tex(256,100,(x,w,h)=>{x.fillStyle='#f4a294';x.fillRect(0,0,w,h);x.fillStyle='#c98a6a';x.fillRect(0,76,w,6);for(let i=0;i<9;i++){x.fillStyle='#fff';x.fillRect(14+i*26,52,14,5);x.fillStyle='#ff8fb0';x.fillRect(14+i*26,57,14,19)}x.fillStyle='#2b1d18';for(const xx of [64,128,192])x.fillRect(xx,0,3,h)})),0,1.75,.08);{const o=g.children[g.children.length-1];g.remove(o)}
    walkIn(X,X.scene,{name:'banapresso',x:E.x-E.nx*.12,z:E.z-E.nz*.12,nx:E.nx,nz:E.nz,w:W,d:6,gh:3.6,k:{wall:0xf4a294,wallE:0x40241e,floor:0xeee4da,floorE:0x2a2420,counter:0x3a2620,top:0xf4f0ea,table:0xfafafa,chair:0xff8fb0,frame:0x2b1d18,board:'#3a2620',boardInk:'#ffc2d4'}});done.banapresso=E}
  E=roadEdge(7.6,291,'Gangnam-daero 55-gil');
  if(E){const off=(7.6-E.x)*E.nz-(291-E.z)*E.nx,{g,pl,bx}=mk(E,off);   // 후문: 면 남쪽 부분(북쪽은 옆 건물 2811에 가려짐)
    pl(3.2,.8,C(0x5d6670),0,3.2,.03);   // 문 위 짙은 회색 판(아래는 걸어 들어가는 후문, 2026-12-11)
    pl(2.4,.55,bnSign('#fff',52),0,3.3,.06);
    pl(2.2,2.7,B(tex(128,160,(x,w,h)=>{x.fillStyle='#2b1d18';x.fillRect(0,0,w,h);x.fillStyle='#f4a294';x.fillRect(8,8,52,152);x.fillRect(68,8,52,152);x.fillStyle='#c98a6a';x.fillRect(8,100,112,4);x.fillStyle='#ddd';x.fillRect(54,70,3,24);x.fillRect(71,70,3,24)})),0,1.35,.06);{const o=g.children[g.children.length-1];g.remove(o)}
    walkIn(X,X.scene,{name:'banapressoBack',x:E.x+E.nz*off-E.nx*.12,z:E.z-E.nx*off-E.nz*.12,nx:E.nx,nz:E.nz,w:3,d:5.5,gh:2.8,dh:.8,k:{wall:0xf4a294,wallE:0x40241e,floor:0xeee4da,floorE:0x2a2420,counter:0x3a2620,top:0xf4f0ea,table:0xfafafa,chair:0xff8fb0,frame:0x2b1d18,board:'#3a2620',boardInk:'#ffc2d4'}});
    // 세로 돌출 간판: 벽에서 튀어나와 골목 양쪽에서 보임(밤엔 분홍 네온)
    const vs=col=>B(tex(64,256,(x,w,h)=>{x.fillStyle='#3a2620';x.fillRect(0,0,w,h);if(col!=='#fff'){x.shadowColor='#ff4f8a';x.shadowBlur=10}x.save();x.translate(w/2,h/2);x.rotate(Math.PI/2);x.font='bold 40px '+KF;x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';x.fillText('banapresso',0,2);x.restore()}),{side:THREE.DoubleSide});
    bx(.06,.06,.7,C(0x222222),1.9,3.9,.35);bx(.06,.06,.7,C(0x222222),1.9,2.3,.35);
    const vd=pl(.5,2,vs('#fff'),1.9,3.1,.75);vd.rotation.y=Math.PI/2;R.day.push(vd);
    const vn=pl(.5,2,vs('#ffa6c4'),1.9,3.1,.751);vn.rotation.y=Math.PI/2;vn.visible=false;R.night.push(vn);
    done.banapressoBack=E}
  // 놀란치킨 강남역점(서초대로74길 29 1층 = 서초파라곤, 뒤편 강남대로55길 쪽 면 북쪽 끝 약 14m, 바나프레소 후문 쪽). 2026-12-10 사용자 선택 시안 seoul_nolan 1번(실제 사진 못 찾음):
  // 노란 띠 + 빨간 굵은 "놀란치킨" + 흰 닭·"마늘·어니언", 아래는 밝은 홀 유리(탁자)와 가운데 문
  E=roadEdge(-7,316,'Gangnam-daero 55-gil');
  if(E){const NW=14,off=(-7.8-E.x)*E.nz-(315-E.z)*E.nx,{g,pl}=mk(E,off);
    pl(NW,1.2,B(tex(1024,88,(x,w,h)=>{x.fillStyle='#ffd21f';x.fillRect(0,0,w,h);x.font='900 64px '+KR;x.fillStyle='#d6201c';x.textAlign='center';x.textBaseline='middle';x.fillText('놀란치킨',w*.42,h/2+3);
      const cx=w*.7,cy=h/2+4;x.fillStyle='#fff';x.beginPath();x.arc(cx,cy,22,0,7);x.fill();x.beginPath();x.arc(cx+20,cy-16,14,0,7);x.fill();x.fillStyle='#f08a1c';x.beginPath();x.moveTo(cx+32,cy-20);x.lineTo(cx+44,cy-15);x.lineTo(cx+32,cy-10);x.fill();
      x.fillStyle='#e02020';x.beginPath();x.moveTo(cx+12,cy-28);x.lineTo(cx+16,cy-40);x.lineTo(cx+21,cy-31);x.lineTo(cx+26,cy-41);x.lineTo(cx+29,cy-28);x.fill();x.fillStyle='#222';x.beginPath();x.arc(cx+24,cy-19,2.5,0,7);x.fill();
      x.font='bold 26px '+KR;x.fillStyle='#d6201c';x.fillText('마늘·어니언',w*.86,h/2+3)})),0,4.8,.1);
    pl(NW-.4,3.2,B(tex(512,100,(x,w,h)=>{x.fillStyle='#ffe2a8';x.fillRect(0,0,w,h);x.fillStyle='#b5652a';for(let i=0;i<14;i++){const xx=14+i*36;if(xx>226&&xx<290)continue;x.fillRect(xx,58,22,5);x.fillRect(xx+9,63,4,30)}
      x.fillStyle='#2b2420';for(let i=1;i<6;i++)x.fillRect(i*w/6-2,0,4,h);x.fillStyle='#222';x.fillRect(236,24,44,76);x.fillStyle='#fff1cf';x.fillRect(241,28,34,72)})),0,1.75,.08);{const o=g.children[g.children.length-1];g.remove(o)}
    walkIn(X,X.scene,{name:'nolan',x:E.x+E.nz*off-E.nx*.12,z:E.z-E.nx*off-E.nz*.12,nx:E.nx,nz:E.nz,w:NW-.4,d:7,gh:3.6,k:{wall:0xffe2a8,wallE:0x40301a,floor:0xcdb894,floorE:0x241c10,counter:0xd6201c,table:0xb5652a,chair:0x7a3a14,board:'#ffd21f',boardInk:'#d6201c'}});
    done.nolan=E}
  // 맥도날드 서초뱅뱅점(강남대로 305 현대렉시온 1층, 2026-12-09 사용자 승인 시안 seoul_mcd 2번, 사용자가 보낸 실제 사진 docs/mockups/seoul_mcd_ref.jpg)
  // 짙은 회색 줄무늬 띠(McCafé·노란 M·흰 McDonald's) / 나무 판 벽 / 검은 띠(McCafé·M) 아래 유리 앞면, 창 안 메뉴 사진 5장, 유리 문
  E=roadEdge(278,873,'Gangnam-daero');
  if(E){const {pl}=mk(E,0),MW=Math.min(14,E.len-1);
    pl(MW+2,1.6,B(tex(512,64,(x,w,h)=>{x.fillStyle='#4a4b4e';x.fillRect(0,0,w,h);x.fillStyle='#5c5d60';for(let i=0;i<8;i++)x.fillRect(0,4+i*8,w,2);
      x.textBaseline='middle';x.textAlign='left';x.font='italic bold 18px Georgia,serif';x.fillStyle='#fff';x.fillText('McCafé',120,34);
      x.font='900 40px Arial,sans-serif';x.fillStyle='#ffbc0d';x.fillText('M',196,34);x.font='900 30px "Arial Black",Arial,sans-serif';x.fillStyle='#fff';x.fillText("McDonald's",240,35)})),0,6.1,.12);
    const wood=B(tex(256,128,(x,w,h)=>{x.fillStyle='#9c5a32';x.fillRect(0,0,w,h);for(let i=0;i<32;i++){x.fillStyle=i%3?'#8a4c2c':'#a86438';x.fillRect(0,i*4,w,1.5)}})),GW=MW-2.4;
    pl(MW,2.3,wood,0,4.15,.04);for(const sg of [-1,1])pl(1.2,3,wood,sg*(GW/2+.6),1.5,.04);   // 나무 판 벽(가운데 유리 자리는 비움)
    pl(GW,.6,B(tex(256,24,(x,w,h)=>{x.fillStyle='#1d1d1f';x.fillRect(0,0,w,h);x.textBaseline='middle';x.font='italic bold 12px Georgia,serif';x.fillStyle='#fff';x.fillText('McCafé',96,13);x.font='900 20px Arial,sans-serif';x.fillStyle='#ffbc0d';x.fillText('M',150,13)})),0,3.3,.08);
    walkIn(X,X.scene,{name:'mcdonalds',x:E.x-E.nx*.12,z:E.z-E.nz*.12,nx:E.nx,nz:E.nz,w:GW,d:8,gh:3,k:{wall:0xf2ece2,wallE:0x3a342c,floor:0x6a5444,floorE:0x1a120c,counter:0x1d1d1f,top:0xdddddd,table:0x9c5a32,chair:0xffbc0d,frame:0x1d1d1f,board:'#1d1d1f',boardInk:'#ffbc0d'}});   // 2026-12-11 사용자 선택: 창 그림 대신 걸어 들어가는 가게
    done.mcdonalds=E}
  window.__shops4=done;return R}
function shops3(X){const THREE=X.THREE,KF='"Arial","Helvetica",sans-serif',done={};
  const tex=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const B=(map)=>new THREE.MeshBasicMaterial({map});
  const mk=(E)=>{const g=new THREE.Group();g.position.set(E.x,0,E.z);g.rotation.y=Math.atan2(E.nx,E.nz);X.scene.add(g);
    const pl=(w,h,m,y,z)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(0,y,z);g.add(o);return o};return {g,pl}};
  const txt=(x,w,h,s,font,col,ls)=>{x.font=font;x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';if(ls&&'letterSpacing' in x)x.letterSpacing=ls;x.fillText(s,w/2,h/2+2)};
  const shopFront=(pl,W,signTex,winTex,wallCol,E,k,nm)=>{pl(W+.6,1.9,new THREE.MeshBasicMaterial({color:wallCol}),4.55,.02);pl(W,1.1,B(signTex),4.8,.1);   // 간판은 엔진 1층 선반(4m) 위
    walkIn(X,X.scene,{name:nm,x:E.x-E.nx*.12,z:E.z-E.nz*.12,nx:E.nx,nz:E.nz,w:W,d:7,gh:3.6,k})};   // 2026-12-11 사용자 선택: 창 그림 대신 걸어 들어가는 가게
  // 지오다노: 남색 띠 + 흰 글자, 창 안 마네킹 3개(빨강·흰·파랑 옷)
  let E=roadEdge(...W2(127.0258541,37.5004779),'Gangnam-daero');
  if(E){const W=Math.min(10,E.len-1),{pl}=mk(E);
    shopFront(pl,W,tex(512,56,(x,w,h)=>{x.fillStyle='#14275a';x.fillRect(0,0,w,h);txt(x,w,h,'GIORDANO','900 34px '+KF,'#fff','6px')}),
      tex(320,112,(x,w,h)=>{x.fillStyle='#ffe7c4';x.fillRect(0,0,w,h);x.fillStyle='#f3d6ae';x.fillRect(0,96,w,16);
        ['#d7262e','#f4f1ea','#1f5fbf'].forEach((c,i)=>{const cx=70+i*90;x.fillStyle='#d9c2a8';x.beginPath();x.arc(cx,24,9,0,7);x.fill();x.fillStyle=c;x.fillRect(cx-13,34,26,36);x.fillStyle='#333';x.fillRect(cx-10,70,8,26);x.fillRect(cx+2,70,8,26)})}),0xe8e4dc,E,{wall:0xf2eee6,wallE:0x3a3834,floor:0xcfc8bc,floorE:0x1e1c18,counter:0x14275a,top:0xeeeeee,rack:1,frame:0x14275a,board:'#14275a',boardInk:'#fff'},'giordano');done.giordano=E}
  // 파이브가이즈: 흰 간판 + 빨간 글자, 위아래 빨강·흰 체크 띠, 빨간 창틀, 창 안 빨간 종이봉투
  E=roadEdge(...W2(127.0255524,37.5011620),'Gangnam-daero');
  if(E){const W=Math.min(10,E.len-1),{pl}=mk(E),red=new THREE.MeshBasicMaterial({color:0xd7262e});
    const chk=tex(256,8,(x,w,h)=>{for(let i=0;i<64;i++){x.fillStyle=i%2?'#fff':'#d7262e';x.fillRect(i*4,0,4,4);x.fillStyle=i%2?'#d7262e':'#fff';x.fillRect(i*4,4,4,4)}});
    shopFront(pl,W,tex(512,56,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);txt(x,w,h,'FIVE GUYS','900 38px '+KF,'#d7262e')}),
      tex(320,112,(x,w,h)=>{x.fillStyle='#ffe2b8';x.fillRect(0,0,w,h);x.fillStyle='#f0cfa0';x.fillRect(0,80,w,32);for(let i=0;i<8;i++){x.fillStyle='#d7262e';x.fillRect(18+i*38,58,22,22);x.fillStyle='#fff';x.fillRect(18+i*38,52,22,6)}}),0xf4f1ea,E,{wall:0xf4f1ea,wallE:0x3c3a36,floor:0xb8a890,floorE:0x1c1810,counter:0xd7262e,top:0xeeeeee,table:0xd7262e,chair:0xf4f1ea,frame:0xd7262e,board:'#d7262e',boardInk:'#fff'},'fiveguys');
    pl(W,.35,B(chk),5.5,.11);pl(W,.35,B(chk),4.08,.11);
    done.fiveguys=E}   // 빨간 창틀은 걸어 들어가는 가게의 창틀(frame) 색으로
  // CGV: 높은 곳 빨간 상자 간판, 영화 포스터 3장, 1층 매표 창
  E=roadEdge(...W2(127.0263548,37.5016555),'Gangnam-daero');
  if(E){const {g,pl}=mk(E),H=Math.max(20,E.h);
    const sg=new THREE.Mesh(new THREE.BoxGeometry(10,4.2,.6),new THREE.MeshBasicMaterial({color:0xe71a0f}));sg.position.set(0,H-4,.3);g.add(sg);
    pl(9,3.4,B(tex(256,96,(x,w,h)=>{x.fillStyle='#e71a0f';x.fillRect(0,0,w,h);txt(x,w,h,'CGV','900 78px '+KF,'#fff')})),H-4,.61);
    const P=[['#1f5fbf','#9fd8ff'],['#c2185b','#ffd1e6'],['#f2a30a','#fff2c0']];
    P.forEach(([a,b],i)=>{pl(3.6,6.2,B(tex(96,160,(x,w,h)=>{const gr=x.createLinearGradient(0,0,0,h);gr.addColorStop(0,a);gr.addColorStop(1,'#111');x.fillStyle=gr;x.fillRect(0,0,w,h);
      x.fillStyle=b;x.beginPath();x.arc(w/2,62,22+i*3,0,7);x.fill();x.fillRect(16,118,w-32,8);x.fillRect(26,132,w-52,6)})),Math.min(H-10,15),.15).position.x=(i-1)*4.2});
    shopFront(pl,8,tex(512,56,(x,w,h)=>{x.fillStyle='#e71a0f';x.fillRect(0,0,w,h);txt(x,w,h,'CGV  CINEMA','900 34px '+KF,'#fff','4px')}),
      tex(320,112,(x,w,h)=>{x.fillStyle='#ffd2c8';x.fillRect(0,0,w,h);txt(x,w,52,'TICKETS','bold 30px '+KF,'#e71a0f');x.fillStyle='#e8b8ac';for(let i=0;i<4;i++)x.fillRect(20+i*75,64,60,40)}),0xd8d4d0,E,{wall:0x2a1e22,wallE:0x30101a,floor:0x7a1a1a,floorE:0x200404,counter:0xe71a0f,top:0x222222,empty:1,frame:0x1a1a1a,board:'#111',boardInk:'#e71a0f'},'cgv');done.cgv=E}
  window.__shops3=done}}
// ---------- 먼 탑 3개 (2026-12-08 사용자 승인 시안 docs/mockups/seoul_far_towers.html 3번: 실제 색 + 빨간 항공 불·꼭대기 빛) ----------
// 롯데월드타워(동 7km)·N서울타워(남산 위, 북 7km)·63빌딩(서 9km). 안개(330m)·카메라(1600m) 밖이라 진짜 자리에 못 둔다 →
// 하늘 다음 첫째로 그리고(깊이 안 씀) 건물·땅이 그 위를 덮는다. 매 프레임 카메라에서 진짜 방향으로 FD(1000m, 하늘 공 1100m 안)에 두고 FD/진짜 거리만큼 줄이되 1.5배(진짜 크기면 손톱만 해서). 판은 늘 카메라를 본다
{const ini=CX.init,FD=1000;let FT=null;
CX.init=X=>{ini(X);const THREE=X.THREE;
  const B=c=>new THREE.MeshBasicMaterial({color:c,fog:false,depthTest:false,depthWrite:false}),M={gold:B(0xd9b45a),goldT:B(0xf0d488),silver:B(0xb8c4d8),silverT:B(0xe6ecf6),slit:B(0x2a1d52),hill:B(0x1c1636),shaft:B(0xd8dce6),deck:B(0x6a5aa0),band:B(0xffe08a),red:B(0xff3344),top:B(0xfff6d8)};
  const shp=(pts,mat,z)=>{const sh=new THREE.Shape();sh.moveTo(pts[0][0],pts[0][1]);for(const q of pts.slice(1))sh.lineTo(q[0],q[1]);const m=new THREE.Mesh(new THREE.ShapeGeometry(sh,8),mat);m.position.z=z||0;return m};
  const box=(w,h,y,mat,z)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat);m.position.set(0,y+h/2,z||0);return m};
  const dot=(r,y,mat,z)=>{const m=new THREE.Mesh(new THREE.CircleGeometry(r,12),mat);m.position.set(0,y,z||0);return m};
  const T=[];const add=(lon,lat,base,parts,lights)=>{const g=new THREE.Group();for(const p of parts)g.add(p);g.scale.setScalar(1);let n=0;g.frustumCulled=false;for(const o of g.children){o.frustumCulled=false;o.renderOrder=-.9+(n++)*.001}   // 하늘 바로 다음, 다른 모든 것보다 먼저 그려 가까운 건물·땅이 덮는다
   X.scene.add(g);T.push({g,x:(lon-127.0276)*88316,z:-(lat-37.49795)*110574,base,lights})};
  // 롯데월드타워 555m: 가운데 세로 틈으로 나뉜 은빛 두 쪽, 꼭대기로 갈수록 좁고 뾰족
  const lr=[box(4,540,0,M.slit,-.2),dot(5,566,M.red,1),box(10,14,538,M.top,.5)];
  for(const s of [-1,1]){lr.push(shp([[s*2,0],[s*34,0],[s*13,505],[s*2,555]],M.silver));lr.push(shp([[s*2,420],[s*17,420],[s*13,505],[s*2,555]],M.silverT,.2))}
  add(127.1025,37.5126,0,lr,[lr[1],lr[2]]);
  // N서울타워: 어두운 남산(262m) 위 흰 탑 236m, 전망대 띠 불빛, 빨간 꼭대기 불
  const ns=[];{const P=[[-900,-5]];for(let i=0;i<=24;i++){const t=i/24,x=-900+1800*t;P.push([x,262*Math.pow(Math.sin(Math.PI*t),1.6)])}P.push([900,-5]);ns.push(shp(P,M.hill))}
  ns.push(box(10,236,262,M.shaft,.3),box(36,22,262+130,M.deck,.6),box(36,6,262+142,M.band,.9),box(3,40,262+236,M.shaft,.3),dot(5,262+278,M.red,1.2));
  add(126.9882,37.5512,0,ns,[ns[3],ns[5]]);
  // 63빌딩 249m: 금빛 유리, 위로 살짝 좁아지는 판
  const sx=[shp([[-34,0],[34,0],[26,249],[-24,240]],M.gold),shp([[-30,180],[29,180],[26,249],[-24,240]],M.goldT,.2),dot(4,258,M.red,.6)];
  add(126.9402,37.5198,0,sx,[sx[2]]);
  FT={T,X,M,cam:X.camera,fc:new THREE.Color(),c:new THREE.Color(),base:{gold:0xd9b45a,goldT:0xf0d488,silver:0xb8c4d8,silverT:0xe6ecf6,hill:0x1c1636,shaft:0xd8dce6,deck:0x6a5aa0},k:0};window.__farT=T}
const tk=CX.tick;CX.tick=(dt,T0)=>{tk(dt,T0);if(!FT)return;const cam=FT.cam,cp=cam.position;
  for(const t of FT.T){const dx=t.x-cp.x,dz=t.z-cp.z,d=Math.hypot(dx,dz)||1,s=FD/d;t.g.position.set(cp.x+dx*s,cp.y+(t.base-cp.y)*s,cp.z+dz*s);t.g.scale.setScalar(s*1.5);t.g.rotation.y=Math.atan2(-dx,-dz);t.g.visible=d>1500}
  const night=FT.X.ENV&&FT.X.ENV.night,on=night&&(performance.now()%2000)<1200;for(const t of FT.T)for(const l of t.lights)l.visible=night?(l.material===FT.M.red?on:true):l.material===FT.M.red;
  if((FT.k-=dt)>0)return;FT.k=1;const fog=FT.X.scene.fog;if(!fog)return;FT.fc.copy(fog.color);const L=FT.X.ENV.last,br=Math.max(.35,Math.min(1,(L?L.hi:1)/1.3));   // 1초마다: 하늘 밝기만큼 어둡게, 안개 색으로 조금 흐리게
  for(const k in FT.base)FT.M[k].color.copy(FT.c.setHex(FT.base[k]).multiplyScalar(k==='hill'?1:br).lerp(FT.fc,night?.25:.4))}}
// ---------- 서초우성5차 (2026-12-09 사용자 승인 시안 docs/mockups/seoul_woosung.html 1번, 실제 사진 seoul_woosung_ref.jpg) ----------
// 자리: 서초대로74길 30, 지도의 긴 아파트 동(가운데 약 x-89 z339, 64m). 흰 복도식 벽(층마다 난간 줄·창·실외기), 끝벽 분홍 판 2장·흰 꽃·검은 "우성5차"·동 번호(남쪽 502, 북쪽 501), 1층 붉은 벽돌 띠
{let WM=null;
const wsMats=X=>{if(WM)return WM;const THREE=X.THREE;let sd=5;const r=()=>(sd=sd*16807%2147483647)/2147483647;
  const T=(c,rx,ry)=>{const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx||1,ry||1);t.anisotropy=X.aniso;return t};
  // 긴 벽: 8칸(4.2m)×8층(2.85m) 한 장
  const [a,x]=X.cnv(512,352),[b,y]=X.cnv(512,352);x.fillStyle='#efeee9';x.fillRect(0,0,512,352);y.fillStyle='#000';y.fillRect(0,0,512,352);
  for(let f=0;f<8;f++){const y0=f*44;x.fillStyle='#c2c5c8';x.fillRect(0,y0+40,512,4);x.fillStyle='#b0b4b8';x.fillRect(0,y0+16,512,2);
    for(let c=0;c<8;c++){const x0=c*64;x.fillStyle='#6f8aa3';x.fillRect(x0+10,y0+18,36,18);x.fillStyle='rgba(255,255,255,.3)';x.fillRect(x0+10,y0+18,36,3);
      if(r()<.25){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.5;y.fillRect(x0+10,y0+18,36,18);y.globalAlpha=1}
      if(r()<.45){x.fillStyle='#dcdcd6';x.fillRect(x0+50,y0+24,11,10);x.fillStyle='#9a9a96';x.fillRect(x0+52,y0+26,7,6)}}}
  // 끝벽: 16m×64m 한 장, 동 번호마다
  const end=num=>{const [c,g]=X.cnv(256,1024),[e,h]=X.cnv(256,1024);g.fillStyle='#f1f0ec';g.fillRect(0,0,256,1024);h.fillStyle='#000';h.fillRect(0,0,256,1024);
    g.fillStyle='#c9cbcd';g.fillRect(0,0,14,1024);g.fillRect(242,0,14,1024);
    for(let f=0;f<22;f++){const yy=1024-(f+1)*46.5+14;g.fillStyle='#6f8aa3';g.fillRect(24,yy,22,18);if(r()<.35){h.fillStyle='#ffd9a0';h.fillRect(24,yy,22,18)}}   // 끝벽 왼쪽 작은 창 한 줄
    const Y=v=>1024*(1-v);g.fillStyle='#e6b6a5';g.fillRect(56,Y(.80),180,Y(.70)-Y(.80));g.fillRect(56,Y(.60),180,Y(.50)-Y(.60));
    g.fillStyle='#fff';const fx=110,fy=Y(.555);for(let i=0;i<5;i++){const t=i/5*6.283;g.beginPath();g.ellipse(fx+Math.cos(t)*14,fy+Math.sin(t)*14,10,6,t,0,6.283);g.fill()}
    g.strokeStyle='#fff';g.lineWidth=4;g.beginPath();g.moveTo(fx,fy);g.quadraticCurveTo(fx+45,fy+22,fx+90,fy-28);g.stroke();g.beginPath();g.arc(fx+90,fy-32,8,0,6.283);g.fill();
    g.fillStyle='#222';g.textAlign='center';g.font='900 40px '+KF;['우','성','5','차'].forEach((ch,i)=>g.fillText(ch,150,Y(.965)+i*44));
    g.font='900 54px '+KF;g.fillText(num,146,Y(.64));g.font='900 44px '+KF;g.fillText(num,146,Y(.10));
    const L=new THREE.MeshLambertMaterial({map:T(c),emissive:0xffffff,emissiveMap:T(e)});return L};
  const L=o=>new THREE.MeshLambertMaterial(o);
  return WM={long:L({map:T(a),emissive:0xffffff,emissiveMap:T(b)}),e501:end('501'),e502:end('502'),roof:L({color:0xc4c3bd}),brick:L({color:0x9c4f3c})}};
const wsBuild=(b,X)=>{const THREE=X.THREE,M=wsMats(X),f=footAxis(b.pts),h=b.h;if(Math.sin(f.ang)<0)f.ang+=Math.PI;const ca=Math.cos(f.ang),sa=Math.sin(f.ang);   // u+가 늘 남쪽이 되게
  // 축: u = 동 긴 방향(+ 남쪽), v = 옆(+ 동쪽 서초대로74길 쪽). 2026-12-09 사용자 승인 시안 seoul_woosung2 A1: 502동(지도에 이미 있던 남쪽 ㄱ자 동), 동쪽 지상주차장, 북쪽 놀이터, 벽돌+흰 울타리 담
  const W=(u,v)=>[f.x+ca*u+sa*v,f.z+sa*u-ca*v];
  const longM=(len,hh)=>{const m=M.long.clone();m.map=M.long.map.clone();m.emissiveMap=M.long.emissiveMap.clone();m.map.needsUpdate=m.emissiveMap.needsUpdate=true;m.map.repeat.set(len/33.6,hh/22.8);m.emissiveMap.repeat.copy(m.map.repeat);return m};
  const dong=(u,len,hh,end)=>{const [cx,cz]=W(u,0),L=longM(len,hh);
    const o=new THREE.Mesh(new THREE.BoxGeometry(len,hh,f.d),[end,end,M.roof,M.roof,L,L]);o.position.set(cx,hh/2,cz);o.rotation.y=-f.ang;X.CUR.add(o);
    const br=new THREE.Mesh(new THREE.BoxGeometry(len+.5,1.3,f.d+.5),M.brick);br.position.set(cx,.65,cz);br.rotation.y=-f.ang;X.CUR.add(br);
    const pr=new THREE.Mesh(new THREE.BoxGeometry(len+.3,.9,f.d+.3),M.roof);pr.position.set(cx,hh+.45,cz);pr.rotation.y=-f.ang;X.CUR.add(pr)};
  dong(0,f.w,h,M.e501);                                   // 지도에 있는 긴 동 = 501(23층)
  const u502=66;                                          // 502동(지도의 ㄱ자 동, ws502Build가 그림) 가운데 자리
  // 바닥 판·상자 모으기(축 기준 상자 → 세계)
  const G={};const put=(k,geo)=>(G[k]=G[k]||[]).push(geo);
  const bx=(k,su,sy,sv,u,y,v)=>{const [x,z]=W(u,v);put(k,new THREE.BoxGeometry(su,sy,sv).rotateY(-f.ang).translate(x,y,z))};
  // 동쪽 주차장: 아스팔트 + 흰 칸 선 + 세워 둔 차 두 줄
  const pu0=-f.w/2-2,pu1=u502-21;bx('asph',pu1-pu0,.06,17,(pu0+pu1)/2,.03,19);
  let k=0;for(let u=pu0+1.4;u<pu1-1.4;u+=2.6){bx('line',.12,.07,5,u-1.3,.04,23);bx('line',.12,.07,5,u-1.3,.04,15);
    for(const v of [23,15]){if(((k*7+(v>20?3:0))%5)===0){k++;continue}const c=['cw','ck','cs','cr','cw','ck'][(k*5+v)%6];k++;
      bx(c,1.8,1.1,4.4,u,.75,v);bx(c,1.6,.6,2.3,u,1.55,v+(v>20?.3:-.3));bx('cg',1.62,.45,2.1,u,1.55,v+(v>20?.3:-.3))}}
  // 북쪽 놀이터: 초록 고무 바닥, 주황 모래, 파란 공 집, 주황 로켓 미끄럼틀, 노란 흔들 놀이
  const g0=-f.w/2-16;bx('grn',22,.08,26,g0,.04,1);bx('sand',12,.1,14,g0,.06,1);
  { const [x,z]=W(g0-3,-4);put('blue',new THREE.SphereGeometry(1.6,12,8).translate(x,1.7,z));const [rx,rz]=W(g0+3,5);put('org',new THREE.CylinderGeometry(.9,.9,4,10).translate(rx,2,rz));put('org',new THREE.ConeGeometry(1.1,1.6,10).translate(rx,4.8,rz));
    bx('sld',1,.25,5,g0+3,1.4,9);for(const [u,v] of [[g0-6,6],[g0-2,8],[g0+5,-6]]){const [sx,sz]=W(u,v);put('yel',new THREE.SphereGeometry(.45,8,6).translate(sx,.6,sz))}}
  // 서쪽 나무 줄
  for(let u=-f.w/2;u<u502+15;u+=8){const [x,z]=W(u,-17.5);put('trunk',new THREE.CylinderGeometry(.18,.22,2.2,6).translate(x,1.1,z));put('leaf',new THREE.SphereGeometry(2.2,8,6).translate(x,3.4,z))}
  // 담: 단지 땅(OSM 서초우성5차아파트)을 2% 안으로, 동쪽 길가 입구 8m 비움. 붉은 벽돌 아랫단 0.6m + 흰 쇠 울타리 1.8m
  const LOT=[[-140,275],[-83,254],[-18,419],[-78,439]],C=[-79,347],IN=LOT.map(p=>[p[0]+(C[0]-p[0])*.03,p[1]+(C[1]-p[1])*.03]);const [gx,gz]=W(0,30);
  for(let i=0;i<4;i++){const A=IN[i],B=IN[(i+1)%4],dx=B[0]-A[0],dz=B[1]-A[1],L=Math.hypot(dx,dz),an=Math.atan2(dz,dx);
    let t0=-1,t1=-1;if(i===1){const t=((gx-A[0])*dx+(gz-A[1])*dz)/(L*L);t0=t-4/L;t1=t+4/L}
    const seg=(s0,s1)=>{if(s1-s0<=0)return;const l=(s1-s0)*L,m=(s0+s1)/2,x=A[0]+dx*m,z=A[1]+dz*m;
      put('wb',new THREE.BoxGeometry(l,.6,.35).rotateY(-an).translate(x,.3,z));
      for(const y of [1.1,1.75])put('fen',new THREE.BoxGeometry(l,.06,.06).rotateY(-an).translate(x,y,z));
      for(let d=0;d<=l;d+=.9){const q=s0+d/L;put('fen',new THREE.BoxGeometry(.05,1.2,.05).translate(A[0]+dx*q,1.2,A[1]+dz*q))}
      for(let d=0;d<=l;d+=1.2){const q=s0+d/L;CX.solids.push([A[0]+dx*q,A[1]+dz*q,.4])}};
    if(t0<0)seg(0,1);else{seg(0,t0);seg(t1,1)}}
  const MM={asph:0x55575b,line:0xe8e8e8,cw:0xe6e6e4,ck:0x26282c,cs:0x9aa3aa,cr:0xa8302a,cg:0x2a3440,grn:0x3f9a5c,sand:0xd88a4a,blue:0x2d7fc0,org:0xe07a32,sld:0x8bbf3a,yel:0xf0c330,trunk:0x5a4030,leaf:0x2f7d45,wb:0x9c4f3c,fen:0xf2f2f0};
  for(const key in G)X.CUR.add(new THREE.Mesh(merge(THREE,G[key]),new THREE.MeshLambertMaterial({color:MM[key]})));
  window.__woosung={x:f.x,z:f.z,ang:f.ang,w:f.w,d:f.d,h,u502};return true};
// 502동: 지도의 남쪽 ㄱ자 건물(가운데 약 x-64 z401, 61m). 벽은 501과 같은 복도식 무늬, 남쪽 벽 동쪽 끝에 끝벽 그림(우성5차·502)
const ws502Build=(b,X)=>{const THREE=X.THREE,M=wsMats(X),P=b.pts,h=b.h;let cx=0,cz=0;for(const p of P){cx+=p[0];cz+=p[1]}cx/=P.length;cz/=P.length;
  if(!M.l502){const m=M.long.clone();m.map=M.long.map.clone();m.emissiveMap=M.long.emissiveMap.clone();m.map.needsUpdate=m.emissiveMap.needsUpdate=true;m.map.repeat.set(1/33.6,1/22.8);m.emissiveMap.repeat.copy(m.map.repeat);M.l502=m}
  const o=new THREE.Mesh(extrude(THREE,P,cx,cz,h),[M.roof,M.l502]);o.position.set(cx,0,cz);X.CUR.add(o);
  const br=new THREE.Mesh(extrude(THREE,P,cx,cz,1.3),M.brick);br.position.set(cx,0,cz);br.scale.set(1.02,1,1.02);X.CUR.add(br);
  // 남쪽을 보는 가장 긴 벽 → 그 동쪽 끝 14m에 끝벽 그림
  let best=null;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);let nx=dz/L,nz=-dx/L;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2;if((mx+nx-cx)**2+(mz+nz-cz)**2<(mx-cx)**2+(mz-cz)**2){nx=-nx;nz=-nz}
    if(nz>.5&&(!best||L>best.L))best={a,c,L,nx,nz}}
  if(best){let {a,c,L,nx,nz}=best;if(a[0]>c[0])[a,c]=[c,a];const ux=(c[0]-a[0])/L,uz=(c[1]-a[1])/L,ew=Math.min(14,L),mx=c[0]-ux*ew/2+nx*.15,mz=c[1]-uz*ew/2+nz*.15;
    const pl=new THREE.Mesh(new THREE.PlaneGeometry(ew,h),M.e502);pl.position.set(mx,h/2,mz);pl.rotation.y=Math.atan2(nx,nz);X.CUR.add(pl);window.__ws502={mx,mz,nx,nz,h,ew}}
  return true};
const is502=b=>{if(b.h<50||b.h>75)return false;let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;return Math.hypot(x+63.8,z-401.3)<6};
const isWS=b=>{if(b.h<50||b.h>80)return false;let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;return Math.hypot(x+88.8,z-339.3)<8};
const cb=CX.building;CX.building=(b,X)=>isWS(b)?wsBuild(b,X):is502(b)?ws502Build(b,X):cb(b,X)}
// ---------- 래미안 에스티지S 201~205동·리더스원 109~112동 (2026-12-09 사용자 승인 시안 docs/mockups/seoul_woosung2.html B1, 리더스원 사진 seoul_raemian_ref.jpg) ----------
// 흰 벽 + 짙은 회색 세로 띠, 층마다 유리 줄, 꼭대기 층층이 유리 왕관, 1층 필로티(안으로 들어간 짙은 바닥층 + 흰 기둥). 리더스원 112동 앞 사임당로 남쪽에 회색 긴 지붕 문주 "RAEMIAN"
// 지도 건물 가운데(OSM 동 번호): 에스티지S 201(-105,497) 202(-33,474) 203(-15,522) 204(4,575) 205(-76,550), 리더스원 109(71,754) 110(-14,722) 111(54,700) 112(37,651) 103(133,913) 104(48,882) 105(119,864) 106(31,830) 107(101,810) 108(-1,774)(101·102는 지도에 없음), 서초에스티지 101(-198,543) 102(-254,554) 103(-243,602) 104(-176,591) — 2026-12-09 사용자 선택으로 같은 모양
{let RM=null;const RAE=[[-105,497],[-33,474],[-15,522],[4,575],[-76,550],[71,754],[-14,722],[54,700],[37,651],[133,913],[48,882],[119,864],[31,830],[101,810],[-1,774],[-198,543],[-254,554],[-243,602],[-176,591]],RNUM=['201','202','203','204','205','109','110','111','112','103','104','105','106','107','108','101','102','103','104'];
const ctr=P=>{let x=0,z=0;for(const p of P){x+=p[0];z+=p[1]}return [x/P.length,z/P.length]};
const isRae=b=>{if(b.h<60)return -1;const [x,z]=ctr(b.pts);return RAE.findIndex(q=>Math.hypot(x-q[0],z-q[1])<6)};
const raeMats=X=>{if(RM)return RM;const THREE=X.THREE;let sd=11;const r=()=>(sd=sd*16807%2147483647)/2147483647;
  const T=c=>{const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(1/12,1/23.2);t.anisotropy=X.aniso;return t};
  // 벽 한 장 = 12m × 8층(2.9m): 왼쪽 1.7m 짙은 회색 띠, 나머지 층마다 유리 줄(흰 창틀)
  const [a,x]=X.cnv(512,352),[e,y]=X.cnv(512,352);x.fillStyle='#eceff1';x.fillRect(0,0,512,352);y.fillStyle='#000';y.fillRect(0,0,512,352);
  x.fillStyle='#5d6670';x.fillRect(0,0,72,352);
  for(let f=0;f<8;f++){const y0=f*44;x.fillStyle='#d4d8dc';x.fillRect(72,y0+40,440,4);x.fillStyle='#4f5761';x.fillRect(16,y0+12,40,22);
    for(let c=0;c<8;c++){const x0=84+c*53;x.fillStyle='#8fa9c0';x.fillRect(x0,y0+10,47,26);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(x0,y0+10,47,4);
      if(r()<.28){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.5;y.fillRect(x0,y0+10,47,26);y.globalAlpha=1}}}
  const L=o=>new THREE.MeshLambertMaterial(o);
  return RM={wall:L({map:T(a),emissive:0xffffff,emissiveMap:T(e)}),roof:L({color:0xc9cdd1}),vc:L({vertexColors:true})}};
// 색을 꼭짓점에 넣어 한 덩어리로 합침(동마다 그리기 1번)
const mergeC=(THREE,list)=>{const P=[],N=[],C=[];for(let [g,hex] of list){if(g.index)g=g.toNonIndexed();const c=new THREE.Color(hex),n=g.attributes.position.count;P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);for(let i=0;i<n;i++)C.push(c.r,c.g,c.b)}
  const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(P,3));G.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));G.setAttribute('color',new THREE.Float32BufferAttribute(C,3));return G};
const raeBuild=(b,X,idx)=>{const THREE=X.THREE,M=raeMats(X),P=b.pts,h=b.h,[cx,cz]=ctr(P),PL=4.5;
  const body=new THREE.Mesh(extrude(THREE,P,cx,cz,h-PL).translate(0,PL,0),[M.roof,M.wall]);body.position.set(cx,0,cz);X.CUR.add(body);
  const parts=[];const ring=(s,y0,y1,hex)=>{const g=extrude(THREE,P,cx,cz,y1-y0);g.scale(s,1,s);g.translate(0,y0,0);parts.push([g,hex])};
  ring(.86,0,PL,0x3a3f46);                                // 필로티: 안으로 들어간 짙은 바닥층
  for(let i=0;i<P.length;i++){const p=P[i];parts.push([new THREE.BoxGeometry(.8,PL,.8).translate((p[0]-cx)*.96,PL/2,(p[1]-cz)*.96),0xeceff1])}   // 모서리 흰 기둥
  ring(1.01,PL-.4,PL,0xd4d8dc);                           // 2층 바닥 띠
  ring(.97,h,h+5,0x4a6a86);ring(.6,h+5,h+9,0x6f93b2);ring(.63,h+9,h+9.4,0xe6ecf0);   // 꼭대기 유리 왕관 두 단 + 흰 테
  const o=new THREE.Mesh(mergeC(THREE,parts),M.vc);o.position.set(cx,0,cz);X.CUR.add(o);
  // 동 번호: 가장 긴 벽 두 곳(서로 다른 쪽) 꼭대기 아래에 짙은 회색 숫자
  const E=[];for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],l=Math.hypot(dx,dz);let nx=dz/l,nz=-dx/l;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2;if((mx+nx-cx)**2+(mz+nz-cz)**2<(mx-cx)**2+(mz-cz)**2){nx=-nx;nz=-nz}E.push({l,mx,mz,nx,nz})}
  E.sort((p,q)=>q.l-p.l);const used=[];const nm=raeNum(X,RNUM[idx]);
  for(const e of E){if(used.length>=2)break;if(e.l<8||used.some(u=>u.nx*e.nx+u.nz*e.nz>.3))continue;used.push(e);
    const w=Math.min(13,e.l*.8),pl=new THREE.Mesh(new THREE.PlaneGeometry(w,w*.66),nm);pl.position.set(e.mx+e.nx*.2,h-2-w*.4,e.mz+e.nz*.2);pl.rotation.y=Math.atan2(e.nx,e.nz);X.CUR.add(pl)}
  if(idx===8){raeGate(X);raeYard(X)}
  return true};
const raeNum=(X,n)=>{const [c,g]=X.cnv(256,170);g.clearRect(0,0,256,170);g.fillStyle='#5d6670';g.textAlign='center';g.font='bold 26px Arial,Helvetica,sans-serif';g.fillText('R A E M I A N',128,34);g.font='bold 110px Arial,Helvetica,sans-serif';g.fillText(n,128,152);
  const t=new X.THREE.CanvasTexture(c);t.anisotropy=X.aniso;return new X.THREE.MeshLambertMaterial({map:t,transparent:true,alphaTest:.3})};
// 리더스원 단지 안(OSM 단지 땅 안, 건물·길에서 5m 넘게 떨어진 곳): 소나무 90그루 + 106~109동 사이 놀이터(사진 seoul_raemian_ref.jpg 맨 아래: 초록 고무 바닥, 주황 로켓 미끄럼틀, 초록 관 미끄럼틀, 파란 공 집)
const RTREE=[[94,964],[86,948],[78,932],[70,916],[46,868],[14,804],[-10,756],[130,964],[94,892],[122,948],[70,844],[22,748],[38,780],[86,876],[30,764],[54,812],[-6,692],[78,860],[102,908],[114,932],[62,828],[14,732],[162,956],[154,940],[50,732],[22,676],[106,844],[78,788],[134,900],[42,716],[82,724],[62,684],[102,764],[110,780],[118,796],[130,820],[90,740],[42,960],[78,960],[70,944],[62,928],[-26,752],[30,864],[54,912],[-2,800],[114,960],[106,944],[90,912],[98,928],[62,856],[10,752],[-14,704],[82,896],[42,816],[70,872],[26,784],[150,960],[10,680],[34,728],[90,840],[62,784],[2,664],[26,712],[118,896],[-6,648],[142,944],[18,696],[54,768],[82,824],[98,784],[74,736],[126,840],[150,888],[26,640],[162,912],[106,800],[50,688],[66,964],[58,948],[50,932],[42,916],[14,860],[-10,812],[-18,796],[6,844],[34,900],[-30,772],[-30,700],[-22,716],[2,764]];
const raeYard=X=>{const THREE=X.THREE,parts=[];
  for(const [x,z] of RTREE){const s=.85+((x*7+z*13)%5)*.08;parts.push([new THREE.CylinderGeometry(.22,.3,3*s,6).translate(x,1.5*s,z),0x5a4030]);
    parts.push([new THREE.ConeGeometry(2.6*s,3.2*s,7).translate(x,4*s,z),0x2f5e3a]);parts.push([new THREE.ConeGeometry(1.9*s,2.6*s,7).translate(x,5.8*s,z),0x3a7046]);CX.solids.push([x,z,.4])}
  const px=44,pz=796;parts.push([new THREE.BoxGeometry(24,.08,20).translate(px,.04,pz),0x3f9a5c]);parts.push([new THREE.BoxGeometry(14,.1,9).translate(px-3,.07,pz+4),0xe9b13a]);
  parts.push([new THREE.CylinderGeometry(1.4,1.4,7,12).translate(px+4,3.5,pz-3),0xe07a32]);parts.push([new THREE.ConeGeometry(1.7,2.6,12).translate(px+4,8.3,pz-3),0xd2552a]);   // 로켓 탑
  for(let i=0;i<10;i++){const a=i/10*Math.PI*1.2,r=3.2;parts.push([new THREE.CylinderGeometry(.6,.6,1.6,8).rotateZ(Math.PI/2).rotateY(-a).translate(px+4+Math.cos(a)*r,6-i*.55,pz-3+Math.sin(a)*r),0x8bbf3a])}   // 초록 관 미끄럼틀(빙 돌아 내려옴)
  parts.push([new THREE.SphereGeometry(2,14,10).translate(px-6,2.2,pz-4),0x2d7fc0]);parts.push([new THREE.BoxGeometry(.3,2.2,.3).translate(px-6,1.1,pz-1.8),0xf2f2f0]);
  for(const [u,v] of [[-9,5],[-5,7],[0,6]])parts.push([new THREE.SphereGeometry(.5,8,6).translate(px+u,.6,pz+v),0xf0c330]);
  for(const [u,v] of [[-12,-11],[12,-11],[-12,11],[12,11]])parts.push([new THREE.BoxGeometry(2.4,.45,.6).translate(px+u,.45,pz+v),0x9c6a44]);
  CX.solids.push([px+4,pz-3,1.6],[px-6,pz-4,2]);
  X.CUR.add(new THREE.Mesh(mergeC(THREE,parts),raeMats(X).vc));window.__raeYard={trees:RTREE.length,px,pz}};
// 문주: 사임당로(59,602)→(-11,628) 남쪽, 길 가운데에서 11.5~16.5m, 길이 45m(동쪽 끝 낮은 건물을 피함)
const raeGate=X=>{const THREE=X.THREE,A=[59,602],B=[-11,628],dx=B[0]-A[0],dz=B[1]-A[1],L=Math.hypot(dx,dz),ux=dx/L,uz=dz/L,nx=uz,nz=-ux;   // n = 남쪽(단지 쪽)
  const t0=.37*L,t1=.97*L,len=t1-t0,tm=(t0+t1)/2,off=14,an=Math.atan2(dz,dx);
  const at=(t,o)=>[A[0]+ux*t+nx*o,A[1]+uz*t+nz*o];const parts=[];
  const box=(l,hh,d,t,y,o,hex)=>{const [x,z]=at(t,o);parts.push([new THREE.BoxGeometry(l,hh,d).rotateY(-an).translate(x,y,z),hex])};
  box(len,1.2,5.6,tm,6.6,off,0x4b4f55);                    // 긴 지붕
  for(const t of [t0+4,t1-4]){box(8,6,5,t,3,off,0xd8dbde);for(let k=-3;k<=3;k+=1.5){const [x,z]=at(t+k,off);CX.solids.push([x,z,2.6])}}   // 양끝 밝은 회색 덩어리(부딪힘)
  box(len-16,.35,5,tm,5.85,off,0x2b2f35);                  // 지붕 밑 짙은 띠
  X.CUR.add(new THREE.Mesh(mergeC(THREE,parts),raeMats(X).vc));
  const [c,g]=X.cnv(1024,64);g.fillStyle='#4b4f55';g.fillRect(0,0,1024,64);g.fillStyle='#f4f4f4';g.font='bold 40px Arial,Helvetica,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('R  A  E  M  I  A  N',512,34);
  const tx=new THREE.CanvasTexture(c);const sg=new THREE.Mesh(new THREE.PlaneGeometry(16,1),new THREE.MeshLambertMaterial({map:tx}));const [sx,sz]=at(tm,off-2.85);sg.position.set(sx,6.6,sz);sg.rotation.y=Math.atan2(-nx,-nz);X.CUR.add(sg);
  window.__raeGate={x:sx,z:sz,nx,nz}};
const cb=CX.building;CX.building=(b,X)=>{const i=isRae(b);return i>=0?raeBuild(b,X,i):cb(b,X)}}
// ---------- 삼성화재 서초사옥(강남대로 355, 2026-12-10 사용자 선택 시안 docs/mockups/seoul_samsungfire.html 3번) ----------
// 붉은 갈색 화강석 + 금빛 유리 가로 띠, 계단식 모서리(두 단), 맨 위층 짙은 돌 띠, 1층 검은 창틀 유리 카페(실제 폴 바셋 사진 seoul_samsungfire_ground_ref.jpg). 지도 건물 가운데 (102,397) 89m
{let SM=null;
const sfMats=X=>{if(SM)return SM;const THREE=X.THREE;let sd=7;const r=()=>(sd=sd*16807%2147483647)/2147483647;
  // 한 장 = 8m × 4층(4.45m): 층마다 화강석 띠 + 금빛 유리 줄(세로 창틀 2m마다)
  const [a,x]=X.cnv(256,512),[e,y]=X.cnv(256,512);x.fillStyle='#8d5646';x.fillRect(0,0,256,512);y.fillStyle='#000';y.fillRect(0,0,256,512);
  for(let f=0;f<4;f++){const y0=f*128;x.fillStyle='#7c4a3c';x.fillRect(0,y0+120,256,8);
    for(let c=0;c<4;c++){const x0=c*64;x.fillStyle='#c9a45a';x.fillRect(x0+3,y0+34,58,80);x.fillStyle='rgba(255,240,200,.35)';x.fillRect(x0+3,y0+34,58,8);x.fillStyle='rgba(90,60,30,.35)';x.fillRect(x0+3,y0+96,58,18);
      if(r()<.3){y.fillStyle='#ffe2a8';y.globalAlpha=.55+r()*.4;y.fillRect(x0+3,y0+34,58,80);y.globalAlpha=1}}}
  const T=c=>{const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso;return t};
  const [g,gx]=X.cnv(256,64),[ge,gy]=X.cnv(256,64);gx.fillStyle='#24272b';gx.fillRect(0,0,256,64);gy.fillStyle='#000';gy.fillRect(0,0,256,64);
  for(let c=0;c<256;c+=32){gx.fillStyle='#e9d3a4';gx.fillRect(c+3,8,26,54);gy.fillStyle='#b89a60';gy.fillRect(c+3,8,26,54)}
  const L=o=>new THREE.MeshLambertMaterial(o);
  return SM={face:L({map:T(a),emissive:0xffffff,emissiveMap:T(e)}),gf:L({map:T(g),emissive:0xffffff,emissiveMap:T(ge)}),roof:L({color:0x7a7470}),top:L({color:0x6a3b30}),base:L({color:0x5e3328})}};
const sfBuild=(b,X)=>{const THREE=X.THREE,M=sfMats(X),f=footAxis(b.pts),h=b.h,G=4.5,TOP=4.5;
  const fm=(base,su,sv)=>{const m=base.clone();m.map=base.map.clone();m.emissiveMap=base.emissiveMap.clone();m.map.needsUpdate=m.emissiveMap.needsUpdate=true;m.map.repeat.set(su,sv);m.emissiveMap.repeat.set(su,sv);return m};
  const box=(w,d,y0,y1,side,top)=>{const hh=y1-y0;const mw=side?fm(side,w/8,hh/17.8):top,md=side?fm(side,d/8,hh/17.8):top;
    const o=new THREE.Mesh(new THREE.BoxGeometry(w,hh,d),[md,md,M.roof,M.roof,mw,mw]);o.position.set(f.x,y0+hh/2,f.z);o.rotation.y=-f.ang;X.CUR.add(o)};
  // 계단식 모서리: 십자 두 개 + 가운데 겹침(모서리가 3m씩 두 번 들어감)
  for(const [w,d] of [[f.w,f.d-6],[f.w-6,f.d],[f.w-3,f.d-3]]){box(w,d,G,h-TOP,M.face,null);box(w,d,h-TOP,h,null,M.top)}
  box(f.w-1.5,f.d-7.5,0,G,M.gf,null);box(f.w-7.5,f.d-1.5,0,G,M.gf,null);box(f.w-4.5,f.d-4.5,0,G,M.gf,null);   // 1층 유리(조금 안으로)
  box(f.w+.4,f.d-5.6,G-.6,G,null,M.base);box(f.w-5.6,f.d+.4,G-.6,G,null,M.base);   // 1층 위 돌 처마
  const eq=new THREE.Mesh(new THREE.BoxGeometry(8,2.4,6),M.roof);eq.position.set(f.x,h+1.2,f.z);eq.rotation.y=-f.ang;X.CUR.add(eq);   // 지붕 설비
  sfSign(X,f,G);
  window.__sfire={x:f.x,z:f.z,ang:f.ang,w:f.w,d:f.d,h};return true};
// 1층 폴 바셋 간판(2026-12-10 사용자 선택 시안 seoul_samsungfire_cafe.html 3번): 강남대로 쪽 돌 처마에 검은 간판 띠 + 흰 글자, 끝에 빨간 왕관 돌출 간판. 글자·왕관만 밤에 빛남
const sfSign=(X,f,G)=>{const THREE=X.THREE,ca=Math.cos(f.ang),sa=Math.sin(f.ang);
  const R=[.8,-.6];   // 건물에서 강남대로 쪽(지도 계산)
  let best=null;for(const [lx,lz,half,span] of [[1,0,(f.w+.4)/2,f.d-5.6],[-1,0,(f.w+.4)/2,f.d-5.6],[0,1,(f.d+.4)/2,f.w-5.6],[0,-1,(f.d+.4)/2,f.w-5.6]]){
    const nx=lx*ca-lz*sa,nz=lx*sa+lz*ca,s=nx*R[0]+nz*R[1];if(!best||s>best.s)best={s,nx,nz,half,span}}
  const {nx,nz,half,span}=best,tx=-nz,tz=nx,L=span*.7,yb=G-.3;   // tx,tz: 면을 따라가는 방향
  const P=(o,a)=>[f.x+nx*(half+o)+tx*a,f.z+nz*(half+o)+tz*a];
  const [c,g]=X.cnv(1024,64),[ce,ge]=X.cnv(1024,64);g.fillStyle='#0d0e10';g.fillRect(0,0,1024,64);ge.fillStyle='#000';ge.fillRect(0,0,1024,64);
  for(const q of [g,ge]){q.font='44px Georgia,"Times New Roman",serif';q.textAlign='center';q.textBaseline='middle';q.fillStyle='#fff';q.fillText('P A U L   B A S S E T T',512,35)}
  const T=x=>{const t=new THREE.CanvasTexture(x);t.anisotropy=X.aniso;return t};
  const band=new THREE.Mesh(new THREE.BoxGeometry(L,1.1,.25),[0,0,0,0,0,0].map((_,i)=>i===4?new THREE.MeshLambertMaterial({map:T(c),emissive:0xffffff,emissiveMap:T(ce)}):new THREE.MeshLambertMaterial({color:0x0d0e10})));
  const [bx,bz]=P(.14,0);band.position.set(bx,yb,bz);band.rotation.y=Math.atan2(nx,nz);X.CUR.add(band);
  // 왕관 돌출 간판: 면에서 수직으로 튀어나온 검은 원판(양면)
  const [k,kg]=X.cnv(128,128),[ke,keg]=X.cnv(128,128);for(const [q,bg] of [[kg,'#111'],[keg,'#000']]){q.fillStyle=bg;q.beginPath();q.arc(64,64,62,0,7);q.fill();
    q.fillStyle='#d6202a';q.beginPath();q.moveTo(36,82);q.lineTo(36,50);q.lineTo(50,66);q.lineTo(64,40);q.lineTo(78,66);q.lineTo(92,50);q.lineTo(92,82);q.closePath();q.fill()}
  const kd=new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.2),new THREE.MeshLambertMaterial({map:T(k),emissive:0xffffff,emissiveMap:T(ke),transparent:true,alphaTest:.5,side:THREE.DoubleSide}));
  const [kx,kz]=P(.7,span/2-1.2);kd.position.set(kx,2.9,kz);kd.rotation.y=Math.atan2(tx,tz);X.CUR.add(kd);
  const arm=new THREE.Mesh(new THREE.BoxGeometry(.06,.06,.5),new THREE.MeshLambertMaterial({color:0x111111}));const [ax,az]=P(.2,span/2-1.2);arm.position.set(ax,3.55,az);arm.rotation.y=Math.atan2(nx,nz);X.CUR.add(arm);
  window.__sfSign={x:bx,z:bz,nx,nz}};
const isSF=b=>{if(b.h<80||b.h>100)return false;let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;return Math.hypot(x-102,z-397)<6};
const cb=CX.building;CX.building=(b,X)=>isSF(b)?sfBuild(b,X):cb(b,X)}
// ---------- 깐부치킨 서초삼성타운점(강남대로53길 11, 2026-12-10 사용자 선택 시안 docs/mockups/seoul_kkanbu.html 1번) ----------
// 지도 건물 가운데 (27.9,442.3) 70m 1층, 강남대로53길 쪽 면: 검은 띠 + 흰 KKANBU + 빨간 세모, 아래 주황 실내 유리. 글자·세모·유리는 밤에 빛남
{const isKB=b=>{if(b.h<60||b.h>80)return false;let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;return Math.hypot(x-27.9,z-442.3)<5};
const kbSign=(b,X)=>{const THREE=X.THREE,P=b.pts,R=[-.34,-.94];let cx=0,cz=0;for(const p of P){cx+=p[0];cz+=p[1]}cx/=P.length;cz/=P.length;
  let best=null;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<6)continue;let nx=(c[1]-a[1])/L,nz=-(c[0]-a[0])/L;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2;if(nx*(mx-cx)+nz*(mz-cz)<0){nx=-nx;nz=-nz}const s=nx*R[0]+nz*R[1];if(!best||s>best.s)best={s,nx,nz,mx,mz,L}}
  const {nx,nz,mx,mz,L}=best,W=Math.min(L-4,22),ry=Math.atan2(nx,nz),T=x=>{const t=new THREE.CanvasTexture(x);t.anisotropy=X.aniso;return t};
  const put=(m,o,y)=>{m.position.set(mx+nx*o,y,mz+nz*o);m.rotation.y=ry;X.CUR.add(m)};
  const [c,g]=X.cnv(1024,64),[ce,ge]=X.cnv(1024,64);g.fillStyle='#0b0b0b';g.fillRect(0,0,1024,64);ge.fillStyle='#000';ge.fillRect(0,0,1024,64);
  for(const q of [g,ge]){q.font='900 44px Arial,Helvetica,sans-serif';q.textAlign='center';q.textBaseline='middle';q.fillStyle='#fff';q.fillText('K K A N B U',492,35);q.fillStyle='#e0262b';q.beginPath();q.moveTo(618,34);q.lineTo(648,18);q.lineTo(648,50);q.closePath();q.fill()}
  put(new THREE.Mesh(new THREE.BoxGeometry(W,1.1,.3),[0,1,2,3,4,5].map(i=>i===4?new THREE.MeshLambertMaterial({map:T(c),emissive:0xffffff,emissiveMap:T(ce)}):new THREE.MeshLambertMaterial({color:0x0b0b0b}))),1.1,3.5);
  // 주황 실내 유리(문 하나 검정)
  const [k,kg]=X.cnv(512,128),[ke,keg]=X.cnv(512,128);kg.fillStyle=keg.fillStyle='#111';kg.fillRect(0,0,512,128);keg.fillStyle='#000';keg.fillRect(0,0,512,128);
  for(let i=0;i<5;i++){const x0=i*102+6;if(i===2){kg.fillStyle='#0d0e10';kg.fillRect(x0,6,90,122);continue}const gr=kg.createLinearGradient(0,0,0,128);gr.addColorStop(0,'#ffb36b');gr.addColorStop(1,'#f07c3a');kg.fillStyle=gr;kg.fillRect(x0,6,90,116);keg.fillStyle='#8a4420';keg.fillRect(x0,6,90,116)}
  walkIn(X,X.CUR,{name:'kkanbu',x:mx,z:mz,nx,nz,w:W,d:7,gh:2.9,k:{wall:0xf6a565,wallE:0x4a2610,floor:0x4a3e36,floorE:0x140e0a,counter:0x161616,top:0x888888,table:0x2a2a2a,chair:0xe0262b,frame:0x111111,board:'#111',boardInk:'#ffb36b'}});   // 예전 주황 유리 그림 대신 걸어 들어가는 가게
  window.__kbSign={x:mx+nx*1.1,z:mz+nz*1.1,nx,nz}};
const cb=CX.building;CX.building=(b,X)=>{const r=cb(b,X);if(isKB(b)){b.noShop=true;kbSign(b,X)}return r}}   // noShop: 엔진 기본 상점·차양이 간판을 가려서 뺌
// 강남선인빌딩(서초대로78길 26, bld 2812): 바나프레소 앞문·후문(shops4)이 엔진 기본 상점·차양과 겹쳐서 기본 상점을 뺌 (2026-12-10)
{const isSI=b=>{if(b.h<50||b.h>60)return false;let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;return Math.hypot(x-16.3,z-283.2)<4};
const cb=CX.building;CX.building=(b,X)=>{if(isSI(b))b.noShop=true;return cb(b,X)}}
// ---------- 서초파라곤(서초대로74길 29) · 강남역 한화오벨리스크(서초대로74길 27) (2026-12-10 사용자 선택 시안 docs/mockups/seoul_paragon.html A1·B1, 실제 사진 seoul_paragon_ref.jpg·seoul_obelisk_ref.jpg) ----------
// 파라곤: 지도 bld 45(가운데 -13.7,333.7, 47m). 갈색 벽돌 + 크림색 세로 구역 두 곳, 북쪽으로 낮아지는 계단 + 유리 경사 지붕, 옥상 "Paragon" 탑, 1층 짙은 갈색 돌 + 금색 "서초 Paragon"
// 1층 청류벽·스타벅스는 shops4가 74길 쪽 벽에 붙인다(엔진 기본 상점은 안 붙음)
// 오벨리스크: 지도 bld 572(가운데 -31.4,295.9, 45m). 밝은 회색 돌 가로 띠 + 유리창 줄, 흰 세로 핀, 1층 회색 돌 처마, 74길 쪽 1층 CU(Nice to CU)·bread&co, 앞 둥근 고리 조형물
{const near=(b,x0,z0,h0,h1,r)=>{if(b.h<h0||b.h>h1)return false;let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}x/=b.pts.length;z/=b.pts.length;return Math.hypot(x-x0,z-z0)<r};
const isPG=b=>near(b,-13.7,333.7,40,55,4),isOB=b=>near(b,-31.4,295.9,38,52,4);
let PM=null,OM=null;
const TX=(X,c,su,sv)=>{const t=new X.THREE.CanvasTexture(c);t.wrapS=t.wrapT=X.THREE.RepeatWrapping;t.anisotropy=X.aniso;if(su)t.repeat.set(su,sv);return t};
// 무늬 한 장을 크기에 맞춰 되풀이하는 재질(장마다 새로 복제)
const rep=(X,base,su,sv)=>{const m=base.clone();for(const k of ['map','emissiveMap'])if(base[k]){m[k]=base[k].clone();m[k].repeat.set(su,sv);m[k].needsUpdate=true}return m};
// 지도 건물 틀(f) 안의 u(긴 쪽)·v 좌표로 상자를 놓는다. mats: [u+끝,u-끝,위,아래,v+면,v-면]
const mkPut=(X,f)=>(geo,mats)=>{const o=new X.THREE.Mesh(geo,mats);o.position.set(f.x,0,f.z);o.rotation.y=-f.ang;X.CUR.add(o);return o};
const pgMats=X=>{if(PM)return PM;const THREE=X.THREE;let sd=11;const r=()=>(sd=sd*16807%2147483647)/2147483647;
  // 벽돌 한 장 = 8m × 4층(3.1m): 창 두 개씩
  const brick=(cream)=>{const [a,x]=X.cnv(256,512),[e,y]=X.cnv(256,512);x.fillStyle=cream?'#e6dfcf':'#8b5745';x.fillRect(0,0,256,512);y.fillStyle='#000';y.fillRect(0,0,256,512);
    if(!cream){x.fillStyle='rgba(60,30,20,.18)';for(let yy=0;yy<512;yy+=8)x.fillRect(0,yy,256,1)}
    for(let fl=0;fl<4;fl++){const y0=fl*128;
      for(const [x0,w] of cream?[[18,220]]:[[22,90],[144,90]]){x.fillStyle='#6f9fb0';x.fillRect(x0,y0+40,w,58);x.fillStyle='rgba(255,255,255,.25)';x.fillRect(x0,y0+40,w,8);x.fillStyle=cream?'#cfc6b2':'#6a3e31';x.fillRect(x0-3,y0+98,w+6,6);
        x.fillStyle='rgba(255,255,255,.55)';for(let k=1;k<(cream?5:2);k++)x.fillRect(x0+w*k/(cream?5:2)-1,y0+40,2,58);
        if(r()<.3){y.fillStyle='#ffe0a8';y.globalAlpha=.5+r()*.45;y.fillRect(x0,y0+40,w,58);y.globalAlpha=1}}}
    return [TX(X,a),TX(X,e)]};
  const [bm,be]=brick(false),[cm,ce]=brick(true);
  // 1층 한 장 = 8m × 4.5m: 짙은 갈색 돌 기둥 + 따뜻한 가게 유리
  const [g,gx]=X.cnv(256,144),[ge,gy]=X.cnv(256,144);gx.fillStyle='#5d382c';gx.fillRect(0,0,256,144);gy.fillStyle='#000';gy.fillRect(0,0,256,144);
  for(const x0 of [14,134]){gx.fillStyle='#e8c99a';gx.fillRect(x0,30,108,114);gx.fillStyle='rgba(60,40,30,.5)';gx.fillRect(x0+52,30,4,114);gy.fillStyle='#a8804c';gy.fillRect(x0,30,108,114)}
  // 유리 경사 지붕: 가로 창살
  const [s,sx]=X.cnv(128,128);sx.fillStyle='#93aebd';sx.fillRect(0,0,128,128);sx.fillStyle='#c9dbe4';sx.fillRect(0,0,128,10);sx.fillStyle='#6f8796';for(let k=0;k<128;k+=32)sx.fillRect(k,0,3,128);sx.fillRect(0,60,128,3);
  const L=o=>new THREE.MeshLambertMaterial(o);
  return PM={br:L({map:bm,emissive:0xffffff,emissiveMap:be}),cr:L({map:cm,emissive:0xffffff,emissiveMap:ce}),gf:L({map:TX(X,g),emissive:0xffffff,emissiveMap:TX(X,ge)}),
    glass:L({map:TX(X,s),side:THREE.DoubleSide}),roof:L({color:0x77706a}),cap:L({color:0xd9d2c2}),base:L({color:0x4e2e24})}};
const pgBuild=(b,X)=>{const THREE=X.THREE,M=pgMats(X),f=footAxis(b.pts),put=mkPut(X,f),G=4.5,FL=12.4;
  // u+ 가 북쪽이 되게(사진: 북쪽 끝이 낮음)
  if(Math.sin(f.ang)>0)f.ang+=Math.PI;const U0=-f.w/2,U1=f.w/2,D=f.d,H=b.h,LOW=H-14;
  const box=(u0,u1,v0,v1,y0,y1,side,top,sideV)=>{const w=u1-u0,d=v1-v0,hh=y1-y0,sm=side?rep(X,side,d/8,hh/FL):top,lm=(sideV||side)?rep(X,sideV||side,w/8,hh/FL):top;
    return put(new THREE.BoxGeometry(w,hh,d).translate((u0+u1)/2,(y0+y1)/2,(v0+v1)/2),[sm,sm,top||M.roof,M.roof,lm,lm])};
  // 1층(조금 안으로) + 처마, 몸통(낮은 쪽 높이까지), 계단 4단(남쪽으로 올라감)
  box(U0+.3,U1-.3,-D/2+.3,D/2-.3,0,G,M.gf,M.base);box(U0,U1,-D/2,D/2,G-.5,G,null,M.base);
  box(U0,U1,-D/2,D/2,G,LOW,M.br,M.roof);
  const ST=4,SL=(U1-2)/ST;   // 북쪽 끝 U1에서 u=2까지 경사
  for(let k=1;k<=ST;k++){const uN=U1-SL*k;box(U0,uN,-D/2,D/2,LOW+(k-1)*14/ST,LOW+k*14/ST,M.br,M.roof)}
  // 유리 경사: (U1, LOW) → (2, H), 폭 전체. 양 끝은 세모 유리
  {const p=[[U1,LOW,-D/2],[2,H,-D/2],[2,H,D/2],[U1,LOW,D/2]],g=new THREE.BufferGeometry(),L=Math.hypot(U1-2,14);
   g.setAttribute('position',new THREE.Float32BufferAttribute([...p[0],...p[1],...p[2],...p[0],...p[2],...p[3]],3));g.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,L/8,0,L/8,D/8,0,0,L/8,D/8,0,D/8],2));g.computeVertexNormals();put(g,M.glass);
   for(const v of [-D/2-.05,D/2+.05]){const t=new THREE.BufferGeometry();t.setAttribute('position',new THREE.Float32BufferAttribute([U1,LOW,v,2,H,v,2,LOW,v],3));t.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,1,1,0],2));t.computeVertexNormals();put(t,M.glass)}}
  // 크림색 세로 구역(긴 두 면에서 0.35m 튀어나옴): 북쪽 것은 경사 아래까지, 남쪽 것은 꼭대기까지
  const slopeY=u=>u>=2?LOW+(U1-u)/(U1-2)*14:H;
  for(const [uc,w] of [[U1-10,9],[-9,11]]){const top=Math.min(slopeY(uc+w/2),slopeY(uc-w/2))-.2;
    for(const sv of [-1,1])box(uc-w/2,uc+w/2,sv<0?-D/2-.35:D/2-.01,sv<0?-D/2+.01:D/2+.35,5.7,top,null,M.cap,M.cr)}   // 5.7m부터: 아래는 1층 간판(청류벽·스타벅스 4.8m) 자리
  // 옥상 Paragon 탑(경사 꼭대기 바로 남쪽)
  box(-3,1.5,-3,3,H,H+5,null,M.cap);
  {const [c,x]=X.cnv(256,128);x.fillStyle='#e8e2d6';x.fillRect(0,0,256,128);x.font='italic 54px Georgia,"Times New Roman",serif';x.textAlign='center';x.textBaseline='middle';x.fillStyle='#8a6a3a';x.fillText('Paragon',128,70);
   const m=new THREE.MeshLambertMaterial({map:TX(X,c),emissive:0x332200});for(const sv of [-1,1]){const pl=new THREE.PlaneGeometry(4,2);if(sv>0)pl.rotateY(Math.PI);pl.translate(-.75,H+3,sv*-3.03);put(pl,m)}}
  // 1층 금색 "서초 Paragon": 74길(서쪽) 면 북쪽 끝 처마 위
  {const ca=Math.cos(f.ang),sa=Math.sin(f.ang),vx=-sa,vz=ca,west=vx<0?1:-1,[c,x]=X.cnv(512,64),[ce,y]=X.cnv(512,64);x.fillStyle='#5d382c';x.fillRect(0,0,512,64);y.fillStyle='#000';y.fillRect(0,0,512,64);
   for(const q of [x,y]){q.font='40px Georgia,"Times New Roman",serif';q.textAlign='center';q.textBaseline='middle';q.fillStyle='#d9b36a';q.fillText('서초  Paragon',256,36)}
   const pl=new THREE.PlaneGeometry(9,1.1);if(west<0)pl.rotateY(Math.PI);pl.translate(U1-8,G+.75,west*(D/2+.37));put(pl,new THREE.MeshLambertMaterial({map:TX(X,c),emissive:0xffffff,emissiveMap:TX(X,ce)}))}
  put(new THREE.BoxGeometry(5,2,5).translate(-12,H+1,0),M.roof);   // 지붕 설비
  window.__paragon={x:f.x,z:f.z,ang:f.ang,w:f.w,d:f.d,h:H};return true};
const obMats=X=>{if(OM)return OM;const THREE=X.THREE;let sd=5;const r=()=>(sd=sd*16807%2147483647)/2147483647;
  // 한 장 = 8m × 4층(3m): 회색 돌 띠 0.9m + 유리 2.1m(창틀 1.6m마다)
  const [a,x]=X.cnv(256,384),[e,y]=X.cnv(256,384);x.fillStyle='#d9d9d4';x.fillRect(0,0,256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);
  for(let fl=0;fl<4;fl++){const y0=fl*96;x.fillStyle='#9dbfca';x.fillRect(0,y0+30,256,60);x.fillStyle='rgba(255,255,255,.3)';x.fillRect(0,y0+30,256,7);x.fillStyle='#c2c2bc';x.fillRect(0,y0+24,256,6);
    x.fillStyle='#eef0ee';for(let k=0;k<256;k+=51)x.fillRect(k,y0+30,3,60);
    for(let k=0;k<5;k++)if(r()<.18){y.fillStyle='#ffe6b8';y.globalAlpha=.5+r()*.45;y.fillRect(k*51+3,y0+30,48,60);y.globalAlpha=1}}
  const [g,gx]=X.cnv(256,128),[ge,gy]=X.cnv(256,128);gx.fillStyle='#bdbab3';gx.fillRect(0,0,256,128);gy.fillStyle='#000';gy.fillRect(0,0,256,128);
  for(const x0 of [10,132]){gx.fillStyle='#b9c0c0';gx.fillRect(x0,18,114,110);gx.fillStyle='#7d7a72';gx.fillRect(x0+55,18,4,110);gy.fillStyle='#4a463c';gy.fillRect(x0,18,114,110)}
  const L=o=>new THREE.MeshLambertMaterial(o);
  return OM={face:L({map:TX(X,a),emissive:0xffffff,emissiveMap:TX(X,e)}),gf:L({map:TX(X,g),emissive:0xffffff,emissiveMap:TX(X,ge)}),stone:L({color:0xc9c6bf}),fin:L({color:0xf0f0ec}),roof:L({color:0x8a8884})}};
const obBuild=(b,X)=>{const THREE=X.THREE,M=obMats(X),f=footAxis(b.pts),put=mkPut(X,f),G=5,H=b.h,FL=12;
  const ca=Math.cos(f.ang),sa=Math.sin(f.ang),W=(-sa<0)?1:-1;   // W: 74길(서쪽) 면이 v+ 이면 1
  // 지도 윤곽: 서쪽 면은 틀 끝(v=±d/2)에 꼭 맞고 동쪽 면은 1.3m 비스듬 → 동쪽을 조금 줄여 튀어나옴을 줄인다
  const vW=W*f.d/2,vE=-W*(f.d/2-.6),v0=Math.min(vW,vE),v1=Math.max(vW,vE),U0=-f.w/2+.3,U1=f.w/2-.3,D=v1-v0;
  const box=(u0,u1,a,c,y0,y1,side,top)=>{const w=u1-u0,d=c-a,hh=y1-y0,sm=side?rep(X,side,d/8,hh/FL):top,lm=side?rep(X,side,w/8,hh/FL):top;return put(new THREE.BoxGeometry(w,hh,d).translate((u0+u1)/2,(y0+y1)/2,(a+c)/2),[sm,sm,top||M.roof,M.roof,lm,lm])};
  // 1층: CU 자리(u CA~CB, 74길 면에서 안쪽 CD m)는 비워 걸어 들어가는 가게로(2026-12-11 사용자 요청 "문 열려 있고 들어가게", 시안 seoul_cu_front 1번 통유리+가운데 자동문)
  const uS=Math.sin(f.ang)>0?1:-1,CU0=-4.75*uS,CA=CU0-8.2,CB=CU0+8.2,CD=7,DH=1.2,vOf=s=>vW-W*s;   // s: 74길 면에서 안쪽으로 잰 거리
  const gfBox=(u0,u1,a,c)=>{if(u1-u0<.05||Math.abs(c-a)<.05)return;const va=Math.min(a,c),vb=Math.max(a,c);put(new THREE.BoxGeometry(u1-u0,G,vb-va).translate((u0+u1)/2,G/2,(va+vb)/2),[rep(X,M.gf,(vb-va)/8,1),rep(X,M.gf,(vb-va)/8,1),M.roof,M.roof,rep(X,M.gf,(u1-u0)/8,1),rep(X,M.gf,(u1-u0)/8,1)])};
  const VI=W>0?v1-.4:v0+.4,VO=W>0?v0+.4:v1-.4;   // VI: 74길 쪽 1층 벽(안으로 0.4m), VO: 반대쪽
  gfBox(U0+.4,CA,VI,VO);gfBox(CB,U1-.4,VI,VO);gfBox(CA,CB,vOf(CD+.2),VO);
  CX.__cu={f,W,uS,vW,CA,CB,CD,DH,CU0};
  box(U0-.3,U1+.3,v0-.6,v1+.6,G,G+.8,null,M.stone);   // 1층 위 돌 처마
  box(U0,U1,v0,v1,G+.8,H,M.face,M.roof);
  for(let k=1;k<6;k++){const u=U0+(U1-U0)*k/6;for(const v of [v0-.25,v1+.25])put(new THREE.BoxGeometry(.25,H-G-1,.5).translate(u,(H+G+.8)/2,v),M.fin)}   // 흰 세로 핀
  put(new THREE.BoxGeometry(6,2.5,5).translate(3,H+1.25,(v0+v1)/2),M.roof);
  // 74길 쪽 1층: CU(가운데, 지도 OSM 점 u≈-1) + bread&co(남쪽 옆)
  const T=c=>TX(X,c),face=vW+W*.62,rotW=W>0?0:Math.PI;
  const sign=(c,ce,w,h,u,y)=>{const pl=new THREE.PlaneGeometry(w,h);pl.rotateY(rotW);pl.translate(u,y,face);put(pl,new THREE.MeshLambertMaterial({map:T(c),emissive:0xffffff,emissiveMap:T(ce),transparent:true}))};
  {const [c,x]=X.cnv(1024,64),[ce,y]=X.cnv(1024,64);x.fillStyle='#474a52';x.fillRect(0,0,1024,64);y.fillStyle='#000';y.fillRect(0,0,1024,64);
   for(const q of [x,y]){const gr=q===x?'#8cc63f':'#2e5a10';q.fillStyle=gr;q.beginPath();q.roundRect?q.roundRect(70,16,92,32,10):q.rect(70,16,92,32);q.fill();q.font='bold 19px Arial,Helvetica,sans-serif';q.textAlign='center';q.textBaseline='middle';q.fillStyle='#fff';q.fillText('Nice to',116,33);
     q.font='900 44px Arial,Helvetica,sans-serif';q.fillStyle=q===x?'#fff':'#ddd';q.fillText('CU',212,35);q.fillStyle=gr;q.beginPath();q.roundRect?q.roundRect(262,16,700,32,10):q.rect(262,16,700,32);q.fill()}
   sign(c,ce,17,1.1,-4.75*uS,G-.6)}   // 2026-12-10 사용자 요청: CU를 왼편(북쪽) 가게 자리까지 넓힘(u -13~3.5)
  {const [c,x]=X.cnv(512,64),[ce,y]=X.cnv(512,64);x.fillStyle='#d6d5d0';x.fillRect(0,0,512,64);y.fillStyle='#000';y.fillRect(0,0,512,64);
   for(const q of [x,y]){q.font='42px Georgia,"Times New Roman",serif';q.textAlign='center';q.textBaseline='middle';q.fillStyle=q===x?'#6b6b6b':'#888';q.fillText('bread&co.',256,34)}
   sign(c,ce,7,1.1,8*uS,G-.6)}
  {const [c,x]=X.cnv(512,128),[ce,y]=X.cnv(512,128);x.fillStyle='#eef0ea';x.fillRect(0,0,512,128);y.fillStyle='#6a6a60';y.fillRect(0,0,512,128);
   const C=['#e8463c','#f2b53a','#3a7bd5','#5aa84a','#d9d9d9','#ff8a3a'];for(let r2=0;r2<4;r2++)for(let k=0;k<53;k++){x.fillStyle=C[(k*7+r2*3)%6];x.fillRect(4+k*9.6,22+r2*24,7,14)}
   x.fillStyle='#777';for(let r2=0;r2<5;r2++)x.fillRect(0,36+r2*24,512,3);x.fillStyle='#333';x.fillRect(366,10,36,118);
   const shM=new THREE.MeshLambertMaterial({map:T(c),emissive:0xffffff,emissiveMap:T(ce)});
   const pl=new THREE.PlaneGeometry(CB-CA-.4,G-1.2);pl.rotateY(rotW);pl.translate(CU0,(G-1.2)/2+.1,vOf(CD-.02));put(pl,shM);   // 안쪽 벽 진열대
   const wM=new THREE.MeshLambertMaterial({color:0xf4f2ec,emissive:0x5a5850,side:THREE.DoubleSide}),flM=new THREE.MeshLambertMaterial({color:0xd8d8d2,emissive:0x3a3a36}),ceM=new THREE.MeshLambertMaterial({color:0xfffbe8,emissive:0xd8d2b8,side:THREE.DoubleSide});
   const vm=(vOf(.4)+vOf(CD))/2,dd=CD-.4;
   put(new THREE.PlaneGeometry(CB-CA,dd).rotateX(-Math.PI/2).translate(CU0,.03,vm),flM);   // 바닥
   put(new THREE.PlaneGeometry(CB-CA,dd).rotateX(Math.PI/2).translate(CU0,G-.15,vm),ceM);   // 천장(밝은 조명)
   for(const u of [CA,CB])put(new THREE.PlaneGeometry(dd,G).rotateY(Math.PI/2).translate(u,G/2,vm),wM);   // 옆벽
   for(let k=-2;k<=2;k++)put(new THREE.BoxGeometry(.5,.12,3.6).translate(CU0+k*2.6,G-.25,vm),ceM);   // 천장 등
   // 가운데 진열대 2줄(문 양옆, 가운데 통로) + 계산대(문 옆 북쪽)
   const sh=(u,ww)=>{const g=new THREE.BoxGeometry(ww,1.5,.9).translate(u,.75,vOf(4.4));const sm=new THREE.MeshLambertMaterial({map:T(c),emissive:0xffffff,emissiveMap:T(ce)});sm.map.repeat.set(ww/8,.5);sm.emissiveMap.repeat.set(ww/8,.5);put(g,[wM,wM,wM,wM,sm,sm])};
   sh(CU0-5*uS,4);sh(CU0+5*uS,4);
   put(new THREE.BoxGeometry(2.6,1,.7).translate(CU0-3*uS,.5,vOf(1.9)),new THREE.MeshLambertMaterial({color:0x6a3a8c}));put(new THREE.BoxGeometry(2.6,.06,.8).translate(CU0-3*uS,1.03,vOf(1.9)),new THREE.MeshLambertMaterial({color:0xe8e8e0}));
   // 통유리(창틀 1.6m마다) + 가운데 자동문 2.4m(열림: 유리문 두 장이 양옆 유리 뒤로 밀려 있음)
   const glM=new THREE.MeshLambertMaterial({color:0xbfd8e0,transparent:true,opacity:.22,depthWrite:false,side:THREE.DoubleSide}),frM=new THREE.MeshLambertMaterial({color:0x5b5e66});
   const gv=vOf(.4);for(const [u0,u1] of [[CA,CU0-DH],[CU0+DH,CB]]){put(new THREE.PlaneGeometry(u1-u0,G-.3).translate((u0+u1)/2,(G-.3)/2,gv),glM);
     for(let u=u0;u<=u1+.01;u+=(u1-u0)/Math.round((u1-u0)/1.6))put(new THREE.BoxGeometry(.08,G-.3,.12).translate(u,(G-.3)/2,gv),frM)}
   put(new THREE.BoxGeometry(CB-CA,.1,.14).translate(CU0,.05,gv),frM);put(new THREE.BoxGeometry(CB-CA,.14,.14).translate(CU0,G-.3,gv),frM);put(new THREE.BoxGeometry(2*DH+.2,.3,.3).translate(CU0,2.6,gv),frM);   // 문 위 가로대
   for(const sg of [-1,1]){const u=CU0+sg*(DH+.6);put(new THREE.PlaneGeometry(1.2,2.45).translate(u,1.25,vOf(.25)),glM);put(new THREE.BoxGeometry(1.24,.06,.06).translate(u,2.47,vOf(.25)),frM)}   // 열린 문짝
   put(new THREE.PlaneGeometry(2*DH,1.2).rotateX(-Math.PI/2).translate(CU0,.025,vOf(-.5)),new THREE.MeshLambertMaterial({color:0x2a2a2a}))}   // 문 앞 매트
  // CU 앞 진열(초록 상자) + 둥근 고리 조형물(CU와 bread&co 사이 보도)
  for(let k=0;k<3;k++)put(new THREE.BoxGeometry(.6,.5,.5).translate(CA+1.2+k*.7,.25+(k%2)*.5,vW+W*1.1),new THREE.MeshLambertMaterial({color:0x2f8a4a}));
  {const ring=new THREE.Mesh(new THREE.TorusGeometry(1.6,.07,8,32),new THREE.MeshLambertMaterial({color:0xb8bcc0}));const ux=4*uS,vv=vW+W*2.6;
   const wx=f.x+ux*ca-vv*sa,wz=f.z+ux*sa+vv*ca;ring.position.set(wx,2.6,wz);ring.rotation.y=-f.ang;X.CUR.add(ring);
   const post=new THREE.Mesh(new THREE.CylinderGeometry(.22,.35,2.4,10),new THREE.MeshLambertMaterial({color:0xe0ddd5}));post.position.set(wx,1.2,wz);X.CUR.add(post);
   const seat=new THREE.Mesh(new THREE.BoxGeometry(2.4,.4,1),new THREE.MeshLambertMaterial({color:0xd8d5cc}));seat.position.set(wx,.2,wz);seat.rotation.y=-f.ang;X.CUR.add(seat)}
  b.open=(x,z)=>{const q=cuLocal(x,z);return q.u>CA-1&&q.u<CB+1&&q.s>-1&&q.s<CD+1};   // CU 자리는 건물이 아님(걸어 들어감), 벽·유리는 아래 CX.walkBlock이 막음
  window.__obelisk={x:f.x,z:f.z,ang:f.ang,w:f.w,d:f.d,h:H,W,uS};return true};
const cuLocal=(x,z)=>{const c=CX.__cu,f=c.f,dx=x-f.x,dz=z-f.z,ca=Math.cos(f.ang),sa=Math.sin(f.ang),v=-dx*sa+dz*ca;return {u:dx*ca+dz*sa,s:c.W*(c.vW-v)}};
{const wb0=CX.walkBlock;CX.walkBlock=(x,z,y)=>{const c=CX.__cu;if(c){const q=cuLocal(x,z),R=.36,{CA,CB,CD,DH,CU0,uS}=c;
  if(q.u>CA-1&&q.u<CB+1&&q.s>.04&&q.s<CD+1){   // CU 가게 안·유리·벽 둘레
    const inRoom=q.u>CA+R&&q.u<CB-R&&q.s>.4+R&&q.s<CD-R,inDoor=q.u>CU0-DH+R&&q.u<CU0+DH-R&&q.s<1.2;
    if(!inRoom&&!inDoor)return true;
    const hit=(u0,u1,s0,s1)=>q.u>Math.min(u0,u1)-R&&q.u<Math.max(u0,u1)+R&&q.s>s0-R&&q.s<s1+R;
    if(hit(CU0-7*uS,CU0-3*uS,3.95,4.85)||hit(CU0+3*uS,CU0+7*uS,3.95,4.85)||hit(CU0-4.3*uS,CU0-1.7*uS,1.55,2.25))return true;   // 진열대 2줄·계산대
    return false}}
  return wb0?wb0(x,z,y):undefined};window.__cuWalk=(x,z)=>({wb:CX.walkBlock(x,z,0),cu:CX.__cu})}   // 시험용
const cb=CX.building;CX.building=(b,X)=>isPG(b)?pgBuild(b,X):isOB(b)?obBuild(b,X):cb(b,X)}
return CX})();
