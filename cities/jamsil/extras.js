/* 잠실 전용 코드 (서울 cities/seoul/extras.js를 복사해 잠실 자료로 바꿈, 2026-12-05. 아래 설명 중 강남 이야기는 서울 것)
   서울 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 지하철 출구 기둥 29곳 (공원·미디어폴·출구 계단은 2026-12-04 사용자 요청으로 뺐다: 가볍게)
   - wallMat / afterLandmarks: 한국 거리(아파트 동 번호, 업무용 유리 고층과 옥상 이름 상자, 옥상 십자가)
   - building / lmWall / landmark: 명소 모양 4곳(city.js landmarks의 shape: kuk 국기원, wave 물결 탑, hive 구멍 벽, dark 검은 유리 고층)
   - 공원·광장·명소: 2026-12-03 승인 시안 docs/mockups/seoul_park_landmarks.html (A·B·C안 + 명소 4곳)
   - 지하철 출구 (2026-12-03 승인 시안 B안: 회색 낮은 벽으로 둘러싼 열린 계단 + 세운 표지판)
     자리와 번호는 OSM railway=subway_entrance(강남역 12곳, 신논현역 9곳, 역삼역 8곳). 게임 글자는 영어 */
window.CITY_X=(()=>{
const CX={};
// 명소 5곳(2026-12-08, 시안 docs/mockups/jamsil_landmarks5.html 모두 1번) 지도 손질: 엔진보다 먼저 읽히므로 여기서 바꾼다(번호 대신 중심 좌표로 찾음)
// 서울놀이마당 자리 36m 상자(OSM 잘못) 빼기 → 아래 lm5가 낮은 원형 마당을 세움 / 몰 높이 34→35.2m(엔진은 35m 이하 건물에 층 간판을 붙여 유리 띠 벽을 가림)
{const M=window.CITY_MAP;if(M&&M.bld){const cen=r=>{let x=0,z=0;const n=(r.length-1)/2;for(let i=1;i<r.length;i+=2){x+=r[i];z+=r[i+1]}return [x/n/10,z/n/10]};
  for(let i=M.bld.length-1;i>=0;i--){const r=M.bld[i],[x,z]=cen(r);
    if(r[0]===360&&Math.hypot(x+467,z-14)<6){M.bld.splice(i,1);if(M.bcode)M.bcode.splice(i,1)}
    else if(r[0]===340&&Math.hypot(x-81,z+465)<6)r[0]=352}}}
/* 호숫가 큰길 당기기(2026-12-09 잠실7, 시안 docs/mockups/jamsil_gap.html 3 "큰길을 호수 쪽으로"): 숲(옹벽에서 30m) 앞에 넓은 빈 돌바닥이 남는 곳은
   큰길(차도, 종류 0·1)을 물가 쪽으로 옮겨 물가~차도 끝이 PULL_G m가 되게 한다. 물가에서 PULL_MAX m 넘게 먼 길, 물 사이에 건물이 있는 길은 그대로.
   꼭짓점마다 옮길 거리를 30m 가우시안으로 부드럽게 해 꺾이지 않게 하고, 노드를 같이 쓰는 골목은 끝만 따라온다. 주소에 &nopull=1이면 끔. 확인용 window.__pull {n,max} */
const PULL_G=48,PULL_MAX=100;
{const M=window.CITY_MAP;if(M&&M.edges&&M.water&&!/nopull/.test(location.search)){
  const rings=[];for(const poly of M.water)for(const r of poly){const P=[];for(let i=0;i<r.length;i+=2)P.push([r[i]/10,r[i+1]/10]);rings.push(P)}
  const near=(x,z)=>{let b=null;for(const P of rings)for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],l=dx*dx+dz*dz||1;let f=((x-a[0])*dx+(z-a[1])*dz)/l;f=f<0?0:f>1?1:f;const px=a[0]+dx*f,pz=a[1]+dz*f,d=Math.hypot(px-x,pz-z);if(!b||d<b.d)b={d,px,pz}}return b};
  const BB=M.bld.map(r=>{const P=[];let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(let i=1;i<r.length;i+=2){const p=[r[i]/10,r[i+1]/10];P.push(p);x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);z0=Math.min(z0,p[1]);z1=Math.max(z1,p[1])}return {P,bb:[x0,z0,x1,z1]}});
  const o3=(p,q,r)=>Math.sign((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])),sx=(a,b,c,d)=>o3(a,b,c)!==o3(a,b,d)&&o3(c,d,a)!==o3(c,d,b);
  const blocked=(a,b)=>BB.some(o=>{if(Math.max(a[0],b[0])<o.bb[0]||Math.min(a[0],b[0])>o.bb[2]||Math.max(a[1],b[1])<o.bb[1]||Math.min(a[1],b[1])>o.bb[3])return false;for(let i=0;i<o.P.length;i++)if(sx(a,b,o.P[i],o.P[(i+1)%o.P.length]))return true;return false});
  const ok=e=>e[6]&&e[5]<=1,V=[],hw={};for(const e of M.edges)if(ok(e))for(const k of [0,1])hw[e[k]]=Math.max(hw[e[k]]||0,e[2]/20);
  for(const n in hw)V.push({n:+n,x:M.nodes[2*n]/10,z:M.nodes[2*n+1]/10,hw:hw[n]});
  M.edges.forEach(e=>{if(ok(e))for(let j=7;j<e.length-1;j+=2)V.push({e,j,x:e[j]/10,z:e[j+1]/10,hw:e[2]/20})});
  for(const v of V){v.dx=v.dz=0;const q=near(v.x,v.z),gap=q.d-v.hw;if(gap<=PULL_G||gap>PULL_MAX||blocked([v.x,v.z],[q.px,q.pz]))continue;const m=gap-PULL_G;v.dx=(q.px-v.x)/q.d*m;v.dz=(q.pz-v.z)/q.d*m}
  let n=0,mx=0;const R2=900,SM=V.map(v=>{let a=0,b=0,w=0;for(const u of V){const d2=(u.x-v.x)**2+(u.z-v.z)**2;if(d2>4*R2)continue;const k=Math.exp(-d2/R2);a+=u.dx*k;b+=u.dz*k;w+=k}return [a/w,b/w]});
  V.forEach((v,k)=>{const [dx,dz]=SM[k],m=Math.hypot(dx,dz);if(m<.5)return;n++;mx=Math.max(mx,m);const X=Math.round((v.x+dx)*10),Z=Math.round((v.z+dz)*10);if(v.e){v.e[v.j]=X;v.e[v.j+1]=Z}else{M.nodes[2*v.n]=X;M.nodes[2*v.n+1]=Z}});
  window.__pull={n,max:+mx.toFixed(1)}}}
/* 더 스피어 건너편 블록(2026-12-09 잠실8, 시안 docs/mockups/jamsil_sphere_block.html 4 "식당 줄 + 뒤 오피스텔"): 원본 지도에 건물이 없는
   석촌호수로 남쪽·송파대로 서쪽·송파대로49길 북쪽 블록에 앞(호수로 쪽) 2~3층 식당 7동, 뒤(49길 쪽) 12층 오피스텔 1동을 지도에 넣는다.
   큰길 당기기 뒤의 길을 따라 자리를 잡고(길·기존 건물에 안 닿게), 아래 sblock()이 식당 1층 간판·차양을 붙인다. &noblock=1이면 끔. 확인용 window.__sblock */
const SBLK=[];
{const M=window.CITY_MAP;if(M&&M.edges&&M.bld&&!/noblock/.test(location.search)){
  const N=n=>[M.nodes[2*n]/10,M.nodes[2*n+1]/10],line=e=>{const a=[N(e[0])];for(let j=7;j<e.length-1;j+=2)a.push([e[j]/10,e[j+1]/10]);a.push(N(e[1]));return a};
  const SG=[];for(const e of M.edges){const L=line(e);for(let i=0;i<L.length-1;i++)SG.push([L[i],L[i+1],e[2]/20])}
  const rd=(x,z)=>{let m=1e9;for(const [a,c,h] of SG){if(Math.min(a[0],c[0])-30>x||Math.max(a[0],c[0])+30<x||Math.min(a[1],c[1])-30>z||Math.max(a[1],c[1])+30<z)continue;const dx=c[0]-a[0],dz=c[1]-a[1],l=dx*dx+dz*dz||1;let f=((x-a[0])*dx+(z-a[1])*dz)/l;f=f<0?0:f>1?1:f;m=Math.min(m,Math.hypot(a[0]+dx*f-x,a[1]+dz*f-z)-h)}return m};
  const inP=(p,P)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>p[1])!==(b[1]>p[1])&&p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
  const OLD=M.bld.map(r=>{const P=[];for(let i=1;i<r.length;i+=2)P.push([r[i]/10,r[i+1]/10]);return P}).filter(P=>P.some(p=>Math.abs(p[0])<260&&Math.abs(p[1]-150)<200));
  const hit=(Q,gap)=>{for(const P of OLD.concat(SBLK.map(b=>b.P))){if(Q.some(p=>inP(p,P))||P.some(p=>inP(p,Q)))return true}
    for(let i=0;i<4;i++){const a=Q[i],b=Q[(i+1)%4];for(let f=0;f<=1;f+=.125)if(rd(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)<gap)return true}return false};
  const rect=(cx,cz,ux,uz,w,d)=>{const nx=-uz,nz=ux;return [[cx-ux*w/2-nx*d/2,cz-uz*w/2-nz*d/2],[cx+ux*w/2-nx*d/2,cz+uz*w/2-nz*d/2],[cx+ux*w/2+nx*d/2,cz+uz*w/2+nz*d/2],[cx-ux*w/2+nx*d/2,cz-uz*w/2+nz*d/2]]};
  const nm=k=>M.edges.filter(e=>e[4]===k);
  // 교차로(송파대로 12 × 석촌호수로 56) 노드: 두 길이 같이 쓰는 노드 중 더 스피어 모퉁이(원래 (21,78)) 가장 가까운 것
  const n12=new Set(),n56=new Set();for(const e of nm(12))for(const k of [0,1])n12.add(e[k]);for(const e of nm(56))for(const k of [0,1])n56.add(e[k]);
  let C=null,cd=1e9;for(const n of n12)if(n56.has(n)){const [x,z]=N(n),d=Math.hypot(x-21,z-78);if(d<cd){cd=d;C=n}}
  const e56=C!==null&&nm(56).filter(e=>e[0]===C||e[1]===C).map(e=>{const L=line(e);return e[0]===C?L:L.reverse()}).sort((a,b)=>b[b.length-1][1]-a[a.length-1][1])[0];   // 남서쪽(블록 쪽)으로 가는 가지
  const s49=nm(40).map(line);
  if(e56&&s49.length&&cd<40){const [cx0,cz0]=N(C);
    // 블록 안쪽 기준점: 교차로와 49길 가운데의 중간
    let bx=0,bz=0,bn=0;for(const L of s49)for(const p of L)if(Math.hypot(p[0]-cx0,p[1]-cz0)<170){bx+=p[0];bz+=p[1];bn++}const RX=(cx0+bx/bn)/2,RZ=(cz0+bz/bn)/2;
    const at=(L,t)=>{for(let i=0;i<L.length-1;i++){const a=L[i],b=L[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(t<=l||i===L.length-2){const f=Math.min(1,t/l);return [a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f]}t-=l}};
    const len=L=>{let s=0;for(let i=0;i<L.length-1;i++)s+=Math.hypot(L[i+1][0]-L[i][0],L[i+1][1]-L[i][1]);return s};
    // 앞: 식당 7동(시안 순서: 3·2·3·2·3·2·3층, 폭은 시안 비율). 높이 3층 8.9m·2층 6.8m: 엔진은 9m 이상에만 위층 간판을 붙여 시안처럼 위층은 창만 보이게
    const FR=[[12,3],[11,2],[12,3],[11,2],[12,3],[11,2],[12,3]],hw=nm(56).filter(e=>e[0]===C||e[1]===C)[0][2]/20,L=e56,T=len(L);let t=20,k=0;
    while(k<FR.length&&t<T-8){const [w,f]=FR[k],a=at(L,t),b=at(L,t+w);let ux=b[0]-a[0],uz=b[1]-a[1];const ul=Math.hypot(ux,uz)||1;ux/=ul;uz/=ul;let nx=-uz,nz=ux;
      const mx=(a[0]+b[0])/2,mz=(a[1]+b[1])/2;if((RX-mx)*nx+(RZ-mz)*nz<0){nx=-nx;nz=-nz}
      let ok=null;for(const sb of [5,6,7.5,9]){const D=13+(k%3),off=hw+sb+D/2,Q=rect(mx+nx*off,mz+nz*off,ux,uz,w,D);if(!hit(Q,3)){ok={P:Q,h:f===3?8.9:6.8,f,ux,uz,nx:-nx,nz:-nz,w,D,i:k,front:[mx+nx*(hw+sb),mz+nz*(hw+sb)]};break}}
      if(ok){SBLK.push(ok);k++;t+=w+1.2}else t+=1.5}
    // 뒤: 12층 오피스텔 1동(49길 북쪽 가, 블록 가운데에 가장 가까운 곳)
    let best=null;for(const L2 of s49){const T2=len(L2);for(let t2=8;t2<T2-8;t2+=2){const a=at(L2,t2-15),b=at(L2,t2+15);let ux=b[0]-a[0],uz=b[1]-a[1];const ul=Math.hypot(ux,uz)||1;ux/=ul;uz/=ul;let nx=-uz,nz=ux;const m=at(L2,t2);
      if((RX-m[0])*nx+(RZ-m[1])*nz<0){nx=-nx;nz=-nz}const off=3.5+5+9,cx=m[0]+nx*off,cz=m[1]+nz*off;if(Math.hypot(cx-cx0,cz-cz0)>150)continue;const Q=rect(cx,cz,ux,uz,28,18);if(hit(Q,3))continue;
      const sc=Math.hypot(cx-RX,cz-RZ);if(!best||sc<best.sc)best={sc,P:Q,h:12*3.3+1.2,f:12,back:1}}}
    if(best)SBLK.push(best);
    let A=0;{const r=M.bld[0];for(let i=1;i<r.length-2;i+=2)A+=r[i]*r[i+3]-r[i+2]*r[i+1]}   // 기존 건물과 같은 감김 방향
    for(const b of SBLK){let P=b.P.slice();let a=0;for(let i=0;i<4;i++){const p=P[i],q=P[(i+1)%4];a+=p[0]*q[1]-q[0]*p[1]}if(Math.sign(a)!==Math.sign(A)&&A)P.reverse();
      const r=[Math.round(b.h*10)];for(const p of P)r.push(Math.round(p[0]*10),Math.round(p[1]*10));M.bld.push(r);if(M.bcode)M.bcode.push(2)}}
  window.__sblock={n:SBLK.length,food:SBLK.filter(b=>!b.back).length,office:SBLK.filter(b=>b.back).length}}}
// 역: 이름, 노선 번호, 노선 색 (2호선 초록, 8호선 분홍, 9호선 금색). 자리는 OSM railway=subway_entrance(2026-12-05)
const ST={J:['JAMSIL','2','#00a84d'],S:['SEOKCHON','8','#e6186c'],G:['SEOKCHON GOBUN','9','#bdb092'],N:['SONGPA NARU','9','#bdb092'],M:['MONGCHONTOSEONG','8','#e6186c'],P:['SONGPA','8','#e6186c']};
// [경도, 위도, 역, 출구 번호]
const EXITS=[[127.09973,37.51426,'J',7],[127.11279,37.51704,'M',2],[127.11236,37.51703,'M',3],[127.11223,37.51759,'M',4],[127.1126,37.51783,'M',5],[127.10118,37.51328,'J',1],[127.1009,37.51285,'J',2],[127.10047,37.51288,'J',"2-1"],[127.10023,37.51238,'J',3],[127.09922,37.51266,'J',4],[127.09887,37.51313,'J',5],[127.09912,37.51405,'J',6],[127.10424,37.51428,'J',11],[127.10454,37.51444,'J',10],[127.10719,37.50565,'S',1],[127.10762,37.50565,'S',2],[127.10787,37.50537,'S',3],[127.10766,37.50501,'S',4],[127.1072,37.5048,'S',5],[127.10667,37.50481,'S',6],[127.10649,37.50503,'S',7],[127.10665,37.5054,'S',8],[127.11251,37.49979,'P',1],[127.11204,37.49954,'P',4],[127.10118,37.51382,'J',8],[127.11329,37.51771,'M',1],[127.10431,37.51479,'J',9],[127.11189,37.51021,'N',1],[127.11239,37.51,'N',4],[127.11261,37.51038,'N',3],[127.11212,37.51061,'N',2],[127.09679,37.50224,'G',4],[127.09716,37.50223,'G',3],[127.09721,37.50264,'G',2],[127.09681,37.50265,'G',1],[127.10237,37.51101,'J',"2-2"],[127.10167,37.51081,'J',"2-3"]];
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
  const hotel=tex((x,y)=>{x.fillStyle='#efeee8';x.fillRect(0,0,256,384);   // 호텔 레이크(2026-12-10 사용자 승인 2안): 흰 타일 벽 + 작은 파란 창 격자(층 3m, 창 폭 1.5m, 32m에 8칸)
    x.fillStyle='rgba(0,0,0,.05)';for(let f=0;f<16;f++)x.fillRect(0,f*24+23,256,1);
    for(let f=0;f<16;f++)for(let c=0;c<8;c++){const x0=c*32+10,y0=f*24+6;x.fillStyle='#c9c7bf';x.fillRect(x0-1,y0-1,14,13);x.fillStyle='#5c9ccc';x.fillRect(x0,y0,12,11);x.fillStyle='rgba(255,255,255,.3)';x.fillRect(x0,y0,12,3);
      if(r()<.35){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.5;y.fillRect(x0,y0,12,11);y.globalAlpha=1}}});
  KM={apt:[apt('#bfc3c0','#6f8596'),apt('#c4beb4','#72889a')],off:[off('#2e5a80','#203f5e'),off('#35668c','#244a6a'),off('#284f72','#1a3650')],steel,hotel};
  CX.tiledMats=(CX.tiledMats||[]).concat(KM.apt,KM.off,[steel,hotel]);return KM};
const TOWER={crown:1,step:1,steel:1};   // 2026-12-04 승인 시안 docs/mockups/seoul_towers_signs.html: 벽은 업무 빌딩 유리, 꼭대기만 따로
CX.wallMat=(b,h,X)=>{const s=b.lm&&b.lm.shape;if(s&&!TOWER[s])return null;   // 다른 모양 명소는 빼고, 이름만 있는 명소는 한국 거리 재질 그대로
  const M=krMats(X),q=hs(b);if(s)return s==='steel'?M.steel:M.off[Math.floor(q*3)];
  if(b.code===1){APT.push(b);return M.apt[q<.7?0:1]}
  if(b.code===3||(h>=12&&h<=40&&q<.035))CROSS.push(b);
  if(h>=40){OFFICE.push(b);return M.off[Math.floor(q*3)]}
  return null};
// 명소 5곳 벽(2026-12-08): 몰은 층마다 유리 띠, 호텔은 유리 그대로지만 옥상 회사 이름 상자 없이(왕관 간판 자리), 놀이공원 단지는 옥상 십자가 없이
const LM5={mall:[81,-465],castle:[-466,-155],hotel:[-323,-205],nori:[-467,14],stage:[-230,-55]};
const cenOf=P=>{let x=0,z=0;for(const p of P){x+=p[0];z+=p[1]}return [x/P.length,z/P.length]};
const isAt=(b,c,tol)=>{const [x,z]=cenOf(b.pts);return Math.hypot(x-c[0],z-c[1])<(tol||8)};
let MALLM=null;
const mallMat=X=>{if(MALLM)return MALLM;const THREE=X.THREE,[a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);let sd=5;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(let f=0;f<8;f++){const y0=f*48,g=x.createLinearGradient(0,y0+12,0,y0+48);g.addColorStop(0,'#6a8fab');g.addColorStop(1,'#3a5872');   // 한 층 6m: 흰 띠 1.5m + 유리 4.5m
    x.fillStyle='#dfe2de';x.fillRect(0,y0,256,12);x.fillStyle='rgba(0,0,0,.12)';x.fillRect(0,y0+10,256,2);x.fillStyle=g;x.fillRect(0,y0+12,256,36);
    x.fillStyle='rgba(255,255,255,.22)';x.fillRect(0,y0+13,256,4);x.fillStyle='#cfd8de';for(let c=0;c<=16;c++)x.fillRect(c*16,y0+12,1.5,36);
    for(let c=0;c<16;c++)if(r()<.6){y.fillStyle=r()<.6?'#fff1d6':'#eaf4ff';y.globalAlpha=.45+r()*.45;y.fillRect(c*16+2,y0+14,13,32);y.globalAlpha=1}}
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
  MALLM=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});MALLM.emissiveIntensity=(KM&&KM.off[0].emissiveIntensity)||.12;   // 밤낮 세기는 엔진이 CX.tiledMats로 바꾼다(처음 값은 다른 벽과 같게)
  window.__mallM=MALLM;CX.tiledMats=(CX.tiledMats||[]).concat([MALLM]);return MALLM};
CX.wallMat=(prev=>(b,h,X)=>{if(!b.pts)return prev(b,h,X);
  if(isAt(b,LM5.mall))return mallMat(X);
  if(isAt(b,LM5.hotel)&&h>100){const M=krMats(X);return M.off[Math.floor(hs(b)*3)]}
  if(isAt(b,LM5.castle,12)&&h>25&&h<32)return null;
  return prev(b,h,X)})(CX.wallMat);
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
  // 잠실(2026-12-05 사용자 선택, 서울과 같은 모양): 석촌역 사거리(송파대로×백제고분로) 2곳, 잠실역 사거리(송파대로×올림픽로) 4곳. 서 있는 곳은 교차로 앞 90m(지도 길에서 계산)
  const GAN=[
    [[127.10651,37.50583],[127.10707,37.50520],['l','올림픽공원','Olympic Park','방이','Bangi'],['u','가락시장','Garak Market','성남','Seongnam']],
    [[127.10762,37.50456],[127.10707,37.50520],['u','잠실','Jamsil','잠실대교','Jamsil Br.'],['r','올림픽공원','Olympic Park','방이','Bangi']],
    [[127.10084,37.51261],[127.10028,37.51326],['l','종합운동장','Sports Complex','삼성','Samseong'],['u','잠실대교','Jamsil Br.','구의','Guui']],
    [[127.09935,37.51309],[127.10028,37.51326],['u','올림픽공원','Olympic Park','천호','Cheonho'],['r','석촌호수','Seokchon Lake','가락시장','Garak Market']],
    [[127.10121,37.51349],[127.10028,37.51326],['l','석촌호수','Seokchon Lake','가락시장','Garak Market'],['u','종합운동장','Sports Complex','삼성','Samseong']],
    [[127.09973,37.51400],[127.10028,37.51326],['l','올림픽공원','Olympic Park','천호','Cheonho'],['u','석촌','Seokchon','가락시장','Garak Market']]];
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
   CM.edges.forEach(e=>{if(!e[6]||CM.names[e[4]]!=='Songpa-daero')return;const p=[nd(e[0])];for(let i=7;i<e.length;i+=2)p.push([e[i]/10,e[i+1]/10]);p.push(nd(e[1]));for(let i=0;i<p.length-1;i++)GS2.push([p[i],p[i+1]])});
   const tanAt=(x,z)=>{let b=1e9,t=[0,-1];for(const [a,c] of GS2){const dx=c[0]-a[0],dz=c[1]-a[1],L=dx*dx+dz*dz||1,u=Math.max(0,Math.min(1,((x-a[0])*dx+(z-a[1])*dz)/L)),d=Math.hypot(a[0]+dx*u-x,a[1]+dz*u-z);if(d<b){b=d;const l=Math.sqrt(L);t=dz>0?[-dx/l,-dz/l]:[dx/l,dz/l]}}return t};   // 북쪽(-z)을 향하게
   const across=(x,z,rx,rz)=>{const ext=sg=>{let last=0,off=0;for(let r=.5;r<=45;r+=.5){if(X.roadD(x+rx*r*sg,z+rz*r*sg)>0){last=r;off=0}else if((off+=.5)>14)break}return last};const R=ext(1),Lf=ext(-1);return [R,Lf]};
   const DEG={};CM.edges.forEach(e=>{DEG[e[0]]=(DEG[e[0]]||0)+1;DEG[e[1]]=(DEG[e[1]]||0)+1});const JN=Object.keys(DEG).filter(k=>DEG[k]>=3).map(k=>nd(+k));   // 갈림길(횡단보도가 생기는 곳)
   const STOPS=[[127.10707,37.50520],[127.10196,37.51122]],IL=40,IW=3.5;   // 잠실: 송파대로 중앙 버스정류장(석촌역 근처, 잠실로 사거리 근처). 자리는 아래에서 찾음
   const SLAB=[],CURB=[],MET=[],GLASS=[],BLUE=[],PPL=[];
   const put=(geo,arr,cx,cz,ry,lx,y,lz)=>{const o=new THREE.Object3D();o.position.set(cx+Math.cos(ry)*lx+Math.sin(ry)*lz,y,cz-Math.sin(ry)*lx+Math.cos(ry)*lz);o.rotation.y=ry;o.updateMatrix();arr.push(geo.applyMatrix4(o.matrix))};
   for(const [lon,lat] of STOPS){const [sx,sz]=X.LL(lon,lat);let spot=null;
    const GXZ=GAN.map(G=>X.LL(...G[0]));for(let j=0;j<44;j++){const off=(j%2?-1:1)*(40+Math.floor(j/2)*8);const [tx,tz]=tanAt(sx,sz);let cx=sx+tx*off,cz=sz+tz*off;const [dx,dz]=tanAt(cx,cz),rx=-dz,rz=dx;
     let [R,Lf]=across(cx,cz,rx,rz);if(!R&&!Lf)continue;const sh=(R-Lf)/2;cx+=rx*sh;cz+=rz*sh;   // 길 폭 가운데로
     let ok=!GXZ.some(([gx,gz])=>Math.hypot(gx-cx,gz-cz)<IL/2+8)&&!JN.some(([jx,jz])=>{const u=(jx-cx)*dx+(jz-cz)*dz,v=(jx-cx)*rx+(jz-cz)*rz;return Math.abs(u)<IL/2+12&&Math.abs(v)<32});for(let s=-IL/2-14;s<=IL/2+14&&ok;s+=2){const [a,b]=across(cx+dx*s,cz+dz*s,rx,rz);const w=a+b;if(w>60||w<14||Math.abs(a-b)>4)ok=false}   // 앞뒤 14m(횡단보도·옆길)까지 길 폭이 고른 곳만
     if(ok){spot=[cx,cz,dx,dz];break}}
    if(!spot)continue;const [scx,scz,dx,dz]=spot,rx0=-dz,rz0=dx;
    // 잠실: 송파대로는 상·하행 차도 사이가 넓은 보도(가운데 띠)라, 가운데에 두면 차도와 떨어진다 → 띠가 넓으면 양쪽 차도 가장자리에 하나씩(파란 기둥·사람이 차도 쪽)
    const gap=sg=>{let g=0;for(let r=0;r<=15;r+=.25){if(X.roadD(scx+rx0*r*sg,scz+rz0*r*sg)>0)break;g=r}return g},gR=gap(1),gL=gap(-1);
    const OFFS=gR+gL>IW+1.2?[gR-IW/2-.15,-(gL-IW/2-.15)]:[0];
    for(const of of OFFS){const cx=scx+rx0*of,cz=scz+rz0*of,ry=Math.atan2(dx,dz)+(of<0?Math.PI:0);   // 로컬 z = 길 방향, x = 가로(-x가 차도 쪽)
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
    CX.carBoxes.push([+cx.toFixed(2),+cz.toFixed(2),IL/2,IW/2,+ry.toFixed(4)]);window.__busStops.push({x:+cx.toFixed(1),z:+cz.toFixed(1)})}}
   const LM=(c,e,o)=>Object.assign(L(c,e),o||{});
   for(const [list,m] of [[SLAB,L(0x8d8f98,0x16171b)],[CURB,L(0xe2c84a,0x2a2410)],[MET,L(0xc9ced8,0x202228)],[GLASS,LM(0x8ccaf0,0x2c5578,{transparent:true,opacity:.72,depthWrite:false})],[BLUE,L(0x1f6fe0,0x0c2a66)]])
    if(list.length)X.scene.add(new THREE.Mesh(merge(THREE,list),m));
   if(PPL.length){const g=merge(THREE,PPL),C=[];for(const p of PPL)C.push(...p.attributes.color.array);g.setAttribute('color',new THREE.Float32BufferAttribute(C,3));X.scene.add(new THREE.Mesh(g,new THREE.MeshLambertMaterial({vertexColors:true,emissive:0x15151a})))}}
  function rr(){return (rr.s=(rr.s||7)*16807%2147483647)/2147483647}
  window.__exits=CX.exits;window.__scene=X.scene;CX.cam=()=>X.camera};   // 시험용(출구 스크린샷, CX.cam은 perf.js·weight.js가 쓴다)
// 같은 재질 조각들을 덩어리 하나로 (위치·법선·uv만)
const merge=(THREE,list)=>{const P=[],N=[],U=[];for(let g of list){if(g.index)g=g.toNonIndexed();P.push(...g.attributes.position.array);N.push(...g.attributes.normal.array);U.push(...g.attributes.uv.array)}
  const m=new THREE.BufferGeometry();m.setAttribute('position',new THREE.Float32BufferAttribute(P,3));m.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));m.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));m.computeBoundingSphere();return m};

