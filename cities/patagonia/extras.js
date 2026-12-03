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
CX.grassTex=tileTex=>tileTex(x=>{x.fillStyle='#4e4a2a';x.fillRect(0,0,256,256);   // 마른 풀(초원·렝가 숲 바닥)
  for(let i=0;i<6000;i++){const r=Math.random();x.fillStyle=r<.45?'rgba(40,35,15,.2)':r<.8?'rgba(200,190,120,.14)':'rgba(90,110,50,.25)';x.fillRect(Math.random()*256,Math.random()*256,1.5,2.5)}});
CX.walkTex=tileTex=>tileTex(x=>{x.fillStyle='#5c5240';x.fillRect(0,0,256,256);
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
CX.init=X=>{houseMats(X);try{stationInit(X)}catch(e){console.warn('station',e)}try{guanacoInit(X)}catch(e){console.warn('guanaco',e)}const THREE=X.THREE,R=1000,Y0=-15,Y1=300,W=4096,HC=512;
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
/* ================= 하늘: 실제 해 뜨고 지는 시각에 맞추기 =================
   엔진 하늘(TOD)은 해가 약 6.4시에 뜨고 18.8시에 진다고 그린다. 엘 찰텐 12월은 5시 반쯤 뜨고 밤 10시쯤 지므로,
   오늘 날짜의 실제 일출·일몰을 계산해(태양 적위, 대기 굴절 포함) 엔진 시각으로 바꿔 넘긴다. 화면 시계는 실제 시각 그대로 */
const SUN=(()=>{const d=new Date(),N=Math.floor((d-new Date(d.getFullYear(),0,0))/864e5),R=Math.PI/180;
  const g=2*Math.PI/365*(N-1),dec=.006918-.399912*Math.cos(g)+.070257*Math.sin(g)-.006758*Math.cos(2*g)+.000907*Math.sin(2*g);
  const eot=229.18*(.000075+.001868*Math.cos(g)-.032077*Math.sin(g)-.014615*Math.cos(2*g)-.040849*Math.sin(2*g));   // 균시차(분)
  const phi=CITY.lat*R,cw=(Math.sin(-.833*R)-Math.sin(phi)*Math.sin(dec))/(Math.cos(phi)*Math.cos(dec)),w=Math.acos(Math.max(-1,Math.min(1,cw)))/R/15;
  const noon=12+(-3*15-CITY.lon)/15-eot/60;   // 아르헨티나 표준시 UTC-3
  return {rise:noon-w,set:noon+w}})();
CX.sun=SUN;
CX.skyHour=h=>{const {rise,set}=SUN,ER=6.4,ES=18.8;
  if(h>=rise&&h<=set)return ER+(h-rise)/(set-rise)*(ES-ER);
  const n=(h<rise?h+24:h)-set,len=24-(set-rise);return (ES+n/len*(24-(ES-ER)))%24};
// 안개: 도시용 보랏빛 대신 낮에는 흙먼지 빛, 맑은 공기라 조금 더 멀리
const mixN=(a,b,t)=>{const r=(a>>16&255)+((b>>16&255)-(a>>16&255))*t,g=(a>>8&255)+((b>>8&255)-(a>>8&255))*t,bb=(a&255)+((b&255)-(a&255))*t;return (r<<16)|(g<<8)|bb};
CX.env=k=>{const day=Math.max(0,Math.min(1,(k.hi-.75)/.8));k.fog=mixN(k.fog,0xb9ae96,.6*day);k.far=k.far*(1+.25*day)};

/* ================= 바람 (시안 1안) =================
   Open-Meteo 실시간 바람(엔진 ENV.wind: 속도·방위·돌풍)으로 달리는 차를 옆으로 민다. 돌풍은 6~16초마다 1.6초 동안 세게
   시험: ?wind=62,270,88 (서풍 62km/h, 돌풍 88) */
const W={gT:4,gLeft:0,gAmp:0,toastT:0,el:null};
function hud(){if(W.el)return W.el;const mw=document.getElementById('miniwrap');if(!mw)return null;
  const st=document.createElement('style');st.textContent=`#pgPanel{display:flex;flex-direction:column;gap:4px;font:700 11px var(--f-num);color:#e8f2ff;text-shadow:0 1px 3px #000;pointer-events:none}
#pgPanel .row{display:flex;align-items:center;gap:6px;background:var(--glass);border:1px solid var(--line);border-radius:10px;padding:3px 8px;width:max-content}
#pgPanel svg{width:18px;height:18px;flex:none}#pgPanel b{color:#fff;font-size:13px}#pgPanel i{font-style:normal;color:#ff9a6a}
#pgPanel .fb{width:70px;height:7px;border:1px solid #ffcf6e;border-radius:2px;overflow:hidden}#pgPanel .fb u{display:block;height:100%;background:#ffcf6e}
#pgPanel .fl{color:#ffcf6e}#pgPanel.low .fb u{background:#ff5a4a}#pgPanel.low .fl{color:#ff7a6a}`;document.head.append(st);
  const d=document.createElement('div');d.id='pgPanel';
  d.innerHTML=`<div class="row" id="pgWind"><svg viewBox="-10 -10 20 20"><g><path d="M0,-8 L4.5,1.5 L1.2,0 L1.2,8 L-1.2,8 L-1.2,0 L-4.5,1.5Z" fill="#cfe9ff"/></g></svg><span>WIND <b>--</b></span></div>
<div class="row"><span class="fl">FUEL</span><span class="fb"><u style="width:100%"></u></span><span class="fs"></span></div>`;
  mw.insertAdjacentElement('afterend',d);W.el=d;W.arrow=d.querySelector('g');W.path=d.querySelector('path');W.txt=d.querySelector('#pgWind span');W.fu=d.querySelector('.fb u');W.fs=d.querySelector('.fs');return d}
function windTick(dt,T){const P=T.player,wd=T.ENV.wind;W.gT-=dt;
  if(W.gT<=0&&wd){W.gT=6+Math.random()*10;W.gLeft=1.6;W.gAmp=Math.max(0,(wd.g||wd.s)-wd.s)}
  let g=0;if(W.gLeft>0){W.gLeft-=dt;g=Math.sin(Math.PI*(1-W.gLeft/1.6))*W.gAmp}
  const sp=Math.hypot(P.vx,P.vz),kmh=wd?wd.s+g:0,b=((wd?wd.d:0)+180)*Math.PI/180,wx=Math.sin(b),wz=-Math.cos(b);   // 바람이 불어 가는 쪽(동쪽 +x, 북쪽 -z)
  if(wd&&!T.onFoot&&sp>2){const ms=kmh/3.6,k=(.1+.28*(g/(kmh||1)))*Math.min(1,sp/12);P.vx+=wx*ms*k*dt;P.vz+=wz*ms*k*dt;
    if(g>30&&W.gLeft>1.2&&W.toastT<=0&&sp>10){W.toastT=50;T.shake=.25;T.toast('Gust! Crosswind',`The wind pushes the car · ${Math.round(kmh)} km/h`,pick(['Hold the wheel, Kay. Hold it.','Whoa! This wind wants my car.','Patagonia says hello.']))}}
  W.toastT-=dt;
  const d=hud();if(!d)return;
  if(!wd){W.txt.innerHTML='WIND <b>--</b>';return}
  // 평소엔 바람 세기(돌풍 최대는 작게), 돌풍 중엔 주황 GUST
  const fx=Math.sin(P.h),fz=Math.cos(P.h),f=wx*fx+wz*fz,r=wx*-fz+wz*fx,ang=Math.atan2(r,f)*180/Math.PI;   // 차 앞이 위
  W.arrow.setAttribute('transform',`rotate(${ang.toFixed(0)})`);W.path.setAttribute('fill',g>8?'#ff9a6a':'#cfe9ff');
  const t=`WIND <b>${Math.round(wd.s)}</b> km/h${g>8?` <i>GUST ${Math.round(kmh)}</i>`:wd.g>wd.s+5?` · gust ${Math.round(wd.g)}`:''}`;if(t!==W.t){W.t=t;W.txt.innerHTML=t}}
const pick=a=>a[Math.floor(Math.random()*a.length)];

/* ================= 연료와 주유소 (시안 1·3안) =================
   마을에 주유소가 하나뿐(실제 자리: OSM amenity=fuel, RP 41가). 한 통으로 약 7km, 부스터는 두 배로 먹는다.
   다 떨어지면 시속 25km까지만. 주유소 둘레 24m 안에 멈추면 초당 30%씩 채우고 1%에 $0.8 (돈이 모자라면 30%까지는 그냥 넣어 줌) */
const FUEL_KEY='ca-fuel-'+CITY.id,FUEL_LL=[-72.87101,-49.33930];
const F={v:100,low:false,out:false,st:null,saveT:0,last:null};
try{const o=JSON.parse(localStorage.getItem(FUEL_KEY)||'null');if(o&&typeof o.v==='number')F.v=Math.max(25,Math.min(100,o.v))}catch(e){}
CX.fuel=F;
function stationInit(X){const THREE=X.THREE;let [nx,nz]=X.LL(FUEL_LL[0],FUEL_LL[1]);
  // 주유소 점에서 가장 가까운 차도 점(R0)을 찾고, 거기서 점 쪽으로 13m 떨어진 차도 밖 땅에 지붕을 세운다
  let R0=null;for(let r=0;r<90&&!R0;r+=2)for(let a=0;a<6.28;a+=.13){const x=nx+Math.cos(a)*r,z=nz+Math.sin(a)*r;if(X.roadD(x,z)>.5){R0=[x,z];break}}
  let best=null,bd=1e9;if(R0)for(let a=0;a<6.28;a+=.1){const x=R0[0]+Math.cos(a)*13,z=R0[1]+Math.sin(a)*13;if(X.roadD(x,z)<-4&&!X.inBuilding(x,z,3)){const d=Math.hypot(x-nx,z-nz);if(d<bd){bd=d;best=[x,z]}}}
  if(R0){nx=R0[0];nz=R0[1]}
  const [cx,cz]=best||[nx+10,nz];F.st={x:cx,z:cz,nx,nz};
  let ang=0;{let m=-1e9;for(let a=0;a<6.28;a+=.2){const d=X.roadD(cx+Math.cos(a)*9,cz+Math.sin(a)*9);if(d>m){m=d;ang=a}}}   // 차도 쪽 방향
  const g=new THREE.Group();g.position.set(cx,0,cz);g.rotation.y=-ang;
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),box=(w,h,d,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);g.add(o);return o};
  const white=L(0xf2f2ee),red=L(0xc8261e),grey=L(0x5a5a60);
  for(const [px,pz] of [[-4,-2.6],[4,-2.6],[-4,2.6],[4,2.6]])box(.35,4.6,.35,grey,px,2.3,pz);
  box(11,.7,7.5,white,0,4.9,0);box(11.1,.32,7.6,red,0,4.62,0);
  const glow=new THREE.Mesh(new THREE.PlaneGeometry(10.4,7),new THREE.MeshBasicMaterial({color:0xfff1c8,transparent:true,opacity:.55}));glow.rotation.x=Math.PI/2;glow.position.y=4.52;g.add(glow);F.glow=glow;
  for(const pz of [-1.4,1.4]){box(.9,1.7,.6,red,0,.85,pz);box(.92,.5,.62,white,0,1.45,pz)}
  box(14,.12,11,L(0x8a8a86),0,.05,0);   // 콘크리트 바닥
  box(3.2,1.8,3.2,L(0xe8e0cc),-1,0,-7.2).position.y=1.4;   // 작은 가게
  // 간판 기둥: COMBUSTIBLE
  const [c,x]=X.cnv(256,128);x.fillStyle='#c8261e';x.fillRect(0,0,256,128);x.fillStyle='#fff';x.fillRect(6,6,244,116);x.fillStyle='#c8261e';x.font='900 30px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('COMBUSTIBLE',128,46);x.font='bold 26px Arial,sans-serif';x.fillStyle='#222';x.fillText('24 H',128,92);
  const sm=new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c),emissive:0x332222});
  box(.3,6.5,.3,grey,6.8,3.25,3.6);const sg=box(2.6,1.3,.2,sm,6.8,6.4,3.6);sg.rotation.y=Math.PI/2;
  X.scene.add(g);CX.solids=(CX.solids||[]).concat([[cx,cz,1.2]])}
