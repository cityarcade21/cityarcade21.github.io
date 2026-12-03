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
CX.init=X=>{houseMats(X);try{stationInit(X)}catch(e){console.warn('station',e)}try{guanacoInit(X)}catch(e){console.warn('guanaco',e)}try{gravelInit(X)}catch(e){console.warn('gravel',e)}try{starsInit(X)}catch(e){console.warn('stars',e)}const THREE=X.THREE,R=1000,Y0=-15,Y1=300,W=4096,HC=512;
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
  // 노을빛(알펜글로): 해 뜰 무렵·질 무렵(하늘 시각 5.6~7.4, 17.6~19.6) 산이 붉게 물든다. 하늘 시각은 CX.skyHour(실제 일출·일몰 기준)
  const QH=new URLSearchParams(location.search).get('hour'),mat=band.material,gcol=new THREE.Color(),warm=new THREE.Color(0xffa08a);let glT=0;
  const realHour=()=>{if(QH!==null)return +QH;try{const p=new Intl.DateTimeFormat('en-US',{timeZone:CITY.tz,hour12:false,hour:'2-digit',minute:'2-digit'}).formatToParts(new Date());return (+p.find(v=>v.type==='hour').value%24)+(+p.find(v=>v.type==='minute').value)/60}catch(e){return 12}};
  const glow=()=>{const h=CX.skyHour(realHour()),f=(a,b,c)=>h<a||h>c?0:h<b?(h-a)/(b-a):(c-h)/(c-b);return Math.max(f(17.6,18.7,19.6),f(5.6,6.5,7.4))};
  const follow=()=>{if(window.__sky){band.position.x=window.__sky.position.x;band.position.z=window.__sky.position.z}
    if((glT-=1)<=0){glT=60;const g=glow();gcol.setRGB(1,1,1).lerp(warm,g*.85);mat.color.copy(gcol);mat.emissive.setRGB(.22*g,.06*g,.05*g);CX.glow=g}   // 1초쯤마다
    requestAnimationFrame(follow)};follow();   // 시작 화면에서도 따라가게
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
  if(wd&&!T.onFoot&&sp>2){const ms=kmh/3.6,k=(.05+.14*(g/(kmh||1)))*Math.min(1,sp/12);   // 2026-12-03 사용자 선택으로 절반(예전 .1+.28)P.vx+=wx*ms*k*dt;P.vz+=wz*ms*k*dt;
    if(g>30&&W.gLeft>1.2&&W.toastT<=0&&sp>10){W.toastT=50;T.shake=.25;T.toast('Gust! Crosswind',`The wind pushes the car · ${Math.round(kmh)} km/h`,say('pg_wind',[0,1,2,3,4]))}}
  W.toastT-=dt;
  const d=hud();if(!d)return;
  if(!wd){W.txt.innerHTML='WIND <b>--</b>';return}
  // 평소엔 바람 세기(돌풍 최대는 작게), 돌풍 중엔 주황 GUST
  const fx=Math.sin(P.h),fz=Math.cos(P.h),f=wx*fx+wz*fz,r=wx*-fz+wz*fx,ang=Math.atan2(r,f)*180/Math.PI;   // 차 앞이 위
  W.arrow.setAttribute('transform',`rotate(${ang.toFixed(0)})`);W.path.setAttribute('fill',g>8?'#ff9a6a':'#cfe9ff');
  const t=`WIND <b>${Math.round(wd.s)}</b> km/h${g>8?` <i>GUST ${Math.round(kmh)}</i>`:wd.g>wd.s+5?` · gust ${Math.round(wd.g)}`:''}`;if(t!==W.t){W.t=t;W.txt.innerHTML=t}}
