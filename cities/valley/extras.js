/* 모뉴먼트 밸리(Valley Road) 전용 코드. 엔진 index.html이 city.js·map.js·terrain.js 다음에 읽는다
   - init(X): 이름 있는 바위산 셋(West·East Mitten, Merrick)을 손그림 모양 카드로 (사용자 결정 2026-12-04: 먼 산은 실제 자료 하늘 그림 hz, 바위산 셋은 손그림 = B+C)
   - 휴게소 MESA STOP(지어낸 이름) 건물과 연료 칸 HUD: 자리·먹기·채우기·카드는 엔진(city.js fuel), 모양과 칸은 도시 쪽(엘 찰텐과 같은 꼴)
   - 지루함 끊기(시안 valley_scenes_v2, 2026-12-04 승인): 회전초가 길을 가로질러 굴러감, 맞은편 대형 트럭이 스쳐 가며 바람으로 차를 밈(가까이 스치면 +$40), 밤엔 길가에 말(OPEN RANGE)
   - 먼지 회오리(낮), 녹색 거리 표지판(US-163 약 3km마다 양쪽, MEXICAN HAT·KAYENTA·GAS 마일), 라디오 칩(누르면 켜짐, 잔잔한 소리)
   - 들판(시안 valley_wildlife A안): 세이지브러시·유카·작은 부채선인장, 소 무리, 까마귀, 길 건너는 코요테·산토끼 / B안: 가끔 갓길에 선 승용차와 여행자 두 명
   - tick: 카드를 늘 카메라 쪽으로 돌리고, 실제 방향·거리에 맞는 크기로 R m 앞에 둔다(하늘처럼 멀리, 안개 없이)
     크기는 실제 올려본각 × EX(하늘 그림 hz의 --ex와 같은 2.5배. 실제 크기로는 휴대폰 화면에서 너무 작다, docs/mockups/valley_buttes.html)
   승인 시안: docs/mockups/valley_buttes.html(C), docs/mockups/valley_scenes_v2.html */
window.CITY_X=(()=>{
const CX={};
const EX=2.5,R=900;
// [경도, 위도, 골짜기 바닥에서 높이 m, 폭 m, 모양] (자리는 대략. 높이 자료 봉우리 근처)
const BUTTES=[[-110.1050,36.9855,300,700,'mitten'],[-110.0950,36.9880,300,700,'mittenR'],[-110.0858,36.9800,330,1100,'dome']];
let cards=[],X0=null;
function draw(X,kind){const [c,x]=X.cnv(256,256);x.clearRect(0,0,256,256);
  const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,'#c0552e');g.addColorStop(.55,'#9a3f22');g.addColorStop(1,'#6a2a18');x.fillStyle=g;x.beginPath();
  const flip=kind==='mittenR';const P=(px,py)=>[flip?256-px:px,py];
  const path=kind==='dome'?[[18,256],[26,150],[40,118],[128,104],[216,118],[230,150],[238,256]]
    :[[40,256],[46,130],[60,104],[92,98],[98,48],[104,30],[114,30],[120,48],[124,98],[176,98],[204,108],[214,132],[218,256]];   // 장갑: 넓은 몸통 + 한쪽 엄지 기둥
  path.forEach((p,i)=>{const q=P(p[0],p[1]);i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1])});x.closePath();x.fill();
  // 아래쪽 비탈(테일러스)과 가로 지층 줄
  x.fillStyle='rgba(60,25,15,.35)';x.beginPath();x.moveTo(0,256);x.lineTo(30,200);x.lineTo(226,200);x.lineTo(256,256);x.fill();
  x.globalCompositeOperation='source-atop';for(let y=110;y<200;y+=9){x.fillStyle='rgba(255,200,150,.06)';x.fillRect(0,y,256,3)}x.globalCompositeOperation='source-over';
  const t=new X.THREE.CanvasTexture(c);t.anisotropy=X.aniso||1;return t}

// ---------- 휴게소 MESA STOP (시안 valley_scenes_v2 3안): 주유기 지붕 + 낮은 가게 + GAS·EAT 네온 + 기둥 간판 ----------
let F={v:100};
function neon(X,t,col){const [c,x]=X.cnv(256,96);x.clearRect(0,0,256,96);x.font='900 64px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.shadowColor=col;x.shadowBlur=18;x.fillStyle=col;x.fillText(t,128,50);x.fillText(t,128,50);
  return new X.THREE.MeshBasicMaterial({map:new X.THREE.CanvasTexture(c),transparent:true,depthWrite:false})}
