/* 모뉴먼트 밸리(Valley Road) 전용 코드. 엔진 index.html이 city.js·map.js·terrain.js 다음에 읽는다
   - init(X): 이름 있는 바위산 셋(West·East Mitten, Merrick)을 손그림 모양 카드로 (사용자 결정 2026-12-04: 먼 산은 실제 자료 하늘 그림 hz, 바위산 셋은 손그림 = B+C)
   - 휴게소 MESA STOP(지어낸 이름) 건물과 연료 칸 HUD: 자리·먹기·채우기·카드는 엔진(city.js fuel), 모양과 칸은 도시 쪽(엘 찰텐과 같은 꼴)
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
CX.init=X=>{X0=X;const THREE=X.THREE;try{stationInit(X)}catch(e){console.warn('station',e)}
  for(const [lon,lat,h,w,kind] of BUTTES){const [bx,bz]=X.LL(lon,lat);
    const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:draw(X,kind),transparent:true,alphaTest:.4,fog:false,depthWrite:false,side:THREE.DoubleSide}));
    m.renderOrder=-.4;m.frustumCulled=false;X.scene.add(m);cards.push({m,bx,bz,h,w})}
  window.__buttes=cards};
// 하늘 밝기에 맞춰 바위 색을 어둡게(밤엔 거의 검은 그림자, 해 질 녘엔 붉게)
const lightAt=h=>{const d=h<5||h>21?.12:h<6.5?.12+(h-5)/1.5*.6:h>19.5?.12+(21-h)/1.5*.6:h>17.5?.72+(19.5-h)/2*.28:1;return d};
CX.tick=(dt,T)=>{fuelTick();if(!X0||!cards.length)return;const cam=X0.camera;const L=lightAt(X0.localHour?X0.localHour():12);
  for(const c of cards){const dx=c.bx-cam.position.x,dz=c.bz-cam.position.z,d=Math.max(200,Math.hypot(dx,dz)),ux=dx/d,uz=dz/d;
    const ang=Math.atan2(c.h,d)*EX,wang=Math.atan2(c.w,d)*EX;   // 올려본각·폭 각도를 키움
    const H=R*Math.tan(Math.min(ang,1.2)),Wd=R*Math.tan(Math.min(wang,1.4));
    c.m.position.set(cam.position.x+ux*R,H/2-2,cam.position.z+uz*R);c.m.scale.set(Wd,H,1);c.m.rotation.set(0,Math.atan2(-ux,-uz),0);
    c.m.material.color.setScalar(L)}};
return CX})();