const pick=a=>a[Math.floor(Math.random()*a.length)];
// 케이 대사: 엔진 LINES의 엘 찰텐 줄(pg_wind 등). 엔진 TICK.kay가 고르고, toast에 넘기면 35%는 목소리(sfx/kay/pg_*_번호.mp3)
const say=(k,idx)=>CX.T&&CX.T.kay?CX.T.kay(k,idx):'';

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
    if(F.v<=0){const m=7;if(sp>m){P.vx*=m/sp;P.vz*=m/sp}if(!F.out){F.out=true;T.toast('Out of fuel','Crawl to the station · minimap ⛽',say('pg_fuel',[2]))}}
    else F.out=false;
    if(F.v<20&&!F.low){F.low=true;T.toast('Low fuel','Next station: the minimap ⛽',say('pg_fuel',[0,1]))}
    if(F.v>30)F.low=false}
  if(F.st&&!T.onFoot&&sp<1.5&&F.v<99.5&&(Math.hypot(P.x-F.st.x,P.z-F.st.z)<24||Math.hypot(P.x-F.st.nx,P.z-F.st.nz)<16)){
    const add=Math.min(100-F.v,30*dt),cost=add*.8;
    if(T.cash>=cost){T.cash=T.cash-cost;F.v+=add;F.fill=1}else if(F.v<30){F.v+=add;F.fill=1}
    if(F.v>=99.5){F.v=100;T.toast('Tank full','Back on the road',say('pg_fuel',[3,4]));T.sfx('cash')}}
  else F.fill=0;
  if((F.saveT-=dt)<=0){F.saveT=3;try{localStorage.setItem(FUEL_KEY,JSON.stringify({v:F.v}))}catch(e){}}
  if(d){const w=F.v.toFixed(0)+'%';if(w!==F.last){F.last=w;W.fu.style.width=w;d.classList.toggle('low',F.v<20)}const s=F.fill?'FUELING':F.v<20?'LOW':'';if(s!==W.fsT){W.fsT=s;W.fs.textContent=s}}}

/* ================= 과나코 (시안 1·3안) =================
   마을 밖 초원에 36마리(3~5마리 무리). 풀을 뜯다가 천천히 걷는다. 마을 밖을 달리면 25~45초마다 한 마리가 앞 길을 건너고,
   부딪치면 과나코는 놀라 달아나고 차는 속도를 잃는다(다치는 장면 없음) */