function stationInit(X){const THREE=X.THREE;F=CX.fuel=X.fuel;if(!F||!F.st||!F.st.length)return;const S=F.st[0];
  const g=new THREE.Group();g.position.set(S.x,0,S.z);g.rotation.y=-S.ang;
  const L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),box=(w,h,d,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);g.add(o);return o};
  const white=L(0xe8e2d6),red=L(0xc0392b),grey=L(0x6a6a70),adobe=L(0x8a5a44);
  for(const [px,pz] of [[-4,-2.6],[4,-2.6],[-4,2.6],[4,2.6]])box(.35,4.6,.35,grey,px,2.3,pz);
  box(11,.6,7.5,white,0,4.9,0);box(11.1,.3,7.6,red,0,4.62,0);
  const glow=new THREE.Mesh(new THREE.PlaneGeometry(10.4,7),new THREE.MeshBasicMaterial({color:0xfff1c8,transparent:true,opacity:.55}));glow.rotation.x=Math.PI/2;glow.position.y=4.45;g.add(glow);
  for(const pz of [-1.4,1.4]){box(.9,1.7,.6,red,0,.85,pz);box(.92,.5,.62,white,0,1.45,pz)}
  box(16,.12,12,L(0x8a7a6a),0,.05,0);
  const shop=box(12,4,6,adobe,0,2,-10);box(12.4,.5,6.4,L(0x5a3a2a),0,4.2,-10);   // 낮은 흙벽 가게
  const win=new THREE.MeshBasicMaterial({color:0xffd890});for(const wx of [-3.5,1.5])box(3,1.6,.1,win,wx,1.8,-6.95);
  for(const [t,col,wx] of [['GAS','#ff5a4a',-3],['EAT','#3af0ff',3]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(4.6,1.7),neon(X,t,col));m.position.set(wx,5.4,-6.9);g.add(m)}
  const [c,x]=X.cnv(256,128);x.fillStyle='#f2c230';x.fillRect(0,0,256,128);x.fillStyle='#111';x.font='900 40px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('MESA STOP',128,46);x.font='bold 24px Arial,sans-serif';x.fillText('GAS · WATER · ICE',128,94);
  box(.35,8,.35,grey,7.5,4,3.6);const sg=box(3.4,1.7,.2,new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c),emissive:0x332200}),7.5,8.2,3.6);sg.rotation.y=Math.PI/2;
  X.scene.add(g);CX.solids=(CX.solids||[]).concat([[S.x,S.z,1.2]])}
// 연료 칸: 미니맵 아래 FUEL 막대 + 다음 주유소 거리(엔진 X.fuel.nextText, "GAS 12 mi")
const W={el:null};
function hud(){if(W.el)return W.el;const mw=document.getElementById('miniwrap');if(!mw)return null;
  const st=document.createElement('style');st.textContent=`#vrPanel{display:flex;flex-direction:column;gap:4px;font:700 11px var(--f-num);color:#e8f2ff;text-shadow:0 1px 3px #000;pointer-events:none;margin-top:4px}
#vrPanel .row{display:flex;align-items:center;gap:6px;background:var(--glass);border:1px solid var(--line);border-radius:10px;padding:3px 8px;width:max-content}
#vrPanel .fb{width:70px;height:7px;border:1px solid #ffcf6e;border-radius:2px;overflow:hidden}#vrPanel .fb u{display:block;height:100%;background:#ffcf6e}
#vrPanel .fl{color:#ffcf6e}#vrPanel.low .fb u{background:#ff5a4a}#vrPanel.low .fl{color:#ff7a6a}`;document.head.append(st);
  const d=document.createElement('div');d.id='vrPanel';d.innerHTML=`<div class="row"><span class="fl">FUEL</span><span class="fb"><u style="width:100%"></u></span><span class="fs"></span></div>`;
  mw.insertAdjacentElement('afterend',d);W.el=d;W.fu=d.querySelector('.fb u');W.fs=d.querySelector('.fs');return d}
function fuelTick(){if(!F||F.v==null)return;const d=hud();if(!d)return;const w=F.v.toFixed(0)+'%';if(w!==W.last){W.last=w;W.fu.style.width=w;d.classList.toggle('low',F.v<20)}
  const s=F.fill?'FUELING':(F.v<20?'LOW · ':'')+(F.nextText?F.nextText():'');if(s!==W.fsT){W.fsT=s;W.fs.textContent=s}}

// ---------- 지루함 끊기 (시안 valley_scenes_v2 1·2안) ----------
// 공통: 차도 위인지(X.roadD>0), 내 차 앞 방향. 모두 내 차 근처에서만 잠깐 생겼다 사라진다(먼 곳에 늘 두지 않아 가볍다)
const FX={weed:null,truck:null,horses:null,wT:12,tT:35,hT:25,rocks:0};
function weedMesh(X){const THREE=X.THREE,g=new THREE.Group(),m=new THREE.MeshLambertMaterial({color:0xb08a58,wireframe:true});
  for(const r of [1,.75,.5]){const o=new THREE.Mesh(new THREE.IcosahedronGeometry(r,1),m);o.rotation.set(r*3,r*5,r*7);g.add(o)}g.visible=false;X.scene.add(g);return g}
function truckMesh(X){const THREE=X.THREE,g=new THREE.Group(),L=c=>new THREE.MeshLambertMaterial({color:c}),B=(w,h,d,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);g.add(o);return o};
  B(2.5,3.6,12,L(0xd9d4cc),0,2.4,-3);B(2.5,2.6,3.4,L(0xb8322a),0,2,5.2);B(2.3,1,.1,new THREE.MeshBasicMaterial({color:0x5a6a80}),0,2.8,6.95);   // 짐칸, 머리, 앞유리
  for(const x of [-.9,.9]){const h=B(.4,.3,.1,new THREE.MeshBasicMaterial({color:0xfff6c0}),x,1,6.96);h.name='lamp'}
  for(const z of [4.6,-1,-7])for(const x of [-1.15,1.15]){const w=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.4,12),L(0x1a1a1a));w.rotation.z=Math.PI/2;w.position.set(x,.55,z);g.add(w)}
  g.visible=false;X.scene.add(g);return g}
