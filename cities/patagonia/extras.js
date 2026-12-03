/* 엘 찰텐 전용 코드 (시험판). 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 피츠로이·세로 토레 산줄기 배경(먼 원통 띠. 산 높낮이는 그림이고 땅은 평평하다)
   - tick: 산 띠를 카메라와 함께 옮긴다(하늘처럼 늘 멀리 보이게)
   - stName: 스페인어 거리 이름 줄이기(Avenida -> Av., Ruta Provincial 41 -> RP 41)
   승인 시안: docs/mockups/patagonia.html. 산은 옷 상표 로고처럼 납작한 색 띠로 그리지 않고, 바위·눈·빙하로 그린다 */
window.CITY_X=(()=>{
const CX={};
CX.stName=n=>(n||'').replace(/^Ruta Provincial (\d+)/,'RP $1').replace(/^Avenida Costanera /,'Costanera ').replace(/^Avenida Martín Miguel de Güemes/,'Av. Güemes')
  .replace(/^Avenida /,'Av. ').replace(/^Camino El Chaltén a /,'Camino a ').replace(/^Padre Alberto de Agostini/,'P. de Agostini');

// 실제 봉우리 [경도, 위도, 해발 m, 모양]. 마을(해발 약 400m)에서 본 방향과 올려다본 각도로 띠에 그린다
const PEAKS=[[-73.0431,-49.2714,3405,'fitz'],[-73.0983,-49.2928,3128,'torre'],[-73.0640,-49.2700,2500,'needle'],[-73.0230,-49.2800,2300,'needle'],[-73.0850,-49.2860,2400,'needle']];
let band=null;
// 바닥 무늬(엔진 tileTex, 256px = 차도 약 10m·바닥 6m): 아스팔트는 햇볕에 바랜 회색, 바닥은 흙·자갈과 마른 풀
CX.asphaltTex=tileTex=>tileTex(x=>{x.fillStyle='#4a4a4e';x.fillRect(0,0,256,256);
  for(let i=0;i<6000;i++){x.fillStyle=Math.random()<.5?'rgba(0,0,0,.18)':'rgba(255,255,255,.08)';x.fillRect(Math.random()*256,Math.random()*256,1.5,1.5)}});
CX.walkTex=tileTex=>tileTex(x=>{x.fillStyle='#6a5e48';x.fillRect(0,0,256,256);
  for(let i=0;i<5000;i++){const r=Math.random();x.fillStyle=r<.4?'rgba(60,45,25,.22)':r<.75?'rgba(235,225,200,.16)':'rgba(110,120,60,.22)';const s=1+Math.random()*2.5;x.fillRect(Math.random()*256,Math.random()*256,s,s)}
  for(let i=0;i<60;i++){x.fillStyle='rgba(120,118,64,.35)';x.beginPath();x.ellipse(Math.random()*256,Math.random()*256,4+Math.random()*9,2+Math.random()*4,0,0,7);x.fill()}});

// ---------- 마을 집 (시안 2안): 나무·판자 벽, 알록달록한 양철 박공지붕 ----------
let wallMats=null,roofMats=null,flatRoof=null;
function houseMats(X){if(wallMats)return;const THREE=X.THREE;
  // 엔진 벽 무늬 좌표: 가로 32m = 256px, 세로 48m = 384px(아래가 땅). 판자 줄과 큰 창 몇 개
  const mk=(wall,seed)=>{let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;
    const [a,x]=X.cnv(256,384),[b,y]=X.cnv(256,384);x.fillStyle=wall;x.fillRect(0,0,256,384);y.fillStyle='#000';y.fillRect(0,0,256,384);
    for(let k=0;k<384;k+=2){x.fillStyle=k%4?'rgba(0,0,0,.06)':'rgba(255,255,255,.05)';x.fillRect(0,k,256,1)}
    for(const fy of [8,33]){for(let wx=10+r()*14;wx<246;wx+=30+r()*22){const ww=9+r()*5,wy=384-fy-11;   // 1층·2층 창
      x.fillStyle='#f4efe4';x.fillRect(wx-1.5,wy-1.5,ww+3,14);x.fillStyle='#22303a';x.fillRect(wx,wy,ww,11);x.fillStyle='rgba(170,200,230,.35)';x.fillRect(wx,wy,ww,3);
      if(r()<.55){const c=X.WARM[(r()*X.WARM.length)|0];y.fillStyle=c;y.globalAlpha=.6+r()*.4;y.fillRect(wx,wy,ww,11);y.globalAlpha=1}}}
    const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping}
    return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})};
  wallMats=['#e6dcc6','#d9cbb0','#c8b48e','#8a6a4a','#6e5038','#e8e2d6','#b9a27c','#9c7b56'].map((c,i)=>mk(c,31+i*7));
  CX.tiledMats=wallMats;
  // 양철 지붕: 세로 골 무늬
  const [c,x]=X.cnv(64,64);x.fillStyle='#fff';x.fillRect(0,0,64,64);for(let k=0;k<64;k+=8){x.fillStyle='rgba(0,0,0,.18)';x.fillRect(k,0,3,64)}
  const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;
  roofMats=[0xb8322a,0x2e7d6b,0x1f4e79,0xc0641a,0x7a8088,0x8a2a2a,0x27632a,0xb08a2a].map(col=>new THREE.MeshLambertMaterial({color:col,map:t,side:THREE.DoubleSide}));
  flatRoof=new THREE.MeshLambertMaterial({color:0x6a6a70})}
