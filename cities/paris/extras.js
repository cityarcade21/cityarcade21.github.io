/* 파리 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다.
   엔진은 window.CITY_X의 자리만 부른다:
   - init(X): 처음 한 번. 재질 만들기, 에펠탑
   - building(b,X): 건물 하나를 따로 만들었으면 true (개선문)
   - wallMat(b,h,X), roofMat(b,X): 건물 벽·지붕 재질
   - tiledMats: 건물 벽 재질 목록(구역 나누기, 밤 창문 밝기)
   - props(TC,A): 거리 소품을 만드는 생성 함수 (칸마다. yield로 쉬어 간다)
   - drawSign(ctx,name,ox,oy): 거리 이름판 그림(256×64)
   - stName(name): 미니맵·표지판 거리 이름 줄이기
   X는 엔진 도구(THREE, CUR, scene, windowMat, stoneMat ...), A는 소품용 도구(add, signG, R, edgeAt, inBuilding, roadD) */
window.CITY_X=(()=>{
const CX={};
let parisMats=null,zincMat=null,PM=null;
// 거리 이름 줄임: Avenue -> Av., Boulevard -> Bd, Place -> Pl., Quai -> Q.
CX.stName=n=>(n||'').replace(/^Avenue /,'Av. ').replace(/^Boulevard /,'Bd ').replace(/^Place /,'Pl. ').replace(/^Quai /,'Q. ');
// 거리 이름판 글자 나누기: 'Avenue des Champs Élysées' -> ['AVENUE DES','CHAMPS ÉLYSÉES']
const PL_SPLIT=n=>{const w=(n||'').split(' ');let i=1;while(i<w.length-1&&/^(de|des|du|la|le|les|d'|l'|aux|à|au)$/i.test(w[i]))i++;
  return [w.slice(0,i).join(' ').toUpperCase(),w.slice(i).join(' ').toUpperCase()||w[0].toUpperCase()]};
// 파란 법랑 거리 이름판: 짙은 초록 테두리 + 흰 선 + 파란 바탕, 위에 작은 글씨(AVENUE DES), 아래 큰 글씨(CHAMPS ÉLYSÉES)
CX.drawSign=(ax,name,ox,oy)=>{ax.fillStyle='#2b4a38';ax.fillRect(ox,oy,256,64);ax.fillStyle='#f2f2ec';ax.fillRect(ox+4,oy+4,248,56);ax.fillStyle='#1f3a7a';ax.fillRect(ox+7,oy+7,242,50);
  const [pre,main]=PL_SPLIT(name);ax.fillStyle='#fff';ax.textAlign='center';ax.textBaseline='middle';ax.font='bold 12px Arial,sans-serif';ax.fillText(pre,ox+128,oy+17,226);ax.font='bold 27px "Arial Narrow",Arial,sans-serif';ax.fillText(main,ox+128,oy+40,230)};

CX.init=X=>{const THREE=X.THREE;
  // 오스만 양식 크림색 돌 벽(창문 줄), 아연 지붕
  parisMats=[X.windowMat('#b9a58a',X.WARM,.36,31),X.windowMat('#c4b294',X.WARM,.32,32),X.windowMat('#a8977e',X.WARM,.4,33),X.windowMat('#bfae92',X.MIX,.34,34)];
  zincMat=new THREE.MeshLambertMaterial({color:0x4a5260});
  CX.tiledMats=[...parisMats,zincMat];
  // 거리 소품 재질과 모양(모든 칸이 같이 쓴다)
  const B=c=>new THREE.MeshBasicMaterial({color:c}),L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const [pc,px]=X.cnv(256,128);const cols=['#c8102e','#f2c230','#1f4fa0','#e8e2d0','#2b8a4a','#d8541c','#7a2a8a','#111'];
  for(let i=0;i<8;i++){px.fillStyle=cols[i];px.fillRect(i*32,0,32,128);px.fillStyle='rgba(255,255,255,.75)';px.font='bold 11px Georgia,serif';px.save();px.translate(i*32+20,120);px.rotate(-Math.PI/2);px.fillText(['THÉÂTRE','OPÉRA','CONCERT','EXPO','CINÉMA','BALLET','JAZZ','CIRQUE'][i],0,0);px.restore()}
  const [mc,mx]=X.cnv(256,48);mx.fillStyle='#24503a';mx.fillRect(0,0,256,48);mx.strokeStyle='#d9c27a';mx.lineWidth=3;mx.strokeRect(3,3,250,42);mx.fillStyle='#f0d98a';mx.font='italic bold 24px Georgia,serif';mx.textAlign='center';mx.textBaseline='middle';mx.fillText('MÉTROPOLITAIN',128,26,236);
  PM={green:L(0x23382c,0x070d0a),black:L(0x101012),brown:L(0x3e2c20,0x0c0806),iron:L(0x2f5a3a,0x081a10),hole:L(0x0c0a10),
    lit:{r:B(0xff3b30),g:B(0x38e07b),a:B(0xffb020)},dim:{r:B(0x3a1512),g:B(0x123a22),a:B(0x3a2a10)},lamp:B(0xff8a3a),
    poster:new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(pc),emissive:0x221a10}),metro:new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(mc),side:THREE.DoubleSide}),
    poleG:new THREE.CylinderGeometry(.07,.08,3.2,8),headG:new THREE.BoxGeometry(.28,.9,.26),repG:new THREE.BoxGeometry(.18,.48,.18),bulb:new THREE.SphereGeometry(.09,8,6),bulbS:new THREE.SphereGeometry(.06,6,5),
    bolG:new THREE.CylinderGeometry(.06,.07,.9,8),bolT:new THREE.SphereGeometry(.075,8,6),
    colG:new THREE.CylinderGeometry(.62,.66,2.8,16),posterG:new THREE.CylinderGeometry(.64,.64,1.9,16,1,true),domeG:new THREE.SphereGeometry(.72,16,8,0,Math.PI*2,0,Math.PI/2),finG:new THREE.ConeGeometry(.12,.5,8),
    railL:new THREE.BoxGeometry(.08,1,3.4),railB:new THREE.BoxGeometry(1.88,1,.08),holeG:new THREE.BoxGeometry(1.7,.02,3.2),postG:new THREE.CylinderGeometry(.06,.09,3,8),lampG:new THREE.SphereGeometry(.17,10,8),metroG:new THREE.PlaneGeometry(1.75,.33)};
  for(const v of Object.values(PM))for(const m of v.isMaterial?[v]:v.isBufferGeometry?[]:Object.values(v))m.userData.shared=1;   // 칸을 지워도 남긴다
  // 에펠탑: 네 다리, 아치, 전망대 두 층, 첨탑 (격자 무늬)
  {const [ex,ez]=[X.MT.eiffel[0]/10,X.MT.eiffel[1]/10],grp=new THREE.Group();
    const [c,x]=X.cnv(64,64);x.clearRect(0,0,64,64);x.strokeStyle='#fff';x.lineWidth=5;x.strokeRect(0,0,64,64);x.lineWidth=3;x.beginPath();x.moveTo(0,0);x.lineTo(64,64);x.moveTo(64,0);x.lineTo(0,64);x.stroke();
    const lt=new THREE.CanvasTexture(c);lt.wrapS=lt.wrapT=THREE.RepeatWrapping;
    const m=new THREE.MeshLambertMaterial({map:lt,transparent:true,alphaTest:.4,side:THREE.DoubleSide,color:0x8a6248,emissive:0x5a3010,emissiveIntensity:.5}),sol=new THREE.MeshLambertMaterial({color:0x6e4e3a,emissive:0x3a1e0a,emissiveIntensity:.5});
    const uvr=(g,a,b)=>{const uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*a,uv.getY(i)*b);return g};
    const frust=(r0,r1,y0,y1,rep)=>{const g=uvr(new THREE.CylinderGeometry(r1,r0,y1-y0,4,1,true).rotateY(Math.PI/4),4,rep),me=new THREE.Mesh(g,m);me.position.y=(y0+y1)/2;grp.add(me)};
    for(const a of[-1,1])for(const b of[-1,1]){const leg=new THREE.Group(),me=new THREE.Mesh(uvr(new THREE.CylinderGeometry(6,9,62,4,1,true).rotateY(Math.PI/4),2,5),m);me.position.y=31;leg.add(me);leg.position.set(a*48,0,b*48);leg.rotation.set(-b*.5,0,a*.5);grp.add(leg)}
    const deck=(sz,y)=>{const d=new THREE.Mesh(new THREE.BoxGeometry(sz,4,sz),sol);d.position.y=y;grp.add(d)};
    deck(70,58);frust(30,20,58,116,6);deck(42,116);frust(17,5,116,250,14);frust(5,3,250,276,3);deck(12,276);
    const sp=new THREE.Mesh(new THREE.CylinderGeometry(.5,1.2,24,6),sol);sp.position.y=288;grp.add(sp);
    for(let r=0;r<4;r++){const t=new THREE.Mesh(new THREE.TorusGeometry(38,2,6,20,Math.PI),sol);t.position.set([0,41,0,-41][r],18,[41,0,-41,0][r]);t.rotation.y=r*Math.PI/2;grp.add(t)}
    const bc=new THREE.Mesh(new THREE.SphereGeometry(1.6,10,8),new THREE.MeshBasicMaterial({color:0xfff2c0}));bc.position.y=300;grp.add(bc);
    grp.position.set(ex,0,ez);grp.rotation.y=-.73;X.scene.add(grp);
    window.__eiffel=grp}
};