// ---------- 석촌호수 (2026-12-05 시안 docs/mockups/jamsil_lake.html, 사용자가 "전부 다" 고름) ----------
// ① 호숫가 산책로: 물가 돌 테두리 + 철제 난간 + 붉은 벽돌 길(차도·건물에 닿으면 좁힘) + 벚나무 + 가로등. 계단은 OSM 계단(map.js walk 종류 1) 자리에 모양만(땅은 평평)
// ② 스카이니들타워(city.js shape:'needle'): 위로 갈수록 좁아지는 흰 유리 탑 + 갈라진 왕관 + 밤 꼭대기 불빛
// ③ 캐슬아일랜드: 큰 섬(호수 안쪽 고리 중 가장 큰 것) 잔디 + 크림색 성(지붕은 시안의 파랑 대신 빨강, 사용자 선택 ⑤) + 대관람차 + 섬 다리(walk 종류 10+)
CX.building=(prev=>(b,X)=>{if(b.lm&&b.lm.shape==='needle'){needle(b,X);return true}return prev(b,X)})(CX.building);
const needle=(b,X)=>{const THREE=X.THREE,P=b.pts,cx=P.reduce((a,q)=>a+q[0],0)/P.length,cz=P.reduce((a,q)=>a+q[1],0)/P.length,H=b.h*.9,N=36;
  const sc=t=>1-.74*Math.pow(t,1.7),pos=[],nor=[],uv=[],n=P.length;
  for(let i=0;i<N;i++){const t0=i/N,t1=(i+1)/N,s0=sc(t0),s1=sc(t1);
    for(let k=0;k<n;k++){const a=P[k],c=P[(k+1)%n],q=(p,s,t)=>[cx+(p[0]-cx)*s,t*H,cz+(p[1]-cz)*s];
      const A=q(a,s0,t0),B=q(c,s0,t0),C=q(c,s1,t1),D=q(a,s1,t1),ex=c[0]-a[0],ez=c[1]-a[1],L=Math.hypot(ex,ez)||1,nx=ez/L,nz=-ex/L;
      for(const v of [A,B,C,A,C,D]){pos.push(...v);nor.push(nx,.15,nz);uv.push(k/n*8,v[1]/48)}}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.computeVertexNormals();
  const [c0,x]=X.cnv(128,256);x.fillStyle='#b8c8da';x.fillRect(0,0,128,256);for(let i=0;i<32;i++){x.fillStyle='rgba(90,120,160,.45)';x.fillRect(0,i*8,128,1.5)}for(let j=0;j<8;j++){x.fillStyle='rgba(140,165,195,.4)';x.fillRect(j*16,0,1,256)}
  const tx=new THREE.CanvasTexture(c0);tx.wrapS=tx.wrapT=THREE.RepeatWrapping;const M=new THREE.MeshLambertMaterial({map:tx,emissive:0x141a24,side:THREE.DoubleSide});
  const m=new THREE.Mesh(g,M);X.CUR.add(m);
  // 꼭대기 왕관: 좁아진 윗면 둘레에서 네 갈래로 솟는 가는 뿔 + 가운데 세로 이음선
  const r=Math.min(...P.map(p=>Math.hypot(p[0]-cx,p[1]-cz)))*sc(1),G=new THREE.Group();
  for(let k=0;k<4;k++){const a=k/4*6.283+.785,sp=new THREE.Mesh(new THREE.ConeGeometry(r*.32,b.h*.1,4),M);sp.position.set(Math.cos(a)*r*.55,H+b.h*.05,Math.sin(a)*r*.55);G.add(sp)}
  const top=new THREE.Mesh(new THREE.SphereGeometry(1.6,10,8),new THREE.MeshBasicMaterial({color:0xfff3b0}));top.position.y=H+b.h*.09;G.add(top);NEEDLE_TOP=top;
  for(const k of [0,1]){const sm=new THREE.Mesh(new THREE.BoxGeometry(k?.6:r*2.05,H*.97,k?r*2.05:.6),new THREE.MeshLambertMaterial({color:0x9db1c9,emissive:0x1a2028}));sm.position.y=H*.485;sm.scale.set(1,1,1);G.add(sm)}
  G.children.slice(-2).forEach(o=>o.visible=false);   // 이음선은 탑 모양과 어긋나 숨김(탑 무늬 세로줄로 대신)
  G.position.set(cx,0,cz);X.CUR.add(G)};
let NEEDLE_TOP=null;
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(NEEDLE_TOP)NEEDLE_TOP.visible=(performance.now()%2000)<1000})(CX.tick);
CX.init=(prev=>X=>{prev(X);try{lake(X)}catch(e){console.warn('lake',e)}})(CX.init);
// 호숫가 숲: 카메라에서 260m 넘게 떨어진 구역 묶음은 숨긴다(안개에 거의 묻힘, 휴대폰 부담 줄이기)
let FOREST=[];CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);const c=LAKEX&&LAKEX.camera;if(!c||!FOREST.length)return;const px=c.position.x,pz=c.position.z;for(const f of FOREST){const d=Math.hypot(f.x-px,f.z-pz)-f.r;f.m.visible=d<260}})(CX.tick);
/* 명소(2026-12-05 시안 jamsil_decor.html ③ 사용자 "전부 다 하기"): 실제 공공 유적. 자리는 OSM(석촌동 제2·3·4호분, 서울 삼전도비)
   - 석촌동 고분군: 네모난 계단 모양 돌무덤 3기(한 변 30·17·15m, 4·3·3단) + 둘레 잔디 + 낮은 나무 울타리. 걸어서만 들어감(울타리는 모양만, 무덤은 못 올라감)
   - 삼전도비: 돌 기단 위 비각(빨간 기둥 4개·초록 단청 띠·검은 기와지붕) 안에 흰 돌 비석 */
const relics=X=>{const THREE=X.THREE,M=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e}),A={st:[],st2:[],gr:[],fe:[],red:[],grn:[],roof:[],stele:[]};
  const put=(geo,arr,x,y,z,ry)=>{const o=new THREE.Object3D();o.position.set(x,y,z);o.rotation.y=ry||0;o.updateMatrix();arr.push(geo.applyMatrix4(o.matrix))};
  const tombs=[[127.10218,37.50370,30,4],[127.10213,37.50300,17,3],[127.10230,37.50251,15,3]];
  for(const [lon,lat,S,N] of tombs){const [x,z]=X.LL(lon,lat);if(X.roadD(x,z)>-S/2)continue;const ry=.12;
    put(new THREE.CylinderGeometry(S*.5+6,S*.5+6,.1,28),A.gr,x,.05,z);   // 잔디 둘레
    const H=S>20?1.1:.9;for(let k=0;k<N;k++){const w=S*(1-k*.2);put(new THREE.BoxGeometry(w,H,w),k%2?A.st2:A.st,x,H*(k+.5),z,ry)}
    const R=S*.5+5,n=Math.round(R*6.283/2.5);for(let k=0;k<n;k++){const a=k/n*6.283,b=(k+1)/n*6.283,px=x+Math.cos(a)*R,pz=z+Math.sin(a)*R,qx=x+Math.cos(b)*R,qz=z+Math.sin(b)*R;   // 울타리(앞쪽 한 칸은 입구로 비움)
      if(k===0)continue;put(new THREE.BoxGeometry(.12,.7,.12),A.fe,px,.35,pz);const L=Math.hypot(qx-px,qz-pz);put(new THREE.BoxGeometry(.06,.08,L),A.fe,(px+qx)/2,.6,(pz+qz)/2,Math.atan2(qx-px,qz-pz))}
    CX.solids.push([+x.toFixed(2),+z.toFixed(2),S*.5*1.2])}
  {const [x,z]=X.LL(127.10166,37.51057);if(X.roadD(x,z)<-4){const ry=0;
    put(new THREE.BoxGeometry(9,.4,6.5),A.st,x,.2,z,ry);put(new THREE.BoxGeometry(7.6,.25,5.2),A.st2,x,.52,z,ry);
    for(const [dx,dz] of [[-3,-2],[3,-2],[-3,2],[3,2]])put(new THREE.CylinderGeometry(.18,.2,3.2,10),A.red,x+dx,2.25,z+dz);
    put(new THREE.BoxGeometry(7.2,.45,4.6),A.grn,x,3.95,z,ry);
    const roof=new THREE.CylinderGeometry(0,1,1,4,1);roof.rotateY(Math.PI/4);roof.scale(6.4,1.8,4.6);put(roof,A.roof,x,5.05,z,ry);   // 네모 기와지붕
    put(new THREE.BoxGeometry(8.4,.15,5.8),A.roof,x,4.2,z,ry);   // 처마
    put(new THREE.BoxGeometry(1.3,.5,.7),A.st,x,.9,z,ry);put(new THREE.BoxGeometry(1.0,2.5,.3),A.stele,x,2.4,z,ry);   // 받침돌·비석
    CX.solids.push([+x.toFixed(2),+z.toFixed(2),.9]);for(const [dx,dz] of [[-3,-2],[3,-2],[-3,2],[3,2]])CX.solids.push([+(x+dx).toFixed(2),+(z+dz).toFixed(2),.3])}}
  for(const [k,m] of [['st',M(0x7d7466,0x100e0c)],['st2',M(0x928a7b,0x121010)],['gr',M(0x4c7a45,0x0a140a)],['fe',M(0x5a3b2e,0x0c0806)],['red',M(0xb0322a,0x2a0806)],['grn',M(0x2f7a5a,0x08180f)],['roof',M(0x3a3f48,0x0a0b0d)],['stele',M(0xdcd6ca,0x1a1916)]])
    if(A[k].length)X.scene.add(new THREE.Mesh(merge(THREE,A[k]),m));
  window.__relics={tombs:A.st.length+A.st2.length,pavilion:A.red.length}};
CX.init=(prev=>X=>{prev(X);try{relics(X)}catch(e){console.warn('relics',e)}})(CX.init);
/* 명소 5곳(2026-12-08 사용자 선택: 시안 docs/mockups/jamsil_landmarks5.html 모두 1번). 상업 건물 이름은 지어낸 것, 서울놀이마당은 공공시설 실명
   - SKY NEEDLE MALL(지도 bld13): 벽 유리 띠(위 CX.wallMat) + 옥상 잔디·나무 + 호수 쪽 벽 1층 위 간판
   - CASTLE WORLD(롯데월드 단지 bld0 지붕, 실내 놀이공원 자리): 큰 반원 유리 돔(안에 회전목마·풍선이 비침) + 지붕 위 세운 간판
   - LAKE CROWN HOTEL(bld94, 129m): 옥상 가로 간판 + 그 위 금색 왕관
   - 서울놀이마당(36m 상자는 맨 위에서 뺌): 둥근 흙 마당 + 기와지붕 원형 회랑(빨간 기둥, 길 쪽 입구 틈) + 입구 현판
   - 수변무대(자리는 shore()의 SHORE.stages): 물 위 반원 나무 무대 + 흰 막 지붕(반쪽 돔, 산책로 쪽으로 열림) */
const lm5=X=>{const THREE=X.THREE,PI=Math.PI,info={};
  const A={};const put=(geo,k,x,y,z,ry)=>{const o=new THREE.Object3D();o.position.set(x,y,z);o.rotation.y=ry||0;o.updateMatrix();(A[k]=A[k]||[]).push(geo.applyMatrix4(o.matrix))};
  const MAT={lawn:[0x2e5525,0x040803],trunk:[0x6b4a32,0x0c0806],leaf:[0x3f8a46,0x081408],bed:[0x9c4f74,0x140a0e],white:[0xf2f2ee,0x262624],gold:[0xf0bd45,0x5a3a00],red:[0xb0322a,0x2a0806],grn:[0x2f7a5a,0x08180f],roof:[0x3a3f48,0x0a0b0d],ridge:[0x8a8f98,0x141518],dirt:[0x5e4426,0x080604],stone:[0x46423c,0x060605],wood:[0x9a6a42,0x140c06],pole:[0x6f7780,0x0e0f10],cr:[0xe8473e,0x3a0c08],cw:[0xfff4e0,0x302c26]};
  const signM=(w,h,bg,fg,txt,font,edge)=>{const [c,x]=X.cnv(w,h);x.fillStyle=bg;x.fillRect(0,0,w,h);if(edge){x.strokeStyle=edge;x.lineWidth=h*.07;x.strokeRect(h*.06,h*.06,w-h*.12,h-h*.12)}
    x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.font=font;x.fillText(txt,w/2,h*.54,w*.9);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return new THREE.MeshBasicMaterial({map:t})};
  const board=(m,w,h,x,y,z,nx,nz,off)=>{off=off||.06;for(const s of [1,-1]){const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(x+nx*s*off,y,z+nz*s*off);o.rotation.y=Math.atan2(nx*s,nz*s);X.scene.add(o)}};
  const edgeD=(P,x,z)=>{let m=1e9;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L2=dx*dx+dz*dz||1;let f=((x-a[0])*dx+(z-a[1])*dz)/L2;f=f<0?0:f>1?1:f;m=Math.min(m,Math.hypot(a[0]+dx*f-x,a[1]+dz*f-z))}return m};
  let sd=3;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const FONT='900 120px Arial Black,Arial,sans-serif';
  // ---- ① SKY NEEDLE MALL ----
  {const b=X.inBuilding(LM5.mall[0],LM5.mall[1],0);if(b&&b.pts&&isAt(b,LM5.mall)){const P=b.pts,H=b.h;let bb=[1e9,1e9,-1e9,-1e9];for(const p of P){bb[0]=Math.min(bb[0],p[0]);bb[1]=Math.min(bb[1],p[1]);bb[2]=Math.max(bb[2],p[0]);bb[3]=Math.max(bb[3],p[1])}
    let nL=0,nT=0;for(let x=bb[0]+4;x<bb[2];x+=8)for(let z=bb[1]+4;z<bb[3];z+=8){if(!inR([x,z],P)||edgeD(P,x,z)<5)continue;const ix=Math.round((x-bb[0])/8),iz=Math.round((z-bb[1])/8);if(ix%4===0||iz%4===0)continue;put(new THREE.BoxGeometry(8.02,.25,8.02),'lawn',x,H+.13,z);nL++;
      const q=rnd();if(q<.28){put(new THREE.CylinderGeometry(.18,.26,2.2,6),'trunk',x,H+1.35,z);put(new THREE.IcosahedronGeometry(1.9,0),'leaf',x,H+3.3,z);nT++}else if(q<.55)put(new THREE.CylinderGeometry(1.4,1.4,.5,10),'bed',x,H+.5,z)}
    let A2=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A2+=a[0]*c[1]-c[0]*a[1]}const sg=A2>0?1:-1;let be=null,bs=0;
    const mm=signM(1024,120,'#f7f7f2','#1f5fbf','SKY NEEDLE MALL',FONT,'#1f5fbf');let ns=0;
    for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<40)continue;const nx=sg*dz/L,nz=-sg*dx/L,w=Math.min(L*.6,48),o=new THREE.Mesh(new THREE.PlaneGeometry(w,w/8.5),mm);o.position.set((a[0]+c[0])/2+nx*.35,9,(a[1]+c[1])/2+nz*.35);o.rotation.y=Math.atan2(nx,nz);X.scene.add(o);ns++}   // 1층 위 벽 간판(긴 벽마다)
    {let d=[-LM5.mall[0],-LM5.mall[1]];const l=Math.hypot(d[0],d[1]);d=[d[0]/l,d[1]/l];let k=0;while(k<80&&inR([LM5.mall[0]+d[0]*(k+2),LM5.mall[1]+d[1]*(k+2)],P))k+=2;k=Math.max(0,k-6);   // 옥상 호수 쪽 가장자리에 세운 간판
      const sx=LM5.mall[0]+d[0]*k,sz=LM5.mall[1]+d[1]*k,W=34;board(mm,W,W/8.5,sx,H+1.8+W/17,sz,d[0],d[1],.06);for(const s of [-1,1])put(new THREE.BoxGeometry(.5,1.8,.5),'pole',sx-d[1]*s*W*.35,H+.9,sz+d[0]*s*W*.35);be=[sx,sz]}
    info.mall={lawn:nL,trees:nT,wallSigns:ns,roofSign:!!be,h:H}}}
  // ---- ② CASTLE WORLD 유리 돔 ----
  {const cx=-469,cz=-175,b=X.inBuilding(cx,cz,0);if(b&&b.pts){const P=b.pts,Y=b.h;let R=0;for(const r of [44,38,32,26]){let ok=true;for(let k=0;k<32&&ok;k++){const a=k/32*2*PI;if(!inR([cx+Math.cos(a)*(r+3),cz+Math.sin(a)*(r+3)],P))ok=false}if(ok){R=r;break}}
    if(R){const glass=new THREE.MeshPhongMaterial({color:0xa8dcff,emissive:0x0e2230,specular:0xffffff,shininess:90,transparent:true,opacity:.34,depthWrite:false,side:THREE.DoubleSide});
      const dome=new THREE.Mesh(new THREE.SphereGeometry(R,48,16,0,2*PI,0,PI/2),glass);dome.position.set(cx,Y+1.4,cz);dome.renderOrder=2;X.scene.add(dome);
      put(new THREE.CylinderGeometry(R+.8,R+1.2,1.4,64),'white',cx,Y+.7,cz);
      for(let k=0;k<8;k++)put(new THREE.TorusGeometry(R,.35,5,40,PI).rotateY(k*PI/8),'white',cx,Y+1.4,cz);
      for(const f of [.5,.85]){const ph=Math.asin(f);put(new THREE.TorusGeometry(R*Math.cos(ph),.3,5,64).rotateX(PI/2),'white',cx,Y+1.4+R*f,cz)}
      // 안: 회전목마 + 풍선
      put(new THREE.CylinderGeometry(9,9.5,1,24),'gold',cx,Y+2,cz);for(let k=0;k<10;k++){const a=k/10*2*PI;put(new THREE.CylinderGeometry(.15,.15,6,6),'gold',cx+Math.cos(a)*7.5,Y+5.5,cz+Math.sin(a)*7.5)}
      put(new THREE.CylinderGeometry(.8,.8,7,10),'cw',cx,Y+6,cz);for(let k=0;k<12;k++)put(new THREE.ConeGeometry(10.5,4.5,24,1,true,k*PI/6,PI/6),k%2?'cw':'cr',cx,Y+10.8,cz);put(new THREE.SphereGeometry(.9,10,8),'gold',cx,Y+13.4,cz);
      const BC=[0xff5a7a,0xffd23f,0x5ad1ff,0x9b6bff,0x5fe08a,0xff9a3c];
      for(let k=0;k<18;k++){const a=rnd()*2*PI,rr=R*(.25+rnd()*.5),bx=cx+Math.cos(a)*rr,bz=cz+Math.sin(a)*rr,by=Y+12+rnd()*Math.min(R*.55,22);put(new THREE.SphereGeometry(1.3+rnd()*.8,10,8),'b'+(k%6),bx,by,bz);put(new THREE.CylinderGeometry(.03,.03,by-Y-1.5,3),'pole',bx,(by+Y+1.5)/2-1,bz)}
      for(let k=0;k<6;k++)MAT['b'+k]=[BC[k],(BC[k]>>2)&0x3f3f3f];
      // 간판: 돔 앞(호수 쪽) 지붕 위
      let d=[-cx,-cz];const l=Math.hypot(d[0],d[1]);d=[d[0]/l,d[1]/l];let sx=cx+d[0]*(R+8),sz=cz+d[1]*(R+8);if(!inR([sx,sz],P)){sx=cx+d[0]*(R+3);sz=cz+d[1]*(R+3)}
      const W=30,Hs=7;board(signM(1024,240,'#d93a7a','#ffe27a','CASTLE WORLD',FONT,'#ffe27a'),W,Hs,sx,Y+2.2+Hs/2,sz,d[0],d[1]);
      for(const s of [-1,1])put(new THREE.BoxGeometry(.5,2.4,.5),'pole',sx-d[1]*s*W*.35,Y+1.2,sz+d[0]*s*W*.35);
      info.castle={R,Y}}}}
  // ---- ③ LAKE CROWN HOTEL 옥상 간판 + 왕관 ----
  {const b=(()=>{for(const r of (window.CITY_MAP||{}).bld||[]){if(r[0]<1000)continue;const P=[];for(let i=1;i<r.length;i+=2)P.push([r[i]/10,r[i+1]/10]);const o={h:r[0]/10,pts:P};if(isAt(o,LM5.hotel))return o}return null})();if(b){   // 호텔은 롯데 단지(bld0) 윤곽 안에 있어 inBuilding이 단지를 먼저 주므로 지도 자료에서 직접 찾는다
    const P=b.pts,H=b.h,[mx,mz]=cenOf(P);let sxx=0,szz=0,sxz=0;for(const p of P){const dx=p[0]-mx,dz=p[1]-mz;sxx+=dx*dx;szz+=dz*dz;sxz+=dx*dz}
    const ang=.5*Math.atan2(2*sxz,sxx-szz),ux=Math.cos(ang),uz=Math.sin(ang),px=-uz,pz=ux;let lo=1e9,hi=-1e9;for(const p of P){const t=(p[0]-mx)*ux+(p[1]-mz)*uz;lo=Math.min(lo,t);hi=Math.max(hi,t)}
    const W=Math.min((hi-lo)*.62,42),Hs=W/5.2,cx=mx+ux*(lo+hi)/2,cz=mz+uz*(lo+hi)/2,y0=H+1.6;
    board(signM(1024,200,'#18213d','#f3c654','LAKE CROWN HOTEL',FONT,'#f3c654'),W,Hs,cx,y0+Hs/2,cz,px,pz,.26);
    put(new THREE.BoxGeometry(.4,Hs+.2,W+.3),'pole',cx,y0+Hs/2,cz,Math.atan2(ux,uz));for(const s of [-.4,0,.4])put(new THREE.BoxGeometry(1,1.8,1),'pole',cx+ux*W*s,H+.8,cz+uz*W*s);
    const yt=y0+Hs,Rc=Math.max(5,W*.15);put(new THREE.CylinderGeometry(Rc,Rc*.92,3,28,1,true),'gold',cx,yt+1.5,cz);put(new THREE.CylinderGeometry(Rc*.92,Rc*.92,.5,28),'gold',cx,yt+.25,cz);   // 왕관 띠
    for(let k=0;k<5;k++){const a=k/5*2*PI+ang,x=cx+Math.cos(a)*Rc,z=cz+Math.sin(a)*Rc;put(new THREE.ConeGeometry(1.3,5,6),'gold',x,yt+5.5,z);put(new THREE.SphereGeometry(.8,10,8),'gold',x,yt+8.4,z)}
    put(new THREE.SphereGeometry(1.1,10,8),'cr',cx+px*Rc,yt+1.6,cz+pz*Rc);put(new THREE.SphereGeometry(1.1,10,8),'cr',cx-px*Rc,yt+1.6,cz-pz*Rc);
    info.hotel={W:+W.toFixed(1),crown:+(yt+8.4).toFixed(1)}}}
  // ---- ④ 서울놀이마당 ----
  {const [cx,cz]=LM5.nori,bad=(x,z)=>X.roadD(x,z)>-1.5||X.inBuilding(x,z,.3);let Ro=0;
    for(const r of [29,26,23,20]){let ok=true;for(let k=0;k<36&&ok;k++){const a=k/36*2*PI;if(bad(cx+Math.cos(a)*(r+1.4),cz+Math.sin(a)*(r+1.4)))ok=false}if(ok){Ro=r;break}}
    if(Ro){const Ri=Ro-4.5,Rm=(Ri+Ro)/2;let e=0,ed=1e9;for(let k=0;k<36;k++){const a=k/36*2*PI;for(let d=Ro+1;d<Ro+70;d+=1){if(X.roadD(cx+Math.cos(a)*d,cz+Math.sin(a)*d)>-1){if(d<ed){ed=d;e=a}break}}}   // 입구: 가장 가까운 길 쪽
      const gh=6.5/Ro,ts=PI/2-(e+2*PI-gh),tl=2*PI-2*gh,ring=(r0,r1,h,y,k)=>put(new THREE.CylinderGeometry(r0,r1,h,72,1,true,ts,tl),k,cx,y,cz);
      put(new THREE.CylinderGeometry(Ri-.4,Ri-.4,.08,56),'dirt',cx,.05,cz);
      put(new THREE.RingGeometry(Ri-.8,Ro+.8,72,1).rotateX(-PI/2),'stone',cx,.06,cz);
      ring(Rm,Ro+1.4,1.4,4.25,'roof');ring(Rm,Ri-1.4,1.4,4.25,'roof');ring(Rm+.2,Rm+.2,.4,5.05,'ridge');ring(Ro,Ro,.5,3.3,'grn');ring(Ri,Ri,.5,3.3,'grn');
      let nc=0;for(let a=e+gh+.04;a<e+2*PI-gh;a+=PI/18)for(const r of [Ri,Ro]){const x=cx+Math.cos(a)*r,z=cz+Math.sin(a)*r;put(new THREE.CylinderGeometry(.22,.25,3.4,8),'red',x,1.7,z);CX.solids.push([+x.toFixed(2),+z.toFixed(2),.3]);nc++}
      const g0=[cx+Math.cos(e-gh)*Ro,cz+Math.sin(e-gh)*Ro],g1=[cx+Math.cos(e+gh)*Ro,cz+Math.sin(e+gh)*Ro],gx=(g0[0]+g1[0])/2,gz=(g0[1]+g1[1])/2,gl=Math.hypot(g1[0]-g0[0],g1[1]-g0[1]);
      for(const g of [g0,g1]){put(new THREE.CylinderGeometry(.32,.36,4.6,8),'red',g[0],2.3,g[1]);CX.solids.push([+g[0].toFixed(2),+g[1].toFixed(2),.4])}
      put(new THREE.BoxGeometry(.5,.55,gl+.8),'grn',gx,4.3,gz,Math.atan2(g1[0]-g0[0],g1[1]-g0[1]));
      board(signM(512,150,'#3b2414','#f3d27a','서울놀이마당','900 92px '+KF,'#c9a04a'),6.2,1.8,gx+Math.cos(e)*.2,5.4,gz+Math.sin(e)*.2,Math.cos(e),Math.sin(e));
      info.nori={Ro,cols:nc,ent:+(e*180/PI).toFixed(0)}}}
  // ---- ⑤ 수변무대 ----
  for(const s of (SHORE&&SHORE.stages)||[]){const Y=-DROP+.3,ry=Math.atan2(-s.nx,-s.nz),R=s.R;
    put(new THREE.CylinderGeometry(R,R,.5,48,1,false,-PI/2,PI),'wood',s.x,Y-.25,s.z,ry);put(new THREE.CylinderGeometry(R+.06,R+.06,.14,48,1,true,-PI/2,PI),'white',s.x,Y-.05,s.z,ry);
    for(const f of [.4,.8])for(let k=0;k<5;k++){const a=PI*(k+.5)/5-PI/2,lx=Math.sin(a)*R*f,lz=Math.cos(a)*R*f,c=Math.cos(ry),sn=Math.sin(ry);put(new THREE.CylinderGeometry(.22,.22,WDROP+.6,6),'pole',s.x+lx*c+lz*sn,Y-.5-(WDROP+.6)/2,s.z-lx*sn+lz*c)}
    // 막 지붕: A자 기둥 두 개(물가 양 끝 → 꼭대기)에 매단 흰 원뿔 막. 막 둘레는 무대 반원(0.92R, 높이 3.6~4.4) + 산책로 쪽 앞 가장자리(가운데가 올라간 아치)
    const c=Math.cos(ry),sn=Math.sin(ry),L2W=(lx,y,lz)=>[s.x+lx*c+lz*sn,y,s.z-lx*sn+lz*c],AP=[0,Y+13,R*.3],PK=[0,Y+12.4,R*.3],RIM=[],NA=24,NF=12,Rr=R*.92;
    for(let k=0;k<=NA;k++){const a=-PI/2+PI*k/NA;RIM.push([Math.sin(a)*Rr,Y+3.6+.8*Math.cos(a),Math.cos(a)*Rr])}
    for(let k=1;k<NF;k++){const f=k/NF,x=Rr-2*Rr*f;RIM.push([x,Y+3.6+2.6*Math.sin(PI*f),.3])}
    const MS=6,mp=[],mn=[],mu=[],pt=(q,t)=>{const p=[PK[0]+(q[0]-PK[0])*t,PK[1]+(q[1]-PK[1])*t-1.1*Math.sin(PI*t),PK[2]+(q[2]-PK[2])*t];return L2W(p[0],p[1],p[2])};
    for(let k=0;k<RIM.length;k++){const q0=RIM[k],q1=RIM[(k+1)%RIM.length];for(let m=0;m<MS;m++){const t0=m/MS,t1=(m+1)/MS,A0=pt(q0,t0),B0=pt(q1,t0),A1=pt(q0,t1),B1=pt(q1,t1);for(const v of [A0,A1,B1,A0,B1,B0]){mp.push(...v);mu.push(0,0)}}}
    const mg=new THREE.BufferGeometry();mg.setAttribute('position',new THREE.Float32BufferAttribute(mp,3));mg.setAttribute('uv',new THREE.Float32BufferAttribute(mu,2));mg.computeVertexNormals();
    X.scene.add(new THREE.Mesh(mg,new THREE.MeshLambertMaterial({color:0xf6f6f2,emissive:0x3a3a38,side:THREE.DoubleSide})));
    const ap=L2W(...AP);for(const sx of [-1,1]){const b0=L2W(sx*R*.97,Y,.2),dx=ap[0]-b0[0],dy=ap[1]-b0[1],dz=ap[2]-b0[2],l=Math.hypot(dx,dy,dz),g=new THREE.CylinderGeometry(.16,.22,l,8);
      const o=new THREE.Mesh(g,new THREE.MeshLambertMaterial({color:0x7d858e}));o.position.set((ap[0]+b0[0])/2,(ap[1]+b0[1])/2,(ap[2]+b0[2])/2);o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),new THREE.Vector3(dx/l,dy/l,dz/l));X.scene.add(o);
      CX.solids.push([+b0[0].toFixed(2),+b0[2].toFixed(2),.3])}
    info.stage={x:+s.x.toFixed(1),z:+s.z.toFixed(1),R}}
  for(const k in A)if(A[k].length){const c=MAT[k]||[0xffffff,0];X.scene.add(new THREE.Mesh(merge(THREE,A[k]),new THREE.MeshLambertMaterial({color:c[0],emissive:c[1]})))}
  window.__lm5=info};
CX.init=(prev=>X=>{prev(X);try{lm5(X)}catch(e){console.warn('lm5',e)}})(CX.init);
/* 명소 7곳 더(2026-12-08 사용자 선택, 시안 docs/mockups/jamsil_landmarks7.html "2 2 3 3 3 1 3", 호텔 레이크는 실명 사용자 선택)
   ① NEEDLE DEPT STORE(백화점 bld14): 호수 쪽 벽 위쪽 큰 LED 화면(색이 천천히 바뀜)  ② CASTLE GOLD TOWER(bld1688): 몸통 금색 띠 + 꼭대기 왕관 조명
   ③ PALACE TWINS(bld1685·1686): 크림색 벽(CX.wallMat) + 꼭대기 유리 원통 전망층  ④ 송파구청(실명): 길 쪽 앞마당 분수 + 나무·벤치 + 현판
   ⑤ 방이 먹자골목: 방이맛골 둘레 보도에 야외 테이블·의자 + 고기 굽는 연기  ⑥ 서호 큰 노란 오리(둥실둥실)  ⑦ 호텔 레이크(석촌호수로 216): 옥상 반원 유리 라운지 + 호수 쪽 벽 간판 */
const LM7={dept:[-130,-363,61],gold:[-268,-539,148],palace:[[-849,-208,149],[-835,-133,149]],gu:[224,-562,20.8],alley:[[307,-506],[362,-455]],hotel:[-215,291,35]};
const bldAt=(x,z,h,tol)=>{for(const r of (window.CITY_MAP||{}).bld||[]){if(Math.abs(r[0]/10-h)>.6)continue;const P=[];for(let i=1;i<r.length;i+=2)P.push([r[i]/10,r[i+1]/10]);const [cx,cz]=cenOf(P);if(Math.hypot(cx-x,cz-z)<(tol||20))return {h:r[0]/10,pts:P,c:[cx,cz]}}return null};
const faceTo=(P,tx,tz,minL)=>{let A2=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A2+=a[0]*c[1]-c[0]*a[1]}const sg=A2>0?1:-1,[cx,cz]=cenOf(P);let dx0=tx-cx,dz0=tz-cz;const l0=Math.hypot(dx0,dz0)||1;dx0/=l0;dz0/=l0;let best=null,bs=-1e9;
  for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<(minL||10))continue;const nx=sg*dz/L,nz=-sg*dx/L,sc=(nx*dx0+nz*dz0)*Math.min(L,60);if(sc>bs){bs=sc;best={x:(a[0]+c[0])/2,z:(a[1]+c[1])/2,nx,nz,L}}}return best};