const hash=b=>{const p=b.pts[0];return Math.abs(Math.round(p[0]*7+p[1]*13+b.h*3))};
CX.wallMat=(b,h,X)=>{houseMats(X);return wallMats[hash(b)%wallMats.length]};
CX.roofMat=(b,X)=>{houseMats(X);return b.gable?roofMats[b.gable-1]:flatRoof};
// 박공지붕: 가장 긴 벽 방향의 둘레 상자에 얹는다(네모에 가까운 작은 집만). 칸마다 모아서 한 덩어리로
const pend=new Map();
function flushRoofs(X){const THREE=X.THREE;for(const [grp,byMat] of pend){for(const [mi,arr] of byMat){if(!arr.length)continue;
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(arr,3));g.computeVertexNormals();
  const uv=[];for(let i=0;i<arr.length;i+=3)uv.push((arr[i]+arr[i+2])/2,arr[i+1]/2);g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
  grp.add(new THREE.Mesh(g,mi>=100?wallMats[mi-100]:roofMats[mi]))}}pend.clear()}
CX.building=(b,X)=>{houseMats(X);const P=b.pts,n=P.length;if(n<4||b.h>12)return false;
  let A=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n];A+=a[0]*c[1]-c[0]*a[1]}A=Math.abs(A)/2;if(A<15||A>650)return false;
  let best=0,ang=0;for(let i=0;i<n;i++){const a=P[i],c=P[(i+1)%n],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l>best){best=l;ang=Math.atan2(c[1]-a[1],c[0]-a[0])}}
  const ca=Math.cos(-ang),sa=Math.sin(-ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=p[0]*ca-p[1]*sa,v=p[0]*sa+p[1]*ca;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  if(A/((u1-u0)*(v1-v0))<.72)return false;   // ㄱ자 등 복잡한 모양은 평지붕
  const hh=hash(b),ri=hh%roofMats.length,wi=hh%wallMats.length;b.gable=ri+1;
  const o=.35,h=b.h,d=v1-v0,rise=Math.min(3.2,d*.32),cv=(v0+v1)/2,cc=Math.cos(ang),ss=Math.sin(ang);
  const W=(u,v,y)=>[u*cc-v*ss,y,u*ss+v*cc];
  const e0=W(u0-o,v0-o,h-.12),e1=W(u1+o,v0-o,h-.12),e2=W(u1+o,v1+o,h-.12),e3=W(u0-o,v1+o,h-.12),r0=W(u0-o,cv,h+rise),r1=W(u1+o,cv,h+rise);
  const g0=W(u0,v0,h),g3=W(u0,v1,h),g1=W(u1,v0,h),g2=W(u1,v1,h),q0=W(u0,cv,h+rise-.05),q1=W(u1,cv,h+rise-.05);
  let byMat=pend.get(X.CUR);if(!byMat){byMat=new Map();pend.set(X.CUR,byMat);Promise.resolve().then(()=>flushRoofs(X))}
  const put=(mi,...tris)=>{let a=byMat.get(mi);if(!a)byMat.set(mi,a=[]);for(const t of tris)for(const q of t)a.push(...q)};
  put(ri,[e0,e1,r1],[e0,r1,r0],[e3,r0,r1],[e3,r1,e2]);   // 두 비탈
  put(100+wi,[g0,q0,g3],[g1,g2,q1]);   // 박공 벽(세모)
  return false};   // 벽과 1층 상점은 엔진이 그대로 만든다