function horseMesh(X){const THREE=X.THREE,g=new THREE.Group(),m=new THREE.MeshLambertMaterial({color:0xb08060,emissive:0x50341f}),B=(w,h,d,x,y,z,rx)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);if(rx)o.rotation.x=rx;g.add(o)};
  const eye=new THREE.MeshBasicMaterial({color:0xd8ff9a,fog:false});   // 밤에 전조등에 비친 눈빛(잘 보이게, 2026-12-04 사용자 요청)
  for(const ox of [0,3.2]){B(.6,.7,1.8,ox,1.3,0);B(.35,.9,.4,ox,1.75,.95,-.5);B(.3,.3,.6,ox,2.15,1.25);for(const ex of [-.1,.1]){const e=new THREE.Mesh(new THREE.SphereGeometry(.06,6,4),eye);e.position.set(ox+ex,2.2,1.56);e.scale.setScalar(1.8);g.add(e)}for(const [lx,lz] of [[-.2,-.7],[.2,-.7],[-.2,.7],[.2,.7]])B(.14,1,.14,ox+lx,.5,lz)}
  g.visible=false;X.scene.add(g);return g}
function fxInit(X){if(/[?&]vfx=1/.test(location.search)){FX.wT=3;FX.tT=4;FX.hT=2}   // 시험: ?vfx=1이면 곧바로 나옴
  FX.weed=weedMesh(X);FX.truck=truckMesh(X);FX.horses=horseMesh(X)}
const onRoad=(X,x,z)=>X.roadD(x,z)>0;
function fxTick(dt,T){if(!X0||!FX.weed)return;const P=T.player,X=X0,sp=Math.hypot(P.vx,P.vz),fx=Math.sin(P.h),fz=Math.cos(P.h);
  const driving=!T.onFoot&&sp>8;
  // 회전초: 25~45초마다, 50m 앞 차도를 옆에서 가로질러 굴러감. 부딪히면 부서져 사라짐(차는 그대로)
  const W=FX.weed;FX.wT-=dt;
  if(!W.visible&&FX.wT<=0&&driving){FX.wT=25+Math.random()*20;const ax=P.x+fx*55,az=P.z+fz*55;
    if(onRoad(X,ax,az)){const sd=Math.random()<.5?1:-1;W.position.set(ax+fz*16*sd,.9,az-fx*16*sd);W.userData={vx:-fz*sd*4.5,vz:fx*sd*4.5,t:12};W.visible=true}}
  if(W.visible){const u=W.userData;u.t-=dt;W.position.x+=u.vx*dt;W.position.z+=u.vz*dt;W.position.y=.9+Math.abs(Math.sin(u.t*5))*.5;W.rotation.x+=dt*4;W.rotation.z+=dt*3;
    if(Math.hypot(W.position.x-P.x,W.position.z-P.z)<2.2&&!T.onFoot){W.visible=false;T.shake=.25;T.toast('Tumbleweed','Just dry brush. No harm done.',T.kay('vr_weed'))}
    if(u.t<=0)W.visible=false}
  // 맞은편 대형 트럭(이 길의 유일한 차, 승용차는 없음 2026-12-04): 28~53초마다, 앞 350m가 곧은 차도면 맞은편 차로(내 차에서 3.6m 옆, 중앙선 건너)에서 시속 90km로 다가와 스쳐 감
  const K=FX.truck;FX.tT-=dt;
  if(!K.visible&&FX.tT<=0&&driving){FX.tT=28+Math.random()*25;let ok=true;for(let d=50;d<=350;d+=50)if(!onRoad(X,P.x+fx*d+fz*3.6,P.z+fz*d-fx*3.6)){ok=false;break}
    if(ok){K.position.set(P.x+fx*350+fz*3.6,0,P.z+fz*350-fx*3.6);K.rotation.y=P.h+Math.PI;K.userData={dx:-fx,dz:-fz,t:20,passed:false};K.visible=true}}
  if(K.visible){const u=K.userData;u.t-=dt;K.position.x+=u.dx*25*dt;K.position.z+=u.dz*25*dt;
    const rx=K.position.x-P.x,rz=K.position.z-P.z,along=rx*fx+rz*fz,side=rx*fz-rz*fx;   // 맞은편 차로까지 옆 거리
    if(!u.passed&&along<0&&Math.abs(along)<10){u.passed=true;const near=Math.abs(side)<3&&!T.onFoot;   // 중앙선 쪽으로 붙어 스치면
      if(near){P.vx-=fz*1.6;P.vz+=fx*1.6;T.shake=.5;T.cash=T.cash+40;T.toast('Big rig','Close pass · +$40',T.kay('vr_truck'))}}   // 바람이 트럭 반대쪽(길가 쪽)으로 훅 민다
    if(u.t<=0||(u.passed&&along<-80))K.visible=false}
  // 밤 길가 말(OPEN RANGE): 저녁 8시~새벽 5시, 60~100초마다 70m 앞, 내 차로 쪽 길가(차도 끝 2.5m 밖)에 두 마리가 차를 보고 섬. 밝은 털과 눈빛. 차도엔 들어오지 않음
  const H=FX.horses,hr=X.localHour?X.localHour():12,night=hr>=20||hr<5;FX.hT-=dt;
  if(!H.visible&&night&&FX.hT<=0&&driving){FX.hT=60+Math.random()*40;const ax=P.x+fx*110,az=P.z+fz*110;let o=4;while(o<20&&onRoad(X,ax-fz*o,az+fx*o))o+=1;o+=1.5;const hx=ax-fz*o,hz=az+fx*o;   // 내 차로 쪽 길가(전조등이 닿는 쪽), 차도 끝에서 2.5m
    if(onRoad(X,ax,az)&&o<22){H.position.set(hx,0,hz);H.rotation.y=P.h+Math.PI;H.scale.setScalar(1.35);H.userData={t:25};H.visible=true;T.toast('Open range','Horses by the road. Ease off.',T.kay('vr_horse'))}}
  if(H.visible){H.userData.t-=dt;if(H.userData.t<=0||Math.hypot(H.position.x-P.x,H.position.z-P.z)>200&&H.userData.t<20)H.visible=false}
  // 바위산이 앞쪽(±25도) 8km 안에 처음 보이면 한 번: Kay 대사(vr_rocks)
  if(!FX.rocks&&driving)for(const c of cards){const dx=c.bx-P.x,dz=c.bz-P.z,d=Math.hypot(dx,dz);if(d<8000&&(dx*fx+dz*fz)/d>.9){FX.rocks=1;T.toast('Red rocks ahead','The buttes of the valley',T.kay('vr_rocks'));break}}
  window.__vfx={weed:W.visible,truck:K.visible,horses:H.visible?Math.round(Math.hypot(H.position.x-P.x,H.position.z-P.z)):0}}