let LEDM=null,DUCK=null;const SMOKE=[];
const lm7=X=>{const THREE=X.THREE,PI=Math.PI,info={},A={};
  const put=(geo,k,x,y,z,ry)=>{const o=new THREE.Object3D();o.position.set(x,y,z);o.rotation.y=ry||0;o.updateMatrix();(A[k]=A[k]||[]).push(geo.applyMatrix4(o.matrix))};
  const MAT={gold:[0xf0bd45,0x6a4600],glass:[0xbfe6ff,0x1a3040],white:[0xf2f2ee,0x262624],stone:[0x55514a,0x080807],water:[0x2fb6d8,0x06303a],trunk:[0x6b4a32,0x0c0806],leaf:[0x3f8a46,0x081408],wood:[0x8a6a44,0x120c06],seat:[0xd8342c,0x3a0a08],steel:[0xb8bcc2,0x202224],grill:[0x222222,0x200800],pole:[0x6f7780,0x0e0f10]};
  const cv=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const plane=(m,w,h,x,y,z,nx,nz,off)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);o.position.set(x+nx*(off||.3),y,z+nz*(off||.3));o.rotation.y=Math.atan2(nx,nz);X.scene.add(o);return o};
  const F='900 120px Arial Black,Arial,sans-serif';
  // ① 백화점 LED 화면
  {const b=bldAt(...LM7.dept);if(b){const f=faceTo(b.pts,0,0,30);if(f){const w=Math.min(f.L*.8,60),h=Math.min(26,w*.45);
    const t=cv(1024,448,(x,W,H)=>{const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#ff4fa0');g.addColorStop(.5,'#7a5cff');g.addColorStop(1,'#2fd0ff');x.fillStyle=g;x.fillRect(0,0,W,H);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font=F;x.fillText('SALE',W/2,H*.42,W*.8);x.font='900 64px Arial Black,Arial,sans-serif';x.fillText('NEEDLE DEPT STORE',W/2,H*.8,W*.9)});
    LEDM=new THREE.MeshBasicMaterial({map:t});const y=Math.min(b.h-h/2-3,40);plane(new THREE.MeshBasicMaterial({color:0x101014}),w+2,h+2,f.x,y,f.z,f.nx,f.nz,.25);plane(LEDM,w,h,f.x,y,f.z,f.nx,f.nz,.32);info.dept={w:+w.toFixed(1),h:+h.toFixed(1)}}}}
  // ② 캐슬골드 금색 띠 + 왕관 조명
  {const b=bldAt(...LM7.gold);if(b){const P=b.pts;let A2=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A2+=a[0]*c[1]-c[0]*a[1]}const sg=A2>0?1:-1;let nb=0;
    for(let y=20;y<b.h-4;y+=20)for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<.5)continue;const nx=sg*dz/L,nz=-sg*dx/L;put(new THREE.BoxGeometry(.35,.9,L+.3),'gold',(a[0]+c[0])/2+nx*.15,y,(a[1]+c[1])/2+nz*.15,Math.atan2(dx,dz));nb++}
    let [cx,cz]=b.c;if(!inR([cx,cz],P)){let bd=1e9;for(const p of P){const d=Math.hypot(p[0]-cx,p[1]-cz);if(d<bd){bd=d}}}
    let ex=1e9;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L2=dx*dx+dz*dz||1;let t=((cx-a[0])*dx+(cz-a[1])*dz)/L2;t=t<0?0:t>1?1:t;ex=Math.min(ex,Math.hypot(a[0]+dx*t-cx,a[1]+dz*t-cz))}
    const Rc=Math.max(4,Math.min(15,ex*.7)),yt=b.h;put(new THREE.CylinderGeometry(Rc,Rc*.92,3.2,28,1,true),'crown',cx,yt+1.6,cz);put(new THREE.CylinderGeometry(Rc*.92,Rc*.92,.5,28),'crown',cx,yt+.25,cz);
    for(let k=0;k<7;k++){const a=k/7*2*PI,x=cx+Math.cos(a)*Rc,z=cz+Math.sin(a)*Rc;put(new THREE.ConeGeometry(1.2,5.5,6),'crown',x,yt+5.9,z);put(new THREE.SphereGeometry(.8,10,8),'lamp',x,yt+9,z)}
    MAT.crown=[0xf3c63f,0x8a5a00];MAT.lamp=[0xfff3b0,0xfff0a0];info.gold={bands:nb,crown:+(yt+9).toFixed(1),R:+Rc.toFixed(1)}}}
  // ③ 팰리스 쌍둥이 꼭대기 유리 원통 전망층
  info.palace=0;for(const q of LM7.palace){const b=bldAt(...q);if(!b)continue;const P=b.pts,[cx,cz]=b.c;let ex=1e9;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L2=dx*dx+dz*dz||1;let t=((cx-a[0])*dx+(cz-a[1])*dz)/L2;t=t<0?0:t>1?1:t;ex=Math.min(ex,Math.hypot(a[0]+dx*t-cx,a[1]+dz*t-cz))}
    const R=Math.max(5,ex*.8);put(new THREE.CylinderGeometry(R+.6,R+.6,.8,32),'white',cx,b.h+.4,cz);put(new THREE.CylinderGeometry(R,R,7,32,1,true),'glass',cx,b.h+4.3,cz);put(new THREE.CylinderGeometry(R+1,R+1,.9,32),'white',cx,b.h+8.2,cz);
    for(let k=0;k<12;k++){const a=k/12*2*PI;put(new THREE.BoxGeometry(.3,7,.3),'white',cx+Math.cos(a)*R,b.h+4.3,cz+Math.sin(a)*R)}info.palace++}
  // ④ 송파구청 분수 광장
  {const b=bldAt(...LM7.gu,30);if(b){const P=b.pts,[cx,cz]=b.c;let best=null;
    for(let k=0;k<36;k++){const a=k/36*2*PI,dx=Math.cos(a),dz=Math.sin(a);let d=4;while(d<80&&inR([cx+dx*d,cz+dz*d],P))d+=1;let e=d;while(e<d+60&&X.roadD(cx+dx*e,cz+dz*e)<-1)e+=1;if(e-d>=18&&(!best||e-d<best.g)){best={dx,dz,d,g:e-d}}}   // 건물 밖 땅이 18m 넘게 이어지는 방향 중 길이 가장 가까운 쪽
    if(best){const fx=cx+best.dx*(best.d+best.g*.5),fz=cz+best.dz*(best.d+best.g*.5),Rf=Math.min(6,best.g*.3);
      put(new THREE.CylinderGeometry(Rf,Rf+.2,.7,32),'stone',fx,.35,fz);put(new THREE.CylinderGeometry(Rf-.4,Rf-.4,.1,32),'water',fx,.68,fz);put(new THREE.CylinderGeometry(.6,.8,1.2,12),'stone',fx,1.2,fz);
      const jet=new THREE.Mesh(new THREE.ConeGeometry(.9,3.2,12,1,true),new THREE.MeshLambertMaterial({color:0xbdf3ff,emissive:0x305060,transparent:true,opacity:.7,depthWrite:false}));jet.position.set(fx,3.4,fz);X.scene.add(jet);GUJET=jet;
      CX.solids.push([+fx.toFixed(2),+fz.toFixed(2),Rf]);const tx=-best.dz,tz=best.dx;
      for(const s of [-1,1])for(const f of [.55,1]){const x=fx+tx*s*(Rf+5)*f*1.4,z=fz+tz*s*(Rf+5)*f*1.4;if(X.roadD(x,z)>-1.5||X.inBuilding(x,z,.5))continue;put(new THREE.CylinderGeometry(.2,.28,2.6,6),'trunk',x,1.3,z);put(new THREE.IcosahedronGeometry(2.2,0),'leaf',x,3.6,z);CX.solids.push([+x.toFixed(2),+z.toFixed(2),.3])}
      for(const s of [-1,1]){const x=fx+tx*s*(Rf+2.5),z=fz+tz*s*(Rf+2.5);put(new THREE.BoxGeometry(1.8,.1,.5),'wood',x,.45,z,Math.atan2(tx,tz)+PI/2);CX.solids.push([+x.toFixed(2),+z.toFixed(2),.6])}
      const f=faceTo(P,fx,fz,15);if(f){const m=new THREE.MeshBasicMaterial({map:cv(512,128,(x,W,H)=>{x.fillStyle='#24384f';x.fillRect(0,0,W,H);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font='900 84px '+KF;x.fillText('송파구청',W/2,H*.55,W*.9)})});plane(m,8,2,f.x,Math.min(b.h-2,9),f.z,f.nx,f.nz,.3)}
      info.gu={x:+fx.toFixed(1),z:+fz.toFixed(1),R:+Rf.toFixed(1)}}}}
  // ⑤ 방이 먹자골목: 두 정류장 둘레 160m 안 보도(차도에서 1.5~4m)에 테이블. 서로 7m 넘게 띄움
  {const T=[];let sd=9;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;const [a0,a1]=LM7.alley;
    for(let g=0;g<6000&&T.length<26;g++){const c=rnd()<.5?a0:a1,x=c[0]+(rnd()-.5)*170,z=c[1]+(rnd()-.5)*170,rd=X.roadD(x,z);if(rd>-1.8||rd<-4.2||X.inBuilding(x,z,1.2)||T.some(t=>Math.hypot(t[0]-x,t[1]-z)<7))continue;T.push([x,z])}
    for(const [x,z] of T){const ry=rnd()*PI;put(new THREE.CylinderGeometry(.55,.55,.08,14),'steel',x,.75,z);put(new THREE.CylinderGeometry(.08,.08,.72,6),'steel',x,.37,z);put(new THREE.CylinderGeometry(.28,.28,.12,12),'grill',x,.84,z);
      for(const s of [-1,1]){const sx=x+Math.cos(ry)*s*.95,sz=z-Math.sin(ry)*s*.95;put(new THREE.CylinderGeometry(.2,.2,.45,8),'seat',sx,.23,sz)}CX.solids.push([+x.toFixed(2),+z.toFixed(2),.9])}
    const sm=new THREE.MeshLambertMaterial({color:0xdddddd,emissive:0x222222,transparent:true,opacity:.35,depthWrite:false}),sg=new THREE.SphereGeometry(.35,8,6);
    for(const [x,z] of T)for(let k=0;k<3;k++){const o=new THREE.Mesh(sg,sm);o.position.set(x,1+k,z);X.scene.add(o);SMOKE.push({o,x,z,t:k/3})}
    info.alley=T.length;info.alleyAt=T.slice(0,3).map(q=>q.map(v=>Math.round(v)))}
  // ⑥ 노란 오리: 동호(송파대로 동쪽, x>70)에서 물가와 가장 먼 물 위 점(2026-12-09 사용자: 러버덕은 서호가 아닌 동호)
  {const S=SHORE;if(S){let best=null;const east=(x,z)=>((z-30)*(-156)-(x-17)*(-225))/274>60;   // 송파대로(호수 위 (17,30)→(-139,-195))에서 동쪽으로 60m 넘게
    let ex=0,ez=0,en=0;for(let x=-300;x<=340;x+=12)for(let z=-450;z<=270;z+=12)if(east(x,z)&&S.wet([x,z])){ex+=x;ez+=z;en++}ex/=en||1;ez/=en||1;   // 동호 가운데
    for(let x=-300;x<=340;x+=6)for(let z=-450;z<=270;z+=6){if(!east(x,z)||!S.wet([x,z]))continue;let m=40;for(let k=0;k<16&&m>0;k++){const a=k/16*2*PI;for(let r=4;r<=m;r+=4)if(!S.wet([x+Math.cos(a)*r,z+Math.sin(a)*r])){m=r-4;break}}if(m<20||S.stairs.some(t=>t.deck&&Math.hypot(t.deck.x-x,t.deck.z-z)<t.deck.R+18))continue;const dd=Math.hypot(x-ex,z-ez);if(!best||dd<best.dd)best={x,z,m,dd}}   // 물가에서 20m 넘게 떨어진 물 중 동호 가운데에 가장 가까운 곳(광장 데크와 떨어짐)
    if(best){const g=new THREE.Group(),Y=-(DROP+WDROP),L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e}),yl=L(0xffd93b,0x3a2c00);
      const body=new THREE.Mesh(new THREE.SphereGeometry(1,28,18),yl);body.scale.set(9,5.6,6.5);body.position.y=2.6;g.add(body);
      const tail=new THREE.Mesh(new THREE.ConeGeometry(2.2,4,12),yl);tail.rotation.z=-1.1;tail.position.set(-8.6,5.4,0);g.add(tail);
      const head=new THREE.Mesh(new THREE.SphereGeometry(4.4,24,16),yl);head.position.set(5.6,10.4,0);g.add(head);
      const beak=new THREE.Mesh(new THREE.SphereGeometry(1,16,10),L(0xff8a1e,0x3a1400));beak.scale.set(2.8,.9,2);beak.position.set(9.6,9.6,0);g.add(beak);
      for(const s of [-1,1]){const e=new THREE.Mesh(new THREE.SphereGeometry(.62,12,8),L(0x111111,0));e.position.set(8.4,11.6,s*2);g.add(e)}
      const ry=Math.atan2(-best.x,0-best.z);g.rotation.y=ry-PI/2;g.position.set(best.x,Y,best.z);X.scene.add(g);DUCK={g,Y,ry:g.rotation.y};info.duck={x:best.x,z:best.z,clear:best.m}}}}
  // ⑦ 호텔 레이크(2026-12-10 사용자 승인 2안, 실제 사진 참조): 아래 7.5m 베이지 돌 아치 회랑 + 맨 위 3.4m 유리 식당층 + 옥상 가로 간판 + 입구 위 금색 글자. 옥상 돔은 없앰
  {const b=bldAt(...LM7.hotel,25);if(b){const P=b.pts,[cx,cz]=b.c,H=b.h;
    const rep=(t,n)=>{t.wrapS=THREE.RepeatWrapping;t.repeat.set(n,1);return t};
    const arch=()=>cv(256,384,(x,W,Hh)=>{x.fillStyle='#d9c39a';x.fillRect(0,0,W,Hh);x.fillStyle='#b89c6c';x.fillRect(0,0,W,22);   // 아치 한 칸(폭 5.5m × 높이 7.5m)
      x.strokeStyle='rgba(120,90,50,.45)';x.lineWidth=3;for(const px of [10,22,34,W-34,W-22,W-10]){x.beginPath();x.moveTo(px,30);x.lineTo(px,Hh);x.stroke()}
      const ax=54,aw=W-108,top=70,rr=aw/2;x.fillStyle='#33404c';x.beginPath();x.moveTo(ax,Hh);x.lineTo(ax,top+rr);x.arc(ax+rr,top+rr,rr,PI,0);x.lineTo(ax+aw,Hh);x.closePath();x.fill();
      x.strokeStyle='#9fc9e6';x.globalAlpha=.6;x.lineWidth=5;x.beginPath();x.arc(ax+rr,top+rr,rr-8,PI,0);x.stroke();x.globalAlpha=1;x.strokeStyle='#c2a878';x.lineWidth=8;x.beginPath();x.arc(ax+rr,top+rr,rr+4,PI,0);x.stroke()});
    const glass=()=>cv(256,128,(x,W,Hh)=>{const g=x.createLinearGradient(0,0,W,Hh);g.addColorStop(0,'#bfe6ff');g.addColorStop(1,'#7fb8de');x.fillStyle=g;x.fillRect(0,0,W,Hh);x.fillStyle='#e8e6dd';x.fillRect(0,0,6,Hh);x.fillRect(0,0,W,8);x.fillRect(0,Hh-8,W,8);x.fillStyle='rgba(255,255,255,.35)';x.fillRect(20,14,30,Hh-28)});
    const aT=arch(),gT=glass();let n=0;
    for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<3)continue;
      let nx=dz/L,nz=-dx/L;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2;if((mx-cx)*nx+(mz-cz)*nz<0){nx=-nx;nz=-nz}
      const t1=aT.clone();t1.needsUpdate=true;plane(new THREE.MeshLambertMaterial({map:rep(t1,Math.max(1,Math.round(L/5.5)))}),L+.3,7.5,mx,3.75,mz,nx,nz,.35);
      const t2=gT.clone();t2.needsUpdate=true;plane(new THREE.MeshLambertMaterial({map:rep(t2,Math.max(1,Math.round(L/2.6))),emissive:0x1c3442}),L+.3,3.4,mx,H-1.7,mz,nx,nz,.3);n++}
    const f=faceTo(P,0,0,12);if(f){
      const gold=new THREE.MeshBasicMaterial({map:cv(512,96,(x,W,Hh)=>{x.fillStyle='#d9c39a';x.fillRect(0,0,W,Hh);x.fillStyle='#5a3e1a';x.textAlign='center';x.textBaseline='middle';x.font='700 62px Georgia,Times New Roman,serif';x.fillText('HOTEL LAKE',W/2,Hh*.56,W*.92)})});
      plane(gold,7,1.3,f.x,6.9,f.z,f.nx,f.nz,.4);   // 입구 위 금색 글자
      const w=Math.min(f.L*.75,22),sh=w*.16,sy=H+1.4+sh/2,ix=f.x-f.nx*1.2,iz=f.z-f.nz*1.2;   // 옥상 가로 간판: 크림 바탕 + 갈색 테두리·글자, 호수 쪽 벽에서 1.2m 안쪽
      plane(new THREE.MeshBasicMaterial({map:cv(1024,164,(x,W,Hh)=>{x.fillStyle='#f6f2e6';x.fillRect(0,0,W,Hh);x.strokeStyle='#b8935a';x.lineWidth=12;x.strokeRect(6,6,W-12,Hh-12);x.fillStyle='#6b4a1e';x.textAlign='center';x.textBaseline='middle';x.font='700 112px Georgia,Times New Roman,serif';x.fillText('HOTEL LAKE',W/2,Hh*.56,W*.9)})}),w,sh,ix,sy,iz,f.nx,f.nz,.05);
      plane(new THREE.MeshLambertMaterial({color:0x8a8a8a}),w,sh,ix,sy,iz,-f.nx,-f.nz,.05);
      for(const s2 of [-.35,.35])put(new THREE.BoxGeometry(.3,1.5,.3),'white',ix-f.nz*w*s2,H+.75,iz+f.nx*w*s2)}
    info.hotelLake={faces:n,sign:!!f}}}
  for(const k in A)if(A[k].length){const c=MAT[k]||[0xffffff,0];X.scene.add(new THREE.Mesh(merge(THREE,A[k]),new THREE.MeshLambertMaterial({color:c[0],emissive:c[1]})))}
  window.__lm7=info};
let GUJET=null;
CX.init=(prev=>X=>{prev(X);try{lm7(X)}catch(e){console.warn('lm7',e)}})(CX.init);
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);const t=performance.now()/1000;
  if(LEDM)LEDM.color.setHSL((t*.03)%1,.55,.82);
  if(DUCK){DUCK.g.position.y=DUCK.Y+Math.sin(t*.9)*.25;DUCK.g.rotation.y=DUCK.ry+Math.sin(t*.25)*.12;DUCK.g.rotation.z=Math.sin(t*.7)*.025}
  if(GUJET){const h=.85+Math.sin(t*1.6)*.2;GUJET.scale.y=h;GUJET.position.y=1.8+1.6*h}
  for(const s of SMOKE){s.t=(s.t+dt*.25)%1;s.o.position.set(s.x+Math.sin(s.t*6+s.x)*.3,1+s.t*3.5,s.z);s.o.scale.setScalar(.6+s.t*2.2)}})(CX.tick);
/* 송파대로 가게 2곳(2026-12-08 잠실5, 시안 docs/mockups/jamsil_bk_lg.html 둘 다 1번, 실명은 사용자 선택)
   ① 버거킹(송파대로 472, bld1672 추정): 1층 위 건물 폭 빨간 띠 간판 + 빨강·크림 줄무늬 차양 + 1층 불빛 유리·문
   ② LG 베스트샵(송파대로 476, bld474): 옥상 흰 바탕 와인색 글씨 큰 간판 + 1층 위 와인색 띠 간판 + 1층 통유리 쇼룸(TV·냉장고·세탁기)
   두 건물은 엔진 상점·층 간판·차양을 끈다(b.noShop, 아래 wallMat). 송파대로 쪽 벽은 길 가운데 점(ROAD)을 향한 벽 */
const LM8={bk:[136,147,27.2],lg:[90,79,23.8]},ROAD8={bk:[102,147],lg:[52,79]};
CX.wallMat=(prev=>(b,h,X)=>{if(b.pts&&((Math.abs(h-LM8.bk[2])<.6&&isAt(b,LM8.bk,8))||(Math.abs(h-LM8.lg[2])<.6&&isAt(b,LM8.lg,8))))b.noShop=true;return prev(b,h,X)})(CX.wallMat);
const lm8=X=>{const THREE=X.THREE,info={};
  const cv=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const plane=(m,w,h,f,y,off,along)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m),a=along||0;o.position.set(f.x+f.nx*off-f.nz*a,y,f.z+f.nz*off+f.nx*a);o.rotation.y=Math.atan2(f.nx,f.nz);X.scene.add(o);return o};
  const B=m=>new THREE.MeshBasicMaterial({map:m}),Lm=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  // 1층 유리(불빛) 그림: 칸 n개, 가운데 문
  const glass=(W,H,bg,frame,draw)=>cv(W,H,(x,w,h)=>{x.fillStyle=bg;x.fillRect(0,0,w,h);if(draw)draw(x,w,h);x.fillStyle=frame;x.fillRect(0,0,w,10);x.fillRect(0,h-8,w,8);const n=6;for(let k=0;k<=n;k++)x.fillRect(k*(w-10)/n,0,10,h)});
  // ① 버거킹
  {const b=bldAt(...LM8.bk,10);if(b){const f=faceTo(b.pts,...ROAD8.bk,10);if(f){const w=f.L*.96;
    plane(B(glass(1024,256,'#f2b86a','#3b2a22',(x,W,H)=>{x.fillStyle='#e9a24f';for(let k=0;k<6;k++)x.fillRect(k*W/6+30,H*.62,W/6-60,14);x.fillStyle='#6a3b22';x.fillRect(W/2-50,30,100,H-38)})),w,3.6,f,1.8,.08);
    plane(B(cv(1024,96,(x,W,H)=>{x.fillStyle='#d62300';x.fillRect(0,0,W,H);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';x.font='900 72px Arial Black,Arial,sans-serif';x.fillText('BURGER KING',W/2,H/2+3,W*.7)})),w,2.2,f,5.3,.12);
    // 줄무늬 차양: 벽에서 1.4m 나온 비스듬한 판(아래 테두리 반원 무늬)
    const at=cv(512,128,(x,W,H)=>{for(let k=0;k<16;k++){x.fillStyle=k%2?'#f5ebdc':'#d62300';x.fillRect(k*W/16,0,W/16,H)}}),am=new THREE.MeshLambertMaterial({map:at,emissive:0x220400,side:THREE.DoubleSide});
    const aw=new THREE.Mesh(new THREE.PlaneGeometry(w,1.6),am);aw.position.set(f.x+f.nx*.72,3.9,f.z+f.nz*.72);aw.rotation.order='YXZ';aw.rotation.y=Math.atan2(f.nx,f.nz);aw.rotation.x=-1.0;X.scene.add(aw);
    info.bk={w:+w.toFixed(1),L:+f.L.toFixed(1)}}}}
  // ② LG 베스트샵
  {const b=bldAt(...LM8.lg,10);if(b){const f=faceTo(b.pts,...ROAD8.lg,10);if(f){const w=f.L*.96,WINE='#a50034';
    plane(B(glass(1024,256,'#eef4fa','#9fb0c2',(x,W,H)=>{const tv=(px,py,pw,ph,c)=>{x.fillStyle='#1b1f2a';x.fillRect(px,py,pw,ph);x.fillStyle=c;x.fillRect(px+5,py+5,pw-10,ph-10)};
      tv(40,40,170,100,'#3a7bd5');x.fillStyle='#555';x.fillRect(118,140,14,20);x.fillStyle='#c9ced6';x.fillRect(260,30,80,210);x.fillStyle='#9aa';x.fillRect(298,30,3,210);
      x.fillStyle='#f4f6f8';x.fillRect(400,120,80,120);x.fillStyle='#7f9bb5';x.beginPath();x.arc(440,180,28,0,7);x.fill();tv(540,50,140,80,'#e0569b');x.fillStyle='#c9ced6';x.fillRect(720,30,80,210);tv(840,40,150,90,'#2fbf8f')})),w,3.6,f,1.8,.08);
    const sign=(W,H,bg,fg)=>B(cv(W,H,(x,w,h)=>{x.fillStyle=bg;x.fillRect(0,0,w,h);if(bg==='#fff'){x.strokeStyle=WINE;x.lineWidth=14;x.strokeRect(7,7,w-14,h-14)}x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.font='800 '+Math.round(h*.6)+'px system-ui,sans-serif';x.fillText('LG 베스트샵',w/2,h/2+4,w*.82)}));
    plane(sign(1024,96,WINE,'#fff'),w,2,f,4.6,.12);
    // 옥상 간판: 벽 끝에서 1.5m 안쪽, 앞뒤 두 면 + 다리
    const sw=Math.min(f.L*.75,22),sh=Math.min(4.5,sw*.22),y=b.h+.8+sh/2,ins=-1.5,m=sign(1024,224,'#fff',WINE);
    plane(m,sw,sh,f,y,ins);const bk=plane(new THREE.MeshLambertMaterial({color:0xdddddd}),sw,sh,f,y,ins-.05);bk.rotation.y+=Math.PI;
    for(const a of [-sw*.35,sw*.35]){const leg=new THREE.Mesh(new THREE.BoxGeometry(.25,.9,.25),Lm(0x777777,0x111111));leg.position.set(f.x+f.nx*(ins-.1)-f.nz*a,b.h+.45,f.z+f.nz*(ins-.1)+f.nx*a);X.scene.add(leg)}
    info.lg={w:+w.toFixed(1),roof:+sw.toFixed(1),L:+f.L.toFixed(1)}}}}
  window.__lm8=info};
CX.init=(prev=>X=>{prev(X);try{lm8(X)}catch(e){console.warn('lm8',e)}})(CX.init);
/* BBQ치킨 석촌점(2026-12-10 잠실10, 시안 docs/mockups/jamsil_bbq.html 2번 "1 + 옥상 bb·q 간판", 실명 사용자 요청)
   실제: 석촌호수로18길 11 1층(네이버 좌표 127.1012518, 37.5059505 → bld1223 중심 -195,389, 13.2m). 흰 타일 4층 모서리 건물,
   1층 위 짙은 회색 간판띠(빨간 테두리 bb·q 상자 + 흰 OLIVE CHICKEN), 모서리 짧은 벽에 회색 경사 차양, 유리 안 빨간 네온, 옆 창 치킨 포스터.
   길(18길)은 서쪽(긴 벽 11m)·남쪽(9.6m)을 돌아감. 벽은 바깥 방향(normal)으로 골라 씀. 엔진 1층 상점은 끔(b.noShop) */
const LM10={bbq:[-195,389,13.2]},BBQ_DIR={main:[-.92,.39],corner:[-.41,.91],side:[.38,.92]};
let BBQM=null;
CX.wallMat=(prev=>(b,h,X)=>{if(b.pts&&Math.abs(h-LM10.bbq[2])<.6&&isAt(b,LM10.bbq,6)){b.noShop=true;
  if(!BBQM){const THREE=X.THREE,[a,x]=X.cnv(256,384),[c,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
    x.fillStyle='#d9d9d3';x.fillRect(0,0,256,384);x.fillStyle='rgba(0,0,0,.12)';for(let k=0;k<384;k+=3)x.fillRect(0,k,256,1);   // 흰 타일 줄눈(8px = 1m, 햇빛에 하얗게 뜨지 않게 조금 어둡게)
    for(let f=0;f<14;f++)for(let cc=0;cc<8;cc++){const x0=cc*32+6,y0=f*27+5;x.fillStyle='#f4f4f0';x.fillRect(x0-2,y0-2,24,20);x.fillStyle='#55807c';x.fillRect(x0,y0,9,16);x.fillStyle='#62908b';x.fillRect(x0+11,y0,9,16);   // 4m마다 흰 틀 2쪽 창
      if(r()<.35){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.4;y.fillRect(x0,y0,20,16);y.globalAlpha=1}}
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(c);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
    BBQM=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});BBQM.emissiveIntensity=(KM&&KM.off[0].emissiveIntensity)||.12;CX.tiledMats=(CX.tiledMats||[]).concat([BBQM])}
  return BBQM}return prev(b,h,X)})(CX.wallMat);
const lm10=X=>{const THREE=X.THREE,info={},RED='#d2232a';
  const b=bldAt(...LM10.bbq,8);if(!b)return;const P=b.pts;
  let A2=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A2+=a[0]*c[1]-c[0]*a[1]}const sg=A2>0?1:-1;
  const pick=d=>{let best=null,bs=-9;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<2)continue;const nx=sg*dz/L,nz=-sg*dx/L,s=nx*d[0]+nz*d[1];if(s>bs){bs=s;best={x:(a[0]+c[0])/2,z:(a[1]+c[1])/2,nx,nz,L}}}return best};
  const cv=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const plane=(m,w,h,f,y,off,along)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m),a=along||0;o.position.set(f.x+f.nx*off-f.nz*a,y,f.z+f.nz*off+f.nx*a);o.rotation.y=Math.atan2(f.nx,f.nz);X.scene.add(o);return o};
  const Bm=t=>new THREE.MeshBasicMaterial({map:t});
  const box=(x,X0,Y0,W,H)=>{x.fillStyle='#fff';x.strokeStyle=RED;x.lineWidth=Math.max(4,H*.12);x.beginPath();x.roundRect?x.roundRect(X0,Y0,W,H,H*.18):x.rect(X0,Y0,W,H);x.fill();x.stroke();
    x.fillStyle=RED;x.textAlign='center';x.textBaseline='middle';x.font='900 '+Math.round(H*.66)+'px Arial Black,Arial,sans-serif';x.fillText('bb·q',X0+W/2,Y0+H*.52,W*.86)};
  // 1층 유리: 어두운 유리 + 하늘색 기둥 + 빨간 네온(+ 포스터)
  const glass=(poster)=>Bm(cv(1024,256,(x,W,H)=>{x.fillStyle='#2f3a44';x.fillRect(0,0,W,H);x.fillStyle='#6b4a3a';x.globalAlpha=.55;x.fillRect(W*.12,H*.25,W*.4,H*.6);x.globalAlpha=1;
    x.fillStyle='#bfe0e2';x.fillRect(W*.06,0,W*.06,H);x.fillRect(W*.55,0,W*.04,H);
    x.shadowColor='#ff3a2a';x.shadowBlur=14;x.fillStyle='#ff5a48';x.font='italic 700 42px Georgia,serif';x.textAlign='center';x.fillText('The Best Recipe',W*.33,H*.3);x.shadowBlur=0;
    if(poster){x.fillStyle='#161616';x.fillRect(W*.61,8,W*.37,H-16);x.fillStyle='#e3a23b';x.beginPath();x.arc(W*.82,H*.45,62,0,7);x.fill();x.fillStyle='#c98426';x.beginPath();x.arc(W*.77,H*.55,34,0,7);x.fill();
      x.fillStyle=RED;x.font='italic 700 38px Georgia,serif';x.fillText('Delicious Story',W*.79,H*.86);box(x,W*.63,20,110,44)}}));
  // 간판띠: 짙은 회색 + bb·q 상자 + OLIVE CHICKEN
  const band=Bm(cv(1024,112,(x,W,H)=>{x.fillStyle='#5b5f66';x.fillRect(0,0,W,H);x.fillStyle='#2b2d31';x.fillRect(0,H-12,W,12);box(x,W*.06,14,200,H-40);
    x.fillStyle='#f4f1e8';x.font='700 58px Georgia,serif';x.textAlign='center';x.textBaseline='middle';x.fillText('OLIVE CHICKEN',W*.62,H*.45,W*.6)}));
  const fm=pick(BBQ_DIR.main),fs=pick(BBQ_DIR.side),fc=pick(BBQ_DIR.corner);
  for(const [f,pos] of [[fm,1],[fs,1]]){if(!f)continue;const w=f.L*.94;plane(glass(pos),w,3.4,f,1.7,.08);plane(band,w,1.15,f,4.0,.1)}
  // 모서리 경사 차양(회색) + bb·q 상자
  if(fc&&fc!==fm&&fc!==fs&&fc.L<6){const w=fc.L*.98,m=new THREE.MeshLambertMaterial({color:0x8a8d93,emissive:0x111214,side:THREE.DoubleSide});
    const aw=new THREE.Mesh(new THREE.PlaneGeometry(w+1.2,1.8),m);aw.position.set(fc.x+fc.nx*.8,4.6,fc.z+fc.nz*.8);aw.rotation.order='YXZ';aw.rotation.y=Math.atan2(fc.nx,fc.nz);aw.rotation.x=-1.0;X.scene.add(aw);
    plane(Bm(cv(256,128,(x,W,H)=>{x.fillStyle='#8a8d93';x.fillRect(0,0,W,H);box(x,20,18,W-40,H-36)})),Math.min(w,2.4),1.1,fc,3.8,1.45);
    plane(glass(0),w,3.4,fc,1.7,.08)}
  // 옥상 간판: 큰길 쪽(긴 벽) 방향, 앞뒤 두 면 + 다리 2개
  if(fm){const sw=Math.min(fm.L*.85,9.5),sh=sw*.33,y=b.h+1+sh/2,ins=-3,t=cv(768,256,(x,W,H)=>box(x,10,10,W-20,H-20)),m=Bm(t);
    plane(m,sw,sh,fm,y,ins);const bk=plane(m,sw,sh,fm,y,ins-.06);bk.rotation.y+=Math.PI;
    for(const a of [-sw*.33,sw*.33]){const leg=new THREE.Mesh(new THREE.BoxGeometry(.22,1.1,.22),new THREE.MeshLambertMaterial({color:0x777777,emissive:0x111111}));leg.position.set(fm.x+fm.nx*(ins-.03)-fm.nz*a,b.h+.55,fm.z+fm.nz*(ins-.03)+fm.nx*a);X.scene.add(leg)}
    info.roof=+sw.toFixed(1)}
  info.main=fm&&+fm.L.toFixed(1);info.side=fs&&+fs.L.toFixed(1);info.corner=fc&&+fc.L.toFixed(1);window.__lm10=info};