function fuelTick(dt,T){const P=T.player,sp=Math.hypot(P.vx,P.vz),d=hud();
  if(!T.onFoot&&T.running){F.v=Math.max(0,F.v-sp*dt/7000*100*(T.boosting?2:1));
    if(F.v<=0){const m=7;if(sp>m){P.vx*=m/sp;P.vz*=m/sp}if(!F.out){F.out=true;T.toast('Out of fuel','Crawl to the station · minimap ⛽','Running on fumes. Great.')}}
    else F.out=false;
    if(F.v<20&&!F.low){F.low=true;T.toast('Low fuel','Next station: the minimap ⛽',pick(['Fuel light. Of course. Out here.','Gas. I need gas.']))}
    if(F.v>30)F.low=false}
  if(F.st&&!T.onFoot&&sp<1.5&&F.v<99.5&&(Math.hypot(P.x-F.st.x,P.z-F.st.z)<24||Math.hypot(P.x-F.st.nx,P.z-F.st.nz)<16)){
    const add=Math.min(100-F.v,30*dt),cost=add*.8;
    if(T.cash>=cost){T.cash=T.cash-cost;F.v+=add;F.fill=1}else if(F.v<30){F.v+=add;F.fill=1}
    if(F.v>=99.5){F.v=100;T.toast('Tank full','Back on the road',pick(['Full tank. Now where?','Okay, Patagonia. Round two.']));T.sfx('cash')}}
  else F.fill=0;
  if((F.saveT-=dt)<=0){F.saveT=3;try{localStorage.setItem(FUEL_KEY,JSON.stringify({v:F.v}))}catch(e){}}
  if(d){const w=F.v.toFixed(0)+'%';if(w!==F.last){F.last=w;W.fu.style.width=w;d.classList.toggle('low',F.v<20)}const s=F.fill?'FUELING':F.v<20?'LOW':'';if(s!==W.fsT){W.fsT=s;W.fs.textContent=s}}}