const G=[],GN=36;let GM=null,GX=null,crossT=20;
function guanacoInit(X){const THREE=X.THREE;GX=X;
  const fur=new THREE.MeshLambertMaterial({color:0xb7773c}),belly=new THREE.MeshLambertMaterial({color:0xeee4d2}),face=new THREE.MeshLambertMaterial({color:0x5e5048});
  const ell=(a,b,c,ox=0,oy=0,oz=0)=>new THREE.SphereGeometry(1,12,8).scale(a,b,c).translate(ox,oy,oz);   // 둥근 몸(타원체)
  const part=(geo,m)=>{const im=new THREE.InstancedMesh(geo,m,GN);im.instanceMatrix.setUsage(THREE.DynamicDrawUsage);im.frustumCulled=false;X.scene.add(im);return im};
  // 뼈대(보이지 않는 틀): 몸 → 목 → 머리, 다리 넷
  const root=new THREE.Object3D(),body=new THREE.Object3D(),bel=new THREE.Object3D(),neck=new THREE.Object3D(),neckM=new THREE.Object3D(),head=new THREE.Object3D(),tail=new THREE.Object3D();
  body.position.set(0,1.3,0);bel.position.set(0,-.2,0);root.add(body);body.add(bel);
  neck.position.set(0,.2,.66);body.add(neck);neckM.position.set(0,.5,0);neck.add(neckM);head.position.set(0,1.02,.1);neck.add(head);tail.position.set(0,.12,-.72);body.add(tail);
  const legs=[[-.22,.55],[.22,.55],[-.22,-.55],[.22,-.55]].map(([x,z])=>{const hip=new THREE.Object3D();hip.position.set(x,-.3,z);body.add(hip);const m=new THREE.Object3D();m.position.y=-.5;hip.add(m);return {hip,m}});
  GM={root,body,bel,neck,neckM,head,tail,legs,
    im:{body:part(ell(.34,.38,.82),fur),bel:part(ell(.27,.1,.62,0,-.16),belly),neck:part(new THREE.CylinderGeometry(.09,.13,1.1,8),fur),
      head:part(ell(.12,.13,.25,0,0,.06),face),tail:part(ell(.07,.16,.07,0,-.05),fur),legs:[0,1,2,3].map(()=>part(new THREE.CylinderGeometry(.055,.075,1.0,6),fur)),ears:part(new THREE.ConeGeometry(.04,.16,4).translate(0,.17,-.06),face)}};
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
        guanacoCall(T,30);T.toast('Guanaco crossing','Slow down',say('pg_guanaco',[0,1,2]))}}}
  const {root,body,neck,head,tail,legs,im}=GM;
  for(let i=0;i<G.length;i++){const q=G[i];q.t-=dt;
    if(q.st==='graze'&&q.t<=0){q.st='walk';q.t=3+Math.random()*5;q.h+=(Math.random()-.5)*1.6;q.sp=.9}
    else if(q.st==='walk'&&q.t<=0){q.st='graze';q.t=5+Math.random()*10;q.sp=0}
    else if((q.st==='flee'||q.st==='cross')&&q.t<=0){q.st='graze';q.t=4;q.sp=0}
    if(q.st==='walk'&&X.roadD(q.x+Math.sin(q.h)*2,q.z+Math.cos(q.h)*2)>-2)q.h+=Math.PI;   // 산책 중엔 차도로 안 들어감
    q.x+=Math.sin(q.h)*q.sp*dt;q.z+=Math.cos(q.h)*q.sp*dt;q.ph+=dt*q.sp*3.2;
    // 차와 부딪침
    const d=Math.hypot(q.x-P.x,q.z-P.z);
    if(!T.onFoot&&d<2.4&&spP>4&&q.st!=='flee'){guanacoCall(T,0);q.st='flee';q.t=4;q.sp=9;q.h=Math.atan2(q.x-P.x,q.z-P.z);P.vx*=.45;P.vz*=.45;T.shake=.5;T.sfx('crash');
      T.toast('Whoa, guanaco!','It ran off, unhurt · you lost speed',say('pg_guanaco',[3,4]))}
    else if(q.st!=='flee'&&d<9&&spP>6&&q.st!=='cross'){if(Math.random()<.5)guanacoCall(T,d);q.st='flee';q.t=3;q.sp=7;q.h=Math.atan2(q.x-P.x,q.z-P.z)}   // 가까이 오면 놀라서 뜀
    root.position.set(q.x,0,q.z);root.rotation.y=q.h;
    const sw=q.sp>0?Math.sin(q.ph)*Math.min(.6,q.sp*.12):0,graze=q.st==='graze'?1:0;
    neck.rotation.x=graze?2.35+Math.sin(q.t*1.3)*0.06:.22+Math.min(.5,q.sp*.06);head.rotation.x=graze?-.9:-.25;   // 풀 뜯을 땐 목을 앞아래로(머리가 땅에)tail.rotation.x=.4+sw*.3;
    body.position.y=1.3+Math.abs(sw)*.06;
    legs[0].hip.rotation.x=sw;legs[3].hip.rotation.x=sw;legs[1].hip.rotation.x=-sw;legs[2].hip.rotation.x=-sw;
    root.updateMatrixWorld(true);
    im.body.setMatrixAt(i,body.matrixWorld);im.bel.setMatrixAt(i,GM.bel.matrixWorld);im.neck.setMatrixAt(i,GM.neckM.matrixWorld);im.head.setMatrixAt(i,head.matrixWorld);im.ears.setMatrixAt(i,head.matrixWorld);im.tail.setMatrixAt(i,tail.matrixWorld);
    legs.forEach((l,k)=>im.legs[k].setMatrixAt(i,l.m.matrixWorld))}
  for(const k of ['body','bel','neck','head','tail','ears'])im[k].instanceMatrix.needsUpdate=true;for(const l of im.legs)l.instanceMatrix.needsUpdate=true}

/* ================= 자갈길 (시안 1안 RIPIO) =================
   OSM에서 surface가 자갈·흙·다짐인 차도(tools/patagonia/gravel.py가 아래 목록을 채움): [반폭(0.1m), x0,z0,x1,z1,...]
   자갈 무늬 띠를 차도 위에 덮고, 그 위(또는 차도 밖 흙)를 달리면 미끄러지고 덜컹이며 뒤로 먼지가 날린다(먼지는 바람 따라) */