CX.init=(prev=>X=>{prev(X);try{lm10(X)}catch(e){console.warn('lm10',e)}})(CX.init);
/* BBQ 석촌점 건너편 연립주택(2026-12-10 잠실10, 사용자 "남쪽으로 맞은편 블럭은 전부 연립주택", 시안 docs/mockups/jamsil_villa.html 3 "벽돌 연립 + 새 빌라 섞기", 범위 2 "남쪽 블록 + 남서쪽 블록")
   석촌호수로18길로 둘러싸인 두 블록(VILLA_Q 사각형 안, 높이 20m 이하) → 엔진 상점·층 간판 끄기(b.noShop) + 벽: 붉은 벽돌(쇠 난간 창) / 새 빌라(석재 타일 + 회색 띠 벽 + 긴 창)를 반씩(hs).
   새 빌라는 1층 필로티 주차장 판, 벽돌 연립은 길 쪽 긴 벽에 공동 현관 판. 27.2m 건물(bld1097)은 연립 높이가 아니라 그대로 */
// 2026-12-10 사용자 "석촌고분까지 계속 연립주택" → 석촌호수로18길(BBQ 남쪽)부터 백제고분로(석촌동 고분군)까지 한 덩어리로 넓힘. 백제고분로에 붙은 줄(18m 안)은 큰길 상가로 남김
const SHOP11=[{k:'gs',c:[-201.2,435.4],h:13.2,dir:[.9,-.44]},{k:'pal',c:[-174.1,422.9],h:16.5,dir:[-.9,.44]},{k:'s7',c:[-274,323],h:91,at:[-253.5,300.2]}];   // 잠실11 가게 3곳(lm11)
const VILLA_Q=[[[-301,409],[-199,403],[-113,359],[-40,410],[5,631],[-191,710],[-310,750]]],VILLA_MAIN=[[-365,764],[-310,750],[-244,732],[-191,710],[5,631]];
const nearMain=c=>{for(let i=0;i+1<VILLA_MAIN.length;i++){const a=VILLA_MAIN[i],b=VILLA_MAIN[i+1],dx=b[0]-a[0],dz=b[1]-a[1],t=Math.max(0,Math.min(1,((c[0]-a[0])*dx+(c[1]-a[1])*dz)/(dx*dx+dz*dz)));if(Math.hypot(a[0]+dx*t-c[0],a[1]+dz*t-c[1])<18)return true}return false};
const inQ=(p,Q)=>{let c=false;for(let i=0,j=Q.length-1;i<Q.length;j=i++){const a=Q[i],b=Q[j];if((a[1]>p[1])!=(b[1]>p[1])&&p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
const VILLAS=[];let VLM=null;
const villaMats=X=>{if(VLM)return VLM;const THREE=X.THREE;let sd=19;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const tex=draw=>{const [a,x]=X.cnv(256,384),[c,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);draw(x,y);const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(c);
    for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}const m=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});m.emissiveIntensity=.12;return m};
  const lit=(y,x0,y0,w,h)=>{if(r()<.35){y.fillStyle=X.WARM[Math.floor(r()*X.WARM.length)];y.globalAlpha=.5+r()*.4;y.fillRect(x0,y0,w,h);y.globalAlpha=1}};
  const brick=(c0,c1)=>tex((x,y)=>{x.fillStyle=c0;x.fillRect(0,0,256,384);x.fillStyle=c1;for(let k=0;k<384;k+=3)x.fillRect(0,k,256,1);   // 붉은 벽돌(층 3.3m = 26.4px, 6m마다 창 2쪽 + 쇠 난간)
    for(let f=0;f<14;f++)for(let cc=0;cc<5;cc++){const x0=cc*51+16,y0=Math.round(f*26.4)+6;x.fillStyle='#cfcac0';x.fillRect(x0-2,y0-2,24,15);x.fillStyle='#46606f';x.fillRect(x0,y0,9,11);x.fillRect(x0+11,y0,9,11);
      x.fillStyle='#333';x.fillRect(x0-3,y0+13,26,1.5);for(let i=0;i<=6;i++)x.fillRect(x0-3+i*4.3,y0+13,1,4);lit(y,x0,y0,20,11)}});
  const villa=(wall,band)=>tex((x,y)=>{x.fillStyle=wall;x.fillRect(0,0,256,384);x.fillStyle='rgba(0,0,0,.07)';for(let k=0;k<384;k+=10)x.fillRect(0,k,256,1);   // 새 빌라: 석재 타일 + 회색 띠 벽 + 가로 긴 창
    x.fillStyle=band;x.fillRect(0,0,56,384);x.fillRect(128,0,30,384);
    for(let f=0;f<14;f++){const y0=Math.round(f*26.4)+6;x.fillStyle='#3c4954';x.fillRect(16,y0+3,24,12);x.fillStyle='#2f3a44';x.fillRect(64,y0,58,16);x.fillRect(166,y0,82,16);x.fillStyle='#e6e6e6';x.fillRect(64,y0+16,58,2);x.fillRect(166,y0+16,82,2);
      lit(y,64,y0,58,16);lit(y,166,y0,82,16)}});
  VLM={brick:[brick('#6e3426','rgba(40,15,10,.35)'),brick('#7a4030','rgba(40,15,10,.3)'),brick('#63301f','rgba(30,12,8,.35)')],villa:[villa('#a19b90','#7b7f84'),villa('#a8a397','#71757a')]};
  CX.tiledMats=(CX.tiledMats||[]).concat(VLM.brick,VLM.villa);return VLM};
CX.wallMat=(prev=>(b,h,X)=>{if(b.pts&&h<=20&&!b.lm){const c=cenOf(b.pts);if(VILLA_Q.some(Q=>inQ(c,Q))&&!nearMain(c)){b.noShop=true;const M=villaMats(X),q=hs(b),sp=SHOP11.some(o=>Math.hypot(o.c[0]-c[0],o.c[1]-c[1])<3),nv=!sp&&q>=.45;VILLAS.push({pts:b.pts,h,nv,sp});
  return nv?M.villa[Math.floor(q*40)%2]:M.brick[Math.floor(q*60)%3]}}return prev(b,h,X)})(CX.wallMat);
const villaFix=X=>{const THREE=X.THREE;let np=0,nd=0;
  const cv=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const pil=new THREE.MeshLambertMaterial({map:cv(512,128,(x,W,H)=>{x.fillStyle='#2e2e2e';x.fillRect(0,0,W,H);x.fillStyle='#454545';x.fillRect(0,H-20,W,20);x.fillStyle='#bdbdbd';for(let k=0;k<4;k++)x.fillRect(k*(W-28)/3,0,28,H);
    x.fillStyle='#e6e6e6';x.fillRect(60,70,110,40);x.fillStyle='#4b5c78';x.fillRect(320,70,110,40)}),emissive:0x111111});
  const door=new THREE.MeshLambertMaterial({map:cv(128,128,(x,W,H)=>{x.fillStyle='#cfcfcf';x.fillRect(0,0,W,24);x.fillStyle='#4a3b30';x.fillRect(16,24,W-32,H-24);x.fillStyle='#8fb0c4';x.fillRect(26,34,W-52,40)}),emissive:0x111111});
  for(const v of VILLAS){if(v.sp)continue;const P=v.pts;let A2=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A2+=a[0]*c[1]-c[0]*a[1]}const sg=A2>0?1:-1;let best=null;
    for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<4)continue;const f={x:(a[0]+c[0])/2,z:(a[1]+c[1])/2,nx:sg*dz/L,nz:-sg*dx/L,L};
      if(v.nv){const o=new THREE.Mesh(new THREE.PlaneGeometry(L*.98,2.9),pil);o.position.set(f.x+f.nx*.06,1.45,f.z+f.nz*.06);o.rotation.y=Math.atan2(f.nx,f.nz);X.scene.add(o);np++}
      if(!best||L>best.L)best=f}
    if(!v.nv&&best){const o=new THREE.Mesh(new THREE.PlaneGeometry(2.4,2.6),door);o.position.set(best.x+best.nx*.06,1.3,best.z+best.nz*.06);o.rotation.y=Math.atan2(best.nx,best.nz);X.scene.add(o);nd++}}
  window.__villa={n:VILLAS.length,villa:VILLAS.filter(v=>v.nv).length,pil:np,door:nd}};
CX.init=(prev=>X=>{prev(X);try{villaFix(X)}catch(e){console.warn('villa',e)}})(CX.init);
/* 잠실11 가게 3곳(2026-12-10, 시안 docs/mockups/jamsil_gs25.html 4번 · jamsil_shops18.html 팔팔 2번 · 세븐 4번).
   GS25 석촌호수점(석촌호수로18길 16, 실제 사진 못 찾음 → GS25 일반 매장): 흰 간판띠+파란 줄, 통유리, 파란 파라솔 2, 세로 돌출 간판.
   팔팔감자탕(18길 15 1층, 네이버 가게 사진): 흰 간판판 빨간 글씨+감자탕 그림, 빨강·흰 줄무늬 차양, 나무 앞면, 노란 판, 나무 데크+검은 말뚝. 간판은 밤에도 밝게(빛 안 받는 재질).
   세븐일레븐(석촌호수로 210 1층, 사진 못 찾음 → 일반 매장): 91m 건물 1층 길 쪽 벽 10m, 흰 간판+3색 줄, 초록 파라솔 2, 세로 7 간판. 확인 window.__lm11 */
