/* 피지 시가토카 전용 코드 (2026-12-06, 사용자 선택: 시안 docs/mockups/fiji_look.html 5번 = 구역별)
   - 기본(②알록달록 열대): 분홍·노랑·민트·하늘·흰 벽 단층집 + 빨강·초록·파랑·회색 양철 지붕(엔진 망사르 지붕을 낮은 박공처럼), 바닥은 풀+붉은 흙 얼룩
   - 읍내(④상가): 시가토카 읍내 둘레 550m. 2층 콘크리트 상가(크림·노랑·산호색), 평지붕, 1층 상점·차양(엔진, 가짜 상호), 바닥에 회색 포장
   - 바닷가(③나무집): 바다(map.js water[0] 땅 고리) 350m 안. 갈색 판자벽, 짙은 갈색 높은 지붕, 모래(map.js nat.beach)
   - 야자수는 엔진 STY.palms(city.js style.palms) */
window.CITY_X=(()=>{
const CX={};
const hs=b=>{const v=Math.sin(b.pts[0][0]*12.9898+b.pts[0][1]*78.233)*43758.5453;return v-Math.floor(v)};
const M0=window.CITY_MAP||{},O=M0.origin||[177.508,-18.142];
const kx=111320*Math.cos(O[1]*Math.PI/180),ky=110574,LL=(lon,lat)=>[(lon-O[0])*kx,-(lat-O[1])*ky];
const TOWN=LL(177.5070,-18.1405),TOWN_R=550;
// 바닷가 판정: 바다 고리(water[0])의 땅 구멍 테두리 점을 40m 격자에 넣어 둔다
const SEA=new Map(),G=40;
{const w=(M0.water||[])[0];if(w)for(const r of w.slice(1))for(let i=0;i+1<r.length;i+=2){const x=r[i]/10,z=r[i+1]/10;if(Math.abs(x)>9000||Math.abs(z)>9000)continue;const k=Math.floor(x/G)+','+Math.floor(z/G);if(!SEA.has(k))SEA.set(k,[x,z])}}
const nearSea=(x,z,R)=>{const n=Math.ceil(R/G),i0=Math.floor(x/G),j0=Math.floor(z/G);for(let i=-n;i<=n;i++)for(let j=-n;j<=n;j++){const p=SEA.get((i0+i)+','+(j0+j));if(p&&Math.hypot(p[0]-x,p[1]-z)<R)return true}return false};
const zoneAt=(x,z)=>Math.hypot(x-TOWN[0],z-TOWN[1])<TOWN_R?'town':nearSea(x,z,350)?'coast':'base';
CX.zoneAt=zoneAt;   // 시험용
const cen=b=>{let x=0,z=0;for(const p of b.pts){x+=p[0];z+=p[1]}return [x/b.pts.length,z/b.pts.length]};
const zoneOf=b=>b._fz||(b._fz=zoneAt(...cen(b)));

let FM=null;
const mats=X=>{if(FM)return FM;const THREE=X.THREE;let sd=5;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const tex=draw=>{const [a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);draw(x,y);
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
    return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})};   // 그림 한 장 = 가로 32m, 세로 48m
  const lit=(y,x0,y0,w,h)=>{if(r()<.45){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.4;y.fillRect(x0,y0,w,h);y.globalAlpha=1}};
  // 칠한 단층집: 층(3.2m≈26px)마다 창 + 흰 창틀, 아래 굽도리
  const painted=wall=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let f=0;f<14;f++){const y0=f*27;for(let c=0;c<5;c++)if(r()<.6){const cx=c*51+12;x.fillStyle='#fff';x.fillRect(cx-2,y0+6,26,17);x.fillStyle='#3b4a55';x.fillRect(cx,y0+8,22,13);x.fillStyle='rgba(255,255,255,.5)';x.fillRect(cx+10,y0+8,2,13);lit(y,cx,y0+8,22,13)}
      x.fillStyle='rgba(0,0,0,.08)';x.fillRect(0,y0+24,256,3)}});
  // 콘크리트 상가: 층(3.6m≈29px)마다 넓은 창 줄
  const shop=wall=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let f=0;f<13;f++){const y0=f*29;for(let c=0;c<4;c++){const cx=c*64+8;x.fillStyle='#55697a';x.fillRect(cx,y0+7,46,15);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(cx,y0+22,46,3);lit(y,cx,y0+7,46,15)}
      x.fillStyle='rgba(0,0,0,.07)';x.fillRect(0,y0,256,2)}});
  // 판자벽 나무집: 가로 판자 줄 + 작은 창
  const plank=wall=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);
    for(let k=0;k<384;k+=6){x.fillStyle=r()<.5?'rgba(0,0,0,.12)':'rgba(255,230,190,.08)';x.fillRect(0,k,256,2)}
    for(let f=0;f<14;f++){const y0=f*27;for(let c=0;c<4;c++)if(r()<.45){const cx=c*64+20;x.fillStyle='#2b2118';x.fillRect(cx,y0+8,20,12);lit(y,cx,y0+8,20,12)}}});
  // 양철 지붕: 골 줄무늬
  const tin=(col,ln)=>tex((x,y)=>{x.fillStyle=col;x.fillRect(0,0,256,384);for(let u=0;u<256;u+=8){x.fillStyle=ln;x.fillRect(u,0,3,384)}
    for(let i=0;i<500;i++){x.fillStyle='rgba(90,50,20,.12)';x.fillRect(r()*256,r()*384,2+r()*4,1+r()*3)}});   // 녹 얼룩
  const thatch=col=>tex((x,y)=>{x.fillStyle=col;x.fillRect(0,0,256,384);for(let i=0;i<2600;i++){x.fillStyle=r()<.5?'rgba(0,0,0,.18)':'rgba(220,180,110,.14)';x.fillRect(r()*256,r()*384,1.5,4+r()*6)}});
  FM={painted:['#f6b3c8','#ffe27a','#9de3cf','#bfe0ee','#f4f1ea','#ffc58a'].map(painted),
      shop:['#f3f0e8','#f4d35e','#e86a5c','#e9e2cf','#9fd3c7'].map(shop),
      plank:['#9c7650','#b08a5e','#7f5f40'].map(plank),
      tin:[['#c8312e','#a22420'],['#2e8b57','#236b43'],['#2f6fa8','#255a8a'],['#9aa3a8','#7f888d']].map(([a,b])=>tin(a,b)),
      thatch:['#5a4030','#6b4a32'].map(thatch),flat:null};
  FM.flat=new THREE.MeshLambertMaterial({color:0xb8b4aa});
  const all=[...FM.painted,...FM.shop,...FM.plank,...FM.tin,...FM.thatch];
  CX.tiledMats=(CX.tiledMats||[]).concat(all);
  for(const m of all)m.color.multiplyScalar(.66);   // 한낮에 하얗게 날아가지 않게(파리·호놀룰루와 같은 방법)
  return FM};