const GRAVEL=/*GRAVEL*/[[35,-3129,2785,-2871,2923,-2758,2990,-2395,3362,-2011,3730,-1895,3846],[35,-2050,2600,-1438,1699,-843,794,-790,716,-707,587],[35,3125,-615,3091,-651,2294,-1508,1777,-2203,1586,-2469,1383,-2754],[35,-1456,-4060,-1519,-4023,-2235,-3569,-2326,-3529,-2383,-3512,-2436,-3519,-2482,-3563,-2548,-3660,-2701,-3923,-2964,-4376,-3281,-4881,-3731,-5651,-4103,-6240,-4205,-6393,-4297,-6535,-4344,-6617,-4392,-6739,-4440,-6867,-4706,-7674],[35,-3731,-5651,-2917,-6174,-2854,-6212],[35,238,-1451,146,-1319,-445,-451,-1045,394,-1060,414],[35,-1198,2299,-699,2821,-635,2889],[35,-1170,3448,-1182,3433,-1766,2802,-2050,2600,-2670,2171],[35,2067,2299,2090,2274,3095,1347,3571,905,4454,87,4481,65,4518,42,4565,20],[32.5,-3146,4484,-2802,4244,-2410,3998,-2162,3854,-1895,3846],[35,-4501,-9090,-4583,-9102,-5913,-9302],[35,-6019,-8448,-5980,-8340,-5854,-8105,-5440,-7498,-5373,-7419,-4638,-6093,-4618,-6023,-4611,-5983],[35,-5373,-7419,-4706,-7674,-4055,-7939,-3997,-7963],[35,-4611,-5983,-4559,-5228,-4387,-4182,-4356,-3971,-4348,-3896,-4348,-3824,-4410,-3569,-4432,-3446,-4434,-3323,-4421,-3262,-4285,-2684,-4252,-2592,-4205,-2528],[32.5,-580,-3875,-441,-3829,-400,-3806,-372,-3770,-189,-3420,-180,-3375,-186,-3330,-219,-3284,-701,-2991,-738,-2964],[32.5,-386,-4683,-412,-4322,-438,-4283,-679,-4182,-1286,-3929,-1354,-3904],[35,1383,-2754,1316,-2810,1227,-2821,1158,-2806,1053,-2739,-69,-2023,-111,-1996],[35,-376,764,-353,731,648,-668,730,-783],[35,3571,905,2997,230,2646,-169],[35,-4038,-2407,-4643,-1602,-4894,-1302,-5151,-980,-5461,-582,-5787,-161],[35,-4894,-1302,-4177,-716,-3677,-282],[35,-3308,-662,-3387,-509,-3421,-456,-3482,-396,-3544,-351,-3677,-282,-3807,-201,-3896,-127,-3966,-53,-4033,51,-4092,187,-4136,336,-4152,444,-4161,654,-4159,875,-4154,1142,-4219,1192,-4269,1212,-4350,1232],[35,3845,-1279,3806,-1313,3590,-1510,3494,-1578,3132,-1808,2800,-2012],[35,-2822,1003,-2804,975,-2744,886,-2211,83,-2166,20,-2099,-90],[35,-3513,648,-3459,567,-2910,-256],[35,-2129,1347,-1518,438,-1464,367,-1407,242],[35,-4611,-5983,-4103,-6240],[35,-3308,-662,-3273,-738,-3184,-914,-3130,-995,-3031,-1098,-2799,-1293,-2673,-1369,-2562,-1433,-2414,-1501,-2007,-1634],[35,-2007,-1634,-1841,-1675,-1767,-1690,-1675,-1735,-1604,-1788,-1467,-1947,-1397,-2001,-1310,-2043,-1179,-2048,-1022,-2033,-829,-1999,-520,-1942,-423,-1918,-376,-1907],[35,-5357,678,-4766,-30,-4177,-716,-3810,-1192,-3094,-2048],[35,1777,-2203,917,-1470,465,-1181,430,-1159],[35,-5787,-161,-5794,-111,-5797,-40,-5791,26,-5764,102,-5698,240,-5587,406,-5357,678,-5234,786,-5138,820,-4989,858,-4844,886,-4719,920,-4646,949,-4574,994,-4501,1062,-4350,1232],[35,-6430,-1972,-5970,-2503,-5898,-2588,-5813,-2649,-5736,-2680,-5639,-2700,-5518,-2707,-5368,-2723,-5282,-2749,-5146,-2815,-5076,-2854,-4978,-2875,-4891,-2859,-4839,-2829,-4657,-2637,-4615,-2595,-4530,-2530,-4431,-2477,-4362,-2440,-4217,-2392,-4160,-2382,-4090,-2399,-4038,-2407],[35,-2395,3362,-1766,2802,-1198,2299,-846,1975,-6,1190,63,1125,159,1033,191,1003,1340,-63],[35,-3281,-4881,-4289,-4245],[55,-8821,-22284,-8798,-22180,-8752,-22075,-8640,-21909,-8446,-21654,-8278,-21491,-8066,-21294,-7998,-21192,-7956,-21090,-7744,-20359,-7574,-19720,-7409,-19074,-7332,-18750,-7286,-18521,-7121,-17642,-6995,-17005,-6960,-16911,-6911,-16822,-6839,-16728,-6356,-16300,-6233,-16203,-6075,-16105,-5831,-15996,-5581,-15867,-5491,-15810,-5428,-15749,-5367,-15680,-5322,-15603,-5283,-15483,-5267,-15363,-5253,-14942,-5246,-14682,-5239,-14531,-5221,-14415,-5183,-14333,-5103,-14206,-5025,-14103,-4846,-13873,-4720,-13720,-4612,-13571,-4453,-13292,-4317,-13025,-4247,-12871,-4192,-12732,-4090,-12444,-4031,-12222,-3973,-11952,-3937,-11758,-3930,-11640,-3937,-11535,-3956,-11408,-4015,-11223,-4116,-10910,-4365,-10050,-4410,-9914,-4448,-9776,-4496,-9580,-4514,-9465,-4528,-9373,-4533,-9229],[35,-5461,-582,-4766,-30],[35,20994,18136,20815,18255,20322,19571],[32.5,-4575,-9511,-4533,-9229],[35,-5869,-9984,-5897,-9545,-5913,-9302,-5958,-8767,-6019,-8448],[32.5,-4729,-9707,-4575,-9511],[32.5,-1814,-6003,-2414,-5626,-2456,-5599]]/*GRAVEL_END*/;
const GV={cells:new Map(),on:false,told:false,dust:[],di:0,emit:0};
function gravelInit(X){const THREE=X.THREE;
  const [c,x]=X.cnv(256,256);x.fillStyle='#6c6250';x.fillRect(0,0,256,256);
  for(let i=0;i<7000;i++){const r=Math.random(),s=1+Math.random()*2.6;x.fillStyle=r<.35?'rgba(70,58,40,.35)':r<.7?'rgba(225,215,190,.3)':'rgba(140,125,100,.5)';x.fillRect(Math.random()*256,Math.random()*256,s,s)}
  for(let i=0;i<8;i++){x.strokeStyle='rgba(80,66,46,.25)';x.lineWidth=6;x.beginPath();const a=60+i*18;x.moveTo(a,0);x.lineTo(a+(Math.random()-.5)*20,256);x.stroke()}   // 바퀴 자국
  const tex=new THREE.CanvasTexture(c);tex.wrapS=tex.wrapT=THREE.RepeatWrapping;
  const pos=[],uv=[],quad=(a,b,c2,d)=>{for(const q of [a,b,c2,a,c2,d]){pos.push(q[0],.035,q[1]);uv.push(q[0]/8,q[1]/8)}};
  for(const r of GRAVEL){const hw=r[0]/10*.96,P=[];for(let i=1;i<r.length;i+=2)P.push([r[i]/10,r[i+1]/10]);
    for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/L*hw,nz=(b[0]-a[0])/L*hw;
      quad([a[0]+nx,a[1]+nz],[b[0]+nx,b[1]+nz],[b[0]-nx,b[1]-nz],[a[0]-nx,a[1]-nz]);
      const seg=[a,b,hw];   // 찾기용 칸(50m). 긴 조각은 지나는 칸마다(앞뒤 칸까지)
      for(let t=0;t<=1;t+=Math.min(1,20/L))for(const [ox,oz] of [[0,0],[hw,0],[-hw,0],[0,hw],[0,-hw]]){const kk=Math.floor((a[0]+(b[0]-a[0])*t+ox)/50)+','+Math.floor((a[1]+(b[1]-a[1])*t+oz)/50);let c=GV.cells.get(kk);if(!c)GV.cells.set(kk,c=[]);if(!c.includes(seg))c.push(seg)}}
    for(const q of P){const n=10;for(let k=0;k<n;k++){const a0=k/n*6.283,a1=(k+1)/n*6.283;   // 꺾이는 곳 둥글게
      for(const v of [q,[q[0]+Math.cos(a0)*hw,q[1]+Math.sin(a0)*hw],[q[0]+Math.cos(a1)*hw,q[1]+Math.sin(a1)*hw]]){pos.push(v[0],.034,v[1]);uv.push(v[0]/8,v[1]/8)}}}}
  if(pos.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
    const n=new Float32Array(pos.length);for(let i=1;i<n.length;i+=3)n[i]=1;g.setAttribute('normal',new THREE.BufferAttribute(n,3));
    const m=new THREE.Mesh(g,new THREE.MeshLambertMaterial({map:tex,color:0xc8c0b0,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}));m.renderOrder=6;m.frustumCulled=false;X.scene.add(m)}
  // 먼지 알갱이 40개(둥근 흙빛 그림)
  const [dc,dx]=X.cnv(64,64),gr=dx.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'rgba(240,232,215,.9)');gr.addColorStop(.5,'rgba(230,220,200,.45)');gr.addColorStop(1,'rgba(230,220,200,0)');dx.fillStyle=gr;dx.fillRect(0,0,64,64);
  const dm=new THREE.SpriteMaterial({map:new THREE.CanvasTexture(dc),transparent:true,depthWrite:false,fog:true});
  for(let i=0;i<40;i++){const s=new THREE.Sprite(dm.clone());s.visible=false;X.scene.add(s);GV.dust.push({s,life:0,vx:0,vz:0})}}
