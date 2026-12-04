/* 모뉴먼트 밸리(Valley Road) 전용 코드. 엔진 index.html이 city.js·map.js·terrain.js 다음에 읽는다
   - init(X): 이름 있는 바위산 셋(West·East Mitten, Merrick)을 손그림 모양 카드로 (사용자 결정 2026-12-04: 먼 산은 실제 자료 하늘 그림 hz, 바위산 셋은 손그림 = B+C)
   - 휴게소 MESA STOP(지어낸 이름) 건물과 연료 칸 HUD: 자리·먹기·채우기·카드는 엔진(city.js fuel), 모양과 칸은 도시 쪽(엘 찰텐과 같은 꼴)
   - 지루함 끊기(시안 valley_scenes_v2, 2026-12-04 승인): 회전초가 길을 가로질러 굴러감, 맞은편 대형 트럭이 스쳐 가며 바람으로 차를 밈(가까이 스치면 +$40), 밤엔 길가에 말(OPEN RANGE)
   - 먼지 회오리(낮), 녹색 거리 표지판(US-163 약 3km마다 양쪽, MEXICAN HAT·KAYENTA·GAS 마일), 라디오 칩(누르면 켜짐, 잔잔한 소리)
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
  for(const ox of [0,3.2]){B(.6,.7,1.8,ox,1.3,0);B(.35,.9,.4,ox,1.75,.95,-.5);B(.3,.3,.6,ox,2.15,1.25);for(const ex of [-.1,.1]){const e=new THREE.Mesh(new THREE.SphereGeometry(.06,6,4),eye);e.position.set(ox+ex,2.2,1.56);g.add(e)}for(const [lx,lz] of [[-.2,-.7],[.2,-.7],[-.2,.7],[.2,.7]])B(.14,1,.14,ox+lx,.5,lz)}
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
  if(!H.visible&&night&&FX.hT<=0&&driving){FX.hT=60+Math.random()*40;const ax=P.x+fx*70,az=P.z+fz*70;let o=4;while(o<20&&onRoad(X,ax-fz*o,az+fx*o))o+=1;o+=2.5;const hx=ax-fz*o,hz=az+fx*o;   // 내 차로 쪽 길가(전조등이 닿는 쪽), 차도 끝에서 2.5m
    if(onRoad(X,ax,az)&&o<22){H.position.set(hx,0,hz);H.rotation.y=P.h+Math.PI;H.userData={t:25};H.visible=true;T.toast('Open range','Horses by the road. Ease off.',T.kay('vr_horse'))}}
  if(H.visible){H.userData.t-=dt;if(H.userData.t<=0||Math.hypot(H.position.x-P.x,H.position.z-P.z)>200&&H.userData.t<20)H.visible=false}
  // 바위산이 앞쪽(±25도) 8km 안에 처음 보이면 한 번: Kay 대사(vr_rocks)
  if(!FX.rocks&&driving)for(const c of cards){const dx=c.bx-P.x,dz=c.bz-P.z,d=Math.hypot(dx,dz);if(d<8000&&(dx*fx+dz*fz)/d>.9){FX.rocks=1;T.toast('Red rocks ahead','The buttes of the valley',T.kay('vr_rocks'));break}}
  window.__vfx={weed:W.visible,truck:K.visible,horses:H.visible}}

// ---------- 먼지 회오리(더스트 데빌, 시안 v2): 낮 9~18시, 50~90초마다 옆 들판 150~350m에 솟았다 20초 뒤 사라짐 ----------
let DD=null;
function dustInit(X){const THREE=X.THREE,g=new THREE.Group(),[c,x]=X.cnv(64,128);const gr=x.createLinearGradient(0,0,64,0);gr.addColorStop(0,'rgba(200,140,90,0)');gr.addColorStop(.5,'rgba(210,160,110,.55)');gr.addColorStop(1,'rgba(200,140,90,0)');x.fillStyle=gr;x.fillRect(0,0,64,128);
  const t=new THREE.CanvasTexture(c);for(let k=0;k<4;k++){const m=new THREE.Mesh(new THREE.CylinderGeometry(3+k*2.2,1+k*.6,22,16,1,true),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,side:THREE.DoubleSide,opacity:.5}));m.position.y=11+k*14;m.scale.y=1+k*.25;g.add(m)}
  g.visible=false;X.scene.add(g);DD={g,t:0,cool:/[?&]vfx=1/.test(location.search)?3:30}}
function dustTick(dt,T){if(!DD)return;const P=T.player,X=X0,hr=X.localHour?X.localHour():12,day=hr>=9&&hr<18;DD.cool-=dt;
  if(!DD.g.visible&&day&&DD.cool<=0){DD.cool=50+Math.random()*40;const fx=Math.sin(P.h),fz=Math.cos(P.h),sd=Math.random()<.5?1:-1,d=150+Math.random()*200,a=180+Math.random()*120;
    const x=P.x+fx*d+fz*a*sd*.6,z=P.z+fz*d-fx*a*sd*.6;if(!onRoad(X,x,z)){DD.g.position.set(x,0,z);DD.t=20;DD.g.visible=true}}
  if(DD.g.visible){DD.t-=dt;const k=Math.min(1,(20-DD.t)/3,DD.t/3);DD.g.children.forEach((m,i)=>{m.rotation.y+=dt*(2.5-i*.4);m.material.opacity=.5*k});DD.g.position.x+=dt*1.2;if(DD.t<=0)DD.g.visible=false}}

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
      const g=new THREE.Group(),o=(hw+3)*dir;g.position.set(x-dz*o,0,z+dx*o);   // 가는 방향 오른쪽 길가g.rotation.y=Math.atan2(dx*dir,dz*dir)+Math.PI;
      const board=new THREE.Mesh(new THREE.PlaneGeometry(3.6,2.25),new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c),emissive:0x0a1a0e}));board.position.y=3.6;g.add(board);
      for(const px of [-1.3,1.3]){const p=new THREE.Mesh(new THREE.BoxGeometry(.12,3.6,.12),post);p.position.set(px,1.8,-.05);g.add(p)}
      X.scene.add(g)}}
  window.__signs=used.length}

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
CX.init=X=>{X0=X;const THREE=X.THREE;try{stationInit(X)}catch(e){console.warn('station',e)}try{fxInit(X)}catch(e){console.warn('fx',e)}try{dustInit(X)}catch(e){console.warn('dust',e)}try{signsInit(X)}catch(e){console.warn('signs',e)}
  for(const [lon,lat,h,w,kind] of BUTTES){const [bx,bz]=X.LL(lon,lat);
    const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:draw(X,kind),transparent:true,alphaTest:.4,fog:false,depthWrite:false,side:THREE.DoubleSide}));
    m.renderOrder=-.4;m.frustumCulled=false;X.scene.add(m);cards.push({m,bx,bz,h,w})}
  window.__buttes=cards};
// 하늘 밝기에 맞춰 바위 색을 어둡게(밤엔 거의 검은 그림자, 해 질 녘엔 붉게)
const lightAt=h=>{const d=h<5||h>21?.12:h<6.5?.12+(h-5)/1.5*.6:h>19.5?.12+(21-h)/1.5*.6:h>17.5?.72+(19.5-h)/2*.28:1;return d};
CX.tick=(dt,T)=>{fuelTick();try{fxTick(dt,T)}catch(e){}try{dustTick(dt,T)}catch(e){}try{radioTick(dt,T)}catch(e){}if(!X0||!cards.length)return;const cam=X0.camera;const L=lightAt(X0.localHour?X0.localHour():12);
  for(const c of cards){const dx=c.bx-cam.position.x,dz=c.bz-cam.position.z,d=Math.max(200,Math.hypot(dx,dz)),ux=dx/d,uz=dz/d;
    const ang=Math.atan2(c.h,d)*EX,wang=Math.atan2(c.w,d)*EX;   // 올려본각·폭 각도를 키움
    const H=R*Math.tan(Math.min(ang,1.2)),Wd=R*Math.tan(Math.min(wang,1.4));
    c.m.position.set(cam.position.x+ux*R,H/2-2,cam.position.z+uz*R);c.m.scale.set(Wd,H,1);c.m.rotation.set(0,Math.atan2(-ux,-uz),0);
    c.m.material.color.setScalar(L)}};
return CX})();