/* ================= 과나코 (시안 1·3안) =================
   마을 밖 초원에 36마리(3~5마리 무리). 풀을 뜯다가 천천히 걷는다. 마을 밖을 달리면 25~45초마다 한 마리가 앞 길을 건너고,
   부딪치면 과나코는 놀라 달아나고 차는 속도를 잃는다(다치는 장면 없음) */
const G=[],GN=36;let GM=null,GX=null,crossT=20;
function guanacoInit(X){const THREE=X.THREE;GX=X;
  const fur=new THREE.MeshLambertMaterial({color:0xb7773c}),belly=new THREE.MeshLambertMaterial({color:0xeee4d2}),face=new THREE.MeshLambertMaterial({color:0x5e5048});
  const part=(geo,m)=>{const im=new THREE.InstancedMesh(geo,m,GN);im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);im.frustumCulled=false;X.scene.add(im);return im};
  // 뼈대(보이지 않는 틀): 몸 → 목 → 머리, 다리 넷
  const root=new THREE.Object3D(),body=new THREE.Object3D(),bel=new THREE.Object3D(),neck=new THREE.Object3D(),neckM=new THREE.Object3D(),head=new THREE.Object3D(),tail=new THREE.Object3D();
  body.position.set(0,1.3,0);bel.position.set(0,-.36,0);root.add(body);body.add(bel);
  neck.position.set(0,.2,.66);body.add(neck);neckM.position.set(0,.5,0);neck.add(neckM);head.position.set(0,1.02,.1);neck.add(head);tail.position.set(0,.12,-.72);body.add(tail);
  const legs=[[-.22,.55],[.22,.55],[-.22,-.55],[.22,-.55]].map(([x,z])=>{const hip=new THREE.Object3D();hip.position.set(x,-.3,z);body.add(hip);const m=new THREE.Object3D();m.position.y=-.5;hip.add(m);return {hip,m}});
  GM={root,body,bel,neck,neckM,head,tail,legs,
    im:{body:part(new THREE.BoxGeometry(.62,.72,1.55),fur),bel:part(new THREE.BoxGeometry(.56,.12,1.3),belly),neck:part(new THREE.BoxGeometry(.24,1.05,.28),fur),
      head:part(new THREE.BoxGeometry(.22,.26,.46),face),tail:part(new THREE.BoxGeometry(.14,.32,.14),fur),legs:[0,1,2,3].map(()=>part(new THREE.BoxGeometry(.14,1.0,.14),fur))}};
  // 자리: 지도 범위 안, 마을(원점) 450m 밖, 차도 4m 밖
  const MT=window.CITY_MAP,bx=MT.box.map(v=>v/10);let s=5;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let tries=0;G.length<GN&&tries<4000;tries++){const x=bx[0]+r()*(bx[2]-bx[0]),z=bx[1]+r()*(bx[3]-bx[1]);if(Math.hypot(x,z)<450||X.roadD(x,z)>-4)continue;
    const n=Math.min(GN-G.length,3+Math.floor(r()*3));for(let k=0;k<n;k++){const gx=x+(r()-.5)*24,gz=z+(r()-.5)*24;if(X.roadD(gx,gz)>-3)continue;G.push({x:gx,z:gz,h:r()*6.28,st:'graze',t:r()*8,ph:r()*6,sp:0})}}
  while(G.length<GN)G.push({x:9e3,z:9e3,h:0,st:'graze',t:9,ph:0,sp:0});
  window.__guanacos=G}