function onGravel(x,z){const s=GV.cells.get(Math.floor(x/50)+','+Math.floor(z/50));if(!s)return false;
  for(const [a,b,hw] of s){const dx=b[0]-a[0],dz=b[1]-a[1],L2=dx*dx+dz*dz||1;let t=((x-a[0])*dx+(z-a[1])*dz)/L2;t=t<0?0:t>1?1:t;if(Math.hypot(a[0]+dx*t-x,a[1]+dz*t-z)<hw+.3)return true}return false}
function gravelTick(dt,T){const P=T.player,sp=Math.hypot(P.vx,P.vz);
  const gv=!T.onFoot&&onGravel(P.x,P.z),dirt=!T.onFoot&&!gv&&GX&&GX.roadD(P.x,P.z)<-1.5,loose=gv||dirt;GV.on=gv;
  if(loose&&sp>3){const fx=Math.sin(P.h),fz=Math.cos(P.h),rx=-fz,rz=fx;
    // 미끄러짐: 핸들을 꺾으면 바깥쪽으로 밀리고, 돌 때문에 조금씩 흔들린다. 빠르면 조금 더 끌림
    const st=P.steer||0,slide=st*sp*.32*dt+(Math.random()-.5)*sp*.05*dt*6;P.vx-=rx*slide;P.vz-=rz*slide;
    const drag=sp>20?.35:.12;P.vx-=P.vx*drag*dt;P.vz-=P.vz*drag*dt;
    if(sp>9&&Math.random()<dt*6)T.shake=.05;
    if(gv&&!GV.told&&sp>8){GV.told=true;T.toast('Ripio · gravel road','Loose stones: brake earlier, steer gently',say('pg_gravel',[0,1,2,3,4]))}
    GV.emit+=dt*Math.min(14,sp*.6)}
  // 먼지: 차 뒤에서 생겨 바람 따라 흐르고 커지며 옅어진다
  const wd=T.ENV.wind,wb=((wd?wd.d:270)+180)*Math.PI/180,ws=(wd?wd.s:15)/3.6*.5;
  while(GV.emit>=1){GV.emit--;const d=GV.dust[GV.di++%GV.dust.length],fx=Math.sin(P.h),fz=Math.cos(P.h);
    d.s.position.set(P.x-fx*2.6+(Math.random()-.5)*1.6,.8,P.z-fz*2.6+(Math.random()-.5)*1.6);d.life=1.6;d.vx=-P.vx*.15+Math.sin(wb)*ws;d.vz=-P.vz*.15-Math.cos(wb)*ws;d.s.visible=true}
  for(const d of GV.dust){if(d.life<=0)continue;d.life-=dt;if(d.life<=0){d.s.visible=false;continue}const a=1-d.life/1.6;
    d.s.position.x+=d.vx*dt;d.s.position.z+=d.vz*dt;d.s.position.y+=dt*.8;const sc=2+a*6;d.s.scale.set(sc,sc*.75,1);d.s.material.opacity=.8*(1-a)}}