const lm11=X=>{const THREE=X.THREE,info={};
  const cv=(w,h,draw)=>{const [c,x]=X.cnv(w,h);draw(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const Bm=t=>new THREE.MeshBasicMaterial({map:t}),Lm=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0x111111});
  const plane=(m,w,h,f,y,off,along)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m),a=along||0;o.position.set(f.x+f.nx*off-f.nz*a,y,f.z+f.nz*off+f.nx*a);o.rotation.y=Math.atan2(f.nx,f.nz);X.scene.add(o);return o};
  const walls=P=>{let A2=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A2+=a[0]*c[1]-c[0]*a[1]}const sg=A2>0?1:-1,W=[];
    for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);if(L<2)continue;W.push({a,c,x:(a[0]+c[0])/2,z:(a[1]+c[1])/2,nx:sg*dz/L,nz:-sg*dx/L,L})}return W};
  const byDir=(W,d)=>{const dot=f=>f.nx*d[0]+f.nz*d[1],ok=W.filter(f=>dot(f)>.8);return ok.length?ok.reduce((b,f)=>f.L>b.L?f:b):W.reduce((b,f)=>dot(f)>dot(b)?f:b)};   // 길 쪽을 보는 벽 중 가장 긴 것(18길 넓히며 깎인 조각 벽 피함)
  const byPt=(W,p,w)=>{let best=null,bd=1e9;for(const f of W){const dx=f.c[0]-f.a[0],dz=f.c[1]-f.a[1],t=Math.max(0,Math.min(1,((p[0]-f.a[0])*dx+(p[1]-f.a[1])*dz)/(f.L*f.L))),d=Math.hypot(f.a[0]+t*dx-p[0],f.a[1]+t*dz-p[1]);
    if(d<bd){bd=d;const tt=Math.max(w/2/f.L,Math.min(1-w/2/f.L,t));best={...f,x:f.a[0]+tt*dx,z:f.a[1]+tt*dz,L:Math.min(w,f.L)}}}return best};
  // 진열대가 보이는 통유리(색은 가게마다)
  const glass=(acc,warm)=>Bm(cv(512,160,(x,W,H)=>{x.fillStyle=warm?'#fff3cf':'#cfe6f0';x.fillRect(0,0,W,H);for(let k=0;k<4;k++){const x0=8+k*126;x.fillStyle='#e9e3c8';x.fillRect(x0,14,110,H-28);x.fillStyle=acc;for(let r=0;r<5;r++)x.fillRect(x0+4,24+r*24,102,5)}
    x.fillStyle='#8a9aa4';for(let k=0;k<=4;k++)x.fillRect(k*126,0,6,H);x.fillStyle='#bfe0ee';x.fillRect(214,40,84,H-40);x.strokeStyle='#7a8a94';x.lineWidth=4;x.strokeRect(214,40,84,H-40)}));
  // 파라솔+탁자(벽 앞 along 위치)
  const para=(f,al,col)=>{const px=f.x+f.nx*2.4-f.nz*al,pz=f.z+f.nz*2.4+f.nx*al;const c=new THREE.Mesh(new THREE.ConeGeometry(1.3,.6,10,1,true),Lm(col,0x0a1a2a));c.material.side=THREE.DoubleSide;c.position.set(px,2.5,pz);X.scene.add(c);
    const p=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,2.3,5),Lm(0x333333));p.position.set(px,1.15,pz);X.scene.add(p);const t=new THREE.Mesh(new THREE.CylinderGeometry(.45,.45,.06,10),Lm(0xdddddd));t.position.set(px,.75,pz);X.scene.add(t)};
  // 세로 돌출 간판(벽에 직각, 앞뒤 두 면)
  const vsign=(f,al,t)=>{const m=Bm(t),y=5.6;for(const s of [1,-1]){const o=new THREE.Mesh(new THREE.PlaneGeometry(.9,2.6),m);o.position.set(f.x+f.nx*.55-f.nz*al+(-f.nz)*.03*s,y,f.z+f.nz*.55+f.nx*al+f.nx*.03*s);o.rotation.y=Math.atan2(-f.nz*s,f.nx*s);X.scene.add(o)}
    const k=new THREE.Mesh(new THREE.BoxGeometry(.08,.08,.5),Lm(0x666666));k.position.set(f.x+f.nx*.2-f.nz*al,y+1.2,f.z+f.nz*.2+f.nx*al);k.rotation.y=Math.atan2(f.nx,f.nz);X.scene.add(k)};
  const find=o=>{const b=bldAt(o.c[0],o.c[1],o.h,4);return b&&walls(b.pts)};
  // ① GS25
  const gs=SHOP11[0],gw=find(gs);if(gw){const f=byDir(gw,gs.dir),w=Math.min(f.L*.94,12);const fw={...f,L:w};
    const band=Bm(cv(1024,96,(x,W,H)=>{x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#1aa6d8';x.fillRect(0,H-14,W,14);x.textBaseline='middle';x.font='900 58px Arial Black,Arial,sans-serif';x.fillStyle='#0d5aa7';x.fillText('GS',24,H*.44);x.fillStyle='#1aa6d8';x.fillText('25',24+x.measureText('GS').width,H*.44)}));
    plane(glass('#3a8fc4'),w,3.1,fw,1.55,.08);plane(band,w,.95,fw,3.6,.1);for(const a of [-w*.3,w*.3])para(fw,a,0x1aa6d8);
    vsign(fw,w/2-.4,cv(96,280,(x,W,H)=>{x.fillStyle='#fff';x.fillRect(0,0,W,H);x.strokeStyle='#1aa6d8';x.lineWidth=10;x.strokeRect(5,5,W-10,H-10);x.textAlign='center';x.font='900 52px Arial Black,Arial,sans-serif';['G','S','2','5'].forEach((ch,i)=>{x.fillStyle=i<2?'#0d5aa7':'#1aa6d8';x.fillText(ch,W/2,62+i*60)})}));info.gs=+w.toFixed(1)}
  // ② 팔팔감자탕
  const pal=SHOP11[1],pw=find(pal);if(pw){const f=byDir(pw,pal.dir),w=Math.min(f.L*.94,13);const fw={...f,L:w};
    const front=Bm(cv(1024,256,(x,W,H)=>{for(let k=0;k<W;k+=18){x.fillStyle=k%36?'#c99a63':'#b98a55';x.fillRect(k,0,18,H)}x.fillStyle='#f0c63a';x.fillRect(W*.1,40,W*.13,H-40);x.fillStyle='#2a2a2a';x.fillRect(W*.4,40,W*.4,70);x.fillStyle='#f0c63a';x.fillRect(W*.4,110,W*.4,56);
      x.fillStyle='#b31d1d';x.font='900 40px sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('감자탕·뼈해장국',W*.6,139,W*.38);x.fillStyle='#4a3020';x.fillRect(W*.12,H-150,W*.09,110)}));
    const sign=Bm(cv(1024,128,(x,W,H)=>{x.fillStyle='#f3f1ec';x.fillRect(0,0,W,H);const g=x.createRadialGradient(W*.25,H/2,6,W*.25,H/2,58);g.addColorStop(0,'#c45a32');g.addColorStop(1,'#5a2a1a');x.fillStyle=g;x.beginPath();x.ellipse(W*.25,H/2,70,40,0,0,7);x.fill();
      x.fillStyle='#d6201f';x.font='900 84px sans-serif';x.textBaseline='middle';x.fillText('팔팔 감자탕',W*.36,H*.54,W*.6)}));
    const awn=Bm(cv(256,32,(x,W,H)=>{for(let k=0;k<W;k+=16){x.fillStyle=k%32?'#f1e6e0':'#b8262c';x.fillRect(k,0,16,H)}}));
    plane(front,w,3.3,fw,1.65,.08);plane(sign,w*.92,1.25,fw,4.25,.12);
    const aw=new THREE.Mesh(new THREE.PlaneGeometry(w,1.0),awn);aw.material.side=THREE.DoubleSide;aw.position.set(f.x+f.nx*.5,3.35,f.z+f.nz*.5);aw.rotation.order='YXZ';aw.rotation.y=Math.atan2(f.nx,f.nz);aw.rotation.x=-1.0;X.scene.add(aw);
    const dk=new THREE.Mesh(new THREE.BoxGeometry(w,.25,1.6),Lm(0x8a5a33,0x1a0f08));dk.position.set(f.x+f.nx*.85,.12,f.z+f.nz*.85);dk.rotation.y=Math.atan2(f.nx,f.nz);X.scene.add(dk);
    for(let i=0;i<5;i++){const al=-w*.42+i*w*.21,p=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.9,6),Lm(0x1c1c1c));p.position.set(f.x+f.nx*1.55-f.nz*al,.7,f.z+f.nz*1.55+f.nx*al);X.scene.add(p)}info.pal=+w.toFixed(1)}
  // ③ 세븐일레븐
  const s7=SHOP11[2],sw=find(s7);if(sw){const f=byPt(sw,s7.at,10),w=f.L;
    const band=Bm(cv(1024,96,(x,W,H)=>{x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#00804a';x.fillRect(0,H-24,W,8);x.fillStyle='#f47b20';x.fillRect(0,H-16,W,8);x.fillStyle='#e4202b';x.fillRect(0,H-8,W,8);
      x.textBaseline='middle';x.font='900 60px Arial Black,Arial,sans-serif';x.fillStyle='#e4202b';x.fillText('7',20,H*.38);x.fillStyle='#00804a';x.font='900 44px Arial Black,Arial,sans-serif';x.fillText('ELEVEn',70,H*.4)}));
    plane(glass('#c96a3a',1),w,3.1,f,1.55,.08);plane(band,w,.95,f,3.6,.1);for(const a of [-w*.3,w*.3])para(f,a,0x00804a);
    vsign(f,w/2-.4,cv(96,280,(x,W,H)=>{x.fillStyle='#fff';x.fillRect(0,0,W,H);x.strokeStyle='#00804a';x.lineWidth=10;x.strokeRect(5,5,W-10,H-10);x.fillStyle='#e4202b';x.font='900 150px Arial Black,Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('7',W/2,H/2+6)}));info.s7=[+w.toFixed(1),+f.x.toFixed(1),+f.z.toFixed(1),+f.nx.toFixed(2),+f.nz.toFixed(2)]}
  window.__lm11=info};
CX.init=(prev=>X=>{prev(X);try{lm11(X)}catch(e){console.warn('lm11',e)}})(CX.init);
/* 더 스피어(2026-12-09 잠실7, 사용자 선택: 시안 docs/mockups/jamsil_sphere.html 3+4 → 지름 9m + 밤에 바닥 빛, 정원은 사진 그대로, 화면 29종 "전부 다").
   실제: 2025년 석촌호수 서호, 송파대로 걷고 싶은 가로정원 시작점의 지름 7m LED 공(바위 받침, 낮은 둥근 유리 울타리, 잔디·꽃밭, 곡선 길, 돌 벤치, 키오스크).
   자리: 석촌호수교차로(송파대로×석촌호수로) 서쪽 모퉁이 = LG베스트샵 대각선 건너편. 원본 지도에 없어 sphSpot이 모퉁이에서 정원이 차도·물·구덩이에 안 닿는 가장 가까운 곳을 찾는다.
   화면: 라스베이거스 스피어 참조(웃는 얼굴·농구공·지구·달·호박·스노글로브 등) + 공·행성·과일 등 29종이 8초마다 바뀜. 그림은 모두 직접 그린 것(로고·캐릭터 없음).
   숲(호숫가 숲)은 SPH 둘레를 비운다. 확인용 window.__sphere {x,z,i(화면 번호),name,night} */
const SPHR=4.5,SPHG=15,SPHC=[50,82];   // 공 반지름, 정원 반지름, 교차로 가운데 근처
let SPH;
const sphSpot=X=>{if(SPH!==undefined)return SPH;SPH=null;const S=SHORE,pit=(x,z)=>!!S&&(S.wet([x,z])||S.LOOPS.some(L=>inR([x,z],L)));let best=null;
  for(let x=SPHC[0]-80;x<=SPHC[0];x+=1.5)for(let z=SPHC[1]-50;z<=SPHC[1]+50;z+=1.5){const dx=x-SPHC[0],dz=z-SPHC[1],d=Math.hypot(dx,dz);if(d<5||(best&&d>=best.d))continue;
    if(Math.abs(Math.atan2(dz,-dx))>.55)continue;   // 교차로에서 서쪽 ±31°(두 큰길 사이 모퉁이)
    if(X.roadD(x,z)>-(SPHG+2)||pit(x,z))continue;let bad=false;for(let a=0;a<16&&!bad;a++){const px=x+Math.cos(a*Math.PI/8)*(SPHG+1),pz=z+Math.sin(a*Math.PI/8)*(SPHG+1);if(pit(px,pz)||X.inBuilding(px,pz,.5))bad=true}
    if(!bad)best={x,z,d}}
  if(best)SPH={x:best.x,z:best.z,R:SPHG+3};return SPH};
// 화면 그림(가로 512 × 세로 256 정거원통 그림: 가운데 u=.5가 공의 앞(교차로 쪽), 양 끝이 뒤)
const SPW=512,SPHH=256;
const sphScreens=(()=>{const W=SPW,H=SPHH,PI=Math.PI;
  const fill=(x,c)=>{x.fillStyle=c;x.fillRect(0,0,W,H)};
  const circ=(x,cx,cy,r,c)=>{x.fillStyle=c;x.beginPath();x.arc(cx,cy,r,0,7);x.fill()};
  const both=(f)=>(x,t)=>{f(x,W/2,t);x.save();x.translate(-W/2,0);f(x,W/2,t,1);x.restore();x.save();x.translate(W/2,0);f(x,W/2,t,1);x.restore()};   // 앞뒤 두 군데
  const stripes=(x,cs)=>{const h=H/cs.length;cs.forEach((c,i)=>{x.fillStyle=c;x.fillRect(0,i*h,W,h+1)})};
  const blobs=(x,c,seed,n,rr)=>{let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;x.fillStyle=c;for(let i=0;i<n;i++){const cx=r()*W,cy=H*.18+r()*H*.64,k=rr*(.5+r());x.beginPath();x.ellipse(cx,cy,k*1.4,k,r()*3,0,7);x.fill();x.beginPath();x.ellipse(cx+k,cy+k*.4,k,k*.7,0,0,7);x.fill()}};
  const sine=(x,c,lw,y0,amp,ph)=>{x.strokeStyle=c;x.lineWidth=lw;x.beginPath();for(let u=0;u<=W;u+=4){const y=y0+Math.sin(u/W*2*PI*2+ph)*amp;u?x.lineTo(u,y):x.moveTo(u,y)}x.stroke()};
  const eyes=(x,cx,ex,ey,look,blink)=>{for(const s of [-1,1]){if(blink){x.strokeStyle='#3a2a10';x.lineWidth=6;x.beginPath();x.moveTo(cx+s*ex-14,ey);x.lineTo(cx+s*ex+14,ey);x.stroke()}else{x.fillStyle='#3a2a10';x.beginPath();x.ellipse(cx+s*ex+look,ey,11,20,0,0,7);x.fill();circ(x,cx+s*ex+look+3,ey-7,4,'#fff')}}};
  const smileF=(x,cx,y0,o)=>{x.strokeStyle='#3a2a10';x.lineWidth=7;x.lineCap='round';x.beginPath();x.arc(cx,y0,o,.15*PI,.85*PI);x.stroke()};
  const yellow=x=>{fill(x,'#ffcc22');const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#ffe066');g.addColorStop(1,'#f0a800');x.fillStyle=g;x.fillRect(0,0,W,H)};
  const face=(draw)=>(x,t)=>{yellow(x);for(const cx of [W/2,0,W])draw(x,cx,t)};
  const fw=(x,t,cols)=>{for(let k=0;k<7;k++){const ph=(t*.45+k*.37)%1,cx=((k*97)%W),cy=50+((k*53)%110),r=ph*60;x.globalAlpha=1-ph;for(let a=0;a<14;a++){const an=a/14*2*PI;circ(x,cx+Math.cos(an)*r,cy+Math.sin(an)*r*.9,3,cols[k%cols.length])}x.globalAlpha=1}};
  const flakes=(x,t,n,c,sp)=>{for(let i=0;i<n;i++){const fx=(i*61.7)%W+Math.sin(t+i)*4,fy=((i*37.3)+t*(sp||18)*(1+i%3*.3))%H;circ(x,fx,fy,1.6+i%3*.6,c)}};
  const L=[
   ['웃는 얼굴',face((x,cx,t)=>{eyes(x,cx,34,104,0,(t%4)<.15);smileF(x,cx,128,44)}),'#ffcc22',1],
   ['표정 바뀜',face((x,cx,t)=>{const k=Math.floor(t/2)%4;if(k===0){eyes(x,cx,34,104,0,0);smileF(x,cx,128,44)}
     if(k===1){x.fillStyle='#3a2a10';x.beginPath();x.ellipse(cx-34,104,11,20,0,0,7);x.fill();circ(x,cx-31,97,4,'#fff');x.strokeStyle='#3a2a10';x.lineWidth=7;x.lineCap='round';x.beginPath();x.arc(cx+34,112,14,1.1*PI,1.9*PI);x.stroke();smileF(x,cx,128,44)}
     if(k===2){eyes(x,cx,34,100,0,0);circ(x,cx,160,16,'#3a2a10')}
     if(k===3){for(const s of [-1,1]){x.fillStyle='#e8243c';x.beginPath();const hx=cx+s*34,hy=104;x.moveTo(hx,hy+16);x.bezierCurveTo(hx-26,hy-4,hx-12,hy-24,hx,hy-8);x.bezierCurveTo(hx+12,hy-24,hx+26,hy-4,hx,hy+16);x.fill()}smileF(x,cx,128,44)}}),'#ffcc22',1],
   ['두리번거리는 얼굴',face((x,cx,t)=>{eyes(x,cx,34,104,Math.sin(t*1.3)*10,0);const o=Math.sin(t*1.3)>.8;if(o)smileF(x,cx,128,44);else{x.strokeStyle='#3a2a10';x.lineWidth=7;x.beginPath();x.moveTo(cx-24,158);x.lineTo(cx+24,158);x.stroke()}}),'#ffcc22',1],
   ['웃는 얼굴 겨울판',(x,t)=>{face((x,cx,t)=>{eyes(x,cx,34,92,0,0);x.strokeStyle='#3a2a10';x.lineWidth=7;x.beginPath();x.arc(cx,112,34,.15*PI,.85*PI);x.stroke();x.fillStyle='#ef6f8a';x.beginPath();x.ellipse(cx,146,12,15,0,0,PI);x.fill()})(x,t);
     x.fillStyle='#c8202f';x.fillRect(0,176,W,80);x.fillStyle='#fff';for(let u=0;u<W;u+=32){x.beginPath();x.moveTo(u,196);x.lineTo(u+16,184);x.lineTo(u+32,196);x.lineTo(u+16,208);x.fill()}x.fillStyle='#1f7a3a';x.fillRect(0,222,W,10);flakes(x,t,60,'#fff',22)},'#ffcc22',1],
   ['웃는 얼굴 새해판',face((x,cx,t)=>{x.fillStyle='#1b1b1b';x.font='900 34px '+KF;x.textAlign='center';x.textBaseline='middle';x.fillStyle='#d4af37';x.fillRect(cx-70,90,140,8);x.fillStyle='#222';x.fillRect(cx-66,82,50,36);x.fillRect(cx+16,82,50,36);
     x.fillStyle='#d4af37';x.fillText('2027',cx,62);smileF(x,cx,128,44);const k=(Math.sin(t*3)+1)/2;x.strokeStyle='#e8243c';x.lineWidth=8;x.beginPath();x.moveTo(cx+30,170);x.lineTo(cx+30+50*k+10,190);x.stroke();x.fillStyle='#ffd23f';for(let i=0;i<12;i++)circ(x,(cx+i*29+t*20)%W,(i*41+t*30)%H,3,['#ff4d6d','#4dd2ff','#7dff6b'][i%3])}),'#ffcc22',1],
   ['농구공',x=>{fill(x,'#e8761e');x.strokeStyle='#2a1a10';x.lineWidth=5;x.beginPath();x.moveTo(0,H/2);x.lineTo(W,H/2);for(const u of [0,W/4,W/2,3*W/4,W]){x.moveTo(u,0);x.lineTo(u,H)}x.stroke();sine(x,'#2a1a10',5,H/2,70,PI/2);for(let i=0;i<900;i++)circ(x,(i*73.1)%W,(i*29.7)%H,1,'#c95f12')},'#e8761e'],
   ['야구공',x=>{fill(x,'#f6f3ea');sine(x,'#b8b2a4',3,H/2,72,0);for(let u=0;u<W;u+=9){const y=H/2+Math.sin(u/W*4*PI)*72,dy=Math.cos(u/W*4*PI)*72*4*PI/W;const n=Math.hypot(1,dy);for(const s of [-1,1]){x.strokeStyle='#d0202a';x.lineWidth=2.5;x.beginPath();x.moveTo(u-s*dy/n*4,y+s/n*4);x.lineTo(u+3-s*dy/n*11,y+s/n*11);x.stroke()}}},'#f6f3ea'],
   ['지구',x=>{fill(x,'#1f5fae');blobs(x,'#3f8f45',5,9,26);blobs(x,'#c9b77a',9,3,14);x.fillStyle='#f4f8fb';x.fillRect(0,0,W,18);x.fillRect(0,H-16,W,16);x.globalAlpha=.55;blobs(x,'#ffffff',21,14,12);x.globalAlpha=1},'#2f78c8'],
   ['보름달',x=>{fill(x,'#c9c6bd');let s=3;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<70;i++){const cx=r()*W,cy=20+r()*(H-40),k=3+r()*14;circ(x,cx,cy,k,'#a9a59c');circ(x,cx-k*.2,cy-k*.2,k*.75,'#b9b5ab')}x.globalAlpha=.5;blobs(x,'#8f8b83',13,5,22);x.globalAlpha=1},'#d8d4c8'],
   ['불꽃놀이',(x,t)=>{fill(x,'#070b24');fw(x,t,['#ff4d6d','#ffd23f','#4dd2ff','#7dff6b','#d77dff'])},'#ff7aa0',1],
   ['핼러윈 호박 등불',x=>{fill(x,'#f07c12');for(let u=0;u<W;u+=W/16){const g=x.createLinearGradient(u,0,u+W/16,0);g.addColorStop(0,'#c85a08');g.addColorStop(.5,'#ff9a2e');g.addColorStop(1,'#c85a08');x.fillStyle=g;x.fillRect(u,0,W/16+1,H)}
     for(const cx of [W/2,0,W]){x.fillStyle='#ffe27a';for(const s of [-1,1]){x.beginPath();x.moveTo(cx+s*40,86);x.lineTo(cx+s*12,122);x.lineTo(cx+s*66,122);x.fill()}x.beginPath();x.moveTo(cx,128);x.lineTo(cx-12,148);x.lineTo(cx+12,148);x.fill();
     x.beginPath();x.moveTo(cx-70,160);for(let k=0;k<=7;k++)x.lineTo(cx-70+k*20,k%2?186:166);x.lineTo(cx+70,196);x.quadraticCurveTo(cx,224,cx-70,196);x.fill()}x.fillStyle='#3c6b22';x.fillRect(0,0,W,12)},'#ff9a2e'],
   ['박쥐 떼',(x,t)=>{fill(x,'#2a1640');circ(x,W/2+60,80,34,'#fff2b0');for(let i=0;i<16;i++){const bx=((i*71)+t*40*(1+i%3*.3))%W,by=60+((i*43)%130)+Math.sin(t*3+i)*8,f=Math.sin(t*12+i)*8;x.fillStyle='#0c0612';x.beginPath();x.moveTo(bx,by);x.quadraticCurveTo(bx-12,by-10-f,bx-24,by-2);x.quadraticCurveTo(bx-12,by+2,bx,by+6);x.quadraticCurveTo(bx+12,by+2,bx+24,by-2);x.quadraticCurveTo(bx+12,by-10-f,bx,by);x.fill()}},'#7a3cc0',1],
   ['스노글로브',(x,t)=>{const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#2a4f8f');g.addColorStop(1,'#9cc6ee');x.fillStyle=g;x.fillRect(0,0,W,H);x.fillStyle='#f4f8ff';x.fillRect(0,182,W,74);
     for(let i=0;i<10;i++){const hx=i*W/10+14,hw=26+i%3*8,hh=24+i%2*12;x.fillStyle=['#c84a3a','#e8c07a','#6a8fc4','#9b5a3a'][i%4];x.fillRect(hx,182-hh,hw,hh);x.fillStyle='#fff';x.beginPath();x.moveTo(hx-4,182-hh);x.lineTo(hx+hw/2,182-hh-16);x.lineTo(hx+hw+4,182-hh);x.fill();x.fillStyle='#ffe08a';x.fillRect(hx+6,182-hh+8,7,7)}
     for(let i=0;i<8;i++){const tx=i*W/8+50;x.fillStyle='#1f6b3a';x.beginPath();x.moveTo(tx,130);x.lineTo(tx-14,184);x.lineTo(tx+14,184);x.fill()}flakes(x,t,110,'#fff',14)},'#cfe4ff',1],
   ['크리스마스 장식 공',x=>{fill(x,'#b5121b');for(const y of [64,192]){x.fillStyle='#d4af37';x.fillRect(0,y-12,W,24);x.fillStyle='#f6e7a8';for(let u=0;u<W;u+=24)circ(x,u+12,y,5,'#f6e7a8')}x.fillStyle='#f6e7a8';for(let u=0;u<W;u+=64){x.save();x.translate(u+32,128);x.rotate(PI/4);x.fillRect(-12,-12,24,24);x.restore()}x.fillStyle='#d4af37';x.fillRect(0,0,W,10)},'#e0303a'],
   ['새해 카운트다운',(x,t)=>{fill(x,'#0a0f2e');const n=10-Math.floor(t)%11;if(Math.floor(t)%11<10){x.fillStyle='#fff';x.font='900 150px '+KF;x.textAlign='center';x.textBaseline='middle';for(const cx of [W/2,0,W])x.fillText(String(n-0),cx,H/2+8)}else{fw(x,t*3,['#ffd23f','#ff4d6d','#4dd2ff']);x.fillStyle='#ffd23f';x.font='900 46px '+KF;x.textAlign='center';x.textBaseline='middle';for(const cx of [W/2,0,W])x.fillText('새해 복 많이!',cx,H/2)}},'#ffd23f',1],
   ['다각형 무늬',(x,t)=>{fill(x,'#0b1a3a');const n=16,m=8;for(let i=0;i<n;i++)for(let j=0;j<m;j++)for(const up of [0,1]){const u0=i*W/n+(j%2)*W/n/2,v0=j*H/m;const k=(Math.sin(t*2+i*1.7+j*2.3+up)+1)/2;x.fillStyle=`hsl(${190+((i+j)*13)%80},80%,${25+k*45}%)`;x.beginPath();if(up){x.moveTo(u0,v0+H/m);x.lineTo(u0+W/n/2,v0);x.lineTo(u0+W/n,v0+H/m)}else{x.moveTo(u0+W/n/2,v0);x.lineTo(u0+W/n,v0+H/m);x.lineTo(u0+W*1.5/n,v0)}x.fill()}},'#3fb6e0',1],
   ['축구공',x=>{fill(x,'#f8f8f6');for(let j=0;j<4;j++)for(let i=0;i<8;i++){const cx=i*W/8+(j%2)*W/16,cy=32+j*64;x.fillStyle='#1b1b1b';x.beginPath();for(let k=0;k<5;k++){const a=k/5*2*PI-PI/2;x.lineTo(cx+Math.cos(a)*17,cy+Math.sin(a)*17)}x.fill();x.strokeStyle='#888';x.lineWidth=2;for(let k=0;k<5;k++){const a=k/5*2*PI-PI/2;x.beginPath();x.moveTo(cx+Math.cos(a)*17,cy+Math.sin(a)*17);x.lineTo(cx+Math.cos(a)*30,cy+Math.sin(a)*30);x.stroke()}}},'#f8f8f6'],
   ['테니스공',x=>{fill(x,'#d6ee3a');for(let i=0;i<1500;i++)circ(x,(i*53.3)%W,(i*17.9)%H,1.2,'#c2dc2a');sine(x,'#ffffff',9,H/2,72,0)},'#d6ee3a'],
   ['목성',x=>{stripes(x,['#e9d2b4','#c7744a','#f0e0c8','#b85a3a','#e8c9a0','#9e4b32','#f1dcc0','#c98258','#e9d2b4']);x.fillStyle='#a8402a';x.beginPath();x.ellipse(W/2+40,170,34,16,0,0,7);x.fill()},'#d9a77c'],
   ['토성',x=>{stripes(x,['#e8d9b0','#d8c08a','#ecdcae','#cfb27a','#e4d2a0','#d6bd86']);x.fillStyle='#5a4a32';x.fillRect(0,H/2-3,W,6);x.globalAlpha=.85;x.fillStyle='#f2e6c4';x.fillRect(0,H/2-20,W,12);x.fillRect(0,H/2+8,W,12);x.globalAlpha=1},'#e4d2a0'],
   ['화성',x=>{fill(x,'#c1440e');blobs(x,'#8f2f0a',7,10,20);blobs(x,'#e0703a',11,8,14);x.fillStyle='#fbf3ee';x.fillRect(0,0,W,22);x.fillRect(0,H-18,W,18)},'#c1440e'],
   ['태양',(x,t)=>{const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#ffb300');g.addColorStop(.5,'#ffe35a');g.addColorStop(1,'#ff8a00');x.fillStyle=g;x.fillRect(0,0,W,H);for(let i=0;i<60;i++){const k=(Math.sin(t*2+i)+1)/2;x.globalAlpha=.25+k*.35;circ(x,(i*83.7)%W,(i*31.1)%H,8+k*10,i%2?'#ff6a00':'#fff3a0')}x.globalAlpha=1},'#ffc400',1],
   ['하트',(x,t)=>{fill(x,'#ffd6e0');const k=1+Math.max(0,Math.sin(t*6))*.12;for(const cx of [W/2,0,W]){x.save();x.translate(cx,120);x.scale(k*2.2,k*2.2);x.fillStyle='#e8243c';x.beginPath();x.moveTo(0,26);x.bezierCurveTo(-40,-2,-22,-34,0,-12);x.bezierCurveTo(22,-34,40,-2,0,26);x.fill();x.restore()}},'#ff6a8a',1],
   ['날씨 시계',(x,t,X)=>{const h=X&&X.localHour?X.localHour():new Date().getHours()+new Date().getMinutes()/60,day=h>=6.5&&h<18.5;const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,day?'#2f7fe0':'#0b1a4a');g.addColorStop(1,day?'#8cc8ff':'#2a3d7a');x.fillStyle=g;x.fillRect(0,0,W,H);
     x.globalAlpha=.6;blobs(x,'#ffffff',4,6,14);x.globalAlpha=1;const hh=Math.floor(h)%24,mm=Math.floor((h-Math.floor(h))*60);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';
     for(const cx of [W/2,0,W]){x.font='900 30px '+KF;x.fillText(day?'☀':'☾',cx,62);x.font='900 64px '+KF;x.fillText(String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0'),cx,120);x.font='700 22px '+KF;x.fillText('석촌호수',cx,172)}},'#5aa8ff',1],
   ['수박',x=>{fill(x,'#2f8a3a');for(let u=0;u<W;u+=W/14){x.strokeStyle='#14501e';x.lineWidth=10;x.beginPath();for(let v=0;v<=H;v+=8){const xx=u+Math.sin(v/18)*6;v?x.lineTo(xx,v):x.moveTo(xx,v)}x.stroke()}},'#2f8a3a'],
   ['오렌지 단면',x=>{fill(x,'#ff9f1c');for(const cx of [W/2,0,W]){circ(x,cx,H/2,92,'#fff3d6');circ(x,cx,H/2,84,'#ff8c00');x.strokeStyle='#fff3d6';x.lineWidth=4;for(let k=0;k<10;k++){const a=k/10*2*PI;x.beginPath();x.moveTo(cx,H/2);x.lineTo(cx+Math.cos(a)*84,H/2+Math.sin(a)*84);x.stroke()}circ(x,cx,H/2,9,'#fff3d6')}},'#ff9f1c'],
   ['해바라기',x=>{fill(x,'#3c7a2a');for(const cx of [W/2,0,W]){for(let k=0;k<20;k++){const a=k/20*2*PI;x.fillStyle=k%2?'#ffd000':'#ffb800';x.beginPath();x.ellipse(cx+Math.cos(a)*70,H/2+Math.sin(a)*70,30,12,a,0,7);x.fill()}circ(x,cx,H/2,52,'#5a3410');for(let i=0;i<80;i++){const a=i*2.4,r=Math.sqrt(i)*5.5;circ(x,cx+Math.cos(a)*r,H/2+Math.sin(a)*r,2.4,'#3a200a')}}},'#ffd000'],
   ['지구본 지도',x=>{fill(x,'#5fb0e8');blobs(x,'#a8d86a',5,9,26);x.strokeStyle='#ffffffaa';x.lineWidth=1.5;for(let u=0;u<=W;u+=W/12){x.beginPath();x.moveTo(u,0);x.lineTo(u,H);x.stroke()}for(let v=H/6;v<H;v+=H/6){x.beginPath();x.moveTo(0,v);x.lineTo(W,v);x.stroke()}x.strokeStyle='#e84a3a';x.lineWidth=2.5;x.beginPath();x.moveTo(0,H/2);x.lineTo(W,H/2);x.stroke()},'#6cc0f0'],
   ['무지개 소용돌이',(x,t)=>{const cs=['#ff3b3b','#ff9a2e','#ffe02e','#3bd16f','#2ea8ff','#3b4bff','#a03bff'];for(let u=0;u<W;u+=4)for(let v=0;v<H;v+=16){x.fillStyle=cs[Math.floor((u/W*14+v/H*7+t*3)%7+7)%7];x.fillRect(u,v,4,16)}},'#ff9a2e',1],
  ];
  return L})();
/* 잔디·꽃밭 바닥 그림(위에서 본 원, 512×512) */
const sphLawn=(X)=>{const [c,x]=X.cnv(512,512),PI=Math.PI;x.fillStyle='#4a7230';x.fillRect(0,0,512,512);let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<2500;i++){x.fillStyle=r()<.5?'#557f37':'#3f6629';x.fillRect(r()*512,r()*512,3,3)}
  x.strokeStyle='#d9d2c4';x.lineWidth=30;x.beginPath();x.arc(256,256,212,.95*PI,1.75*PI);x.stroke();x.beginPath();x.moveTo(256-212*Math.cos(.05*PI),256+212*Math.sin(.05*PI));x.quadraticCurveTo(140,420,40,500);x.stroke();
  const cs=['#e8453c','#f7c531','#f08bb5','#ffffff','#9a6be0','#f39a2b','#e8243c'];for(const [a0,a1] of [[.1,.8],[1.82,1.96]])for(let i=0;i<900;i++){const a=(a0+r()*(a1-a0))*PI,rr=200+r()*48;x.fillStyle=r()<.4?'#2f5a22':cs[i%7];x.beginPath();x.arc(256+Math.cos(a)*rr,256+Math.sin(a)*rr,2+r()*2.5,0,7);x.fill()}
  x.fillStyle='#a9a39a';x.beginPath();x.arc(256,256,64,0,7);x.fill();x.fillStyle='#bcb6ac';x.beginPath();x.arc(256,256,56,0,7);x.fill();
  const t=new X.THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
let SPHX=null;
const sphere=X=>{const THREE=X.THREE,S=sphSpot(X);if(!S){window.__sphere={none:1};return}const {x,z}=S,G=new THREE.Group();G.position.set(x,0,z);X.scene.add(G);
  const dx=SPHC[0]-x,dz=SPHC[1]-z,ry=Math.atan2(-dz,dx);   // 공 앞(u=.5)이 교차로를 본다
  const Lm=(c,e,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c,emissive:e||0},o||{}));
  // 바닥(잔디·꽃밭·곡선 길) 원
  const lawn=new THREE.Mesh(new THREE.CircleGeometry(SPHG,48).rotateX(-Math.PI/2),Lm(0xd8d8d8,0,{map:sphLawn(X),polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));lawn.position.y=.06;lawn.rotation.y=ry;lawn.renderOrder=2;G.add(lawn);
  // 바위 받침
  const rockG=new THREE.DodecahedronGeometry(2.6,1);rockG.scale(1.25,.62,1.25);const rock=new THREE.Mesh(rockG,Lm(0x6e6a64,0x0c0b0a,{flatShading:true}));rock.position.y=.9;G.add(rock);
  for(const [a,k] of [[.4,1],[2.3,.8],[4.1,.9]]){const r2=new THREE.Mesh(new THREE.DodecahedronGeometry(1.1*k,0),rock.material);r2.position.set(Math.cos(a)*2.9,.45*k,Math.sin(a)*2.9);r2.rotation.set(a,a*2,0);G.add(r2)}
  // 공(LED 화면)
  const [cvs,ctx]=X.cnv(SPW,SPHH),tex=new THREE.CanvasTexture(cvs);tex.anisotropy=X.aniso;const ball=new THREE.Mesh(new THREE.SphereGeometry(SPHR,48,32),new THREE.MeshBasicMaterial({map:tex}));ball.position.y=1.5+SPHR;ball.rotation.y=ry;G.add(ball);
  // 낮은 둥근 유리 울타리 + 위 난간
  const fence=new THREE.Mesh(new THREE.CylinderGeometry(8.5,8.5,1.1,64,1,true),new THREE.MeshLambertMaterial({color:0xcfeaff,emissive:0x0a1418,transparent:true,opacity:.28,side:THREE.DoubleSide,depthWrite:false}));fence.position.y=.55;G.add(fence);
  const rail=new THREE.Mesh(new THREE.TorusGeometry(8.5,.05,6,96).rotateX(Math.PI/2),Lm(0xb8c2c8,0x101214));rail.position.y=1.1;G.add(rail);
  // 돌 벤치 2, 키오스크 2
  const benchM=Lm(0x75777d,0x0c0c0e),kioM=Lm(0x1d1f24,0x040405),scrM=new THREE.MeshBasicMaterial({color:0x5ab0e0});
  for(const [a,rr] of [[ry+2.2,11.5],[ry-2.4,11.5]]){const bx=Math.cos(a)*rr,bz=-Math.sin(a)*rr,b=new THREE.Mesh(new THREE.BoxGeometry(2.4,.45,.7),benchM);b.position.set(bx,.23,bz);b.rotation.y=a+Math.PI/2;G.add(b);CX.solids.push([+(x+bx).toFixed(2),+(z+bz).toFixed(2),.6])}
  for(const a of [ry+.7,ry-.75]){const kx=Math.cos(a)*10.2,kz=-Math.sin(a)*10.2,k=new THREE.Mesh(new THREE.BoxGeometry(.7,1.7,.5),kioM);k.position.set(kx,.85,kz);k.rotation.y=a+Math.PI/2;G.add(k);
    const sc=new THREE.Mesh(new THREE.PlaneGeometry(.5,.7),scrM);sc.position.set(kx+Math.cos(a)*.26,1.15,kz-Math.sin(a)*.26);sc.rotation.y=a+Math.PI/2;sc.rotation.y=Math.atan2(Math.cos(a),-Math.sin(a));G.add(sc);CX.solids.push([+(x+kx).toFixed(2),+(z+kz).toFixed(2),.45])}
  CX.solids.push([+x.toFixed(2),+z.toFixed(2),8.6]);   // 유리 울타리 안으로는 못 들어감
  // 둘레 큰 나무(사진의 메타세쿼이아·느티나무 느낌)
  const TR=[],CR=[];for(let i=0;i<12;i++){const a=i/12*2*Math.PI+.13,rr=SPHG+1.5+(i%3)*1.2,tx=x+Math.cos(a)*rr,tz=z+Math.sin(a)*rr;if(X.roadD(tx,tz)>-2.5||X.inBuilding(tx,tz,1)||(SHORE&&SHORE.wet([tx,tz])))continue;
    const g1=new THREE.CylinderGeometry(.25,.4,5,7);g1.translate(tx,2.5,tz);TR.push(g1);const g2=i%2?new THREE.ConeGeometry(2.6,8,8):new THREE.IcosahedronGeometry(3.4,1);g2.translate(tx,i%2?8:6.6,tz);CR.push(g2);CX.solids.push([+tx.toFixed(2),+tz.toFixed(2),.4])}
  if(TR.length){X.scene.add(new THREE.Mesh(merge(THREE,TR),Lm(0x5a4330,0x0a0806)));X.scene.add(new THREE.Mesh(merge(THREE,CR),Lm(0x3f7a35,0x081008,{flatShading:true})))}
  // 밤 바닥 빛(화면 색)
  const [gc,gx]=X.cnv(128,128),gr=gx.createRadialGradient(64,64,6,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.45,'rgba(255,255,255,.45)');gr.addColorStop(1,'rgba(255,255,255,0)');gx.fillStyle=gr;gx.fillRect(0,0,128,128);
  const glowM=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(gc),transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,color:0xffffff});
  const glow=new THREE.Mesh(new THREE.PlaneGeometry(SPHG*2.2,SPHG*2.2).rotateX(-Math.PI/2),glowM);glow.position.y=.12;glow.renderOrder=4;G.add(glow);
  SPHX={X,ball,tex,ctx,glow,glowM,i:-1,t0:0,last:0,x,z,night:0};sphDraw(0,true);
  window.__sphere={x:+x.toFixed(1),z:+z.toFixed(1),get i(){return SPHX.i},get name(){return sphScreens[SPHX.i][0]},get night(){return SPHX.night},n:sphScreens.length,list:sphScreens,show:k=>{SPHX.pin=k;sphDraw(performance.now()/1000,true);sphNight(SPHX)}}};   // show: 시험용(그 화면에 고정, null이면 다시 돌아감)
const sphDraw=(now,force)=>{const s=SPHX,L=sphScreens,k=s.pin!=null?s.pin:Math.floor(now/8)%L.length;let ch=false;if(k!==s.i){s.i=k;s.t0=now;ch=true;s.glowM.color.set(L[k][2])}
  if(ch||force||(L[k][3]&&now-s.last>.12)){s.last=now;s.ctx.save();L[k][1](s.ctx,now-s.t0,s.X);s.ctx.restore();s.tex.needsUpdate=true}};
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);const s=SPHX;if(!s)return;const c=s.X.camera;if(c&&Math.hypot(c.position.x-s.x,c.position.z-s.z)>400)return;const now=performance.now()/1000;sphDraw(now);
  if(now-(s.nt||0)>1){s.nt=now;sphNight(s)}})(CX.tick);
const sphNight=s=>{let el=10;try{const h=s.X.localHour(),u=s.X.sunAt(h);el=u&&u.el!=null?u.el:(h<6.5||h>18.5?-10:10)}catch(e){}s.night=Math.max(0,Math.min(1,(4-el)/10));s.glowM.opacity=s.night*.75;s.glow.visible=s.night>.02};
CX.init=(prev=>X=>{prev(X);try{sphere(X)}catch(e){console.warn('sphere',e)}})(CX.init);
/* 더 스피어 건너편 식당 줄 1층(2026-12-09 잠실8, 시안 jamsil_sphere_block.html 4): 맨 위 SBLK가 지도에 넣은 식당 7동의 길 쪽 벽에 가게 간판(이름은 지어낸 것) + 줄무늬 차양 */
const SB_NAMES=[['석촌 고깃집','#c0392b'],['호수 해장국','#2e7d32'],['레이크 카페','#1565c0'],['한그릇 덮밥','#6a1b9a'],['바삭 치킨','#e65100'],['연탄 삼겹살','#00838f'],['호수 분식','#ad1457']];
const sblock=X=>{const THREE=X.THREE,F=SBLK.filter(b=>!b.back);if(!F.length)return;const FT='"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif';
  for(const b of F){const [nm,col]=SB_NAMES[b.i%SB_NAMES.length],ry=Math.atan2(b.nx,b.nz),[fx,fz]=b.front,W=b.w-.6;
    const [c,x]=X.cnv(512,64);x.fillStyle=col;x.fillRect(0,0,512,64);x.fillStyle='rgba(255,255,255,.25)';x.fillRect(0,56,512,4);x.fillStyle='#fff';x.font='900 40px '+FT;x.textAlign='center';x.textBaseline='middle';x.fillText(nm,256,33,480);
    const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;const bx=new THREE.Mesh(new THREE.BoxGeometry(W,1.3,1.2),new THREE.MeshLambertMaterial({color:col}));bx.position.set(fx+b.nx*.6,3.6,fz+b.nz*.6);bx.rotation.y=ry;X.scene.add(bx);   // 상자 간판: 엔진이 붙인 1층 간판 띠·차양을 덮는다(재질 배열은 엔진 묶기에서 빠져 앞면 그림은 따로)
    const s=new THREE.Mesh(new THREE.PlaneGeometry(W,1.3),new THREE.MeshBasicMaterial({map:t}));s.position.set(fx+b.nx*1.22,3.6,fz+b.nz*1.22);s.rotation.y=ry;X.scene.add(s);
    const [c2,x2]=X.cnv(64,8);for(let k=0;k<8;k++){x2.fillStyle=k%2?'#f4f1ea':col;x2.fillRect(k*8,0,8,8)}const t2=new THREE.CanvasTexture(c2);t2.wrapS=THREE.RepeatWrapping;t2.repeat.set(Math.round(W/2.4),1);
    const a=new THREE.Mesh(new THREE.BoxGeometry(W-.2,.08,2),new THREE.MeshLambertMaterial({map:t2,emissive:0x222222}));a.position.set(fx+b.nx*1,2.66,fz+b.nz*1);a.rotation.order='YXZ';a.rotation.y=ry;a.rotation.x=.32;X.scene.add(a)}
  window.__sblock.signs=F.length};
CX.init=(prev=>X=>{prev(X);try{sblock(X)}catch(e){console.warn('sblock',e)}})(CX.init);
// 식당 벽: 시안 베이지 3색(엔진 windowMat, 그림 없는 단색 재질은 먼 건물 처리에서 하얗게 뜸). 화면이 밝게 나와 시안 색보다 어둡게 줌
let SBM=null;
CX.wallMat=(prev=>(b,h,X)=>{if(b.pts&&SBLK.length){const [x,z]=cenOf(b.pts),s=SBLK.find(o=>{if(o.back)return false;const c=cenOf(o.P);return Math.hypot(c[0]-x,c[1]-z)<1.5});
  if(s){if(!SBM)SBM=['#a8977c','#b3a386','#9c8a70'].map((c,i)=>X.windowMat(c,X.WARM,.35,31+i));return SBM[s.i%3]}}   // CX.tiledMats에는 넣지 않는다(먼 건물 단색 처리와 섞여 하얗게 뜸)
  return prev(b,h,X)})(CX.wallMat);
// 팰리스 쌍둥이 벽: 크림색 + 층 띠 창
let PALM=null;
CX.wallMat=(prev=>(b,h,X)=>{if(b.pts&&Math.abs(h-LM7.hotel[2])<.6&&isAt(b,LM7.hotel,25)){const M=krMats(X);return M.hotel}   // 호텔 레이크: 흰 타일 + 파란 창(실제 사진, 아파트 동 번호도 안 붙음)
  if(b.pts&&h>140&&LM7.palace.some(q=>isAt(b,q,25))){if(!PALM){const THREE=X.THREE,[a,x]=X.cnv(256,384),[c,y]=X.cnv(256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);let sd=11;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
    x.fillStyle='#efe7d6';x.fillRect(0,0,256,384);for(let f=0;f<12;f++){const y0=f*32;x.fillStyle='#8aa0b6';x.fillRect(0,y0+8,256,18);x.fillStyle='#e2d8c4';for(let k=0;k<=8;k++)x.fillRect(k*32,y0+8,3,18);for(let k=0;k<8;k++)if(r()<.5){y.fillStyle='#ffe0a0';y.globalAlpha=.5+r()*.4;y.fillRect(k*32+4,y0+9,26,16);y.globalAlpha=1}}
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(c);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}PALM=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2});PALM.emissiveIntensity=(KM&&KM.off[0].emissiveIntensity)||.12;CX.tiledMats=(CX.tiledMats||[]).concat([PALM])}
  return PALM}return prev(b,h,X)})(CX.wallMat);
const B=()=>({p:[],n:[],u:[]});
/* 낮은 산책로(2026-12-05 사용자 선택, 시안 docs/mockups/jamsil_lowwalk.html ①): 호숫가 산책로를 위쪽 길보다 DROP(city.js style.lakeDrop, m)만큼 낮춘다.
   - 엔진 땅은 평평한 한 장이라, 산책로 바깥 끝을 이은 고리(E)를 CX.groundHoles로 넘겨 그 안을 도려내고, 그 안에 낮은 벽돌 길·옹벽·물(style.waterY)을 그린다
   - 걷는 높이는 CX.groundY(x,z): 구덩이 안은 -DROP, 계단 위는 비탈, 섬과 바깥은 0. 엔진이 0.45m 넘는 높이 차를 벽처럼 막으므로 계단으로만 오르내린다(차는 원래 차도 밖으로 못 나온다)
   - 계단은 OSM 계단(map.js walk 종류 1) 가까운 물가에, 옹벽에 붙여 벽과 나란히 내려간다(단 높이 0.2m → 3m면 15단). 위쪽에는 평평한 참(1.4m)이 있어 그리로 드나든다
   lakeDrop이 0이면 예전처럼 평평하다 */
const FMAX=30;   // 숲이 옹벽에서 뻗는 최대 거리(m). 2026-12-09 잠실7: 70으로 늘렸다가 사용자 요청("숲을 늘리지 말고 영역 자체를 줄이기")으로 30 그대로
const WMAX=14;   // 낮은 산책로 최대 너비(m). 2026-12-09 사용자 선택 시안 jamsil_lakeforest.html ④: 7→14로 넓혀 위쪽 빈 땅을 줄이고 남은 곳은 숲(forest)
const DROP=Math.max(0,+((window.CITY||{}).style||{}).lakeDrop||0),WDROP=.35,RISE=.2,RUN=.3,LAND=1.4,SWID=1.5,STW=[12,10,8],SD=5.4,SK=6,SCW=1.6,PN=10,PD=12,PU=7,PW=[70,60,50,40,30],PR=[35,30,25,20,15];
/* 모서리 계단광장(2026-12-08 사용자 선택, 시안 docs/mockups/jamsil_corner_plaza.html 위치 1·모양 3 → 크기 jamsil_corner_plaza_big.html 3 "아주 크게"):
   호수 바깥 끝 모서리 4곳(서호 서쪽 끝 2, 동호 동쪽 끝 2). 물가 곡선을 따라 휜 폭 PW(70m부터) 계단(PN단, 깊이 PD) + 그 뒤 돌바닥 광장(깊이 PU)
   + 물 위 반원 나무 데크 두 층(아래층 반지름 PR 중 물에 들어가는 것, 위층 반지름 20m·0.3m씩 두 단 높음, 가운데 둥근 화단·벚나무).
   데크가 작게만 들어가는 모서리는 60m 안에서 큰 데크가 들어가는 물가로 옮긴다 */
const CORNERS=[[300,-385],[328,-272],[-484,112],[-462,258]];
if(DROP&&window.CITY&&window.CITY.style)window.CITY.style.waterY=-(DROP+WDROP);
const inR=(p,r)=>{let c=false;for(let i=0,j=r.length-1;i<r.length;j=i++){const a=r[i],b=r[j];if((a[1]>p[1])!=(b[1]>p[1])&&p[0]<a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1]))c=!c}return c};
let SHORE=null;
// 광장 데크 층 높이: 아래층 Y0+.07, 위층(반지름 r2) +.37, 맨 위(물 쪽으로 1.2m 들인 반원) +.67. 데크 밖이면 null
const deckY=(t,x,z)=>{const D=t.deck;if(!D)return null;const dx=x-D.x,dz=z-D.z,dot=dx*D.nx+dz*D.nz;if(dot>.3)return null;const d=Math.hypot(dx,dz);if(d>D.R)return null;
  if(dot<-1.2&&Math.hypot(dx+D.nx*1.2,dz+D.nz*1.2)<D.r2-1.2)return -DROP+.67;if(dot<0&&d<D.r2)return -DROP+.37;return -DROP+.07};
// 물가 표본(2m마다)과 산책로 너비, 구덩이 고리, 계단 자리. 땅을 그리기 전(CX.groundHoles)과 뒤(lake)에 같이 쓰므로 한 번만 계산한다
const shore=X=>{if(SHORE)return SHORE;const MAP=window.CITY_MAP||{},WS=MAP.water||[];
  const ring=r=>{const o=[];for(let i=0;i<r.length;i+=2)o.push([r[i]/10,r[i+1]/10]);return o},OUT=WS.map(w=>ring(w[0])),HOLES=[].concat(...WS.map(w=>w.slice(1).map(ring)));   // 호수 조각마다(송파대로가 동호·서호를 나눔)
  const wet=p=>OUT.some(r=>inR(p,r))&&!HOLES.some(h=>inR(p,h));
  /* 송파대로 밑 굴다리(2026-12-07 사용자 선택, 시안 docs/mockups/jamsil_underpass.html ①): 서호·동호를 잇는 물길(tools/jamsil/join_lake.py, 띠 폭 45m 가운데 물 25m) 위로
     차도가 지나는 구간(T0~T1)은 고가 상판이 덮고, 그 밑 낮은 산책로로 걸어서 지난다. 띠 좌표: t = 띠 방향, d = 가로(법선) */
  const BD={tx:-.8196,tz:.573,nx:.573,nz:.8196,d0:-87.2,d1:-41.9,n0:-36,n1:68};
  const tdOf=(x,z)=>[x*BD.tx+z*BD.tz,x*BD.nx+z*BD.nz],xzOf=(t,d)=>[t*BD.tx+d*BD.nx,t*BD.tz+d*BD.nz];
  let T0=1e9,T1=-1e9;if(DROP)for(let t=BD.n0;t<=BD.n1;t+=.5)for(const d of [BD.d0+3,(BD.d0+BD.d1)/2,BD.d1-3]){const [x,z]=xzOf(t,d);if(X.roadD(x,z)>-4){T0=Math.min(T0,t);T1=Math.max(T1,t)}}
  const deck=T1>T0?{T0,T1,BD,tdOf,xzOf}:null,inDeck=(x,z,m)=>{if(!deck)return false;const [t,d]=tdOf(x,z);m=m||0;return t>=T0-m&&t<=T1+m&&d>=BD.d0-m&&d<=BD.d1+m};
  const free=(x,z)=>(inDeck(x,z)||X.roadD(x,z)<(DROP?-3.5:-1))&&!X.inBuilding(x,z,.6)&&!wet([x,z]);   // 굴다리 밑은 위에 차도가 있어도 산책로를 낸다   // 낮출 때는 차도 옆에 보도 3.5m를 남긴다(바로 옆이 3m 낭떠러지가 되지 않게)
  const rings=[];
  for(const R of OUT){
    const S=[];for(let i=0;i<R.length;i++){const a=R[i],b=R[(i+1)%R.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(1,Math.round(L/2));for(let j=0;j<k;j++)S.push([a[0]+(b[0]-a[0])*j/k,a[1]+(b[1]-a[1])*j/k])}
    const NS=S.length,pts=S.map((p,i)=>{const a=S[(i-1+NS)%NS],b=S[(i+1)%NS];let tx=b[0]-a[0],tz=b[1]-a[1];const l=Math.hypot(tx,tz)||1;tx/=l;tz/=l;let nx=tz,nz=-tx;if(wet([p[0]+nx*1.5,p[1]+nz*1.5])){nx=-nx;nz=-nz}
      const seam=![.6,1.5,3].some(d=>wet([p[0]+nx*d,p[1]+nz*d])||wet([p[0]-nx*d,p[1]-nz*d]));   // 양쪽 다 물이 아님 = 너비 없는 이음선
      let w=0;if(!seam)for(let d=1;d<=WMAX;d+=1){if(!free(p[0]+nx*d,p[1]+nz*d))break;w=d}return {x:p[0],z:p[1],nx,nz,tx,tz,w,seam}});
    for(let it=0;it<2;it++)pts.forEach((q,i)=>{const a=pts[(i-1+NS)%NS].w,b=pts[(i+1)%NS].w;q.w2=Math.min(q.w,(a+b+q.w*2)/4)});pts.forEach(q=>{q.w=q.w2;q.we=q.w>=1.5?q.w:0});   // 너비가 갑자기 튀지 않게. we: 산책로가 없으면 0(옹벽이 물가에 바로 선다)
    /* 구덩이 고리: 산책로 바깥 끝 점들을 이은 닫힌 선. 땅 구멍(CX.groundHoles)·옹벽·난간·높이(CX.groundY)가 모두 이 고리를 쓴다.
       꼬인 고리로 땅에 구멍을 내면 그 둘레 바닥이 구덩이를 덮으므로 반드시 꼬임 없는 고리로 만든다:
       ① 물 다각형이 너비 없는 이음선(동호·서호를 잇는 선)을 따라 갔다 오는 구간(seam)은 빼고, 남은 토막마다 고리 하나
       ② 안쪽으로 굽은 물가에서 엇갈린 짧은 꼬임은 잘라 내고 ③ 그래도 남은 꼬임은 만나는 점에서 둘로 갈라 방향이 같은(=진짜 구덩이인) 쪽만 남긴다 */
    const cut=(a,b,c,d)=>{const o=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]);return o(a,b,c)*o(a,b,d)<0&&o(c,d,a)*o(c,d,b)<0};
    const sarea=E=>E.reduce((s,a,i)=>{const b=E[(i+1)%E.length];return s+a[0]*b[1]-b[0]*a[1]},0)/2;
    const runs=[];{const st=pts.findIndex(q=>q.seam);if(st<0)runs.push(pts.map((q,i)=>i));else{let cur=null;for(let k=1;k<=NS;k++){const i=(st+k)%NS;if(pts[i].seam){if(cur&&cur.length>3)runs.push(cur);cur=null}else(cur=cur||[]).push(i)}}}
    const loops=[];
    for(const run of runs){let E=run.map(i=>{const q=pts[i];return [q.x+q.nx*q.we,q.z+q.nz*q.we,i]});
      for(let i=0;i<E.length-3;i++){for(let j=Math.min(E.length-2,i+40);j>i+1;j--)if(cut(E[i],E[i+1],E[j],E[j+1])){E.splice(i+1,j-i);break}}
      const sg=Math.sign(sarea(E)),st=[E];let guard=0;
      while(st.length&&guard++<200){const L=st.pop(),n=L.length;if(n<3)continue;let hit=null;
        for(let i=0;i<n&&!hit;i++)for(let j=i+2;j<n;j++){if(i===0&&j===n-1)continue;const a=L[i],b=L[(i+1)%n],c=L[j],d=L[(j+1)%n];if(!cut(a,b,c,d))continue;
          const den=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0]),t=((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/den;hit=[i,j,[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]]];break}
        if(!hit){const A=sarea(L);let nw=0;for(const e of L){const q=pts[e[2]],c=[q.x-q.nx*1.5,q.z-q.nz*1.5];if(wet(c)&&inR(c,L))nw++}if(Math.sign(A)===sg&&Math.abs(A)>15&&nw>n*.3)loops.push(L);continue}   // 물을 품지 않은 고리(이음선 옆 자투리)는 버린다
        const [i,j,x]=hit;st.push(L.slice(i+1,j+1).concat([x]),L.slice(0,i+1).concat([x],L.slice(j+1)))}}
    rings.push({pts,loops,NS})}
  /* 앉는 나무 스탠드(2026-12-08 사용자 선택, 시안 docs/mockups/jamsil_woodstairs.html ② 23곳 모두): OSM 계단 자리 가까운 물가에서, 산책로 바깥 끝(옹벽)부터 위쪽 땅으로
     폭 W(12→10→8m, 차도·건물·물·굴다리 없는 만큼) × 깊이 SD를 파고 들어가 호수를 보며 내려가는 넓은 단 SK개(앉는 단) + 가운데 걷는 작은 단(폭 SCW, 비탈로 걸음).
     구덩이 고리에 그 사각형만큼 홈을 낸다(옹벽·위 난간·땅 구멍이 저절로 따라감). 뒤쪽 가장자리(위쪽 땅에서 들어오는 곳)는 난간을 비운다(e[3]=1) */
  const stairs=[];
  if(DROP){const allL=[].concat(...rings.map(r=>r.loops)),inAny=(x,z)=>allL.some(L=>inR([x,z],L));
    const near=(mx,mz,bd)=>{let best=null;for(const r of rings)for(let i=0;i<r.NS;i++){const a=r.pts[i],d=Math.hypot(a.x-mx,a.z-mz);if(d<bd&&a.we>=1.5){bd=d;best=[r,i]}}return best};
    const cand=[];
    // ---- 모서리 광장(스탠드보다 먼저) ----
    const nrmOf=(r,j)=>{let x=0,z=0;for(let k=-4;k<=4;k++){const q=r.pts[(j+k+r.NS)%r.NS];x+=q.nx;z+=q.nz}const l=Math.hypot(x,z)||1;return [x/l,z/l]};
    const fitR=(q,nx,nz)=>{const tx=-nz,tz=nx;for(const R of PR){let ok=true;for(let k=0;k<=16&&ok;k++){const th=Math.PI*k/16,ca=Math.cos(th),sa=Math.sin(th);if(sa<.35)continue;for(const f of [.5,.8,1]){if(!wet([q.x+(tx*ca-nx*sa)*R*f,q.z+(tz*ca-nz*sa)*R*f])){ok=false;break}}}if(ok)return R}return 0};
    const dig=(r,i)=>{const P=r.pts,NS=r.NS;
      for(const W of PW){const h=Math.round(W/4);
        for(const L of r.loops){const n=L.length,k0=L.findIndex(e=>e[2]===i&&!e[4]);if(k0<0)continue;
          const within=e=>{if(!e||e[4])return false;let dd=((e[2]-i)%NS+NS)%NS;if(dd>NS/2)dd-=NS;return Math.abs(dd)<=h},at=k=>L[((k%n)+n)%n];
          let kS=k0,kE=k0,g=0;while(within(at(kS-1))&&g++<n)kS--;g=0;while(within(at(kE+1))&&g++<n)kE++;if(kE-kS<6)continue;
          const seg=[];for(let k=kS;k<=kE;k++){const e=at(k),[nx,nz]=nrmOf(r,e[2]);seg.push({x:e[0],z:e[1],nx,nz,i:e[2]})}
          let ok=true;for(const q of seg){for(let d=.6;d<=PD+PU&&ok;d+=1){const x=q.x+q.nx*d,z=q.z+q.nz*d;if(X.inBuilding(x,z,.3)||X.roadD(x,z)>-1.5||wet([x,z])||inAny(x,z)||inDeck(x,z,2))ok=false}if(!ok)break}
          if(!ok)continue;
          // 고리: 계단 아래 가장자리(옛 점들)를 계단 꼭대기(PD만큼 바깥)로 바꾼다. 꼭대기 변은 난간을 비운다(뒤쪽 광장에서 들어옴), 양옆 변은 난간
          const off=seg.map((q,j)=>[q.x+q.nx*PD,q.z+q.nz*PD,q.i,j<seg.length-1?1:0,[q.nx,q.nz]]);
          const keep=[];for(let k=kE;k<=kS+n;k++)keep.push(at(k));L.length=0;L.push(...keep,...off);
          const poly=seg.map(q=>[q.x,q.z]).concat(off.slice().reverse().map(e=>[e[0],e[1]]));
          const [cnx,cnz]=nrmOf(r,i);let bb=[1e9,1e9,-1e9,-1e9];for(const v of poly){bb[0]=Math.min(bb[0],v[0]);bb[1]=Math.min(bb[1],v[1]);bb[2]=Math.max(bb[2],v[0]);bb[3]=Math.max(bb[3],v[1])}
          const mid=seg[Math.floor(seg.length/2)];return {plaza:1,x:mid.x,z:mid.z,nx:cnx,nz:cnz,tx:-cnz,tz:cnx,W,seg,poly,bb,ring:r,i,sd:PD}}}
      return null};
    for(const c of CORNERS){const opts=[];for(const r of rings)for(let i=0;i<r.NS;i++){const a=r.pts[i],d=Math.hypot(a.x-c[0],a.z-c[1]);if(d<60&&a.we>=1.5){const [nx,nz]=nrmOf(r,i);opts.push({r,i,d,R:fitR(a,nx,nz),nx,nz})}}
      opts.sort((a,b)=>(b.R-a.R)||(a.d-b.d));let tries=0;
      for(const o of opts){if(tries>25||!o.R)break;const q=o.r.pts[o.i];
        if(stairs.some(t=>t.deck&&(Math.hypot(t.deck.x-q.x,t.deck.z-q.z)<t.deck.R+o.R+6||Math.hypot(t.x-q.x,t.z-q.z)<t.W/2+40)))continue;tries++;
        const t=dig(o.r,o.i);if(!t)continue;t.deck={x:q.x,z:q.z,R:o.R,r2:Math.min(20,o.R*.6),nx:o.nx,nz:o.nz};
        const R=o.R;t.bb=[Math.min(t.bb[0],q.x-R),Math.min(t.bb[1],q.z-R),Math.max(t.bb[2],q.x+R),Math.max(t.bb[3],q.z+R)];stairs.push(t);break}}
    for(const w of MAP.walk||[]){if(w[0]!==1)continue;const q0=[];for(let i=1;i<w.length;i+=2)q0.push([w[i]/10,w[i+1]/10]);if(q0.length<2)continue;
      const b=near((q0[0][0]+q0[q0.length-1][0])/2,(q0[0][1]+q0[q0.length-1][1])/2,30);if(b)cand.push([b[0],b[1],0])}
    for(const [r,i] of cand){const plaza=0,q=r.pts[i],bx=q.x+q.nx*q.we,bz=q.z+q.nz*q.we,tx=q.tx,tz=q.tz,nx=q.nx,nz=q.nz;
      if(inDeck(bx,bz,SD+6)||stairs.some(t=>Math.hypot(t.x-bx,t.z-bz)<t.W/2+20))continue;
      let W=0;for(const ww of STW){let ok=true;for(let a=-ww/2-1;a<=ww/2+1&&ok;a+=1)for(let d=.6;d<=SD+1;d+=.5){const x=bx+tx*a+nx*d,z=bz+tz*a+nz*d;if(X.inBuilding(x,z,.3)||X.roadD(x,z)>-1.5||wet([x,z])||inAny(x,z)||inDeck(x,z,2)){ok=false;break}}if(ok){W=ww;break}}
      if(!W)continue;
      // 고리 홈: 이 물가 쪽 고리에서 |a|≤W/2, |d|<3 인 연속 구간을 찾아 뒤쪽 사각형으로 바꾼다
      const loc=e=>[(e[0]-bx)*tx+(e[1]-bz)*tz,(e[0]-bx)*nx+(e[1]-bz)*nz],at=(a,d)=>[bx+tx*a+nx*d,bz+tz*a+nz*d];let done=null;
      for(const L of r.loops){const n=L.length;let k0=-1,kb=1e9;for(let k=0;k<n;k++){const [a,d]=loc(L[k]);if(Math.abs(d)<3&&Math.abs(a)+Math.abs(d)<kb){kb=Math.abs(a)+Math.abs(d);k0=k}}
        if(k0<0||kb>4)continue;const inside=k=>{const [a,d]=loc(L[((k%n)+n)%n]);return Math.abs(a)<=W/2&&Math.abs(d)<5};
        let kS=k0,kE=k0,g=0;while(inside(kS-1)&&g++<n)kS--;g=0;while(inside(kE+1)&&g++<n)kE++;if(kE-kS<2)continue;
        // 구간 바로 바깥 변에서 a=±W/2를 지나는 점을 찾아 폭을 정확히 W로(물가 점이 2m 간격이라 안쪽 점만 쓰면 폭이 8~10m로 줄었음)
        const cross=(P,Q)=>{const [pa,pd]=loc(P),[qa,qd]=loc(Q);const tgt=Math.sign(qa)*W/2;if(Math.abs(qa)<=W/2||Math.abs(qd)>5||(pa-tgt)*(qa-tgt)>0)return P;const f=(tgt-pa)/(qa-pa);return [P[0]+(Q[0]-P[0])*f,P[1]+(Q[1]-P[1])*f,P[2]]};
        const A=cross(L[((kS%n)+n)%n],L[((kS-1)%n+n)%n]),Z=cross(L[((kE%n)+n)%n],L[((kE+1)%n+n)%n]),aA=loc(A)[0],aZ=loc(Z)[0];if(aA*aZ>=0)continue;
        const c1=at(aA,SD),c2=at(aZ,SD),sA=Math.sign(aA),sZ=Math.sign(aZ);
        const NL=[[A[0],A[1],A[2],0,[tx*sA,tz*sA]],[c1[0],c1[1],A[2],1,[(tx*sA+nx)/1.414,(tz*sA+nz)/1.414]],[c2[0],c2[1],Z[2],0,[(tx*sZ+nx)/1.414,(tz*sZ+nz)/1.414]],[Z[0],Z[1],Z[2],0,[tx*sZ,tz*sZ]]];   // [x,z,물가점 번호, 난간 비움, 위쪽 길 바깥 방향]
        for(let k=kE+1;k<kS+n;k++)NL.push(L[((k%n)+n)%n]);L.length=0;L.push(...NL);done=[Math.min(aA,aZ),Math.max(aA,aZ)];break}
      if(!done)continue;
      const t={x:bx,z:bz,tx,tz,nx,nz,W,a0:done[0],a1:done[1],ac:(done[0]+done[1])/2,ring:r,i,plaza};
      stairs.push(t)}}
  /* 수변무대(2026-12-08 시안 jamsil_landmarks5.html ⑤-1): 서호 북쪽 물가(LM5.stage 60m 안)에서 물 위로 나간 반원 무대. 반지름 SGR 중 물에 들어가는 가장 큰 것, 그중 목표에 가장 가까운 물가.
     광장·스탠드·굴다리·다리와 떨어진 곳. 걷기는 광장 데크처럼 낮은 데서만(산책로보다 0.3m 높음). 그림은 lm5 */
  const stages=[];
  if(DROP){const SGR=[12,10,8],nrm=(r,j)=>{let x=0,z=0;for(let k=-4;k<=4;k++){const q=r.pts[(j+k+r.NS)%r.NS];x+=q.nx;z+=q.nz}const l=Math.hypot(x,z)||1;return [x/l,z/l]};
    const fits=(q,nx,nz,R)=>{const tx=-nz,tz=nx;for(let k=0;k<=16;k++){const th=Math.PI*k/16,ca=Math.cos(th),sa=Math.sin(th);if(sa<.3)continue;for(const f of [.5,.8,1,1.15])if(!wet([q.x+(tx*ca-nx*sa)*R*f,q.z+(tz*ca-nz*sa)*R*f]))return false}return true};
    const segs=[];for(const w of MAP.walk||[]){if(w[0]<10)continue;for(let i=1;i+3<w.length;i+=2)segs.push([w[i]/10,w[i+1]/10,w[i+2]/10,w[i+3]/10])}
    const segD=(x,z)=>{let m=1e9;for(const [ax,az,bx,bz] of segs){const dx=bx-ax,dz=bz-az,L2=dx*dx+dz*dz||1;let f=((x-ax)*dx+(z-az)*dz)/L2;f=f<0?0:f>1?1:f;m=Math.min(m,Math.hypot(ax+dx*f-x,az+dz*f-z))}return m};
    let best=null;
    for(const R of SGR){for(const r of rings)for(let i=0;i<r.NS;i++){const q=r.pts[i],d=Math.hypot(q.x-LM5.stage[0],q.z-LM5.stage[1]);if(d>60||q.we<3||(best&&d>=best.d))continue;
        if(inDeck(q.x,q.z,R+10)||segD(q.x,q.z)<R+8||stairs.some(t=>Math.hypot(t.x-q.x,t.z-q.z)<(t.W||12)/2+R+8||(t.deck&&Math.hypot(t.deck.x-q.x,t.deck.z-q.z)<t.deck.R+R+8)))continue;
        const [nx,nz]=nrm(r,i);if(fits(q,nx,nz,R))best={x:q.x,z:q.z,R,nx,nz,ring:r,i,d}}
      if(best)break}
    if(best)stages.push(best)}
  let bb=[1e9,1e9,-1e9,-1e9];const LOOPS=[].concat(...rings.map(r=>r.loops));for(const L of LOOPS)for(const e of L){bb[0]=Math.min(bb[0],e[0]);bb[1]=Math.min(bb[1],e[1]);bb[2]=Math.max(bb[2],e[0]);bb[3]=Math.max(bb[3],e[1])}
  return SHORE={OUT,HOLES,wet,free,rings,stairs,stages,bb,LOOPS,deck,inDeck}};