function guanacoTick(dt,T){if(!GM)return;const P=T.player,X=GX,spP=Math.hypot(P.vx,P.vz);
  // 길 건너기: 마을 밖을 달릴 때, 70m 앞이 차도면 옆 14m에서 한 마리를 건너게
  crossT-=dt;if(crossT<=0&&!T.onFoot&&spP>8&&Math.hypot(P.x,P.z)>550){crossT=25+Math.random()*20;
    const fx=Math.sin(P.h),fz=Math.cos(P.h),ax=P.x+fx*70,az=P.z+fz*70;
    if(X.roadD(ax,az)>0){let b=null,bd=-1;for(const q of G){if(q.st==='cross')continue;const d=Math.hypot(q.x-P.x,q.z-P.z);if(d>bd&&d>150){bd=d;b=q}}   // 화면 밖 먼 놈을 데려온다
      if(b){const sd=Math.random()<.5?1:-1;b.x=ax+fz*14*sd;b.z=az-fx*14*sd;b.h=Math.atan2(-fz*sd,fx*sd);b.st='cross';b.t=18;b.sp=1.7;
        T.toast('Guanaco crossing','Slow down',pick(["Hey, it's a guanaco! Hi, buddy.",'Llama? No, guanaco. Wild one.']))}}}
  const {root,body,neck,head,tail,legs,im}=GM;
  for(let i=0;i<G.length;i++){const q=G[i];q.t-=dt;
    if(q.st==='graze'&&q.t<=0){q.st='walk';q.t=3+Math.random()*5;q.h+=(Math.random()-.5)*1.6;q.sp=.9}
    else if(q.st==='walk'&&q.t<=0){q.st='graze';q.t=5+Math.random()*10;q.sp=0}
    else if((q.st==='flee'||q.st==='cross')&&q.t<=0){q.st='graze';q.t=4;q.sp=0}
    if(q.st==='walk'&&X.roadD(q.x+Math.sin(q.h)*2,q.z+Math.cos(q.h)*2)>-2)q.h+=Math.PI;   // 산책 중엔 차도로 안 들어감
    q.x+=Math.sin(q.h)*q.sp*dt;q.z+=Math.cos(q.h)*q.sp*dt;q.ph+=dt*q.sp*3.2;
    // 차와 부딪침
    const d=Math.hypot(q.x-P.x,q.z-P.z);
    if(!T.onFoot&&d<2.4&&spP>4&&q.st!=='flee'){q.st='flee';q.t=4;q.sp=9;q.h=Math.atan2(q.x-P.x,q.z-P.z);P.vx*=.45;P.vz*=.45;T.shake=.5;T.sfx('crash');
      T.toast('Whoa, guanaco!','It ran off, unhurt · you lost speed',pick(['Sorry! Sorry, buddy!','Okay, that was close.']))}
    else if(q.st!=='flee'&&d<9&&spP>6&&q.st!=='cross'){q.st='flee';q.t=3;q.sp=7;q.h=Math.atan2(q.x-P.x,q.z-P.z)}   // 가까이 오면 놀라서 뜀
    root.position.set(q.x,0,q.z);root.rotation.y=q.h;
    const sw=q.sp>0?Math.sin(q.ph)*Math.min(.6,q.sp*.12):0,graze=q.st==='graze'?1:0;
    neck.rotation.x=graze?2.35+Math.sin(q.t*1.3)*0.06:.22+Math.min(.5,q.sp*.06);head.rotation.x=graze?-.9:-.25;   // 풀 뜯을 땐 목을 앞아래로(머리가 땅에)tail.rotation.x=.4+sw*.3;
    body.position.y=1.3+Math.abs(sw)*.06;
    legs[0].hip.rotation.x=sw;legs[3].hip.rotation.x=sw;legs[1].hip.rotation.x=-sw;legs[2].hip.rotation.x=-sw;
    root.updateMatrixWorld(true);
    im.body.setMatrixAt(i,body.matrixWorld);im.bel.setMatrixAt(i,GM.bel.matrixWorld);im.neck.setMatrixAt(i,GM.neckM.matrixWorld);im.head.setMatrixAt(i,head.matrixWorld);im.tail.setMatrixAt(i,tail.matrixWorld);
    legs.forEach((l,k)=>im.legs[k].setMatrixAt(i,l.m.matrixWorld))}
  for(const k of ['body','bel','neck','head','tail'])im[k].instanceMatrix.needsUpdate=true;for(const l of im.legs)l.instanceMatrix.needsUpdate=true}