/* ================= 별밤 (시안 3안): 남십자성과 은하수 =================
   엔진 하늘 안쪽에 투명한 큰 공을 하나 더 씌워 그린다. 밤에만(하늘 별 밝기 starA), 흐리면 옅게. 방향은 실제와 비슷하게:
   12월 밤 엘 찰텐에서 남십자성은 남쪽 낮은 하늘(실제 가장 낮을 때 고도 약 20도. 게임 카메라는 고도 20도 위가 화면 밖이고, 휴대폰 세로에선 오른쪽 위 버튼에 가려서 7도로 내려 그림), 은하수는 그 둘레에서 북서 지평선 쪽으로 하늘을 가로지른다 */
let SKYX=null;
function starsInit(X){const THREE=X.THREE,Wd=2048,Hd=1024,[c,x]=X.cnv(Wd,Hd);x.clearRect(0,0,Wd,Hd);
  const R=Math.PI/180,dir=(az,alt)=>[Math.sin(az*R)*Math.cos(alt*R),Math.sin(alt*R),-Math.cos(az*R)*Math.cos(alt*R)];
  const px=v=>{const phi=Math.atan2(v[2],-v[0]),th=Math.acos(Math.max(-1,Math.min(1,v[1])));return [((phi/(2*Math.PI))%1+1)%1*Wd,th/Math.PI*Hd]};
  // 은하수: 남십자성 근처(남남동)에서 하늘을 넘어 북서 지평선까지 큰 원
  const A=dir(140,4),B=dir(330,4),ang=Math.acos(A[0]*B[0]+A[1]*B[1]+A[2]*B[2]);
  const sl=t=>{const s=Math.sin(ang),a=Math.sin((1-t)*ang)/s,b=Math.sin(t*ang)/s;let v=[A[0]*a+B[0]*b,A[1]*a+B[1]*b,A[2]*a+B[2]*b];if(v[1]<.3&&t>.15&&t<.85)v=[v[0],.3+v[1]*.2,v[2]];const n=Math.hypot(...v);return v.map(q=>q/n)};
  for(let t=-.08;t<=1.08;t+=.004){const v=sl(Math.max(0,Math.min(1,t))),[u,w]=px(v),wide=60+40*Math.sin(t*9);
    const g=x.createRadialGradient(u,w,0,u,w,wide);g.addColorStop(0,'rgba(220,215,255,.05)');g.addColorStop(1,'rgba(220,215,255,0)');x.fillStyle=g;x.fillRect(u-wide,w-wide,wide*2,wide*2);
    for(let k=0;k<26;k++){x.fillStyle=`rgba(255,250,240,${(.25+Math.random()*.6).toFixed(2)})`;const r=Math.random()*wide*.8,a=Math.random()*6.28;x.fillRect(u+Math.cos(a)*r,w+Math.sin(a)*r*.7,1.3,1.3)}
    if(Math.random()<.25){x.fillStyle='rgba(10,8,20,.35)';x.beginPath();x.ellipse(u+(Math.random()-.5)*20,w+(Math.random()-.5)*12,14,5,Math.random(),0,7);x.fill()}}   // 어두운 먼지 띠
  // 남십자성(Acrux, Gacrux, Mimosa, Delta, Epsilon) + 지시별(알파·베타 켄타우리)
  const C=[172,7],ST=[[0,-4.2,4.2],[0,4.2,3.6],[3.2,.8,3.4],[-3,1.6,2.8],[-1.4,-1.8,1.8],[11,-1,4.4],[8,-.4,3.6]];
  for(const [da,dh,r] of ST){const [u,w]=px(dir(C[0]+da,C[1]+dh));const g=x.createRadialGradient(u,w,0,u,w,r*1.6);g.addColorStop(0,'rgba(235,240,255,.95)');g.addColorStop(.35,'rgba(200,215,255,.25)');g.addColorStop(1,'rgba(200,215,255,0)');
    x.fillStyle=g;x.fillRect(u-r*1.6,w-r*1.6,r*3.2,r*3.2);x.fillStyle='#fff';x.beginPath();x.arc(u,w,r*.45,0,7);x.fill()}
  const tex=new THREE.CanvasTexture(c);
  SKYX=new THREE.Mesh(new THREE.SphereGeometry(1050,48,24),new THREE.MeshBasicMaterial({map:tex,transparent:true,opacity:0,side:THREE.BackSide,fog:false,depthWrite:false}));
  SKYX.renderOrder=-.9;SKYX.frustumCulled=false;X.scene.add(SKYX);window.__skyx=SKYX}