// 벽: 큰 기념 건물(code 1, 2)은 돌, 나머지는 오스만 크림색. 지붕: 성당(code 1)은 첨탑 회색, 나머지는 아연
CX.wallMat=(b,h,X)=>b.code===1||b.code===2?X.stoneMat:X.pick(parisMats);
CX.roofMat=(b,X)=>b.code===1?X.spireMat:zincMat;

// 개선문(code 3, 높이 40m 넘음): 네 기둥, 위 덩어리, 처마
CX.building=(b,X)=>{if(!(b.code===3&&b.h>40))return false;const THREE=X.THREE;
  let best=0,ang=0;const P=b.pts;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l>best){best=l;ang=Math.atan2(c[1]-a[1],c[0]-a[0])}}
  const ca=Math.cos(-ang),sa=Math.sin(-ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=p[0]*ca-p[1]*sa,v=p[0]*sa+p[1]*ca;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  const g=new THREE.Group(),w=u1-u0,d=v1-v0,h=b.h,cu=(u0+u1)/2,cv=(v0+v1)/2;
  const bx=(sx,sy,sz,px,py,pz)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(sx,sy,sz),X.stoneMat);m.position.set(px,py,pz);g.add(m)};
  const pw=w*.3,pd=d*.3,ah=h*.62;for(const a of[-1,1])for(const c of[-1,1])bx(pw,ah,pd,a*(w-pw)/2,ah/2,c*(d-pd)/2);
  bx(w,h-ah,d,0,ah+(h-ah)/2,0);bx(w*1.04,2,d*1.04,0,h-6,0);
  const cc=Math.cos(ang),ss=Math.sin(ang);g.position.set(cu*cc-cv*ss,0,cu*ss+cv*cc);g.rotation.y=-ang;X.CUR.add(g);return true};