// 미니맵: 주유소 ⛽ (연료 25% 아래면 멀리 있어도 가장자리에 방향 표시)
CX.mini=(ctx,P2,C,act)=>{if(!F.st)return;let [x,y]=P2(F.st.x,F.st.z);const dx=x-C,dy=y-C,dd=Math.hypot(dx,dy);
  if(dd>C-12){if(F.v>=25)return;x=C+dx/dd*(C-14);y=C+dy/dd*(C-14)}
  ctx.fillStyle=F.v<25?'#ff5a4a':'#ffb347';ctx.strokeStyle='#fff';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.stroke();
  ctx.fillStyle='#1a1a1a';ctx.fillRect(x-4.5,y-5.5,6,11);ctx.fillStyle='#fff';ctx.fillRect(x-3.3,y-4,3.6,3);ctx.strokeStyle='#1a1a1a';ctx.lineWidth=1.6;ctx.beginPath();ctx.moveTo(x+1.5,y-3);ctx.lineTo(x+4.5,y-1);ctx.lineTo(x+4.5,y+4);ctx.stroke()};
CX.locExtra=(x,z)=>F.st&&Math.hypot(x-F.st.x,z-F.st.z)<40?' · ⛽ Fuel':'';

CX.tick=(dt,T)=>{CX.me=T.player;windTick(dt,T);fuelTick(dt,T);guanacoTick(dt,T)};
return CX;
})();