function starsTick(T){if(!SKYX||!window.__sky)return;SKYX.position.copy(window.__sky.position);
  const k=T.ENV.last,cl=T.ENV.wx==='clear'?1:T.ENV.wx==='cloudy'?.25:0;SKYX.material.opacity=k?Math.max(0,(k.starA-.5)*2)*cl:0;SKYX.visible=SKYX.material.opacity>.01}

/* ================= 소리: 바람과 과나코 =================
   엔진 TICK.audio(AC, master)에 이어서 만든다(소리 끄기 M을 따름). 녹음 파일 없이 합성.
   바람: 흰 잡음을 띠 거르개로 '쉬익'. 세기는 실시간 바람(km/h)과 차 속도(뚜껑 없는 차라 빠를수록 큼), 돌풍 때 더 크고 높게.
   게임이 멈추면(일시정지·메뉴) 0.3초 안에 조용해진다. 과나코: 높고 떨리는 짧은 울음 세 번(실제 과나코는 웃음 같은 높은 소리) */
const SND=window.__pgSnd={wind:null,last:0};
function windSound(A){const {AC,master}=A,n=AC.sampleRate*2,b=AC.createBuffer(1,n,AC.sampleRate),d=b.getChannelData(0);let l=0;
  for(let i=0;i<n;i++){l=l*.97+(Math.random()*2-1)*.03;d[i]=l*6}   // 갈색 잡음(낮은 쉬익)
  const src=AC.createBufferSource();src.buffer=b;src.loop=true;const f=AC.createBiquadFilter();f.type='bandpass';f.frequency.value=500;f.Q.value=.7;const g=AC.createGain();g.gain.value=0;
  src.connect(f);f.connect(g);g.connect(master);src.start();return {f,g,AC}}