// ---------- 먼지 회오리(더스트 데빌, 시안 v2): 낮 9~18시, 50~90초마다 옆 들판 150~350m에 솟았다 20초 뒤 사라짐 ----------
let DD=null;
function dustInit(X){const THREE=X.THREE,g=new THREE.Group(),[c,x]=X.cnv(64,128);const gr=x.createLinearGradient(0,0,64,0);gr.addColorStop(0,'rgba(200,140,90,0)');gr.addColorStop(.5,'rgba(210,160,110,.55)');gr.addColorStop(1,'rgba(200,140,90,0)');x.fillStyle=gr;x.fillRect(0,0,64,128);
  const t=new THREE.CanvasTexture(c);for(let k=0;k<4;k++){const m=new THREE.Mesh(new THREE.CylinderGeometry(3+k*2.2,1+k*.6,22,16,1,true),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,side:THREE.DoubleSide,opacity:.5}));m.position.y=11+k*14;m.scale.y=1+k*.25;g.add(m)}
  g.visible=false;X.scene.add(g);DD={g,t:0,cool:/[?&]vfx=1/.test(location.search)?3:30}}
function dustTick(dt,T){if(!DD)return;const P=T.player,X=X0,hr=X.localHour?X.localHour():12,day=hr>=9&&hr<18;DD.cool-=dt;
  if(!DD.g.visible&&day&&DD.cool<=0){DD.cool=50+Math.random()*40;const fx=Math.sin(P.h),fz=Math.cos(P.h),sd=Math.random()<.5?1:-1,d=150+Math.random()*200,a=180+Math.random()*120;
    const vf=/[?&]vfx=1/.test(location.search),aa=vf?28:a*.6,dd=vf?230:d,x=P.x+fx*dd+fz*aa*sd,z=P.z+fz*dd-fx*aa*sd;/* 시험(?vfx=1)은 앞 140m, 옆 40m(화면 안) */if(!onRoad(X,x,z)){DD.g.position.set(x,0,z);DD.t=20;DD.g.visible=true}}
  if(DD.g.visible){DD.t-=dt;const k=Math.min(1,(20-DD.t)/3,DD.t/3);DD.g.children.forEach((m,i)=>{m.rotation.y+=dt*(2.5-i*.4);m.material.opacity=.85*k});DD.g.position.x+=dt*1.2;if(DD.t<=0)DD.g.visible=false}window.__dust=DD.g.visible?Math.round(Math.hypot(DD.g.position.x-P.x,DD.g.position.z-P.z)):0}