// 파리 거리 소품(2026-12-03 승인): 법랑 거리 이름판(모퉁이 건물 벽), 짙은 초록 신호등, 갈색 말뚝, 모리스 기둥, 기마르 메트로 입구
const PROPS_AT=window.__props=[];   // 시험용: 소품 자리
CX.props=function*(TC,A){const {add,R}=A,walk=(x,z)=>A.roadD(x,z)<-.2&&!A.inBuilding(x,z,.3);
  let q=0,yn=0;
  for(const N0 of TC.N){if(++yn%25===0)yield 'props';if(N0.e.length<3)continue;q++;
    // 거리 이름판: 길마다 모퉁이 건물 벽에 (길 쪽을 보게)
    for(const e of N0.e.slice().sort((a,b)=>b.hw-a.hw).slice(0,2)){if(!e.name||e.len<12)continue;
      const s=Math.min(7,e.len/2),p=A.edgeAt(e,e.a===N0.id?s:e.len-s),nx=-p.dz,nz=p.dx;
      for(const sd of (R()<.5?[1,-1]:[-1,1])){let hit=-1;for(let t=e.hw+.5;t<e.hw+12;t+=.6)if(A.inBuilding(p.x+nx*sd*t,p.z+nz*sd*t,0)){hit=t;break}
        if(hit<0)continue;const t=hit-.12;add(A.signG(e.name,1.7/2.3),A.signAtlas,p.x+nx*sd*t,4.5,p.z+nz*sd*t,Math.atan2(-nx*sd,-nz*sd));PROPS_AT.push(['plaque',p.x+nx*sd*t,p.z+nz*sd*t,-nx*sd,-nz*sd]);break}}
    let ev=null,eh=null;for(const e of N0.e){const p=A.edgeAt(e,e.a===N0.id?1:e.len-1);if(Math.abs(p.dz)>Math.abs(p.dx)){if(!ev||e.hw>ev.hw)ev=e}else if(!eh||e.hw>eh.hw)eh=e}
    if(!ev||!eh)continue;
    let sx=R()<.5?1:-1,sz=R()<.5?1:-1,px,pz,ok=false;
    for(let t=0;t<4&&!ok;t++){if(t)[sx,sz]=t===1?[-sx,sz]:t===2?[-sx,-sz]:[sx,-sz];px=N0.x+sx*(ev.hw+.9);pz=N0.z+sz*(eh.hw+.9);ok=walk(px,pz)}
    if(!ok)continue;
    // 신호등: 짙은 초록 낮은 기둥, 검은 신호 상자, 아래에 작은 보조등
    if(ev.hw+eh.hw>9){const go=q%2===0;add(PM.poleG,PM.green,px,1.6,pz);add(PM.headG,PM.black,px,2.85,pz-sz*.16);add(PM.repG,PM.black,px,1.55,pz-sz*.12);
      for(const [y,c] of [[3.13,go?PM.dim.r:PM.lit.r],[2.85,PM.dim.a],[2.57,go?PM.lit.g:PM.dim.g]])add(PM.bulb,c,px,y,pz-sz*.3);
      for(const [y,c] of [[1.68,go?PM.dim.r:PM.lit.r],[1.42,go?PM.lit.g:PM.dim.g]])add(PM.bulbS,c,px,y,pz-sz*.2)}
    // 갈색 말뚝: 모퉁이 보도 가장자리를 따라
    for(let k=1;k<=4;k++){const bx=px-sx*k*1.4,bz=pz;if(!walk(bx,bz))break;add(PM.bolG,PM.brown,bx,.45,bz);add(PM.bolT,PM.brown,bx,.92,bz)}
    // 모리스 기둥(광고 기둥)
    if(q%9===4){const mx=N0.x+sx*(ev.hw+2.2),mz=N0.z+sz*(eh.hw+6);if(walk(mx,mz)&&!A.inBuilding(mx,mz,1.2)){add(PM.colG,PM.green,mx,1.4,mz);add(PM.posterG,PM.poster,mx,1.55,mz,R()*6);add(PM.domeG,PM.green,mx,2.85,mz);add(PM.finG,PM.green,mx,3.55,mz);PROPS_AT.push(['morris',mx,mz])}}
    // 기마르 메트로 입구
    if(q%5===0){const ux=N0.x+sx*(ev.hw+2.6),uz=N0.z+sz*(eh.hw+9);
      if(!A.inBuilding(ux,uz,2)&&A.roadD(ux,uz)<-1.2){
        for(const e of [-.9,.9])add(PM.railL,PM.iron,ux+e,.5,uz);add(PM.railB,PM.iron,ux,.5,uz+sz*1.7);add(PM.holeG,PM.hole,ux,.03,uz);
        for(const e of [-.9,.9]){const po=add(PM.postG,PM.iron,ux+e,1.5,uz-sz*1.7);po.rotation.z=-e*.12;add(PM.lampG,PM.lamp,ux+e*.72,3.05,uz-sz*1.7)}
        add(PM.metroG,PM.metro,ux,2.55,uz-sz*1.72,sz>0?Math.PI:0);PROPS_AT.push(['metro',ux,uz,0,-sz])}}
  }
};