function soundTick(T){const A=T.audio;if(!A)return;if(!SND.wind)SND.wind=windSound(A);SND.last=performance.now();
  const P=T.player,wd=T.ENV.wind,sp=Math.hypot(P.vx,P.vz),gust=W.gLeft>0?Math.sin(Math.PI*(1-W.gLeft/1.6))*W.gAmp:0,kmh=(wd?wd.s:0)+gust;
  const v=Math.min(.35,(wd?.015+kmh/700:0)+(T.onFoot?0:sp/400))*(T.running?1:0),t=A.AC.currentTime;
  SND.wind.g.gain.setTargetAtTime(v,t,.25);SND.wind.f.frequency.setTargetAtTime(380+kmh*6+sp*8,t,.3)}
(function quiet(){if(SND.wind&&performance.now()-SND.last>300)SND.wind.g.gain.setTargetAtTime(0,SND.wind.AC.currentTime,.08);requestAnimationFrame(quiet)})();
function guanacoCall(T,dist){const A=T.audio;if(!A||dist>70)return;const {AC,master}=A,t=AC.currentTime,vol=.22*(1-dist/80);
  for(let k=0;k<3;k++){const o=AC.createOscillator(),lf=AC.createOscillator(),lg=AC.createGain(),f=AC.createBiquadFilter(),g=AC.createGain(),t0=t+k*.17,p=900-k*90+Math.random()*60;
    o.type='sawtooth';o.frequency.setValueAtTime(p,t0);o.frequency.exponentialRampToValueAtTime(p*.7,t0+.14);lf.frequency.value=22;lg.gain.value=40;lf.connect(lg);lg.connect(o.frequency);
    f.type='bandpass';f.frequency.value=1400;f.Q.value=2.5;g.gain.setValueAtTime(0,t0);g.gain.linearRampToValueAtTime(vol,t0+.02);g.gain.exponentialRampToValueAtTime(.001,t0+.15);
    o.connect(f);f.connect(g);g.connect(master);o.start(t0);lf.start(t0);o.stop(t0+.16);lf.stop(t0+.16)}}

// 미니맵: 주유소 ⛽ (연료 25% 아래면 멀리 있어도 가장자리에 방향 표시)
CX.mini=(ctx,P2,C,act)=>{if(!F.st)return;let [x,y]=P2(F.st.x,F.st.z);const dx=x-C,dy=y-C,dd=Math.hypot(dx,dy);
  if(dd>C-12){if(F.v>=25)return;x=C+dx/dd*(C-14);y=C+dy/dd*(C-14)}
  ctx.fillStyle=F.v<25?'#ff5a4a':'#ffb347';ctx.strokeStyle='#fff';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.stroke();
  ctx.fillStyle='#1a1a1a';ctx.fillRect(x-4.5,y-5.5,6,11);ctx.fillStyle='#fff';ctx.fillRect(x-3.3,y-4,3.6,3);ctx.strokeStyle='#1a1a1a';ctx.lineWidth=1.6;ctx.beginPath();ctx.moveTo(x+1.5,y-3);ctx.lineTo(x+4.5,y-1);ctx.lineTo(x+4.5,y+4);ctx.stroke()};
CX.locExtra=(x,z)=>F.st&&Math.hypot(x-F.st.x,z-F.st.z)<40?' · ⛽ Fuel':'';

CX.tick=(dt,T)=>{CX.me=T.player;CX.T=T;windTick(dt,T);fuelTick(dt,T);guanacoTick(dt,T);gravelTick(dt,T);starsTick(T);soundTick(T)};
return CX;
})();