// ---------- 녹색 거리 표지판(시안 v2 1안): US-163을 따라 약 3km마다, 양쪽 방향. 다음 마을과 다음 주유소까지 마일 ----------
const TOWNS={N:['MEXICAN HAT',-109.8590,37.1489],S:['KAYENTA',-110.2540,36.7280]};
function signsInit(X){const THREE=X.THREE,M=X.MT,ni=M.names.indexOf('US-163');if(ni<0)return;const N=M.nodes,pts=[];
  for(const e of M.edges){if(e[4]!==ni||!e[6])continue;const q=[[N[e[0]*2]/10,N[e[0]*2+1]/10]];for(let k=7;k<e.length;k+=2)q.push([e[k]/10,e[k+1]/10]);q.push([N[e[1]*2]/10,N[e[1]*2+1]/10]);
    for(let i=1;i<q.length;i++){const [ax,az]=q[i-1],[bx,bz]=q[i],L=Math.hypot(bx-ax,bz-az);for(let s=0;s<L;s+=50)pts.push([ax+(bx-ax)*s/L,az+(bz-az)*s/L,(bx-ax)/L,(bz-az)/L,e[2]/20])}}
  const mi=m=>Math.max(1,Math.round(m/1609)),D=(x,z,lon,lat)=>{const [tx,tz]=X.LL(lon,lat);return Math.hypot(tx-x,tz-z)*1.12},st=X.fuel&&X.fuel.st&&X.fuel.st[0];
  const used=[];const post=new THREE.MeshLambertMaterial({color:0x8a8a8a});
  for(const [x,z,dx,dz,hw] of pts){if(used.some(u=>Math.hypot(u[0]-x,u[1]-z)<2800))continue;used.push([x,z]);
    for(const dir of [1,-1]){const toN=(dz*dir<0);   // 북쪽(-z)으로 가는 쪽이면 MEXICAN HAT
      const T1=toN?TOWNS.N:TOWNS.S,gas=st?mi(Math.hypot(st.x-x,st.z-z)*1.15):0,[c,cx]=X.cnv(256,160);cx.fillStyle='#1d6b3a';cx.fillRect(0,0,256,160);cx.strokeStyle='#fff';cx.lineWidth=6;cx.strokeRect(6,6,244,148);
      cx.fillStyle='#fff';cx.font='bold 30px Arial,sans-serif';cx.textAlign='left';cx.textBaseline='middle';cx.fillText(T1[0],20,50);cx.textAlign='right';cx.fillText(String(mi(D(x,z,T1[1],T1[2]))),236,50);
      cx.fillStyle='#ffcf6e';cx.textAlign='left';cx.fillText('GAS',20,110);cx.textAlign='right';cx.fillText(gas+' MI',236,110);
      const g=new THREE.Group(),o=(hw+3)*dir;g.position.set(x-dz*o,0,z+dx*o);/* 가는 방향 오른쪽 길가 */g.rotation.y=Math.atan2(dx*dir,dz*dir)+Math.PI;/* 판 앞면이 다가오는 차를 보게 */
      const board=new THREE.Mesh(new THREE.PlaneGeometry(3.6,2.25),new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c),emissive:0x0a1a0e}));board.position.y=3.6;g.add(board);
      for(const px of [-1.3,1.3]){const p=new THREE.Mesh(new THREE.BoxGeometry(.12,3.6,.12),post);p.position.set(px,1.8,-.05);g.add(p)}
      X.scene.add(g)}}
  window.__signs=used.length;window.__signPos=used}

// ---------- 라디오(시안 v2 2안): 미니맵 아래 FM 88.1 칩. 누르면 켜고 끔. 켜면 잔잔한 사막 기타풍 소리(소리 끄기 M을 따름), 곡이 바뀌면 이름이 바뀜 ----------
const SONGS=['Long Way Down','Red Rock Lullaby','Coyote Moon','Dust & Chrome','Mesa Blue','Last Gas Waltz'];
const RAD={on:false,el:null,i:0,t:0,nodes:null};
function radioHud(){if(RAD.el)return RAD.el;const p=hud();if(!p)return null;const r=document.createElement('div');r.className='row';r.id='vrRadio';r.style.pointerEvents='auto';r.style.cursor='pointer';r.style.color='#9dffc8';
  r.textContent='♪ FM 88.1 · OFF';r.addEventListener('click',e=>{e.stopPropagation();RAD.on=!RAD.on;RAD.t=0;radioLabel()});p.appendChild(r);RAD.el=r;return r}
function radioLabel(){if(!RAD.el)return;const hr=X0&&X0.localHour?X0.localHour():12,nm=hr>=20||hr<5?'DESERT NIGHT':'HIGH DESERT';RAD.el.textContent=RAD.on?`♪ FM 88.1 · ${nm} · ${SONGS[RAD.i]}`:'♪ FM 88.1 · OFF'}
function radioTick(dt,T){radioHud();const A=T.audio;if(!A)return;const {AC,master}=A;
  if(RAD.on&&!RAD.nodes){const g=AC.createGain();g.gain.value=0;g.connect(master);const f=AC.createBiquadFilter();f.type='lowpass';f.frequency.value=1400;f.connect(g);
    const osc=[0,1,2].map(k=>{const o=AC.createOscillator();o.type=k===2?'sine':'triangle';o.connect(f);o.start();return o});RAD.nodes={g,osc};RAD.step=0;RAD.nt=0}
  if(RAD.nodes){const n=RAD.nodes,now=AC.currentTime;n.g.gain.setTargetAtTime(RAD.on?.035:0,now,.4);
    if(!RAD.on&&n.g.gain.value<.002){n.osc.forEach(o=>o.stop());n.g.disconnect();RAD.nodes=null;return}
    RAD.nt-=dt;if(RAD.nt<=0){RAD.nt=1.6;const CH=[[110,164.8,277.2],[98,146.8,246.9],[123.5,185,293.7],[82.4,123.5,207.7]],c=CH[(RAD.step++)%CH.length];n.osc.forEach((o,k)=>o.frequency.setTargetAtTime(c[k],now,.08))}
    RAD.t+=dt;if(RAD.t>90){RAD.t=0;RAD.i=(RAD.i+1)%SONGS.length;radioLabel()}}}