CX.wallMat=(b,h,X)=>{if(b.lm&&b.lm.shape)return null;const M=mats(X),q=hs(b),z=zoneOf(b);
  if(z!=='town')b.noShop=true;   // 상점·차양·간판은 읍내 건물에만
  return z==='town'?M.shop[Math.floor(q*M.shop.length)]:z==='coast'?M.plank[Math.floor(q*M.plank.length)]:M.painted[Math.floor(q*M.painted.length)]};
CX.roofMat=(b,X)=>{const M=mats(X),q=hs(b),z=zoneOf(b);return z==='town'?M.flat:z==='coast'?M.thatch[Math.floor(q*2)]:M.tin[Math.floor(q*7)%4]};
// 기운 지붕: 엔진 망사르 지붕으로 낮은 양철 지붕(기본)·높은 초가 느낌 지붕(바닷가). 읍내 상가는 평지붕. 큰 건물(창고)은 평지붕
CX.mansard=(b,h,X)=>{const z=zoneOf(b);if(z==='town'||h>9)return null;
  let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9;for(const p of b.pts){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);z0=Math.min(z0,p[1]);z1=Math.max(z1,p[1])}
  const s=Math.min(x1-x0,z1-z0);if(s<4||s>30)return null;const ins=Math.min(s*.42,4);
  return z==='coast'?{mh:Math.min(h*.55,ins*1.3+.6),ins}:{mh:Math.min(h*.35,ins*.5+.4),ins}};
// 바닥: 풀에 붉은 흙 얼룩(엔진 기본 보랏빛 포장 대신)
CX.walkTex=tileTex=>{let sd=13;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  return tileTex(x=>{x.fillStyle='#4f7d34';x.fillRect(0,0,256,256);
    for(let i=0;i<14;i++){const cx=r()*256,cy=r()*256,rr=10+r()*30;const g=x.createRadialGradient(cx,cy,2,cx,cy,rr);g.addColorStop(0,'rgba(120,70,40,.38)');g.addColorStop(1,'rgba(120,70,40,0)');x.fillStyle=g;x.fillRect(cx-rr,cy-rr,rr*2,rr*2)}
    for(let i=0;i<5000;i++){x.fillStyle=r()<.5?'rgba(20,50,10,.2)':'rgba(140,180,90,.08)';x.fillRect(r()*256,r()*256,1.2,1+r()*2.5)}})};