/* 알마 지하차도 (2026-12-03 사용자 선택: 입구·출구 모양 + 순간 이동)
   실제로는 알마 광장 밑 약 140m를 지나는 두 갈래 지하 길(BD TOPO 지하 -1)이다. 게임 길은 평평해서 땅 밑을 만들 수 없으므로
   막다른 비탈 4곳에 터널 입구를 세우고, 내 차가 입구로 들어가면 1초쯤 어두운 터널 불빛을 보여 주고 짝이 되는 반대쪽 출구로 옮긴다.
   짝(실제 한 갈래로 이어진 입구): 동쪽 남쪽 비탈 ↔ 서쪽 남쪽 비탈, 동쪽 북쪽 비탈 ↔ 서쪽 북쪽 비탈. 다른 차와 경찰은 쓰지 않는다 */
const ALMA=[[2.30273775,48.86441745],[2.30271217,48.86449554],[2.3008193,48.86415084],[2.30080076,48.86421189]];   // 동남, 동북, 서남, 서북
const ALMA_PAIR=[2,3,0,1];
let almaM=null,almaFx=null,almaT=0,almaGo=null;
function almaMouths(X){const N=X.MT.nodes;return ALMA.map(([lo,la])=>{const [x,z]=X.LL(lo,la);let b=0,bd=1e18;
  for(let i=0;i<N.length;i+=2){const d=(N[i]/10-x)**2+(N[i+1]/10-z)**2;if(d<bd){bd=d;b=i}}return bd<25?{x:N[b]/10,z:N[b+1]/10}:{x,z}})}