// ---------- 들판 식물과 동물 (2026-12-04 사용자 승인 시안 valley_wildlife.html A안, 실제 이 지역 식물) ----------
// 식물: 세이지브러시(낮은 회록 덤불)·유카(뾰족 잎 다발)·작은 부채선인장. 길 둘레 10~260m에 드문드문(인스턴스 한 번씩 그려 가볍다)
// 동물: 풀어 키우는 소 무리(길가 들판에 서서 풀 뜯음), 하늘의 까마귀 두 마리(내 차 위를 맴돎), 낮에 가끔 길을 건너는 코요테·산토끼(부딪혀도 달아나기만)
let LIFE=null;
function lifeInit(X){const THREE=X.THREE,M=X.MT,N=M.nodes;let sd=7;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const along=[];for(const e of M.edges){if(!e[6])continue;const q=[[N[e[0]*2]/10,N[e[0]*2+1]/10]];for(let k=7;k<e.length;k+=2)q.push([e[k]/10,e[k+1]/10]);q.push([N[e[1]*2]/10,N[e[1]*2+1]/10]);
    for(let i=1;i<q.length;i++){const [ax,az]=q[i-1],[bx,bz]=q[i],L=Math.hypot(bx-ax,bz-az);for(let t=0;t<L;t+=40)along.push([ax+(bx-ax)*t/L,az+(bz-az)*t/L,(bx-ax)/L,(bz-az)/L])}}
  const spot=(min,max)=>{for(let k=0;k<8;k++){const a=along[(r()*along.length)|0],sdd=r()<.5?1:-1,o=(min+r()*(max-min))*sdd,x=a[0]-a[3]*o+(r()-.5)*30,z=a[1]+a[2]*o+(r()-.5)*30;if(X.roadD(x,z)<-2&&!X.inBuilding(x,z,2))return [x,z]}return null};
  const inst=(geo,mat,n,place)=>{const im=new THREE.InstancedMesh(geo,mat,n),o=new THREE.Object3D();let c=0;for(let i=0;i<n;i++){const p=i%3?spot(4,60):spot(60,260);/* 2/3은 길 가까이 */if(!p)continue;place(o,p);o.updateMatrix();im.setMatrixAt(c++,o.matrix)}im.count=c;X.scene.add(im);return im};
  const sage=new THREE.MeshLambertMaterial({color:0x56603e,flatShading:false}),yuc=new THREE.MeshLambertMaterial({color:0x5a7a3a}),pear=new THREE.MeshLambertMaterial({color:0x5f8a4a});
  inst(new THREE.IcosahedronGeometry(1,0).scale(1,.55,1),sage,7000,(o,[x,z])=>{const k=.8+r()*1.4;o.position.set(x,k*.35,z);o.scale.set(k,k,k);o.rotation.set(0,r()*6,0)});
  const yg=new THREE.BufferGeometry();{const g=[];for(let i=0;i<9;i++){const a=i/9*6.28,b=new THREE.ConeGeometry(.06,1.1,3).rotateZ(.35).rotateY(a).translate(Math.cos(a)*.18,.5,Math.sin(a)*.18);g.push(b)}
    const pos=[];for(const b of g){const nb=b.toNonIndexed();pos.push(...nb.attributes.position.array)}yg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));yg.computeVertexNormals()}
  inst(yg,yuc,1500,(o,[x,z])=>{const k=.7+r()*.6;o.position.set(x,0,z);o.scale.set(k,k,k);o.rotation.set(0,r()*6,0)});
  const pg=new THREE.BufferGeometry();{const pos=[];for(const [px,py,rz] of [[0,.35,0],[.25,.7,.5],[-.22,.65,-.4]]){const b=new THREE.SphereGeometry(.28,6,4).scale(1,1.3,.35).rotateZ(rz).translate(px,py,0).toNonIndexed();pos.push(...b.attributes.position.array)}
    pg.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));pg.computeVertexNormals()}
  inst(pg,pear,1000,(o,[x,z])=>{const k=.8+r()*.6;o.position.set(x,0,z);o.scale.set(k,k,k);o.rotation.set(0,r()*6,0)});
  // 소 무리: 18무리 × 3~4마리, 길에서 40~200m 들판
  const cow=(col)=>{const g=new THREE.Group(),m=new THREE.MeshLambertMaterial({color:col}),B=(w,h,d,x,y,z)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);g.add(b)};
    B(.9,.9,2,0,1.1,0);B(.5,.55,.6,0,1.3,1.2);for(const [lx,lz] of [[-.3,-.7],[.3,-.7],[-.3,.7],[.3,.7]])B(.16,.7,.16,lx,.35,lz);return g};
  const cows=[];for(let h=0;h<18;h++){const p=spot(40,200);if(!p)continue;const n=3+((r()*2)|0);for(let i=0;i<n;i++){const c=cow([0x5a3424,0xe8e0d0,0x2a2220,0x8a5a3a][(r()*4)|0]);c.position.set(p[0]+(r()-.5)*14,0,p[1]+(r()-.5)*14);c.rotation.y=r()*6;c.userData={t:r()*5,h:c.rotation.y};X.scene.add(c);cows.push(c)}}
  // 까마귀 두 마리
  const bm=new THREE.MeshBasicMaterial({color:0x111111,side:THREE.DoubleSide}),birds=[0,1].map(i=>{const g=new THREE.Group();for(const sx of [-1,1]){const w=new THREE.Mesh(new THREE.PlaneGeometry(.9,.3),bm);w.position.x=sx*.45;w.rotation.x=-Math.PI/2;g.add(w)}X.scene.add(g);return {g,a:i*3,r:30+i*12,h:28+i*8}});
  // 길 건너는 코요테·산토끼
  const mk=(col,sc)=>{const g=new THREE.Group(),m=new THREE.MeshLambertMaterial({color:col}),B=(w,h,d,x,y,z)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);g.add(b)};
    B(.35,.35,.9,0,.55,0);B(.25,.25,.35,0,.72,.55);B(.08,.22,.08,-.07,.92,.55);B(.08,.22,.08,.07,.92,.55);B(.1,.1,.45,0,.6,-.6);for(const [lx,lz] of [[-.12,-.3],[.12,-.3],[-.12,.3],[.12,.3]])B(.07,.4,.07,lx,.2,lz);g.scale.setScalar(sc);g.visible=false;X.scene.add(g);return g};
  const runner={coyote:mk(0x9a7a5a,1.15),rabbit:mk(0xb09a7a,.45),cur:null,t:0,cool:/[?&]vfx=1/.test(location.search)?5:35};
  LIFE={cows,birds,runner};window.__life={cows:cows.length}}