const stageY=(s,x,z)=>{const dx=x-s.x,dz=z-s.z;if(dx*s.nx+dz*s.nz>.3||dx*dx+dz*dz>s.R*s.R)return null;return -DROP+.3};
if(DROP){
  CX.groundHoles=X=>shore(X).LOOPS.map(L=>L.map(e=>[e[0],e[1]]));
  // 스탠드 위 높이: 가운데 걷는 단은 산책로(-DROP)에서 위쪽 땅(0)까지 비탈, 양옆 앉는 단은 단마다 DROP/SK씩(0.5m라 걸어서는 못 오름). 스탠드 밖이면 null
  // 광장: 계단 띠(poly) 안이면 아래 가장자리(seg)에서 잰 거리로 단 높이
  const segD=(t,x,z)=>{let m=1e9;const S=t.seg;for(let j=0;j<S.length-1;j++){const a=S[j],b=S[j+1],dx=b.x-a.x,dz=b.z-a.z,L2=dx*dx+dz*dz||1;let f=((x-a.x)*dx+(z-a.z)*dz)/L2;f=f<0?0:f>1?1:f;m=Math.min(m,Math.hypot(a.x+dx*f-x,a.z+dz*f-z))}return m};
  const plazaY=(t,x,z)=>{if(x<t.bb[0]||x>t.bb[2]||z<t.bb[1]||z>t.bb[3]||!inR([x,z],t.poly))return null;return -DROP+DROP/PN*Math.min(PN,Math.floor(segD(t,x,z)/(PD/PN))+1)};
  const stairY=(t,x,z)=>{if(t.plaza)return plazaY(t,x,z);const dx=x-t.x,dz=z-t.z,a=dx*t.tx+dz*t.tz,d=dx*t.nx+dz*t.nz;if(a<t.a0-.3||a>t.a1+.3||d<0||d>SD+.05)return null;
    if(Math.abs(a-t.ac)<=SCW/2+.15)return -DROP+DROP*Math.min(1,d/SD);
    return -DROP+DROP/SK*Math.min(SK,Math.floor(d/(SD/SK))+1)};
  CX.groundY=(x,z)=>{const S=SHORE;if(!S||x<S.bb[0]||x>S.bb[2]||z<S.bb[1]||z>S.bb[3])return 0;
    if(!S.LOOPS.some(L=>inR([x,z],L)))return 0;
    const w=window.__walker;if(!w||w.y<-1.5){for(const t of S.stairs){const y=deckY(t,x,z);if(y!==null)return y}for(const s of S.stages){const y=stageY(s,x,z);if(y!==null)return y}}   // 광장 데크·수변무대(물 위, 낮은 데서 걸을 때만)
    for(const t of S.stairs){const y=stairY(t,x,z);if(y!==null)return y}
    if(S.HOLES.some(h=>inR([x,z],h)))return 0;   // 섬
    return -DROP}}