function almaBuild(X){const THREE=X.THREE,M=almaM=almaMouths(X);
  for(let i=0;i<4;i++){const a=M[i],b=M[ALMA_PAIR[i]],L=Math.hypot(b.x-a.x,b.z-a.z);a.dx=(b.x-a.x)/L;a.dz=(b.z-a.z)/L}   // 터널 안쪽 방향
  const conc=new THREE.MeshLambertMaterial({color:0x9a93a3}),dark=new THREE.MeshBasicMaterial({color:0x07050c}),amber=new THREE.MeshBasicMaterial({color:0xffb347}),
    tile=new THREE.MeshLambertMaterial({color:0xcfc8d6,emissive:0x2a2630});
  const [sc,sx]=X.cnv(256,64);sx.fillStyle='#1d4fa8';sx.fillRect(0,0,256,64);sx.strokeStyle='#fff';sx.lineWidth=4;sx.strokeRect(6,6,244,52);
  sx.fillStyle='#fff';sx.font='bold 30px Arial,sans-serif';sx.textAlign='center';sx.textBaseline='middle';sx.fillText('⬇ SOUTERRAIN',128,34);
  const sign=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc)});
  for(const [i,j] of [[0,1],[2,3]]){const a=M[i],b=M[j],cx=(a.x+b.x)/2,cz=(a.z+b.z)/2,dx=(a.dx+b.dx)/2,dz=(a.dz+b.dz)/2,rx=-dz,rz=dx;
    const sep=Math.abs((b.x-a.x)*rx+(b.z-a.z)*rz),W=sep+15,H=5.2,g=new THREE.Group();   // 두 비탈을 함께 덮는 입구 (비탈 폭 14m)
    const box=(w,h,d,x,y,z,m)=>{const me=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);me.position.set(x,y,z);g.add(me);return me};
    box(W,H,14,0,H/2,7.2,dark);                                  // 어두운 터널 속
    box(W+4,1.6,16,0,H+.8,8,conc);                               // 위를 지나는 광장 길 상판
    box(W+4.4,.9,.3,0,H+2.05,0,conc);                            // 난간
    for(const s of [-1,1])box(2,H,16,s*(W/2+1),H/2,8,conc);      // 양쪽 기둥
    box(1.2,H,14,0,H/2,7.2,conc);                                // 두 갈래 사이 벽
    for(const s of [-1,1])for(let k=0;k<3;k++)box(W/2-2.5,.12,.5,s*W/4,H-.25,1.2+k*3.5,amber);   // 천장 주황 등
    for(const s of [-1,1])box(.1,.5,13,s*(W/2-.06),1.4,7.4,tile);    // 벽 흰 타일 띠
    for(const s of [-1,1])box(.5,1.1,18,s*(W/2+1.75),.55,-9,conc);   // 내리막 옆 옹벽(낮은 벽)
    const sg=new THREE.Mesh(new THREE.PlaneGeometry(4.4,1.1),sign);sg.position.set(0,H+.8,-.12);sg.rotation.y=Math.PI;g.add(sg);
    g.position.set(cx,0,cz);g.rotation.y=Math.atan2(dx,dz);X.scene.add(g)}
  // 순간 이동할 때 덮는 화면: 어둠 + 지나가는 주황 등
  const st=document.createElement('style');st.textContent='#almaFx{position:fixed;inset:0;pointer-events:none;opacity:0;z-index:40;background:radial-gradient(ellipse at 50% 45%,rgba(255,240,200,.0) 0,rgba(10,7,16,.92) 38%,#05030a 70%)}'+
    '#almaFx i{position:absolute;left:50%;top:0;width:50%;height:3%;margin-left:-25%;background:#ffb347;border-radius:40%;filter:blur(3px);box-shadow:0 0 30px 10px rgba(255,160,60,.5);opacity:.85;animation:almaL .45s linear infinite}'+
    '#almaFx i:nth-child(2){animation-delay:-.15s}#almaFx i:nth-child(3){animation-delay:-.3s}'+
    '@keyframes almaL{0%{top:44%;transform:scale(.08)}100%{top:-14%;transform:scale(1.2)}}';
  document.head.appendChild(st);almaFx=document.createElement('div');almaFx.id='almaFx';almaFx.innerHTML='<i></i><i></i><i></i>';document.body.appendChild(almaFx)}