function lifeTick(dt,T){if(!LIFE)return;const P=T.player,X=X0,fx=Math.sin(P.h),fz=Math.cos(P.h),hr=X.localHour?X.localHour():12,day=hr>=6&&hr<19.5;
  for(const c of LIFE.cows){const d=Math.abs(c.position.x-P.x)+Math.abs(c.position.z-P.z);if(d>400)continue;c.userData.t-=dt;if(c.userData.t<0){c.userData.t=4+Math.random()*6;c.userData.h+=(Math.random()-.5)*1.2}c.rotation.y+=(c.userData.h-c.rotation.y)*dt}
  for(const b of LIFE.birds){b.a+=dt*.25;b.g.visible=day;b.g.position.set(P.x+Math.cos(b.a)*b.r,b.h,P.z+Math.sin(b.a)*b.r);b.g.rotation.y=-b.a;const f=Math.sin(performance.now()/180+b.r)*.35;b.g.children[0].rotation.z=f;b.g.children[1].rotation.z=-f}
  const R=LIFE.runner,sp=Math.hypot(P.vx,P.vz);R.cool-=dt;
  if(!R.cur&&day&&R.cool<=0&&!T.onFoot&&sp>8){R.cool=40+Math.random()*30;const ax=P.x+fx*55,az=P.z+fz*55;
    if(X.roadD(ax,az)>0){const kind=Math.random()<.5?'coyote':'rabbit',g=R[kind],sd=Math.random()<.5?1:-1;g.position.set(ax+fz*14*sd,0,az-fx*14*sd);g.rotation.y=Math.atan2(-fz*sd,fx*sd);g.userData={vx:-fz*sd*(kind==='rabbit'?6:4.5),vz:fx*sd*(kind==='rabbit'?6:4.5),t:9,flee:false};g.visible=true;R.cur=g;R.kind=kind}}
  if(R.cur){const g=R.cur,u=g.userData;u.t-=dt;g.position.x+=u.vx*dt;g.position.z+=u.vz*dt;g.position.y=Math.abs(Math.sin(u.t*(R.kind==='rabbit'?14:9)))*.15;
    if(!u.flee&&Math.hypot(g.position.x-P.x,g.position.z-P.z)<2.5){u.flee=true;{const lx=-fz,lz=fx,sd=((g.position.x-P.x)*lx+(g.position.z-P.z)*lz)>=0?1:-1,v=Math.hypot(u.vx,u.vz)*2.2;u.vx=lx*sd*v;u.vz=lz*sd*v;g.rotation.y=Math.atan2(u.vx,u.vz)}u.t=Math.min(u.t,2.5);/* 차 옆으로(차에서 먼 쪽) 달아남: 카메라 앞을 지나지 않게 */T.toast(R.kind==='rabbit'?'Jackrabbit':'Coyote','It ran off. No harm done.')}
    if(u.t<=0){g.visible=false;R.cur=null}}}