const lake=X=>{const THREE=X.THREE,MAP=window.CITY_MAP||{},WS=MAP.water||[];if(!WS.length)return;LAKEX=X;
  const SH=shore(X),{OUT,HOLES,wet}=SH,Y0=-DROP;   // Y0: 산책로 높이
  const LCH=[],BR=B(),ST=B(),WALL=B(),RAIL=[],POST=[],TRUNK=[],CROWN=[],LAMP=[],BULB=[],STEP=[],BENCH=[];let NW=0,NB=0;
  const tri=(G,a,b,c)=>{for(const v of [a,b,c]){G.p.push(v[0],v[1],v[2]);G.n.push(0,1,0);G.u.push(v[0]/4,v[2]/4)}};
  const vquad=(G,a,b,y0,y1)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1]),nx=(b[1]-a[1])/(L||1),nz=-(b[0]-a[0])/(L||1),u0=(a[0]+a[1])/3,u1=u0+L/3;   // 세로 면(옹벽)
    for(const [p,y,u] of [[a,y0,u0],[b,y0,u1],[b,y1,u1],[a,y0,u0],[b,y1,u1],[a,y1,u0]]){G.p.push(p[0],y,p[1]);G.n.push(nx,0,nz);G.u.push(u,y/3)}};
  const put=(geo,arr,x,y,z,ry)=>{const o=new THREE.Object3D();o.position.set(x,y,z);o.rotation.y=ry||0;o.updateMatrix();arr.push(geo.clone().applyMatrix4(o.matrix))};
  const postG=new THREE.CylinderGeometry(.05,.05,1,6),trunkG=new THREE.CylinderGeometry(.18,.26,2.6,6),crownG=new THREE.IcosahedronGeometry(2.4,0),poleG=new THREE.CylinderGeometry(.07,.09,4.2,6),bulbG=new THREE.SphereGeometry(.28,8,6),benchSeat=new THREE.BoxGeometry(1.6,.08,.45),benchBack=new THREE.BoxGeometry(1.6,.45,.06),benchLeg=new THREE.BoxGeometry(.08,.45,.4);
  const mk=G=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(G.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(G.n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(G.u,2));return g};
  const rail=(ax,az,bx,bz,y)=>{const L=Math.hypot(bx-ax,bz-az);if(L<.05)return;const ry=Math.atan2(bx-ax,bz-az);put(new THREE.BoxGeometry(.07,.07,L+.02),RAIL,(ax+bx)/2,y+1.0,(az+bz)/2,ry);put(new THREE.BoxGeometry(.04,.04,L+.02),RAIL,(ax+bx)/2,y+.5,(az+bz)/2,ry)};
  for(const r of SH.rings){const pts=r.pts,NS=r.NS;
    const used=new Set();for(const t of SH.stairs.concat(SH.stages))if(t.ring===r){const h=Math.ceil((t.W||t.R*2+8)/4)+2;for(let k=-h;k<=h;k++)used.add((t.i+k+NS)%NS)}   // 스탠드·수변무대 앞: 나무·가로등·벤치를 놓지 않는다
  for(let i=0;i<NS;i++){const a=pts[i],b=pts[(i+1)%NS];if(a.w<1.5||b.w<1.5)continue;
    const o=(q,d,y)=>[q.x+q.nx*d,y,q.z+q.nz*d],under=SH.inDeck(a.x,a.z,4);   // under: 굴다리 밑(나무·가로등은 상판을 뚫으므로 안 둠)
    tri(ST,o(a,0,Y0+.05),o(b,0,Y0+.05),o(b,.7,Y0+.05));tri(ST,o(a,0,Y0+.05),o(b,.7,Y0+.05),o(a,.7,Y0+.05));   // 돌 테두리
    tri(BR,o(a,.7,Y0+.04),o(b,.7,Y0+.04),o(b,b.w,Y0+.04));tri(BR,o(a,.7,Y0+.04),o(b,b.w,Y0+.04),o(a,a.w,Y0+.04));   // 벽돌 길
    if(DROP)vquad(WALL,[a.x,a.z],[b.x,b.z],Y0+.05,Y0-WDROP-.3);                                       // 물가 돌 턱(산책로에서 물까지)
    const [rx,,rz]=o(a,.35,0),[sx,,sz]=o(b,.35,0);const gap=SH.stairs.some(t=>t.deck&&Math.min(Math.hypot(rx-t.deck.x,rz-t.deck.z),Math.hypot(sx-t.deck.x,sz-t.deck.z))<t.deck.R+.3)||SH.stages.some(s=>Math.min(Math.hypot(rx-s.x,rz-s.z),Math.hypot(sx-s.x,sz-s.z))<s.R+.3);if(!gap)rail(rx,rz,sx,sz,Y0);   // 물가 난간(광장 데크로 드나드는 곳은 비움)
    if(i%2===0&&!gap)put(postG,POST,rx,Y0+.5,rz);
    if(i%10===0&&a.w>=4&&!used.has(i)&&!under){const [tx,,tz]=o(a,a.w-1.6,0);   // 벚나무: 벽 쪽에 20m마다 듬성듬성(2026-12-09 사용자: 호수 쪽 아니고 벽 쪽, 벤치와 함께)
    LCH.push([tx,tz,i]);CX.solids.push([+tx.toFixed(2),+tz.toFixed(2),.3])}
    if(i%15===3&&a.w>=3&&!used.has(i)&&!under){const [lx,,lz]=o(a,a.w-.6,0);put(poleG,LAMP,lx,Y0+2.1,lz);put(bulbG,BULB,lx,Y0+4.3,lz);CX.solids.push([+lx.toFixed(2),+lz.toFixed(2),.15])}
    // 벤치(2026-12-07 사용자 선택, 굴다리 밑은 빼고. 2026-12-09: 벽 앞 벚나무 사이 20m마다): 물을 보고 앉는다. 등받이는 땅 쪽
    if(i%10===5&&a.w>=4&&!used.has(i)&&!under){const [bx,,bz]=o(a,a.w-.9,0),ry=Math.atan2(-a.nx,-a.nz);
      put(benchSeat,BENCH,bx,Y0+.45,bz,ry);put(benchBack,BENCH,bx+a.nx*.22,Y0+.72,bz+a.nz*.22,ry);for(const sx of [-.65,.65])put(benchLeg,BENCH,bx+a.tx*sx,Y0+.22,bz+a.tz*sx,ry);NB++;LBENCH.push([bx,bz,ry]);CX.solids.push([+bx.toFixed(2),+bz.toFixed(2),.6])}}
  if(DROP)for(const E of r.loops){const NE=E.length;   // 옹벽: 구덩이 고리를 따라 위쪽 땅(0)에서 물 아래까지. 위에는 떨어짐 방지 난간(계단 참 자리는 비움)
    for(let k=0;k<NE;k++){const a=E[k],b=E[(k+1)%NE];vquad(WALL,a,b,.02,Y0-WDROP-.3);
      if(!a[3]&&!SH.inDeck((a[0]+b[0])/2,(a[1]+b[1])/2,1)){rail(a[0],a[1],b[0],b[1],0);if(k%2===0)put(postG,POST,a[0],.5,a[1])}}}
  NW+=pts.filter(q=>q.w>=1.5).length;window.__lakeN=(window.__lakeN||0)+NS}
  // 스탠드: 양옆 앉는 단(단마다 상자 하나, 아래는 산책로 높이까지) + 가운데 걷는 작은 단 12개. 재질은 아래에서(나무 무늬)
  const STAND=[],PLZP=[],TIER=[],BED=[],PST=B(),PRS=B(),PPV=B();
  for(const t of SH.stairs){const ry=Math.atan2(t.nx,t.nz),RB=SD/SK,box=(a,d,w,dep,y0,y1)=>{const x=t.x+t.tx*a+t.nx*d,z=t.z+t.tz*a+t.nz*d;put(new THREE.BoxGeometry(w,y1-y0,dep),STAND,x,(y0+y1)/2,z,ry)};
    if(t.plaza){const S=t.seg,hh=PD/PN,ry2=Math.atan2(t.deck.nx,t.deck.nz);
      for(let k=1;k<=PN;k++){const y=-DROP+DROP/PN*k,o0=(k-1)*hh,o1=k*hh;for(let j=0;j<S.length-1;j++){const a=S[j],b=S[j+1],A=o=>[a.x+a.nx*o,a.z+a.nz*o],Bq=o=>[b.x+b.nx*o,b.z+b.nz*o];
        const p0=A(o0),p1=Bq(o0),p2=Bq(o1),p3=A(o1);tri(PST,[p0[0],y,p0[1]],[p1[0],y,p1[1]],[p2[0],y,p2[1]]);tri(PST,[p0[0],y,p0[1]],[p2[0],y,p2[1]],[p3[0],y,p3[1]]);vquad(PRS,p0,p1,y-DROP/PN-.02,y)}}
      for(let j=0;j<S.length-1;j++){const a=S[j],b=S[j+1],A=o=>[a.x+a.nx*o,a.z+a.nz*o],Bq=o=>[b.x+b.nx*o,b.z+b.nz*o],p0=A(PD),p1=Bq(PD),p2=Bq(PD+PU),p3=A(PD+PU);   // 뒤쪽 돌바닥 광장
        tri(PPV,[p0[0],.04,p0[1]],[p1[0],.04,p1[1]],[p2[0],.04,p2[1]]);tri(PPV,[p0[0],.04,p0[1]],[p2[0],.04,p2[1]],[p3[0],.04,p3[1]])}
      const D=t.deck,ca=D.nx,cb=D.nz,P2=(cx,cz,r,th)=>[cx+(-cb*Math.cos(th)-ca*Math.sin(th))*r,cz+(ca*Math.cos(th)-cb*Math.sin(th))*r];
      const half=(r,h,yTop,cx,cz,arr)=>put(new THREE.CylinderGeometry(r,r,h,56,1,false,Math.PI/2,Math.PI),arr,cx,yTop-h/2,cz,ry2);
      half(D.R,.3,Y0+.07,D.x,D.z,STAND);half(D.r2,.3,Y0+.37,D.x,D.z,TIER);half(D.r2-1.2,.3,Y0+.67,D.x-D.nx*1.2,D.z-D.nz*1.2,TIER);   // 두 층 데크
      for(let k=0;k<40;k++){const a=P2(D.x,D.z,D.R*.985,Math.PI*k/40),b=P2(D.x,D.z,D.R*.985,Math.PI*(k+1)/40);rail(a[0],a[1],b[0],b[1],Y0+.07);if(k%2===0)put(postG,POST,a[0],Y0+.57,a[1])}
      for(const f of [.35,.65,.92])for(let k=0;k<7;k++){const c=P2(D.x,D.z,D.R*f,Math.PI*(k+.5)/7);put(new THREE.CylinderGeometry(.22,.22,WDROP+.4,6),PLZP,c[0],Y0-.23-(WDROP+.4)/2,c[1])}   // 물속 기둥
      const bx=D.x-D.nx*D.R*.45,bz=D.z-D.nz*D.R*.45,Rb=Math.min(6,D.R*.18),by=deckY(t,bx,bz);   // 가운데 둥근 화단 + 큰 벚나무
      put(new THREE.CylinderGeometry(Rb,Rb,.5,28),PLZP,bx,by+.25,bz);put(new THREE.CylinderGeometry(Rb-.3,Rb-.3,.06,28),BED,bx,by+.52,bz);
      put(new THREE.CylinderGeometry(.3,.45,4,7),TRUNK,bx,by+2.5,bz);put(new THREE.IcosahedronGeometry(3.5,1),CROWN,bx,by+5.6,bz);CX.solids.push([+bx.toFixed(2),+bz.toFixed(2),Rb]);
      continue}
    const sw=(t.a1-t.a0-SCW)/2;
    for(let k=1;k<=SK;k++)for(const sd of [-1,1]){const ac=sd<0?t.a0+sw/2:t.a1-sw/2;box(ac,(k-.5)*RB,sw,RB+.01,-DROP,-DROP+DROP/SK*k)}
    const NC=12;for(let j=1;j<=NC;j++)box(t.ac,(j-.5)*SD/NC,SCW,SD/NC+.01,-DROP,-DROP+DROP/NC*j)}
  // 섬: 큰 섬은 잔디, 작은 고리(섬 안 연못)는 물로 남긴다
  const area=r=>Math.abs(r.reduce((s,a,i)=>{const b=r[(i+1)%r.length];return s+a[0]*b[1]-b[0]*a[1]},0))/2;
  const isl=HOLES.slice().sort((a,b)=>area(b)-area(a))[0],GR=B(),POND=B(),PAVE=B();
  if(isl){const inner=HOLES.filter(h=>h!==isl&&inR(h[0],isl));const all=isl.concat(...inner);
    try{for(const t of THREE.ShapeUtils.triangulateShape(isl.map(q=>new THREE.Vector2(q[0],q[1])),inner.map(h=>h.map(q=>new THREE.Vector2(q[0],q[1])))))tri(GR,[all[t[0]][0],.06,all[t[0]][1]],[all[t[1]][0],.06,all[t[1]][1]],[all[t[2]][0],.06,all[t[2]][1]])}catch(e){}
    if(DROP){for(let k=0;k<isl.length;k++)vquad(WALL,isl[k],isl[(k+1)%isl.length],.06,Y0-WDROP-.3);   // 섬 둘레 옹벽(물이 낮아졌으므로)
      for(const h of HOLES){if(h===isl)continue;try{for(const t of THREE.ShapeUtils.triangulateShape(h.map(q=>new THREE.Vector2(q[0],q[1])),[]))tri(inR(h[0],isl)?POND:GR,[h[t[0]][0],.05,h[t[0]][1]],[h[t[1]][0],.05,h[t[1]][1]],[h[t[2]][0],.05,h[t[2]][1]])}catch(e){}   // 땅을 도려냈으므로 섬 안 연못·작은 섬을 직접 채운다
        if(!inR(h[0],isl))for(let k=0;k<h.length;k++)vquad(WALL,h[k],h[(k+1)%h.length],.05,Y0-WDROP-.3)}}
    castle(X,isl,inR)}
  // 예전 평평한 땅일 때의 계단 모양(낮은 단 4개)
  const BRAIL=[],WOOD=[],WRAIL=[];
  const [wc0,wx0]=X.cnv(64,128);wx0.fillStyle='#b98557';wx0.fillRect(0,0,64,128);for(let y=0;y<128;y+=16){wx0.fillStyle='#8e6038';wx0.fillRect(0,y,64,2);wx0.fillStyle='rgba(120,80,45,.25)';wx0.fillRect(0,y+6,64,1)}   // 널빤지(다리 길이 방향으로 가로줄)
  const woodT=new THREE.CanvasTexture(wc0);
  for(const w of MAP.walk||[]){const k=w[0],q=[];for(let i=1;i<w.length;i+=2)q.push([w[i]/10,w[i+1]/10]);if(q.length<2)continue;
    if(k===1&&!DROP){const a=q[0],b=q[q.length-1],mx=(a[0]+b[0])/2,mz=(a[1]+b[1])/2;if(X.roadD(mx,mz)>-1||X.inBuilding(mx,mz,.3))continue;const ry=Math.atan2(b[0]-a[0],b[1]-a[1]);
      for(let s=0;s<4;s++)put(new THREE.BoxGeometry(2.6,.09+s*.09,.45),STEP,mx+Math.sin(ry)*(s-1.5)*.45,(.09+s*.09)/2,mz+Math.cos(ry)*(s-1.5)*.45,ry)}}
  /* 섬 다리(OSM 다리 길, 2026-12-05 캐슬아일랜드 걸어서 들어가기): 걸어서 건넌다. 두 끝의 발밑 높이(물이 아닌 첫 땅)를 이어 기울기를 만든다
     → 롯데월드 쪽 긴 다리는 위쪽 땅(0)에서 성 섬(0)까지 평평하게 산책로 구덩이·물 위를 지나고, 호숫가 짧은 다리는 낮은 산책로(-3)에서 섬(0)까지 오르막.
     차도 위·건물 안 조각은 그리지 않는다(차가 지나는 자리). 물 위 조각에는 기둥 */
  BRIDGES=[];
  for(const w of MAP.walk||[]){if(w[0]<10)continue;const q=[];for(let i=1;i<w.length;i+=2)q.push([w[i]/10,w[i+1]/10]);if(q.length<2)continue;
    const endY=(a,b)=>{const dx=a[0]-b[0],dz=a[1]-b[1],L=Math.hypot(dx,dz)||1;for(let d=0;d<=5;d+=.5){const p=[a[0]+dx/L*d,a[1]+dz/L*d];if(!SH.wet(p))return GY0(p[0],p[1])}return GY0(a[0],a[1])};
    const cum=[0];for(let i=1;i<q.length;i++)cum.push(cum[i-1]+Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]));
    if(q.some(p=>SH.inDeck(p[0],p[1],2)))continue;   // 송파대로 가운데 보도의 OSM 다리 = 굴다리 상판 자리(상판이 대신함)
    const xs=q.map(p=>p[0]),zs=q.map(p=>p[1]);
    BRIDGES.push({q,cum,len:cum[cum.length-1],y0:endY(q[0],q[1]),y1:endY(q[q.length-1],q[q.length-2]),bb:[Math.min(...xs)-2,Math.min(...zs)-2,Math.max(...xs)+2,Math.max(...zs)+2]})}
  for(const b of BRIDGES){const N=Math.max(1,Math.ceil(b.len/2));
    for(let n=0;n<N;n++){const t0=b.len*n/N,t1=b.len*(n+1)/N,[ax,az]=bAt(b,t0),[cx2,cz2]=bAt(b,t1),mx=(ax+cx2)/2,mz=(az+cz2)/2;
      if(X.roadD(mx,mz)>-.5||X.inBuilding(mx,mz,.2))continue;
      if(!SH.wet([mx,mz])&&GY0(mx,mz)>-.5&&!SH.wet([ax,az])&&!SH.wet([cx2,cz2]))continue;   // 물·낮은 산책로 위만 그림(송파대로 가운데 보도 위 OSM 다리 = 땅 밑 물길 자리는 판이 떠 보여서 뺌)
      const y0=bY(b,t0),y1=bY(b,t1),L=Math.hypot(cx2-ax,cz2-az),ry=Math.atan2(cx2-ax,cz2-az),pit=-Math.atan2(y1-y0,L),ym=(y0+y1)/2;
      const SL=Math.hypot(L,y1-y0),tilt=(G,arr,lx,y)=>{const o=new THREE.Object3D();o.rotation.order='YXZ';o.position.set(mx+Math.cos(ry)*lx,ym+y,mz-Math.sin(ry)*lx);o.rotation.set(pit,ry,0);o.updateMatrix();arr.push(G.applyMatrix4(o.matrix))};
      // 2026-12-05 시안 jamsil_decor.html ①-3 사용자 선택: 나무 바닥(널빤지) + 흰 철 난간 두 줄 + 20m마다 작은 가로등
      tilt(new THREE.BoxGeometry(3,.25,SL+.15),WOOD,0,-.075);
      for(const sd of [-1,1]){tilt(new THREE.BoxGeometry(.06,.06,SL+.05),WRAIL,sd*1.42,1.0);tilt(new THREE.BoxGeometry(.04,.04,SL+.05),WRAIL,sd*1.42,.55);put(new THREE.CylinderGeometry(.035,.035,1.0,6),WRAIL,ax+Math.cos(ry)*sd*1.42,(y0)+.5,az-Math.sin(ry)*sd*1.42)}
      if(Math.floor(t1/20)>Math.floor(t0/20)){const sd=Math.floor(t1/20)%2?1:-1,lx=ax+Math.cos(ry)*sd*1.55,lz=az-Math.sin(ry)*sd*1.55;put(poleG,LAMP,lx,y0+2.1,lz);put(bulbG,BULB,lx,y0+4.3,lz)}
      if(DROP&&n%4===0&&SH.wet([mx,mz])){const bot=-DROP-WDROP-.3,h=ym-.2-bot;if(h>.3)put(new THREE.BoxGeometry(.7,h,.7),BRAIL,mx,bot+h/2,mz,ry)}}}
  // 성 섬: 성이 선 작은 섬(큰 섬 말고 성 가운데를 품은 섬)을 돌길로 덮고, 성 앞(문 쪽 +z)에 배달 자리. 차 세울 곳은 성 섬에 닿는 가장 긴 다리가 차도를 건너는 자리
  const cs=CASTLE_AT;if(cs){const islet=HOLES.filter(h=>h!==isl).find(h=>inR([cs.x,cs.z],h))||HOLES.filter(h=>h!==isl).sort((a,b)=>Math.hypot(a[0][0]-cs.x,a[0][1]-cs.z)-Math.hypot(b[0][0]-cs.x,b[0][1]-cs.z))[0];
    if(islet){try{for(const t of THREE.ShapeUtils.triangulateShape(islet.map(q=>new THREE.Vector2(q[0],q[1])),[]))tri(PAVE,[islet[t[0]][0],.08,islet[t[0]][1]],[islet[t[1]][0],.08,islet[t[1]][1]],[islet[t[2]][0],.08,islet[t[2]][1]])}catch(e){}}
    const near=(b,p)=>Math.min(...b.q.map(c=>Math.hypot(c[0]-p[0],c[1]-p[1])));
    const main=islet&&BRIDGES.filter(b=>Math.min(...islet.map(p=>near(b,p)))<6).sort((a,b)=>b.len-a.len)[0];
    let park=null;if(main){const d0=Math.hypot(main.q[0][0]-cs.x,main.q[0][1]-cs.z),d1=Math.hypot(main.q[main.q.length-1][0]-cs.x,main.q[main.q.length-1][1]-cs.z),far=d1>d0;   // 성에서 먼 끝부터 차도를 찾는다
      for(let k=0;k<=200&&!park;k++){const t=far?main.len*(1-k/200):main.len*k/200,[x,z]=bAt(main,t);if(X.roadD(x,z)>.5)park=[x,z]}
      if(!park)park=far?main.q[main.q.length-1]:main.q[0]}
    // 성 앞 광장(2026-12-05 시안 jamsil_decor.html ②-1 사용자 선택): 작은 둥근 분수(지름 약 5m, 물줄기 오르내림) + 벤치 4개 + 양옆 꽃밭. 배달 자리는 문과 분수 사이
    const spot={x:cs.x-3,z:cs.z+13},F={x:cs.x-5,z:cs.z+17.5},onI=(x,z,m)=>!islet||[[0,0],[m,0],[-m,0],[0,m],[0,-m]].every(([a,b])=>inR([x+a,z+b],islet));
    {const LM2=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e}),ST2=LM2(0xd9d2c4,0x161412),WAT=new THREE.MeshPhongMaterial({color:0x6ec8f0,emissive:0x0a2a40,specular:0xffffff,shininess:90});
     const G2=new THREE.Group();G2.position.set(F.x,0,F.z);X.scene.add(G2);
     const rim=new THREE.Mesh(new THREE.CylinderGeometry(2.5,2.6,.55,24,1,true),ST2);rim.position.y=.28;G2.add(rim);
     const lip=new THREE.Mesh(new THREE.RingGeometry(2.15,2.55,24).rotateX(-Math.PI/2),ST2);lip.position.y=.56;G2.add(lip);
     const pool=new THREE.Mesh(new THREE.CircleGeometry(2.2,24).rotateX(-Math.PI/2),WAT);pool.position.y=.42;G2.add(pool);
     const col=new THREE.Mesh(new THREE.CylinderGeometry(.25,.4,1.1,10),ST2);col.position.y=.6;G2.add(col);
     const jet=new THREE.Mesh(new THREE.CylinderGeometry(.08,.2,1,8),new THREE.MeshBasicMaterial({color:0xe9f8ff,transparent:true,opacity:.8}));jet.position.y=1.15+.6;G2.add(jet);FOUNT=jet;
     CX.solids.push([+F.x.toFixed(2),+F.z.toFixed(2),2.6]);
     const BEN=[],FLW=[],FP=[],FY=[];
     for(const [bx,bz,rot] of [[F.x-4,F.z,Math.PI/2],[F.x+4,F.z,-Math.PI/2],[F.x-1.4,F.z+3.4,Math.PI],[F.x+1.4,F.z+3.4,Math.PI]]){if(!onI(bx,bz,1))continue;   // 벤치: 분수를 본다
       put(new THREE.BoxGeometry(1.6,.08,.45),BEN,bx,.45,bz,rot);const bk=new THREE.Object3D();bk.position.set(bx-Math.sin(rot)*.22,.72,bz-Math.cos(rot)*.22);bk.rotation.y=rot;bk.updateMatrix();BEN.push(new THREE.BoxGeometry(1.6,.45,.06).applyMatrix4(bk.matrix));
       for(const sx of [-.65,.65])put(new THREE.BoxGeometry(.08,.45,.4),BEN,bx+Math.cos(rot)*sx,.22,bz-Math.sin(rot)*sx,rot);CX.solids.push([+bx.toFixed(2),+bz.toFixed(2),.5])}
     for(const side of [[[-15,14.5],[-12,13.2],[-12.5,12.6],[-16.5,13.2]],[[4.5,14.5],[4,13.5]]]){const c=side.find(([a,b])=>onI(cs.x+a,cs.z+b,1.5));if(!c)continue;const fx=cs.x+c[0],fz=cs.z+c[1];   // 꽃밭: 낮은 잔디 둔덕 + 분홍·노랑 꽃
       put(new THREE.CylinderGeometry(1.4,1.5,.3,16),FLW,fx,.22,fz);let r=(fx*7+fz*13)%1;for(let k=0;k<18;k++){r=(r*9301+49297)%233280/233280;const a=k*2.4,d=.25+((k*37)%10)/10*1.0;put(new THREE.SphereGeometry(.17,6,5),k%3?FP:FY,fx+Math.cos(a)*d,.45+r*.1,fz+Math.sin(a)*d)}
       CX.solids.push([+fx.toFixed(2),+fz.toFixed(2),1.5])}
     for(const [list,m] of [[BEN,LM2(0x7a5132,0x140c06)],[FLW,LM2(0x4c7a45,0x0a140a)],[FP,LM2(0xf4b6c8,0x3a2030)],[FY,LM2(0xffd54a,0x3a2c08)]])if(list.length)X.scene.add(new THREE.Mesh(merge(THREE,list),m));
     window.__plaza={fountain:[+F.x.toFixed(1),+F.z.toFixed(1)],benches:BEN.length/4,flowers:FLW.length}}
    window.__castleJob=()=>({x:spot.x,z:spot.z,place:'Castle Island',park});
    window.__isl={castle:[+cs.x.toFixed(1),+cs.z.toFixed(1)],spot:[+spot.x.toFixed(1),+spot.z.toFixed(1)],park:park&&park.map(v=>+v.toFixed(1)),main:main&&{len:+main.len.toFixed(1),y0:main.y0,y1:main.y1,a:main.q[0],b:main.q[main.q.length-1]},bridges:BRIDGES.map(b=>[+b.len.toFixed(1),+b.y0.toFixed(2),+b.y1.toFixed(2)])}}
  const add=(G,m,ro)=>{if(!G.p.length)return;const me=new THREE.Mesh(mk(G),m);me.renderOrder=ro||0;X.scene.add(me)};
  const L=(c,e,o)=>Object.assign(new THREE.MeshLambertMaterial({color:c,emissive:e||0}),o||{}),OFF={polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,side:THREE.DoubleSide};   // 양면: 위에서 보이게(삼각형 방향이 제각각)
  const [bc,bx]=X.cnv(64,64);bx.fillStyle='#a8665a';bx.fillRect(0,0,64,64);bx.fillStyle='#8d5148';for(let y=0;y<64;y+=16){bx.fillRect(0,y,64,2);for(let xx=(y/16%2)*16;xx<64;xx+=32)bx.fillRect(xx,y,2,16)}
  const bt=new THREE.CanvasTexture(bc);bt.wrapS=bt.wrapT=THREE.RepeatWrapping;
  const brick=L(0xffffff,0x1a0c0a,Object.assign({map:bt},OFF));
  if(DROP){   // 구덩이 바닥 받침: 고리를 다듬으며 생긴 틈으로 빈 곳이 보이지 않게, 물보다 조금 아래에 벽돌 바닥을 한 장 깐다
    const b=SH.bb,g=new THREE.PlaneGeometry(b[2]-b[0]+6,b[3]-b[1]+6).rotateX(-Math.PI/2),uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*(b[2]-b[0])/4,uv.getY(i)*(b[3]-b[1])/4);
    const m=new THREE.Mesh(g,L(0xffffff,0x1a0c0a,{map:bt}));m.position.set((b[0]+b[2])/2,Y0-WDROP-.25,(b[1]+b[3])/2);X.scene.add(m);
    const [wc,wx]=X.cnv(64,64);wx.fillStyle='#a39b8e';wx.fillRect(0,0,64,64);wx.fillStyle='#8f877b';for(let y=0;y<64;y+=16){wx.fillRect(0,y,64,1.5);for(let xx=(y/16%2)*16;xx<64;xx+=32)wx.fillRect(xx,y,1.5,16)}
    const wt=new THREE.CanvasTexture(wc);wt.wrapS=wt.wrapT=THREE.RepeatWrapping;add(WALL,L(0xb4ada2,0x0e0d0c,{map:wt,side:THREE.DoubleSide}));
    add(POND,new THREE.MeshPhongMaterial(Object.assign({color:0x2c5a9a,emissive:0x0a1a38,specular:0xbfd8ff,shininess:80},OFF)),4)}
  add(BR,brick,4);add(PAVE,L(0xcfc6b6,0x161412,OFF),5);add(ST,L(0xb9b2a6,0x141210,OFF),5);add(GR,L(0x4c7a45,0x0a140a,OFF),4);
  /* 굴다리 고가(2026-12-07 시안 ①): 구덩이 고리 중 차도 밑(T0~T1) 부분을 위쪽 땅 높이(0)의 상판으로 덮는다. 윗면은 엔진 보도 재질(차도는 엔진이 그 위에 그림),
     아랫면·옆면(두께 DECK)은 회색 콘크리트, 물가를 따라 사각 기둥 두 줄(12m마다), 천장 등(10m마다). 밑을 걷는 사람·카메라는 아래 CX.groundY·CX.camTop이 맡는다 */
  if(SH.deck){const {T0,T1,BD,xzOf,tdOf}=SH.deck,DECK=.45,TOP=B(),BOT=B(),FAS=B(),PIL=[],CL=[];
    const clip=(P,f)=>{const o=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],fa=f(a),fb=f(b);if(fa>=0)o.push(a);if((fa>=0)!==(fb>=0)){const k=fa/(fa-fb);o.push([a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k])}}return o};
    const ftri=(G,a,b,c,y,up)=>{if(((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])>0)===(up>0)){const t=b;b=c;c=t}   // 앞면이 위(아랫면은 아래)를 보게(양면 재질은 뒷면을 어둡게 비춤)
      for(const v of [a,b,c]){G.p.push(v[0],y,v[1]);G.n.push(0,up,0);G.u.push(v[0]/6,-v[1]/6)}};
    for(const L of SH.LOOPS){let P=L.map(e=>tdOf(e[0],e[1]));for(const f of [q=>q[0]-T0,q=>T1-q[0],q=>q[1]-BD.d0,q=>BD.d1-q[1]])P=clip(P,f);if(P.length<3)continue;
      const Q=P.map(q=>xzOf(q[0],q[1]));let T=null;try{T=THREE.ShapeUtils.triangulateShape(Q.map(q=>new THREE.Vector2(q[0],q[1])),[])}catch(e){}if(!T)continue;
      for(const t of T){ftri(TOP,Q[t[0]],Q[t[1]],Q[t[2]],0,1);ftri(BOT,Q[t[0]],Q[t[1]],Q[t[2]],-DECK,-1)}
      for(let k=0;k<P.length;k++){const a=P[k],b=P[(k+1)%P.length];if((Math.abs(a[0]-T0)<.01&&Math.abs(b[0]-T0)<.01)||(Math.abs(a[0]-T1)<.01&&Math.abs(b[0]-T1)<.01))vquad(FAS,xzOf(a[0],a[1]),xzOf(b[0],b[1]),0,-DECK-.05)}}   // 상판 두 끝 옆면
    // 상판 끝 난간(위쪽 보도에서 떨어지지 않게) 
    for(const t of [T0,T1])for(let d=BD.d0;d<BD.d1;d+=2){const [ax,az]=xzOf(t,d),[bx,bz]=xzOf(t,d+2),[mx,mz]=xzOf(t+(t===T0?-1:1),d+1);if(GY0(mx,mz)>-.5||X.roadD(ax,az)>-.3||X.roadD(bx,bz)>-.3)continue;rail(ax,az,bx,bz,0);put(postG,POST,ax,.5,az)}
    // 물길 가장자리(d)를 찾아 기둥·등을 산책로 위에 둔다
    const tm=(T0+T1)/2;let w0=null,w1=null;for(let d=BD.d0;d<=BD.d1;d+=.25){const [x,z]=xzOf(tm,d);if(wet([x,z])){if(w0===null)w0=d;w1=d}}
    if(w0!==null){const pilG=new THREE.BoxGeometry(.9,DROP+WDROP-DECK,.9),ry=Math.atan2(BD.tx,BD.tz);
      for(let t=T0+5;t<=T1-4;t+=12)for(const d of [w0-1.4,w1+1.4]){const [x,z]=xzOf(t,d);if(GY0(x,z)>-.5)continue;put(pilG,PIL,x,(-DROP-WDROP-DECK)/2,z,ry);DPIL.push([x,z])}
      for(let t=T0+3;t<=T1-2;t+=10)for(const d of [w0-3.8,w1+3.8]){const [x,z]=xzOf(t,d);if(GY0(x,z)>-.5)continue;put(new THREE.BoxGeometry(.25,.06,1.4),CL,x,-DECK-.04,z,ry)}}
    if(TOP.p.length){const m=new THREE.Mesh(mk(TOP),X.GROUND.walk||L(0xa7a1cc));m.renderOrder=3;X.scene.add(m);DECKTOP=window.__deckTop=m;DECKX=X}   // 윗면 재질은 엔진 보도 재질(땅을 다 그린 뒤 생기므로 CX.tick에서 바꿔 끼움)
    add(BOT,L(0x8d8a93,0x3c3a40,{side:THREE.DoubleSide}));add(FAS,L(0x9a97a0,0x3a383e,{side:THREE.DoubleSide}));
    if(PIL.length)X.scene.add(new THREE.Mesh(merge(THREE,PIL),L(0x9b98a1,0x141316)));if(CL.length)X.scene.add(new THREE.Mesh(merge(THREE,CL),new THREE.MeshBasicMaterial({color:0xfff6c8})));
    window.__deck={T0:+T0.toFixed(1),T1:+T1.toFixed(1),len:+(T1-T0).toFixed(1),water:[w0,w1],pillars:DPIL.length,lights:CL.length}}
  for(const [list,m] of [[RAIL,L(0x2e3238,0x08090a)],[POST,L(0x2e3238,0x08090a)],[TRUNK,L(0x5a3b2e,0x0c0806)],[CROWN,L(0xf4b6c8,0x3a2030,{flatShading:true})],[LAMP,L(0x2a2a30,0x060608)],[BULB,new THREE.MeshBasicMaterial({color:0xffe7a0})],[STEP,L(0xcfc8bc,0x181614)],[BRAIL,L(0xb4ada2,0x141210)],[WOOD,L(0x8a7868,0x120c08,{map:woodT})],[WRAIL,L(0xf4f4f2,0x202020)],[STAND,L(0xa89a88,0x0a0806,{map:woodT})],[PLZP,L(0x6f6a64,0x0c0b0a)],[TIER,L(0xc4b29a,0x0c0a08,{map:woodT})],[BED,L(0x4c7a45,0x0a140a)],[BENCH,L(0x7a5132,0x140c06)]])
    if(list.length)X.scene.add(new THREE.Mesh(merge(THREE,list),m));
  for(const [G,m] of [[PST,L(0xb8a184,0x0c0a08,{side:THREE.DoubleSide})],[PRS,L(0x7d6b58,0x0a0806,{side:THREE.DoubleSide})],[PPV,L(0xd8d0c0,0x141312,{side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2})]])if(G.p.length)X.scene.add(new THREE.Mesh(mk(G),m));

  /* 호숫가 숲(2026-12-09 사용자 선택, 시안 docs/mockups/jamsil_lakeforest.html ④): 옹벽 위 ~ 차도 옆 보도(차도에서 4m) 사이 빈 땅에 풀·흙 바닥 + 나무를 빽빽이.
     활엽수·소나무·벚나무 섞음(InstancedMesh 4개), 줄기는 걸을 때 부딪힘(CX.solids). 계단 광장 뒤 돌바닥·스탠드 입구·다리 끝·건물·이미 있는 기둥 둘레는 비운다 */
  if(DROP&&!/noforest/.test(location.search)){const SPZ=sphSpot(X),R0=(CX.solids||[]).slice(),FS=[],FB=[],FG=B(),allL=SH.LOOPS,inPit=(x,z)=>allL.some(L=>inR([x,z],L));
    const nearBr=(x,z,m)=>BRIDGES.some(b=>{if(x<b.bb[0]-m||x>b.bb[2]+m||z<b.bb[1]-m||z>b.bb[3]+m)return false;for(let j=0;j<b.q.length-1;j++){const [ax,az]=b.q[j],[bx,bz]=b.q[j+1],dx=bx-ax,dz=bz-az,l2=dx*dx+dz*dz||1;let f=((x-ax)*dx+(z-az)*dz)/l2;f=f<0?0:f>1?1:f;if(Math.hypot(ax+dx*f-x,az+dz*f-z)<m)return true}return false});
    const nearSt=(x,z,m)=>SH.stairs.some(t=>t.plaza?t.seg.some(q=>Math.hypot(q.x-x,q.z-z)<PD+PU+m):Math.hypot(t.x+t.nx*SD-x,t.z+t.nz*SD-z)<t.W/2+m)||SH.stages.some(s=>Math.hypot(s.x-x,s.z-z)<s.R+m);
    const ok=(x,z,m)=>X.roadD(x,z)<-1.7-m&&!X.inBuilding(x,z,.6+m)&&!wet([x,z])&&!inPit(x,z)&&!SH.inDeck(x,z,3)&&!nearBr(x,z,3+m)&&!nearSt(x,z,1+m)&&!R0.some(o=>Math.abs(o[0]-x)<o[2]+1.5+m&&Math.abs(o[1]-z)<o[2]+1.5+m)&&!(SPZ&&Math.hypot(x-SPZ.x,z-SPZ.z)<SPZ.R+m);
    let seed=9;const rn=()=>(seed=(seed*16807)%2147483647)/2147483647;
    for(const r of SH.rings){const P=r.pts,NS=r.NS,D1=new Array(NS).fill(0),D0=new Array(NS).fill(0);
      for(let i=0;i<NS;i++){const q=P[i];if(q.seam)continue;const d0=q.we+.3;let d1=d0;for(let d=d0+.5;d<=q.we+FMAX;d+=.5){const x=q.x+q.nx*d,z=q.z+q.nz*d;if(!ok(x,z,0))break;d1=d}D0[i]=d0;D1[i]=d1}
      for(let i=0;i<NS;i++){const a=P[i],j=(i+1)%NS,b=P[j];if(D1[i]-D0[i]<1.5||D1[j]-D0[j]<1.5)continue;   // 풀·흙 바닥 띠
        const o=(q,d)=>[q.x+q.nx*d,.1,q.z+q.nz*d];tri(FG,o(a,D0[i]),o(b,D0[j]),o(b,D1[j]));tri(FG,o(a,D0[i]),o(b,D1[j]),o(a,D1[i]))}
      for(let i=0;i<NS;i+=2){const q=P[i];if(D1[i]-D0[i]<2)continue;
        for(let d=D0[i]+1.2+rn()*1.5;d<=D1[i]-.8;d+=3.2+rn()*1.6){const s=(rn()-.5)*3,x=q.x+q.nx*d+q.tx*s,z=q.z+q.nz*d+q.tz*s;if(!ok(x,z,0)||FS.some(f=>Math.abs(f[0]-x)<2.2&&Math.abs(f[1]-z)<2.2))continue;
          const k=rn(),sc=.75+rn()*.65;FS.push([x,z,k<.22?1:k<.3?2:0,sc,rn()*6.3,rn()])}}
      // 꽃떨기·꽃밭: 숲 바닥 빈 곳(나무 사이)에 1.2m마다 시도
      for(let i=1;i<NS;i+=2){const q=P[i];if(D1[i]-D0[i]<1.5)continue;for(let d=D0[i]+.6+rn();d<=D1[i]-.4;d+=1.6+rn()*1.4){const s=(rn()-.5)*2,x=q.x+q.nx*d+q.tx*s,z=q.z+q.nz*d+q.tz*s;
        if(rn()<.35||!ok(x,z,0)||FS.some(f=>Math.abs(f[0]-x)<1.1&&Math.abs(f[1]-z)<1.1))continue;FB.push([x,z,.7+rn()*.7,rn()*6.3,rn(),rn()])}}
      // 숲 가장자리(보도 쪽) 꽃떨기 줄(2026-12-09 사용자 선택 3): 물가 점마다 숲 끝에서 0.7m 안쪽, 좀 더 크게
      for(let i=0;i<NS;i++){const q=P[i];if(D1[i]-D0[i]<2.5)continue;const d=D1[i]-.7,s=(rn()-.5)*.6,x=q.x+q.nx*d+q.tx*s,z=q.z+q.nz*d+q.tz*s;if(!ok(x,z,0)||FS.some(f=>Math.abs(f[0]-x)<.9&&Math.abs(f[1]-z)<.9))continue;FB.push([x,z,1.05+rn()*.35,rn()*6.3,rn(),1])}}
    /* 나무 모양(2026-12-09 사용자 선택, 시안 docs/mockups/jamsil_treeshape.html ② "잎 그림 판"): 잎·가지를 캔버스에 그린 그림(5×5칸 1024px 한 장)을
       엇갈린 판 2장(X자)에 붙인다. 판의 법선은 위로 둬서 어느 방향에서 봐도 밝기가 같다. 색: 봄(초록·연두·벚꽃·목련·자목련), 꽃떨기 진달래·철쭉·개나리 등 */
    const PAL=[['#24502a',20],['#2c5530',20],['#2f5f2e',18],['#33602f',17],['#4a7a36',8],['#6a9a3c',7],['#8cb84a',5],['#f9d0dc',3],['#f6f2ea',2]];   // 2026-12-09 사용자: 짙은 녹색 75%, 나머지는 중간·연한 초록과 꽃나무 조금
    const PSUM=PAL.reduce((t,p)=>t+p[1],0),pick=u=>{u*=PSUM;for(let i=0;i<PAL.length;i++){if((u-=PAL[i][1])<0)return i}return 0};
    const FLW=['#e84a8a','#ff6fa8','#ffd54a','#f7f2e8','#9b6ad6','#d94fb0'];
    if(FS.length){const N=5,CS=1024/N,cv=document.createElement('canvas');cv.width=cv.height=1024;const g=cv.getContext('2d');let sd=11;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
      const sh=(h,k)=>{const n=parseInt(h.slice(1),16);return `rgb(${Math.min(255,(n>>16)*k)|0},${Math.min(255,(n>>8&255)*k)|0},${Math.min(255,(n&255)*k)|0})`};
      const cell=i=>[(i%N)*CS,Math.floor(i/N)*CS];
      const leaves=(cx,cy,rx,ry,c,n,lw,soft)=>{for(let i=0;i<n;i++){const a=r()*6.283,d=Math.pow(r(),.55),px=cx+Math.cos(a)*d*rx*(1+.12*Math.sin(a*5+cx)),py=cy+Math.sin(a)*d*ry;
          const lit=soft?(py<cy?1.04:.94)*(.9+r()*.18):(py<cy?1.0:.76)*(px<cx?1.04:.94)*(.8+r()*.32);   /* soft: 꽃나무는 그늘을 옅게(진하면 자줏빛) */g.fillStyle=sh(c,lit);g.beginPath();g.ellipse(px,py,lw,lw*.62,r()*3.14,0,6.283);g.fill()}};
      const trunk=(x0,y0,h,w)=>{g.fillStyle='#5e4030';g.beginPath();g.moveTo(x0-w,y0);g.lineTo(x0-w*.5,y0-h);g.lineTo(x0+w*.5,y0-h);g.lineTo(x0+w,y0);g.fill()};
      const twigs=(x0,y0,h)=>{g.strokeStyle='#5e4030';g.lineCap='round';for(const [dx,dy,w] of [[-.28,-.2,5],[.26,-.25,5],[-.08,-.34,4],[.36,-.05,3.5],[-.4,.02,3]]){g.lineWidth=w;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(x0+dx*CS*.3,y0-h*.3,x0+dx*CS,y0-h*.55+dy*CS*.4);g.stroke()}};
      // 칸 0~9: 둥근 잎 나무(PAL 색), 10·11: 소나무, 12·13: 포플러(초록·연두), 14~19: 꽃떨기(FLW 색)
      PAL.forEach(([c],i)=>{const [x,y]=cell(i),bx=x+CS/2,by=y+CS-2;trunk(bx,by,CS*.5,CS*.035);twigs(bx,by-CS*.38,CS*.4);
        const so=i>=7;leaves(bx,y+CS*.36,CS*.4,CS*.3,c,900,CS*.028,so);leaves(bx-CS*.12,y+CS*.3,CS*.2,CS*.15,c,200,CS*.026,so)});
      for(const i of [10,11]){const [x,y]=cell(i),bx=x+CS/2,by=y+CS-2,c=i===10?'#24502a':'#2c5a30';trunk(bx,by,CS*.3,CS*.03);
        for(let k=0;k<6;k++){const yy=by-CS*.14-k*CS*.13,ww=CS*(.42-k*.065);for(let j=0;j<160;j++){const t=r(),px=bx+(r()-.5)*2*ww*(1-t*.85),py=yy-t*CS*.17;g.fillStyle=sh(c,(px<bx?1.1:.85)*(.75+r()*.45));g.beginPath();g.ellipse(px,py,CS*.03,CS*.012,(px-bx)*.01,0,6.283);g.fill()}}}
      for(const i of [12,13]){const [x,y]=cell(i),bx=x+CS/2,by=y+CS-2,c=i===12?'#2f5f2e':'#4a7a36';trunk(bx,by,CS*.35,CS*.025);leaves(bx,y+CS*.45,CS*.2,CS*.42,c,700,CS*.025)}
      {const [x,y]=cell(20),bx=x+CS/2,by=y+CS*.95;leaves(bx,by-CS*.25,CS*.44,CS*.24,'#2f5a2c',800,CS*.03)}   // 칸 20: 꽃 없는 초록 떨기
      FLW.forEach((c,j)=>{const [x,y]=cell(14+j),bx=x+CS/2,by=y+CS*.95;leaves(bx,by-CS*.25,CS*.44,CS*.24,'#3c6e30',700,CS*.03);
        for(let i=0;i<160;i++){const a=r()*6.283,d=Math.pow(r(),.6),px=bx+Math.cos(a)*d*CS*.4,py=by-CS*.27+Math.sin(a)*d*CS*.2-(1-d)*CS*.04;g.fillStyle=sh(c,.85+r()*.3);g.beginPath();g.arc(px,py,CS*.022,0,6.283);g.fill()}});
      const tex=new THREE.CanvasTexture(cv);tex.anisotropy=4;
      // 120m 구역마다 판을 한 덩어리로 합친다 → 구역당 그리기 1번. 먼 구역은 CX.tick에서 숨긴다
      const CH=120,GB=new Map();
      const add=(ci,x,z,w,h,ry,y0)=>{const k=Math.floor(x/CH)+','+Math.floor(z/CH);let e=GB.get(k);if(!e)GB.set(k,e={p:[],n:[],u:[]});const [cx,cy]=cell(ci),u0=(cx+1)/1024,u1=(cx+CS-1)/1024,v1=1-(cy+1)/1024,v0=1-(cy+CS-1)/1024;
        for(const a of [ry,ry+1.5708]){const dx=Math.cos(a)*w/2,dz=Math.sin(a)*w/2,P=[[x-dx,y0,z-dz,u0,v0],[x+dx,y0,z+dz,u1,v0],[x+dx,y0+h,z+dz,u1,v1],[x-dx,y0+h,z-dz,u0,v1]];
          for(const j of [0,1,2,0,2,3]){const q=P[j];e.p.push(q[0],q[1],q[2]);e.n.push(0,1,0);e.u.push(q[3],q[4])}}};
      for(const [x,z,k,sc,ry,u] of FS){if(k===0)add(pick(u),x,z,8.4*sc,8.4*sc,ry,0);else if(k===1)add(u<.5?10:11,x,z,6.4*sc,8.6*sc,ry,0);else add(u<.6?12:13,x,z,5*sc,9.5*sc,ry,0);
        CX.solids.push([+x.toFixed(2),+z.toFixed(2),.35])}
      for(const [x,z,i] of LCH)add(7,x,z,6.6,6.6,i*.7,Y0);   // 산책로 벚나무(벽 쪽)도 같은 그림 판
      for(const [x,z,sc,ry,u,v] of FB)add(v===1?14+Math.floor(u*FLW.length):20,x,z,2.2*sc,2.2*sc,ry,-.05);   // 꽃은 길가 줄만, 숲 안쪽은 초록 떨기
      const MAT=new THREE.MeshLambertMaterial({map:tex,color:0xd6d6d6,alphaTest:.45,side:THREE.DoubleSide,emissive:0x0c0c0c});FOREST=[];
      for(const e of GB.values()){const G=new THREE.BufferGeometry();G.setAttribute('position',new THREE.Float32BufferAttribute(e.p,3));G.setAttribute('normal',new THREE.Float32BufferAttribute(e.n,3));G.setAttribute('uv',new THREE.Float32BufferAttribute(e.u,2));G.computeBoundingSphere();
        const m=new THREE.Mesh(G,MAT);X.scene.add(m);FOREST.push({m,x:G.boundingSphere.center.x,z:G.boundingSphere.center.z,r:G.boundingSphere.radius})}
      window.__forestTex=cv}
    if(FG.p.length)X.scene.add(new THREE.Mesh(mk(FG),L(0x5e7238,0x080c05,{polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,side:THREE.DoubleSide})));
    window.__forest={trees:FS.length,kinds:[0,1,2].map(k=>FS.filter(f=>f[2]===k).length),flowers:FB.length,floor:FG.p.length/9}}
  window.__lake={samples:window.__lakeN,walk:NW,benches:NB,trees:LCH.length,lamps:LAMP.length,steps:DROP?SH.stairs.length:STEP.length/4,bridge:BRAIL.length,drop:DROP,plazas:SH.stairs.filter(t=>t.plaza).map(t=>[+t.x.toFixed(1),+t.z.toFixed(1),t.W,t.deck.R,+t.deck.x.toFixed(1),+t.deck.z.toFixed(1)]),stairs:SH.stairs.filter(t=>!t.plaza).map(t=>[+t.x.toFixed(1),+t.z.toFixed(1),t.W,+(t.a1-t.a0).toFixed(1),+t.nx.toFixed(2),+t.nz.toFixed(2)])}};