const ALMA_FX=1.3;   // 화면이 어두운 시간(초). 가운데에서 옮긴다
CX.tick=(dt,T)=>{if(!almaM)return;const P=T.player;
  if(almaT>0){almaT-=dt;const u=1-almaT/ALMA_FX;
    if(almaGo&&u>=.1){const o=almaGo;almaGo=null;T.warp(o.x,o.z,o.h)}
    almaFx.style.opacity=String(Math.min(1,u/.1,almaT/.45));if(almaT<=0){almaT=0;almaFx.style.opacity='0'}return}
  if(T.onFoot)return;
  for(let i=0;i<4;i++){const m=almaM[i],ex=P.x-m.x,ez=P.z-m.z,d=ex*m.dx+ez*m.dz,lat=Math.abs(-ex*m.dz+ez*m.dx);
    if(d>.5&&d<8&&lat<5&&P.vx*m.dx+P.vz*m.dz>2){   // 입구 선을 넘어 안쪽으로 달리는 중
      const o=almaM[ALMA_PAIR[i]];almaGo={x:o.x-o.dx*4,z:o.z-o.dz*4,h:Math.atan2(-o.dx,-o.dz)};almaT=ALMA_FX;window.__almaN=(window.__almaN||0)+1;break}}};
{const init0=CX.init;CX.init=X=>{init0(X);almaBuild(X)}}
return CX})();