// 아스팔트: 엔진 기본(푸른 회색)은 열대 햇빛에서 보랏빛으로 보여 따뜻한 회색으로
CX.asphaltTex=tileTex=>{let sd=17;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  return tileTex(x=>{x.fillStyle='#4b4844';x.fillRect(0,0,256,256);for(let i=0;i<4000;i++){x.fillStyle=r()<.5?'rgba(0,0,0,.16)':'rgba(255,240,220,.07)';x.fillRect(r()*256,r()*256,1.5,1.5)}})};
// 읍내 회색 포장 + 바닷가 모래
CX.plateY=-2;   // 엔진의 어두운 밑판을 2m 아래로: 풀밭 판(-0.03)과 5cm 차이로는 먼 거리(시작 화면 높은 카메라, 수백 m)에서 깊이 정밀도가 모자라 밑판이 얼룩덜룩 비쳤다(2026-12-06 어려운 일 5)
CX.init=X=>{const THREE=X.THREE,g=new THREE.Group();
  // 범위 전체 풀밭 바닥(땅 그물 -0.03과 엔진 바닥 0 사이): 엔진 바닥이 비는 곳에 어두운 밑판(보랏빛)이 보이던 것을 덮는다
  {const B=(M0.box||[-20000,-8000,56000,48000]).map(v=>v/10),pad=400,w=B[2]-B[0]+pad*2,d=B[3]-B[1]+pad*2;
   const [cv,cx]=X.cnv(256,256);let sd=13;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;cx.fillStyle='#4f7d34';cx.fillRect(0,0,256,256);
   for(let i=0;i<14;i++){const px=r()*256,py=r()*256,rr=10+r()*30,gr=cx.createRadialGradient(px,py,2,px,py,rr);gr.addColorStop(0,'rgba(120,70,40,.38)');gr.addColorStop(1,'rgba(120,70,40,0)');cx.fillStyle=gr;cx.fillRect(px-rr,py-rr,rr*2,rr*2)}
   for(let i=0;i<5000;i++){cx.fillStyle=r()<.5?'rgba(20,50,10,.2)':'rgba(140,180,90,.08)';cx.fillRect(r()*256,r()*256,1.2,1+r()*2.5)}
   const t=new THREE.CanvasTexture(cv);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(w/40,d/40);t.anisotropy=X.aniso;
   const m=new THREE.Mesh(new THREE.PlaneGeometry(w,d,Math.ceil(w/200),Math.ceil(d/200)).rotateX(-Math.PI/2),new THREE.MeshLambertMaterial({map:t}));m.position.set((B[0]+B[2])/2,-.03,(B[1]+B[3])/2);g.add(m)}   // 엔진 바닥(0)과 밑판(-0.08) 사이. polygonOffset은 쓰지 않는다(비스듬히 보면 깊이가 8cm보다 더 밀려 밑판 뒤로 숨어 보랏빛이 됐음, 2026-12-06 어려운 일 4)
  const town=new THREE.Mesh(new THREE.RingGeometry(.01,TOWN_R,48,12).rotateX(-Math.PI/2),new THREE.MeshLambertMaterial({color:0xb9a582,polygonOffset:true,polygonOffsetFactor:-.5,polygonOffsetUnits:-.5}));town.position.set(TOWN[0],.012,TOWN[1]);town.receiveShadow=false;g.add(town);
  const sand=new THREE.MeshLambertMaterial({color:0xb89e6a,polygonOffset:true,polygonOffsetFactor:-.5,polygonOffsetUnits:-.5});
  for(const f of ((M0.nat||{}).beach||[])){const P=[];for(let i=0;i+1<f.length;i+=2)P.push(new THREE.Vector2(f[i]/10,-f[i+1]/10));if(P.length<3)continue;
    const geo=new THREE.ShapeGeometry(new THREE.Shape(P));geo.rotateX(-Math.PI/2);const m=new THREE.Mesh(geo,sand);m.position.y=.016;m.receiveShadow=false;g.add(m)}
  X.scene.add(g)};
return CX})();