// ---------- 길가에 선 승용차와 여행자 두 명 (시안 B안): 2~3분에 한 번, 180m 앞 내 차로 쪽 갓길. 한 명은 사진, 한 명은 손 흔듦. 차도엔 안 들어옴 ----------
let STOP=null;
function stopInit(X){const THREE=X.THREE,g=new THREE.Group(),L=c=>new THREE.MeshLambertMaterial({color:c}),B=(w,h,d,m,x,y,z,p)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);(p||g).add(b);return b};
  B(1.9,.8,4.4,L(0xe8e2d6),0,.75,0);B(1.7,.6,2.2,L(0xc8c2b6),0,1.45,-.2);B(1.6,.45,.05,new THREE.MeshBasicMaterial({color:0x5a6a80}),0,1.45,.92);
  const blink=[];for(const x of [-.8,.8]){blink.push(B(.25,.15,.06,new THREE.MeshBasicMaterial({color:0xff8a1a}),x,.9,-2.23))}
  for(const [x,z] of [[-.95,1.3],[.95,1.3],[-.95,-1.3],[.95,-1.3]]){const w=new THREE.Mesh(new THREE.CylinderGeometry(.35,.35,.25,10),L(0x1a1a1a));w.rotation.z=Math.PI/2;w.position.set(x,.35,z);g.add(w)}
  const person=(top,pants,hair,skin,ox)=>{const p=new THREE.Group();B(.42,.62,.26,L(top),0,1.18,0,p);B(.17,.82,.2,L(pants),-.1,.41,0,p);B(.17,.82,.2,L(pants),.1,.41,0,p);
    const h=new THREE.Mesh(new THREE.SphereGeometry(.15,10,8),L(skin));h.position.y=1.66;p.add(h);B(.34,.36,.3,L(hair),0,1.62,-.05,p);
    const arm=new THREE.Group();arm.position.set(.27,1.45,0);B(.1,.55,.1,L(top),0,-.27,0,arm);p.add(arm);B(.1,.55,.1,L(top),-.27,1.18,0,p);p.position.x=ox;g.add(p);return {p,arm}};
  const a=person(0x2a9a8a,0x3a3a5a,0x2a1a14,0x6a4a3a,2.3),b=person(0xe8e2d0,0x5a6a90,0xc8862a,0xe8c090,3.1);
  a.arm.rotation.x=-1.3;B(.16,.1,.08,L(0x222222),0,-.55,0,a.arm);   // 사진기 든 팔
  g.visible=false;X.scene.add(g);STOP={g,blink,wave:b.arm,cool:/[?&]vfx=1/.test(location.search)?6:90,t:0}}
function stopTick(dt,T){if(!STOP)return;const P=T.player,X=X0,fx=Math.sin(P.h),fz=Math.cos(P.h),S=STOP;S.cool-=dt;
  if(!S.g.visible&&S.cool<=0&&!T.onFoot&&Math.hypot(P.vx,P.vz)>8){S.cool=120+Math.random()*60;const ax=P.x+fx*180,az=P.z+fz*180;
    if(X.roadD(ax,az)>0){let o=3;while(o<20&&X.roadD(ax-fz*o,az+fx*o)>0)o+=.5;o+=1.6;S.g.position.set(ax-fz*o,0,az+fx*o);S.g.rotation.y=P.h;S.t=60;S.g.visible=true}}
  if(S.g.visible){S.t-=dt;const on=Math.sin(performance.now()/300)>0;for(const b of S.blink)b.visible=on;S.wave.rotation.z=Math.PI-.4+Math.sin(performance.now()/160)*.5;
    const rx=S.g.position.x-P.x,rz=S.g.position.z-P.z;if(S.t<=0||(rx*fx+rz*fz<-120))S.g.visible=false}
  window.__stop=S.g.visible?Math.round(Math.hypot(S.g.position.x-P.x,S.g.position.z-P.z)):0}
CX.init=X=>{X0=X;const THREE=X.THREE;try{stationInit(X)}catch(e){console.warn('station',e)}try{fxInit(X)}catch(e){console.warn('fx',e)}try{dustInit(X)}catch(e){console.warn('dust',e)}try{signsInit(X)}catch(e){console.warn('signs',e)}try{lifeInit(X)}catch(e){console.warn('life',e)}try{stopInit(X)}catch(e){console.warn('stop',e)}
  for(const [lon,lat,h,w,kind] of BUTTES){const [bx,bz]=X.LL(lon,lat);
    const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:draw(X,kind),transparent:true,alphaTest:.4,fog:false,depthWrite:false,side:THREE.DoubleSide}));
    m.renderOrder=-.4;m.frustumCulled=false;X.scene.add(m);cards.push({m,bx,bz,h,w})}
  window.__buttes=cards};
// 하늘 밝기에 맞춰 바위 색을 어둡게(밤엔 거의 검은 그림자, 해 질 녘엔 붉게)
const lightAt=h=>{const d=h<5||h>21?.12:h<6.5?.12+(h-5)/1.5*.6:h>19.5?.12+(21-h)/1.5*.6:h>17.5?.72+(19.5-h)/2*.28:1;return d};
CX.tick=(dt,T)=>{fuelTick();try{fxTick(dt,T)}catch(e){}try{dustTick(dt,T)}catch(e){}try{radioTick(dt,T)}catch(e){}try{lifeTick(dt,T)}catch(e){}try{stopTick(dt,T)}catch(e){}if(!X0||!cards.length)return;const cam=X0.camera;const L=lightAt(X0.localHour?X0.localHour():12);
  for(const c of cards){const dx=c.bx-cam.position.x,dz=c.bz-cam.position.z,d=Math.max(200,Math.hypot(dx,dz)),ux=dx/d,uz=dz/d;
    const ang=Math.atan2(c.h,d)*EX,wang=Math.atan2(c.w,d)*EX;   // 올려본각·폭 각도를 키움
    const H=R*Math.tan(Math.min(ang,1.2)),Wd=R*Math.tan(Math.min(wang,1.4));
    c.m.position.set(cam.position.x+ux*R,H/2-2,cam.position.z+uz*R);c.m.scale.set(Wd,H,1);c.m.rotation.set(0,Math.atan2(-ux,-uz),0);
    c.m.material.color.setScalar(L)}};
return CX})();