// 캐슬아일랜드: 섬 가운데 크림색 성(빨간 뾰족 지붕) + 섬 동쪽 끝 대관람차. 모양은 지어낸 것
const castle=(X,isl,inR)=>{const THREE=X.THREE,cx=isl.reduce((a,q)=>a+q[0],0)/isl.length,cz=isl.reduce((a,q)=>a+q[1],0)/isl.length,G=new THREE.Group();
  const wall=new THREE.MeshLambertMaterial({color:0xf1ebe0,emissive:0x2a2620}),roof=new THREE.MeshLambertMaterial({color:0xc8443a,emissive:0x2a0a08}),win=new THREE.MeshLambertMaterial({color:0x4a5a7a,emissive:0x101828});
  const bx=(geo,m,x,y,z)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);G.add(o);return o};
  bx(new THREE.BoxGeometry(30,16,20),wall,0,8,0);
  for(const [x,z] of [[-15,-10],[15,-10],[-15,10],[15,10]]){bx(new THREE.CylinderGeometry(3.4,3.6,24,12),wall,x,12,z);bx(new THREE.ConeGeometry(4.4,10,12),roof,x,29,z)}
  bx(new THREE.CylinderGeometry(4.6,5,36,12),wall,0,18,0);bx(new THREE.ConeGeometry(6,15,12),roof,0,43.5,0);
  bx(new THREE.BoxGeometry(4,7,.4),win,0,3.5,10.1);for(const x of [-8,8])bx(new THREE.BoxGeometry(2,3,.4),win,x,10,10.1);
  G.position.set(cx,0,cz);X.scene.add(G);for(const [dx,dz,r] of [[-10,0,10.3],[0,0,10.3],[10,0,10.3],[-15,-10,3.8],[15,-10,3.8],[-15,10,3.8],[15,10,3.8]])CX.solids.push([+(cx+dx).toFixed(2),+(cz+dz).toFixed(2),r]);CASTLE_AT={x:cx,z:cz};   // 몸통(30×20)·탑 넷 모양대로 막음(성 앞 광장까지 걸어가게, 예전엔 반지름 16 원 하나)
  // 대관람차: 섬에서 성과 가장 먼 쪽 점 근처
  let far=isl[0],fd=0;for(const q of isl){const d=Math.hypot(q[0]-cx,q[1]-cz);if(d>fd){fd=d;far=q}}
  const ux=(far[0]-cx)/fd,uz=(far[1]-cz)/fd,wx=cx+ux*fd*.7,wz=cz+uz*fd*.7,Wg=new THREE.Group(),pink=new THREE.MeshLambertMaterial({color:0xe85fb5,emissive:0x401030});
  const rim=new THREE.Mesh(new THREE.TorusGeometry(16,.45,6,40),pink);Wg.add(rim);
  for(let k=0;k<12;k++){const a=k/12*6.283,sp=new THREE.Mesh(new THREE.BoxGeometry(.25,16,.25),pink);sp.position.set(Math.cos(a)*8,Math.sin(a)*8,0);sp.rotation.z=a-Math.PI/2;Wg.add(sp);
    const cab=new THREE.Mesh(new THREE.BoxGeometry(1.6,1.6,1.6),wall);cab.position.set(Math.cos(a)*16,Math.sin(a)*16-1.2,0);Wg.add(cab)}
  for(const s of [-1,1]){const leg=new THREE.Mesh(new THREE.BoxGeometry(.6,19,.6),pink);leg.position.set(s*4.5,-8.5,0);leg.rotation.z=s*.25;Wg.add(leg)}
  Wg.position.set(wx,18,wz);Wg.rotation.y=Math.atan2(ux,uz)+Math.PI/2;X.scene.add(Wg);WHEEL=rim.parent;CX.solids.push([+wx.toFixed(2),+wz.toFixed(2),3])};
let WHEEL=null,CASTLE_AT=null,BRIDGES=[],FOUNT=null,DECKTOP=null,DECKX=null;const DPIL=[];
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(DECKTOP&&DECKX.GROUND.walk&&DECKTOP.material!==DECKX.GROUND.walk)DECKTOP.material=DECKX.GROUND.walk;if(FOUNT){const t=performance.now()/1000,h=1.2+Math.sin(t*1.7)*.5;FOUNT.scale.y=h;FOUNT.position.y=1.15+h/2}})(CX.tick);   // 분수 물줄기 오르내림
// 다리 위 자리·높이(섬 다리 걷기). t: 다리 처음부터의 거리
const bAt=(b,t)=>{for(let i=1;i<b.q.length;i++)if(t<=b.cum[i]||i===b.q.length-1){const a=b.q[i-1],c=b.q[i],f=Math.max(0,Math.min(1,(t-b.cum[i-1])/((b.cum[i]-b.cum[i-1])||1)));return [a[0]+(c[0]-a[0])*f,a[1]+(c[1]-a[1])*f]}return b.q[0]};
const bY=(b,t)=>b.y0+(b.y1-b.y0)*t/(b.len||1);
/* 다리 위인가: 가운데 선에서 1.3m 안이고, 다리 높이가 지금 걷는 높이(y)와 1.2m 안일 때만(다리 밑 낮은 산책로를 걷는 사람은 다리에 안 걸림) → 다리 높이, 아니면 null */
const onBridge=(x,z,y)=>{for(const b of BRIDGES){if(x<b.bb[0]||x>b.bb[2]||z<b.bb[1]||z>b.bb[3])continue;
  for(let i=1;i<b.q.length;i++){const a=b.q[i-1],c=b.q[i],dx=c[0]-a[0],dz=c[1]-a[1],L2=dx*dx+dz*dz||1;let f=((x-a[0])*dx+(z-a[1])*dz)/L2;f=f<0?0:f>1?1:f;
    if(Math.hypot(a[0]+dx*f-x,a[1]+dz*f-z)>1.3)continue;const h=bY(b,b.cum[i-1]+(b.cum[i]-b.cum[i-1])*f);if(y===undefined||Math.abs(h-y)<1.2)return h}}return null};
const GY0=CX.groundY||(()=>0);
/* 굴다리 상판 위(걷는 높이가 -1.5m보다 높으면) = 0, 밑이면 낮은 산책로. 기둥은 밑에서만 막는다 */
const onDeck=(x,z,y)=>SHORE&&SHORE.inDeck(x,z)&&(y===undefined||y>-1.5);
CX.groundY=(x,z)=>{const w=window.__walker;if(onDeck(x,z,w?w.y:undefined))return 0;const h=BRIDGES.length?onBridge(x,z,w?w.y:undefined):null;return h!==null?h:GY0(x,z)};
CX.walkBlock=(x,z,y)=>{if(onDeck(x,z,y))return false;if(SHORE&&SHORE.inDeck(x,z)&&DPIL.some(p=>Math.abs(p[0]-x)<.75&&Math.abs(p[1]-z)<.75))return true;return BRIDGES.length&&onBridge(x,z,y)!==null?false:undefined};
{const wb0=CX.walkBlock;CX.walkBlock=(x,z,y)=>{if(SHORE&&(y===undefined||y<-1.5))for(const t of SHORE.stairs){const D=t.deck;if(!D)continue;const dx=x-D.x,dz=z-D.z;if(dx*dx+dz*dz<(D.R-.45)**2&&dx*t.nx+dz*t.nz<.5)return false}
  if(SHORE&&(y===undefined||y<-1.5))for(const s of SHORE.stages){const dx=x-s.x,dz=z-s.z;if(dx*dx+dz*dz<(s.R-.45)**2&&dx*s.nx+dz*s.nz<.5)return false}return wb0(x,z,y)}}   // 수변무대도 같은 방식   // 광장 데크 위는 물 위라도 걷는다(난간 안쪽까지)
CX.camTop=(x,z,y)=>SHORE&&SHORE.inDeck(x,z,.6)&&y<-1.5?-.8:null;   // 굴다리 밑을 걸을 때 카메라가 상판(아랫면 -0.45)을 뚫지 않게   // 다리 위는 물 위라도 걷는다

/* 호숫가 사람(2026-12-07 사용자 요청 "호수 산책로에 사람이 없다, 위쪽 길에도 사람 많게"): 엔진 행인은 차도 옆 보도만 걷는다.
   그래서 낮은 산책로(높이 -DROP)와 옹벽 위 호숫가 길(높이 0)을 따라 걷는 사람, 벤치에 앉은 사람을 따로 둔다. 몸 부위는 엔진 행인(X.PED)의 모양·재질을 그대로 쓴다.
   엔진 행인은 CX.init 뒤에 생기므로 첫 tick에서 만든다. 호수에서 멀면(카메라 350m 밖) 숨긴다. 확인용 window.__lakePeople */
let LAKEX=null;window.__jsh=()=>({S:SHORE,X:LAKEX});   // 시험용(계단 자리 재기)
const LBENCH=[],LP={tried:0,ms:null,list:[]};
const lakePeopleInit=()=>{const X=LAKEX,S=SHORE;if(!X||!S||!X.PED||!X.PED.torso)return false;const THREE=X.THREE,PED=X.PED,PARTS=['torso','head','legL','legR','armL','armR'];
  const LOWN=180,UPN=110,SITN=Math.min(30,Math.ceil(LBENCH.length*.45)),STN=S.stairs.length*3+S.stairs.filter(t=>t.plaza).length*40,N=LOWN+UPN+SITN+STN;let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,pk=a=>a[Math.floor(rnd()*a.length)];
  const CR=X.pedCrowd?X.pedCrowd(N):null,ms=CR?CR.M:{};   // 엔진 길 행인과 같은 생김새(머리 모양·의상·가방, 2026-12-10). 조각·색 정보는 이 묶음 것을 따로 쓴다
  if(!CR)for(const k of PARTS){const m=new THREE.InstancedMesh(PED[k].geometry,PED[k].material,N);m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);m.frustumCulled=false;X.scene.add(m);ms[k]=m}
  const CL=[0xe8e4dc,0x2b3a55,0xc8443a,0x4c7a45,0xf2c14e,0x6a4c93,0x1f1f24,0xf4b6c8,0x7fb3d5,0xd98c5f],PA=[0x23262c,0x2b3a55,0x5a5048,0xc9c2b2,0x3d4f6b],SKN=[0xf1d3b5,0xe0b896,0xc89a74,0xf6dcc4];
  // 길: 점마다 가로 범위(lo~hi, 물가 또는 옹벽에서 바깥으로 m). 범위가 없으면 그 점에서 돌아선다
  const paths=[];
  for(const r of S.rings){
    paths.push({y:-DROP,p:r.pts.map((q,i)=>{const w=q.w;let lo=w>=3.5?2.3:1,hi=Math.min(3.4,w-1.2);if(w>=5)hi=Math.min(hi,Math.min(w-1.5,4.2)-.6);if(hi<lo&&w>=1.5){lo=hi=Math.max(.9,w*.5)}if(w<1.5)hi=-1;return {x:q.x,z:q.z,nx:q.nx,nz:q.nz,lo,hi}})});
    for(const L of r.loops){paths.push({y:0,up:1,p:L.map(e=>{const q=e[4]?{nx:e[4][0],nz:e[4][1]}:r.pts[e[2]];let hi=-1;for(let d=1;d<=4.5;d+=.5){const x=e[0]+q.nx*d,z=e[1]+q.nz*d;if(X.inBuilding(x,z,.4)||X.roadD(x,z)>-.8||S.inDeck(x,z,1))break;hi=d-.5}return {x:e[0],z:e[1],nx:q.nx,nz:q.nz,lo:.9,hi}})})}}
  const ok=(P,i)=>{const q=P.p[(i+P.p.length)%P.p.length];return q.hi>=q.lo};
  const add=(o)=>{const i=LP.list.length;if(CR){CR.look(i,rnd);o.i=i;o.ph=rnd()*6;LP.list.push(o);return}const sh=pk(CL),pa=pk(PA);ms.torso.setColorAt(i,new THREE.Color(sh));ms.armL.setColorAt(i,new THREE.Color(sh));ms.armR.setColorAt(i,new THREE.Color(sh));ms.legL.setColorAt(i,new THREE.Color(pa));ms.legR.setColorAt(i,new THREE.Color(pa));ms.head.setColorAt(i,new THREE.Color(pk(SKN)));o.i=i;o.ph=rnd()*6;LP.list.push(o)};
  const lowP=paths.filter(P=>!P.up),upP=paths.filter(P=>P.up&&P.p.length>8),place=(arr,n)=>{let g=0;for(let k=0;k<n&&g<n*20;g++){const P=pk(arr),i=Math.floor(rnd()*P.p.length);if(!ok(P,i)||!ok(P,i+1))continue;const jog=rnd()<.15;add({P,s:i+rnd(),dir:rnd()<.5?1:-1,sp:jog?rf2(2.4,3,rnd):rf2(.9,1.4,rnd),jog,f:rnd()});k++}};
  place(lowP,LOWN);if(upP.length)place(upP,UPN);
  for(let k=0;k<SITN;k++){const b=LBENCH[Math.floor(k/SITN*LBENCH.length)];if(!b)break;const ox=(rnd()-.5)*.8;add({sit:1,x:b[0]+Math.cos(b[2])*ox,z:b[1]-Math.sin(b[2])*ox,h:b[2],y:-DROP})}
  // 스탠드 단에 앉은 사람(곳마다 1~3명, 가운데 걷는 단은 비움): 호수를 보고, 다리는 아래 단 쪽으로
  for(const t of S.stairs.filter(t=>t.plaza)){const D=t.deck,face=Math.atan2(-D.nx,-D.nz),ca=D.nx,cb=D.nz,bx=D.x-D.nx*D.R*.45,bz=D.z-D.nz*D.R*.45;
    for(let m=0,g=0;m<Math.round(D.R/2)&&g<200;g++){const th=.25+rnd()*2.65,f=.2+rnd()*.72,x=D.x+(-cb*Math.cos(th)-ca*Math.sin(th))*D.R*f,z=D.z+(ca*Math.cos(th)-cb*Math.sin(th))*D.R*f;if(Math.hypot(x-bx,z-bz)<Math.min(6,D.R*.18)+1)continue;add({stand:1,x,z,h:face+(rnd()-.5)*1.2,y:deckY(t,x,z)});m++}
    const Sg=t.seg;for(let m=0;m<12;m++){const q=Sg[1+Math.floor(rnd()*(Sg.length-2))],k=2+Math.floor(rnd()*(PN-2)),d=(k-1)*PD/PN+.4;add({sit:1,x:q.x+q.nx*d,z:q.z+q.nz*d,h:Math.atan2(-q.nx,-q.nz),y:-DROP+DROP/PN*k})}
    for(let m=0;m<6;m++){const q=Sg[1+Math.floor(rnd()*(Sg.length-2))],d=PD+1+rnd()*(PU-2);add({stand:1,x:q.x+q.nx*d,z:q.z+q.nz*d,h:rnd()*6.28,y:0})}}
  for(const t of S.stairs.filter(t=>!t.plaza)){const n=1+Math.floor(rnd()*3),RB=SD/SK,sw=(t.a1-t.a0-SCW)/2;for(let m=0;m<n;m++){const k=1+Math.floor(rnd()*SK),side=rnd()<.5?-1:1,a=side<0?t.a0+.4+rnd()*(sw-.8):t.a1-.4-rnd()*(sw-.8),d=(k-1)*RB+.3;
    add({sit:1,x:t.x+t.tx*a+t.nx*d,z:t.z+t.tz*a+t.nz*d,h:Math.atan2(-t.nx,-t.nz),y:-DROP+DROP/SK*k})}}
  if(CR)CR.done();for(const k of PARTS){ms[k].count=LP.list.length;if(ms[k].instanceColor)ms[k].instanceColor.needsUpdate=true}
  LP.ms=ms;window.__lakePeople={walk:LP.list.filter(o=>!o.sit).length,low:LP.list.filter(o=>o.P&&!o.P.up).length,up:LP.list.filter(o=>o.P&&o.P.up).length,sit:LP.list.filter(o=>o.sit).length,stands:S.stairs.filter(t=>!t.plaza).length,plazaPeople:LP.list.filter(o=>o.stand).length,sitAt:LP.list.filter(o=>o.sit).slice(-2).map(o=>[o.x,o.z,o.y]),paths:paths.length};return true};
const rf2=(a,b,r)=>a+(b-a)*r();
const _lo=[],_lm=[];
const lakePeopleTick=dt=>{if(!LP.ms){if(LP.tried++<600&&LAKEX&&SHORE){try{lakePeopleInit()}catch(e){console.warn('lakePeople',e);LP.tried=1e9}}if(!LP.ms)return}
  const X=LAKEX,THREE=X.THREE,cam=X.camera,S=SHORE,b=S.bb,far=cam&&(cam.position.x<b[0]-350||cam.position.x>b[2]+350||cam.position.z<b[1]-350||cam.position.z>b[3]+350);
  for(const m of Object.values(LP.ms))m.visible=!far;if(far)return;
  if(!_lo.length){_lo.push(new THREE.Object3D(),new THREE.Object3D());_lm.push(new THREE.Matrix4())}
  const O=_lo[0],C=_lo[1],M=_lm[0];dt=Math.min(dt||.016,.1);
  const cx=cam.position.x,cz=cam.position.z;
  for(const q of LP.list){let x,z,y,h,sw=0,P=null;let st=dt;if(q.dr!==undefined&&Math.abs(q.lx-cx)+Math.abs(q.lz-cz)>300){if((q.dr+=dt)<1)continue;st=q.dr}   // 먼 사람(300m 밖)은 1초에 한 번만 움직인다
    if(q.sit||q.stand){x=q.x;z=q.z;y=q.y-(q.sit?.39:0);h=q.h}
    else{P=q.P;const n=P.p.length;const a=P.p[((Math.floor(q.s)%n)+n)%n],c=P.p[((Math.floor(q.s)+1)%n+n)%n],seg=Math.hypot(c.x-a.x,c.z-a.z)||2;
      q.s+=q.dir*q.sp*st/seg;const nxt=q.dir>0?Math.floor(q.s)+1:Math.floor(q.s);if(!(P.p[((nxt%n)+n)%n].hi>=P.p[((nxt%n)+n)%n].lo)){q.dir=-q.dir;q.s=q.dir>0?Math.floor(q.s)+.01:Math.floor(q.s)+.99}
      q.s=((q.s%n)+n)%n;const i=Math.floor(q.s),t=q.s-i,A=P.p[i],B2=P.p[(i+1)%n],ofs=p=>p.lo+(p.hi-p.lo)*q.f,oa=ofs(A),ob=ofs(B2);
      x=A.x+A.nx*oa+(B2.x+B2.nx*ob-A.x-A.nx*oa)*t;z=A.z+A.nz*oa+(B2.z+B2.nz*ob-A.z-A.nz*oa)*t;y=P.y;h=Math.atan2((B2.x-A.x)*q.dir,(B2.z-A.z)*q.dir);
      q.ph+=st*q.sp*4.2;sw=Math.sin(q.ph)*(q.jog?.85:.55)}
    q.lx=x;q.lz=z;q.dr=0;O.position.set(x,y,z);O.rotation.set(0,h,0);O.updateMatrix();
    const part=(m,px,py,rx)=>{C.position.set(px,py,0);C.rotation.set(rx,0,0);C.updateMatrix();M.multiplyMatrices(O.matrix,C.matrix);m.setMatrixAt(q.i,M)},ms=LP.ms;
    part(ms.torso,0,.86,0);part(ms.head,0,1.62,0);
    if(q.sit){part(ms.legL,-.1,.86,-1.45);part(ms.legR,.1,.86,-1.45);part(ms.armL,-.29,1.44,-.45);part(ms.armR,.29,1.44,-.45)}
    else{part(ms.legL,-.1,.86,sw);part(ms.legR,.1,.86,-sw);part(ms.armL,-.29,1.44,-sw*.8);part(ms.armR,.29,1.44,sw*.8)}}
  for(const m of Object.values(LP.ms))m.instanceMatrix.needsUpdate=true};
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);lakePeopleTick(dt)})(CX.tick);
return CX})();