CX.init=X=>{houseMats(X);const THREE=X.THREE,R=1000,Y0=-15,Y1=300,W=4096,HC=512;
  const kx=111320*Math.cos(CITY.lat*Math.PI/180),ky=110574;
  // 각도 θ: atan2(z, x). 게임은 동쪽 +x, 북쪽 -z
  const dir=(lon,lat)=>{const x=(lon-CITY.lon)*kx,z=-(lat-CITY.lat)*ky;return [Math.atan2(z,x),Math.hypot(x,z)]};
  const col=th=>((th+Math.PI)/(2*Math.PI))*W;
  const hpx=wy=>HC-(wy-Y0)/(Y1-Y0)*HC;   // 띠 위 높이(월드) -> 그림 y
  let s=11;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
  // 부드러운 잡음(여러 겹 사인)
  const ph=[...Array(8)].map(()=>rnd()*7);
  const noise=t=>{let v=0;for(let k=0;k<8;k++)v+=Math.sin(t*(k+1)*3+ph[k])/(k+1);return v};
  const h=new Float32Array(W),snowLine=new Float32Array(W);
  const [fth]=dir(-73.0431,-49.2714);
  for(let i=0;i<W;i++){const th=i/W*2*Math.PI-Math.PI;
    let d=Math.atan2(Math.sin(th-fth),Math.cos(th-fth));   // 피츠로이 쪽에서 벗어난 각
    let v=20+11*noise(th)+3*noise(th*4);   // 둘레 낮은 언덕(갈색 초원 언덕)
    const range=Math.exp(-(d*d)/(2*0.55*0.55));   // 서북쪽 안데스 산줄기
    v+=range*(70+25*noise(th*3+1)+12*Math.abs(noise(th*23)));
    h[i]=v;snowLine[i]=95+10*noise(th*5)}
  // 봉우리 옆모습(가로·세로 모두 꼭대기 높이에 대한 비율). 피츠로이는 시안과 같은 꼴: 깎아지른 화강암 탑과 양옆 바늘봉
  const PROF={fitz:[[-210,0],[-160,-40],[-120,-70],[-104,-92],[-96,-138],[-90,-150],[-84,-124],[-72,-112],[-64,-150],[-57,-172],[-50,-150],[-42,-128],[-34,-150],[-27,-206],[-16,-230],[0,-238],[14,-232],[23,-212],[29,-168],[38,-140],[46,-152],[52,-178],[58,-152],[64,-128],[74,-122],[80,-142],[86,-120],[100,-94],[130,-66],[170,-36],[220,0]].map(([a,b])=>[a/238,-b/238]),
    torre:[[-.55,0],[-.3,.42],[-.14,.66],[-.06,.9],[0,1],[.05,.94],[.11,.7],[.2,.52],[.5,0]],
    needle:[[-.6,0],[-.2,.55],[-.05,.9],[0,1],[.06,.86],[.25,.5],[.6,0]]};
  for(const [lon,lat,el,shape] of PEAKS){const [th,dist]=dir(lon,lat),top=R*Math.tan(Math.atan((el-400)/dist)),c0=col(th),pr=PROF[shape];
    const cpu=top/R/(2*Math.PI)*W;   // 비율 1 = 몇 칸
    for(let k=0;k<pr.length-1;k++){const [xa,ya]=pr[k],[xb,yb]=pr[k+1],ia=Math.round(c0+xa*cpu),ib=Math.round(c0+xb*cpu);
      for(let q=ia;q<=ib;q++){const t=ib>ia?(q-ia)/(ib-ia):0,v=(ya+(yb-ya)*t)*top,i=((q%W)+W)%W;if(v>h[i])h[i]=v}}}
  // 그리기: 다각형으로(세로 줄무늬가 생기지 않게). 바위 → 눈 → 그늘(동쪽 비탈)
  const [c,x]=X.cnv(W,HC);x.clearRect(0,0,W,HC);
  const top=i=>hpx(h[((i%W)+W)%W]);
  x.beginPath();x.moveTo(0,HC);for(let i=0;i<=W;i++)x.lineTo(i,top(i));x.lineTo(W,HC);x.closePath();
  const g=x.createLinearGradient(0,hpx(240),0,HC);g.addColorStop(0,'#5d6678');g.addColorStop(.45,'#6a6e72');g.addColorStop(.62,'#8a7a58');g.addColorStop(1,'#6e6044');x.fillStyle=g;x.fill();
  const snowTop=i=>{const v=h[i];return v>165?Math.min(v,165+(v-165)*.15):v};   // 큰 봉우리는 높은 바위벽엔 눈이 안 붙는다
  const runs=(test,draw)=>{let s=-1;for(let i=0;i<=W;i++){const ok=i<W&&test(i);if(ok&&s<0)s=i;if(!ok&&s>=0){draw(s,i-1);s=-1}}};
  x.fillStyle='#eef2f8';
  runs(i=>h[i]>snowLine[i],(a,b)=>{x.beginPath();for(let i=a;i<=b;i++)x.lineTo(i,hpx(snowTop(i)));for(let i=b;i>=a;i--)x.lineTo(i,hpx(snowLine[i]-6*Math.abs(noise(i*.05))));x.closePath();x.fill()});
  x.fillStyle='rgba(20,24,40,.26)';
  runs(i=>h[(i+18)%W]-h[(i+W-18)%W]>2.5,(a,b)=>{x.beginPath();x.moveTo(a,HC);for(let i=a;i<=b+1;i++)x.lineTo(i,top(i));x.lineTo(b+1,HC);x.closePath();x.fill()});
  // 먼 산은 아래쪽을 옅은 안개로
  const hz=x.createLinearGradient(0,hpx(40),0,HC);hz.addColorStop(0,'rgba(200,190,170,0)');hz.addColorStop(1,'rgba(200,190,170,.35)');x.globalCompositeOperation='source-atop';x.fillStyle=hz;x.fillRect(0,0,W,HC);x.globalCompositeOperation='source-over';
  const tex=new THREE.CanvasTexture(c);tex.wrapS=THREE.RepeatWrapping;tex.anisotropy=X.aniso||1;
  // 원통 띠: 안쪽을 보게, 법선은 가운데를 향하게(빛을 받게)
  const N=256,pos=[],uv=[],nor=[],idx=[];
  for(let i=0;i<=N;i++){const th=i/N*2*Math.PI-Math.PI,cx=Math.cos(th),cz=Math.sin(th);
    for(const [y,v] of [[Y0,0],[Y1,1]]){pos.push(R*cx,y,R*cz);uv.push(i/N,v);nor.push(-cx*.6,.8,-cz*.6)}}
  for(let i=0;i<N;i++){const a=i*2;idx.push(a,a+1,a+2,a+1,a+3,a+2)}
  const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));geo.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));geo.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));geo.setIndex(idx);
  band=new THREE.Mesh(geo,new THREE.MeshLambertMaterial({map:tex,transparent:true,alphaTest:.5,side:THREE.DoubleSide,fog:false,depthWrite:false}));
  band.renderOrder=-.5;band.frustumCulled=false;X.scene.add(band);window.__mountains=band;
  const follow=()=>{if(window.__sky){band.position.x=window.__sky.position.x;band.position.z=window.__sky.position.z}requestAnimationFrame(follow)};follow();   // 시작 화면에서도 따라가게
};
return CX;
})();
