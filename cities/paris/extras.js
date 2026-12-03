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
  parisMats=[X.windowMat('#a08a68',X.WARM,.36,31),X.windowMat('#a89272',X.WARM,.32,32),X.windowMat('#958062',X.WARM,.4,33),X.windowMat('#a48e6e',X.MIX,.34,34)];   // 2026-12-03 시안 2: 한낮에 하얗게 뜨지 않게 진한 꿀색 돌
  zincMat=new THREE.MeshLambertMaterial({color:0x323a48});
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
/* 큰 건물(2026-12-03 사용자 승인 시안 A안+B안): 면적 2,000㎡ 넘고 높이 12~40m인 보통 건물은 오스만 벽(키 큰 창, 2·5층 쇠 발코니 줄, 1층 돌 띠와 아치),
   5,000㎡ 넘으면 궁전 벽(밝은 돌, 둥근 아치 창, 세로 기둥 줄). 둘 다 위에 망사르 지붕(엔진 CX.mansard): 회색 아연 비탈 + 지붕창 + 굴뚝 */
let hausMats=null,palMats=null,smallMats=null,MSA=null,MSB=null;
const bArea=b=>{if(b._A!==undefined)return b._A;const P=b.pts;let A=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A+=a[0]*c[1]-c[0]*a[1]}return b._A=Math.abs(A)/2};
const bigKind=b=>b.code!==0||b.h<12||b.h>40?0:bArea(b)>5000?2:bArea(b)>2000?1:0;
function facadeMat(X,kind,seed,bal){bal=bal||[2,5];   // bal: 쇠 발코니 줄이 있는 층(작은 건물은 여러 가지로 섞는다)
  const THREE=X.THREE;let r=seed*9301+49297;const R=()=>((r=(r*16807)%2147483647)/2147483647);const W=256,H=384,[a,x]=X.cnv(W,H),[b,y]=X.cnv(W,H);
  const wall=kind===2?['#a49274','#9c8a6c'][seed%2]:['#a08660','#9a8262','#a48c68','#968060'][seed%4],line=kind===2?'#8e8068':'#7e6a50';   // 시안 2: 진한 꿀색 돌
  x.fillStyle=wall;x.fillRect(0,0,W,H);y.fillStyle='#000';y.fillRect(0,0,W,H);
  for(let i=0;i<1200;i++){x.fillStyle=R()<.5?'rgba(0,0,0,.05)':'rgba(255,255,255,.05)';x.fillRect(R()*W,R()*H,2,2)}
  for(let row=0;row<16;row++){const top=H-(row+1)*24;   // 아래에서 row층(한 칸 = 폭 2m, 높이 3m)
    x.fillStyle=line;x.fillRect(0,top+23,W,1);
    if(row===0){   // 1층: 돌 띠(가로 줄눈) + 아치 문
      x.fillStyle='rgba(0,0,0,.12)';for(let k=0;k<3;k++)x.fillRect(0,top+6+k*7,W,1);
      for(let col=0;col<16;col+=2){const wx=col*16+6;x.fillStyle='#2b3346';x.fillRect(wx,top+7,20,17);x.beginPath();x.arc(wx+10,top+7,10,Math.PI,0);x.fill();
        if(R()<.5){y.fillStyle='#ffcf80';y.globalAlpha=.6;y.fillRect(wx,top+7,20,17);y.globalAlpha=1}}
      continue}
    if(kind===2){for(let col=0;col<16;col+=2){x.fillStyle='rgba(255,255,255,.22)';x.fillRect(col*16,top,4,24)}}   // 궁전: 세로 기둥 줄
    for(let col=0;col<16;col++){if(kind===2&&col%2===0)continue;const ww=kind===2?10:8,wh=kind===2?18:17,wx=col*16+(16-ww)/2+(kind===2?2:0),wy=top+3;
      const lit=R()<(row===1?.25:.38);x.fillStyle=lit?['#ffd59a','#ffe7c2','#fff1d6'][Math.floor(R()*3)]:'#3d4458';
      if(kind===2){x.fillRect(wx,wy+5,ww,wh-5);x.beginPath();x.arc(wx+ww/2,wy+5,ww/2,Math.PI,0);x.fill()}else x.fillRect(wx,wy,ww,wh);
      if(!lit){x.fillStyle='rgba(150,160,230,.12)';x.fillRect(wx,wy,ww,3)}else{y.globalAlpha=.5+R()*.5;y.fillStyle='#ffd59a';y.fillRect(wx,wy,ww,wh);y.globalAlpha=1}
      x.fillStyle='rgba(255,250,235,.55)';x.fillRect(wx-1,wy-2,ww+2,2);   // 창 위 돌 처마
      x.fillStyle='rgba(0,0,0,.25)';x.fillRect(wx+ww/2-.5,wy,1,wh)}   // 창 가운데 살
    if(kind===1&&bal.includes(row)){x.fillStyle='#1d1f26';x.fillRect(0,top+19,W,3);for(let k=0;k<W;k+=4)x.fillRect(k,top+14,1,6);x.fillRect(0,top+13,W,1)}   // 2·5층 쇠 발코니 줄
    else if(kind===1&&row>2){for(let col=0;col<16;col++){x.fillStyle='#1d1f26';x.fillRect(col*16+4,top+18,8,1);for(let k=0;k<8;k+=2)x.fillRect(col*16+4+k,top+18,1,3)}}   // 다른 층: 창마다 작은 난간
  }
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
  return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})}
function bigInit(X){const THREE=X.THREE;hausMats=[0,1,2].map(i=>facadeMat(X,1,41+i));palMats=[0,1].map(i=>facadeMat(X,2,51+i));
  smallMats=[[2,5],[2],[5],[2,5]].map((bal,i)=>facadeMat(X,1,61+i,bal));   // 시안 3: 작은 건물도 오스만 벽(발코니 층을 섞어 단조롭지 않게)
  CX.tiledMats.push(...hausMats,...palMats,...smallMats);
  for(const m of CX.tiledMats)if(m.color)m.color.multiplyScalar(.82);   // 파리 벽·지붕만 빛을 덜 받게(한낮에 하얗게 날아가지 않게)
  const dormer=new THREE.MeshLambertMaterial({color:0x9c8a6a}),win=new THREE.MeshLambertMaterial({color:0x2b3346,emissive:0x1a1408}),chim=new THREE.MeshLambertMaterial({color:0xb3866a});
  for(const m of [dormer,win,chim])m.userData.shared=1;
  MSA={mh:4.2,ins:2.4,dormer,win,chim,gap:4.2};MSB={mh:3.6,ins:2.6,dormer,win,chim,gap:6}}
CX.mansard=b=>{const k=bigKind(b);return k===1?MSA:k===2?MSB:null};
CX.wallMat=(b,h,X)=>{const k=bigKind(b),s=Math.abs(Math.round(b.pts[0][0]*3+b.pts[0][1]*7));if(k&&hausMats)return k===2?palMats[s%2]:hausMats[s%3];
  if(b.code===1||b.code===2)return X.stoneMat;return smallMats&&b.h>=6?smallMats[s%4]:X.pick(parisMats)};   // 6m 안 되는 낮은 건물은 원래 창문 벽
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

/* 랜드마크 3곳(2026-12-03 사용자 승인 시안): 루브르 유리 피라미드, 그랑 팔레 유리 둥근 지붕, 앵발리드 황금 돔.
   지도의 건물을 자리(경위도)와 넓이로 알아본다. 피라미드·돔은 원래 건물 대신 세우고(true), 그랑 팔레는 건물은 그대로 두고 지붕만 얹는다(false) */
let LM=null;
// 앵발리드 기단 벽: 하얀 돌기둥 한 칸(기둥 + 사이 창)을 n번 둘러 붙인다. k=0 아래 큰 기둥 줄, k=1 위 작은 기둥 줄(둥근 창)
function colMat(X,n,k){const THREE=X.THREE,[a,x]=X.cnv(64,256),[b,y]=X.cnv(64,256);x.fillStyle='#b4a68a';x.fillRect(0,0,64,256);y.fillStyle='#000';y.fillRect(0,0,64,256);
  x.fillStyle='#e8e0cc';x.fillRect(0,0,64,14);x.fillRect(0,242,64,14);x.fillStyle='rgba(0,0,0,.18)';x.fillRect(0,14,64,3);
  x.fillStyle='#3d4458';const wy=k?60:90,wh=k?120:110;x.fillRect(38,wy,18,wh);x.beginPath();x.arc(47,wy,9,Math.PI,0);x.fill();y.fillStyle='#ffd59a';y.globalAlpha=.7;y.fillRect(38,wy,18,wh);y.globalAlpha=1;
  x.fillStyle='#efe8d6';x.fillRect(6,17,22,225);x.fillStyle='rgba(255,255,255,.55)';x.fillRect(10,17,6,225);x.fillStyle='rgba(0,0,0,.15)';x.fillRect(24,17,4,225);
  x.fillStyle='#e8e0cc';x.fillRect(2,17,30,8);x.fillRect(2,232,30,10);
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=THREE.RepeatWrapping;t.repeat.set(n,1)}
  return new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2})}
const bCen=b=>{const P=b.pts;let x=0,z=0;for(const p of P){x+=p[0];z+=p[1]}return [x/P.length,z/P.length]};
const bAng=b=>{const P=b.pts;let best=0,ang=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l>best){best=l;ang=Math.atan2(c[1]-a[1],c[0]-a[0])}}return ang};
function lmInit(X){const THREE=X.THREE;
  const grid=(bg,ln,n,w)=>{const [c,x]=X.cnv(128,128);x.fillStyle=bg;x.fillRect(0,0,128,128);x.fillStyle=ln;for(let i=0;i<n;i++){x.fillRect(i*128/n,0,w,128);x.fillRect(0,i*128/n,128,w)}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;return t};
  const glass=(t,c,e)=>new THREE.MeshLambertMaterial({map:t,color:c,emissive:e,transparent:true,opacity:.88,side:THREE.DoubleSide,depthWrite:false});
  const pyrT=grid('#a8d4ec','#4a5e74',8,3);pyrT.repeat.set(4,4);
  const gpT=grid('#cfe6e8','#2f5b4a',6,4);gpT.repeat.set(12,6);
  const gdT=grid('#cfe6e8','#2f5b4a',6,4);gdT.repeat.set(16,4);
  const [rc,rx]=X.cnv(256,64);rx.fillStyle='#d9a62a';rx.fillRect(0,0,256,64);for(let i=0;i<256;i+=16){rx.fillStyle='#8a6210';rx.fillRect(i,0,3,64);rx.fillStyle='#f4d27a';rx.fillRect(i+5,0,3,64)}
  const ribT=new THREE.CanvasTexture(rc);ribT.wrapS=THREE.RepeatWrapping;
  const [fc,fx]=X.cnv(48,32);for(const [i,c] of ['#1f4fa0','#ffffff','#d0202e'].entries()){fx.fillStyle=c;fx.fillRect(i*16,0,16,32)}
  LM={pyr:X.LL(2.33585,48.86100),gp:X.LL(2.3125,48.8661),inv:X.LL(2.31255,48.85485),
    pyrM:glass(pyrT,0x9cb6cc,0x1c3a52),frameM:new THREE.MeshLambertMaterial({color:0x3a4656}),
    gpM:glass(gpT,0xa8bcc0,0xd8a050),gdM:glass(gdT,0xa8bcc0,0xd8a050),drA:colMat(X,24,0),drB:colMat(X,16,1),
    goldM:new THREE.MeshLambertMaterial({map:ribT,emissive:0x3a2804}),goldS:new THREE.MeshLambertMaterial({color:0xe0b040,emissive:0x4a3408}),
    flagM:new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(fc),side:THREE.DoubleSide}),pole:new THREE.MeshLambertMaterial({color:0x333338})};
  for(const k in LM)if(LM[k]&&LM[k].isMaterial)LM[k].userData.shared=1;
  CX.tiledMats.push(LM.gpM,LM.gdM,LM.drA,LM.drB)}   // 밤에만 밝아지게(엔진이 emissiveIntensity를 낮 .12 ~ 밤 1로 바꾼다): 그랑 팔레 유리는 안쪽 금빛, 앵발리드 기단은 창 불빛
const near=(c,p,r)=>Math.hypot(c[0]-p[0],c[1]-p[1])<r;
const isGP=b=>b.code===0&&bArea(b)>25000&&LM&&near(bCen(b),LM.gp,90);
function lmBuild(b,X){if(!LM)return false;const THREE=X.THREE,c=bCen(b),A=bArea(b),G=new THREE.Group(),add=(g,m,x,y,z)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);G.add(o);return o};
  if(b.code===2&&A>800&&A<2000&&near(c,LM.pyr,25)){   // 루브르 피라미드: 밑변 = 지도 모양, 높이 21.6m
    const side=Math.sqrt(A),r=side/Math.SQRT2,h=21.6,g=new THREE.ConeGeometry(r,h,4,1,true);
    const m=add(g,LM.pyrM,c[0],h/2,c[1]);m.rotation.y=-bAng(b)+Math.PI/4;
    const e=new THREE.LineSegments(new THREE.EdgesGeometry(g),new THREE.LineBasicMaterial({color:0x2a3442}));e.position.copy(m.position);e.rotation.copy(m.rotation);G.add(e);
    X.CUR.add(G);return true}
  if(b.code===1&&A>500&&A<1300&&near(c,LM.inv,35)){   // 앵발리드 돔: 둥근 기단 → 기둥 북 → 황금 돔 → 등탑 → 첨탑(꼭대기 107m)
    const r=Math.sqrt(A/Math.PI);
    add(new THREE.CylinderGeometry(r,r,44,32,1,true),LM.drA,c[0],22,c[1]);add(new THREE.CircleGeometry(r,32).rotateX(-Math.PI/2),X.stoneMat,c[0],44,c[1]);
    add(new THREE.CylinderGeometry(r*.8,r*.8,14,32,1,true),LM.drB,c[0],51,c[1]);
    add(new THREE.CylinderGeometry(r*.86,r*.86,1.2,28),X.stoneMat,c[0],58.6,c[1]);
    const d=add(new THREE.SphereGeometry(r*.8,28,12,0,Math.PI*2,0,Math.PI/2),LM.goldM,c[0],58,c[1]);d.scale.y=28/(r*.8);
    add(new THREE.CylinderGeometry(r*.16,r*.18,9,12),LM.goldS,c[0],90,c[1]);
    add(new THREE.ConeGeometry(r*.17,10,12),LM.goldS,c[0],99.5,c[1]);add(new THREE.SphereGeometry(.9,8,6),LM.goldS,c[0],105,c[1]);
    X.CUR.add(G);return true}
  if(isGP(b)){   // 그랑 팔레: 본관(남북 235m) 위 유리 반원 지붕 + 서쪽 날개 지붕 + 가운데 돔 + 깃발. 건물 자체는 엔진이 그대로 세운다
    const h=b.h,T=[-573,-340],B=[-583,-138],L=Math.hypot(B[0]-T[0],B[1]-T[1]),ang=Math.atan2(B[0]-T[0],B[1]-T[1]),cx=(T[0]+B[0])/2,cz=(T[1]+B[1])/2;   // 본관 축(게임 좌표, OSM 모양에서 잼)
    const vault=(len,rad,rise,x,z,ry,m)=>{const v=new THREE.Mesh(new THREE.CylinderGeometry(rad,rad,len,20,1,true,Math.PI/2,Math.PI),m);v.rotation.x=Math.PI/2;v.scale.z=rise/rad;
      const w=new THREE.Group();w.position.set(x,h,z);w.rotation.y=ry;w.add(v);G.add(w)};
    vault(L,30,15,cx,cz,ang,LM.gpM);
    const wz=-243,dx=T[0]+(B[0]-T[0])*(wz-T[1])/(B[1]-T[1]);   // 서쪽 날개(동서)와 만나는 자리에 돔
    vault(dx+728,20,10,(dx-728)/2,wz,ang+Math.PI/2,LM.gdM);
    add(new THREE.CylinderGeometry(19,19,12,24,1,true),LM.gdM,dx,h+6,wz);
    const dm=add(new THREE.SphereGeometry(19,24,10,0,Math.PI*2,0,Math.PI/2),LM.gdM,dx,h+12,wz);
    add(new THREE.CylinderGeometry(.2,.2,10,6),LM.pole,dx,h+31+5,wz);
    add(new THREE.PlaneGeometry(4.5,3),LM.flagM,dx+2.25,h+31+8.5,wz);
    X.CUR.add(G);return false}
  return false}
{const b0=CX.building;CX.building=(b,X)=>lmBuild(b,X)||b0(b,X)}
{const m0=CX.mansard;CX.mansard=(b,h,X)=>isGP(b)?null:m0(b,h,X)}
{const init0=CX.init;CX.init=X=>{init0(X);almaBuild(X);bigInit(X);lmInit(X)}}

/* 메트로 출구 (2026-12-03 사용자 승인, 역마다 2개씩): 실제 자리(OSM, tools/paris/metro.py가 아래 METRO를 채운다)
   문화재 출구는 기마르 아치(초록 쇠 난간·기둥, 빨간 등, METROPOLITAIN 판), 나머지는 돌 난간 + 파란 MÉTRO 판 + 노란 테두리 M 기둥.
   둘 다 옆에 역 이름판. 미니맵에 M(15m 안 같은 역은 하나), 출구 60m 안이면 위치 표시 뒤에 "· Ⓜ 역 이름" */
/*METRO*/const METRO={"n":["Abbesses","Alexandre Dumas","Alma-Marceau","Alésia","Anatole France","Anvers","Argentine","Arts et Métiers","Assemblée Nationale","Avenue Émile Zola","Avron","Balard","Barbès - Rochechouart","Bastille","Bel-Air","Belleville","Bercy","Bibliothèque François Mitterrand","Billancourt","Bir-Hakeim","Blanche","Bobigny - Pantin - Raymond Queneau","Boissière","Bolivar","Bonne Nouvelle","Botzaris","Boucicaut","Boulogne - Jean Jaurès","Boulogne - Pont de Saint-Cloud","Bourse","Brochant","Bréguet-Sabin","Buttes Chaumont","Buzenval","Bérault","Cadet","Cambronne","Campo-Formio","Cardinal Lemoine","Censier - Daubenton","Champs-Élysées - Clemenceau","Chardon-Lagache","Charenton - Écoles","Charles Michels","Charles de Gaulle — Étoile","Charonne","Chaussée d'Antin - La Fayette","Chemin Vert","Chevaleret","Château Landon","Château Rouge","Château d'Eau","Château de Vincennes","Châtelet","Cité","Cluny-La Sorbonne","Colonel Fabien","Commerce","Concorde","Convention","Corentin Cariou","Corentin Celton","Corvisart","Coteaux Beauclair","Cour Saint-Émilion","Courcelles","Couronnes","Crimée","Croix de Chavaux","Danube","Daumesnil","Denfert-Rochereau","Dugommier","Dupleix","Duroc","Edgar Quinet","Esplanade de La Défense","Europe","Exelmans","Faidherbe — Chaligny","Falguière","Filles du Calvaire","Franklin D. Roosevelt","Félix Faure","Gallieni","Gambetta","Gare d'Austerlitz","Gare de Lyon","Gare de l'Est","Gare du Nord","Gaîté","George V","Glacière","Goncourt","Grands Boulevards","Guy Môquet","Havre - Caumartin","Hoche","Hôtel de Ville","Invalides","Iéna","Jacques Bonsergent","Jasmin","Jaurès","Javel - André Citroën","Jourdain","Jules Joffrin","Jussieu","Kléber","La Chapelle","La Dhuys","La Défense - Grande Arche","La Fourche","La Motte-Picquet - Grenelle","La Muette","La Tour Maubourg","Lamarck - Caulaincourt","Laumière","Le Peletier","Ledru-Rollin","Les Gobelins","Les Halles","Les Sablons","Liberté","Liège","Louis Blanc","Louise Michel","Lourmel","Louvre - Rivoli","Mabillon","Mairie d'Issy","Mairie de Montreuil","Mairie de Montrouge","Mairie des Lilas","Maison Blanche","Malakoff - Plateau de Vanves","Malesherbes","Maraîchers","Marcadet - Poissonniers","Marcadet - Poissonniers","Marcel Sembat","Marx Dormoy","Maubert - Mutualité","Michel Bizot","Michel-Ange - Auteuil","Michel-Ange - Molitor","Mirabeau","Miromesnil","Monceau","Montgallet","Montparnasse-Bienvenüe","Montparnasse-Bienvenüe","Montreuil - Hôpital","Mouton-Duvernet","Ménilmontant","Nation","Nationale","Notre-Dame de Lorette","Notre-Dame des Champs","Oberkampf","Odéon","Olympiades","Opéra","Ourcq","Palais Royal - Musée du Louvre","Parmentier","Passy","Pasteur","Pelleport","Pereire","Pernety","Philippe Auguste","Picpus","Pigalle","Place Monge","Place d'Italie","Place de Clichy","Place des Fêtes","Plaisance","Poissonnière","Pont Cardinet","Pont Marie","Pont Neuf","Pont de Levallois - Bécon","Pont de Sèvres","Porte Dauphine","Porte Dorée","Porte Maillot","Porte d'Auteuil","Porte d'Italie","Porte d'Ivry","Porte d'Orléans","Porte de Bagnolet","Porte de Charenton","Porte de Choisy","Porte de Clichy","Porte de Clichy","Porte de Clignancourt","Porte de Montreuil","Porte de Pantin","Porte de Saint-Cloud","Porte de Saint-Ouen","Porte de Vanves","Porte de Versailles","Porte de Vincennes","Porte de la Chapelle","Porte de la Villette","Porte des Lilas","Pré Saint-Gervais","Pyramides","Pyrénées","Père Lachaise","Quai de la Gare","Quai de la Rapée","Quatre Septembre","Rambuteau","Ranelagh","Raspail","Rennes","Reuilly — Diderot","Richard Lenoir","Richelieu - Drouot","Riquet","Robespierre","Romainville - Carnot","Rome","Rue Saint-Maur","Rue de la Pompe","Rue des Boulets","Rue du Bac","Réaumur - Sébastopol","République","Saint-Ambroise","Saint-Augustin","Saint-Fargeau","Saint-François-Xavier","Saint-Georges","Saint-Germain-des-Prés","Saint-Jacques","Saint-Lazare","Saint-Mandé","Saint-Marcel","Saint-Michel","Saint-Paul","Saint-Philippe du Roule","Saint-Placide","Saint-Sulpice","Saint-Sébastien - Froissart","Sentier","Serge Gainsbourg","Simplon","Solférino","Stalingrad","Stalingrad","Strasbourg - Saint-Denis","Sully - Morland","Sèvres-Babylone","Sèvres-Lecourbe","Ségur","Temple","Ternes","Tolbiac","Trinité d'Estienne d'Orves","Trocadéro","Tuileries","Télégraphe","Vaneau","Varenne","Vaugirard","Vavin","Victor Hugo","Villiers","Volontaires","Voltaire","Wagram","École Militaire","Église d'Auteuil","Église de Pantin","Étienne Marcel"],"e":[13293,-22623,0,0,54148,8514,1,1,54188,8501,0,1,-13756,-1007,0,2,-14634,-1155,0,2,4998,39610,0,3,4416,39542,0,3,-25858,-31129,0,4,-26110,-30977,0,4,17254,-20879,1,5,16233,-22838,0,5,-22851,-12655,0,6,-22786,-13005,0,6,25663,-1616,0,7,27759,-1172,0,7,404,3277,0,8,482,4129,0,8,-18503,18852,0,9,-18513,18717,0,9,56894,13837,0,10,-30408,29973,0,11,-31594,32444,0,11,22442,-21960,0,12,20955,-21813,0,12,36059,12776,0,13,35540,10824,0,13,59063,24645,0,14,59106,24470,0,14,41343,-9170,0,15,40350,-8397,0,15,44889,26611,0,16,43297,26240,0,16,41494,37054,0,17,41268,37753,0,17,-61631,36244,0,18,-59932,35089,0,18,-23051,10711,0,19,-22547,11709,0,19,9137,-21789,1,20,76731,-34387,0,21,76740,-34913,0,21,-22163,-3282,0,22,39255,-18520,0,23,19746,-7360,0,24,22065,-6877,0,24,50228,-17247,0,25,-23920,25427,0,26,-23699,25360,0,26,-59749,24445,0,27,-58855,23980,0,27,-68150,25687,0,28,-66768,25946,0,28,14807,-5474,0,29,15615,-5237,0,29,-381,-29306,0,30,-297,-29229,0,30,36307,9221,0,31,36615,8197,0,31,44540,-15625,0,32,59043,13538,0,33,59076,13326,0,33,80768,20760,0,34,81036,18256,0,34,17257,-13321,0,35,-13365,17943,0,36,-13397,18023,0,36,27720,31379,1,37,22947,19274,0,38,22681,19237,0,38,22712,25852,0,39,22710,26049,0,39,-5293,-3838,0,40,-5909,-3607,0,40,-39556,20970,0,41,67367,45973,0,42,68919,47469,0,42,-25324,19414,0,43,-25242,19146,0,43,-18367,-11837,0,44,-17156,-10455,0,44,47470,10413,0,45,46325,9380,0,45,9223,-10111,0,46,8011,-11266,0,46,34974,7282,0,47,34748,7254,0,47,34354,32415,0,48,34323,32345,0,48,30563,-16863,0,49,21435,-25802,0,50,21397,-25406,0,50,25928,-9415,0,51,26118,-9382,0,51,87462,21744,0,52,85389,21196,0,52,19447,4901,0,53,20715,7359,0,53,19505,9738,0,54,19729,9237,0,54,16863,13937,0,55,18092,14389,0,55,36734,-14953,1,56,-19676,21451,0,57,-19534,21201,0,57,2364,-2769,0,58,897,-3320,0,58,-17633,29393,0,59,-17378,29572,0,59,45417,-34071,0,60,45266,-34209,0,60,-30434,40613,0,61,-30335,40632,0,61,21538,38062,0,62,21504,37981,0,62,107473,-19977,0,63,47976,33654,0,64,47617,34226,0,64,-12482,-16992,0,65,-12320,-16741,0,65,43870,-5602,0,66,40963,-29450,0,67,42140,-30111,0,67,82748,7011,0,68,85103,6901,0,68,53429,-19912,0,69,55341,27403,0,70,54444,26353,0,70,8389,32964,1,71,9658,34664,0,71,50540,27518,0,72,-20171,14838,0,73,-20126,14750,0,73,-2477,18953,0,74,-3060,18785,0,74,3296,25281,0,75,-51980,-26984,0,76,-51098,-26373,0,76,1608,-16429,1,77,-44366,23198,0,78,-44859,24475,0,78,45470,15045,0,79,46656,15455,0,79,-2025,21532,0,80,33666,791,0,81,33849,649,0,81,-9534,-6643,0,82,-8031,-4963,0,82,-20865,23613,0,83,-21173,23545,0,83,70378,-1169,0,84,68774,-1265,0,84,57147,-1337,0,85,54476,-1219,0,85,32011,23333,0,86,33376,23713,0,86,38444,20292,0,87,39683,23365,0,87,27239,-13323,0,88,28652,-13696,0,88,25177,-17400,0,89,26935,-18097,0,89,1538,27914,0,90,1135,28108,0,90,-14613,-8664,0,91,-14671,-9124,0,91,16309,36109,0,92,36957,-6901,0,93,36040,-6230,0,93,16233,-8246,0,94,18584,-7878,0,94,4817,-30539,0,95,4870,-32086,0,95,5418,-10774,0,96,6099,-13005,0,96,59954,-29981,0,97,59452,-29771,0,97,24120,7924,0,98,21159,7558,0,98,-4388,3405,0,99,-4629,1753,0,99,-19531,-444,0,100,-19494,-1180,0,100,29757,-7609,0,101,29563,-7429,0,101,-38391,12714,0,102,-38305,12869,0,102,36440,-19468,0,103,37016,-21115,0,103,-31306,19823,0,104,-30413,19530,0,104,50601,-12334,0,105,50230,-12351,0,105,17766,-31577,0,106,17223,-31509,0,106,25084,19857,0,107,25173,19988,0,107,-20511,-10447,0,108,-19680,-8449,0,108,28669,-22526,0,109,28678,-22620,0,109,105795,-14158,0,110,106114,-15795,0,110,-60469,-31163,0,111,-58654,-30203,0,111,3634,-26156,0,112,3662,-26163,0,112,-16194,16656,0,113,-14990,14732,0,113,-33896,6704,0,114,-33964,6540,0,114,-7532,6890,0,115,-7399,6625,0,115,13293,-28542,0,116,43158,-23186,0,117,43254,-23586,0,117,14406,-12151,0,118,40853,14171,0,119,39025,13488,0,119,23264,30452,0,120,23702,32025,0,120,18392,1161,0,121,19061,3770,0,121,-35861,-19276,0,122,-34418,-18586,0,122,63161,41907,0,123,61727,40519,0,123,4558,-17240,0,124,32808,-19220,0,125,-23782,-27243,0,126,-23923,-27388,0,126,-27763,27582,0,127,-28554,28132,0,127,14929,3657,0,128,11181,12251,0,129,10819,12321,0,129,-34659,43619,0,130,-34756,44049,0,130,88310,2252,0,131,88837,1269,0,131,-451,50475,0,132,-947,51792,0,132,70320,-17467,0,133,71353,-17644,0,133,27590,45473,0,134,28269,47324,0,134,-16228,45800,0,135,-16166,45902,0,135,-8357,-21115,0,136,-8631,-21110,0,136,62641,12646,0,137,62579,12261,0,137,21198,-29447,0,138,21430,-28683,0,138,22950,-30103,0,139,23095,-30064,0,139,-56038,33591,0,140,-54388,32754,0,140,28977,-29323,0,141,28997,-29323,0,141,20105,15331,0,142,20320,15572,0,142,60174,29992,0,143,59269,29532,0,143,-41158,17812,0,144,-41563,17754,0,144,-43094,20811,0,145,-35115,18802,0,146,-34621,18601,0,146,-4525,-10585,0,147,-3456,-11067,0,147,-8100,-18107,1,148,50891,21772,0,149,777,24662,0,150,-67,23694,0,150,3239,22494,0,151,2086,21905,0,151,97512,-15871,0,152,98467,-15643,0,152,6647,36326,1,153,6923,35820,0,153,45970,-2930,0,154,54684,17917,0,155,56028,16717,0,155,30454,34330,0,156,11819,-13455,0,157,13267,-13535,0,157,6111,21520,0,158,6063,21258,0,158,36249,61,0,159,34232,-1484,0,159,13788,13022,0,160,15608,13476,0,160,33514,41031,0,161,34785,40557,0,161,8569,-7625,0,162,8930,-5934,0,162,48631,-25505,0,163,48377,-25607,0,163,11783,1755,1,164,10310,1485,0,164,39602,-1600,1,165,-25387,7161,0,166,-25481,7219,0,166,-5649,23621,1,167,-5934,23174,0,167,59277,-4518,0,168,-16473,-22870,0,169,-16728,-22923,0,169,-1910,33187,0,170,-1090,32612,0,170,51108,6356,1,171,50606,6321,0,171,59118,21065,0,172,12834,-20180,0,173,12293,-20378,0,173,23090,23085,0,174,23560,21589,0,174,26433,36303,0,175,25111,36584,0,175,5401,-21663,1,176,6259,-22413,0,176,52872,-14121,0,177,53601,-14298,0,177,-4485,35720,0,178,-5206,35873,0,178,21092,-14611,0,179,20989,-14759,0,179,-3526,-27447,0,180,-4957,-28345,0,180,26940,11461,0,181,26839,11407,0,181,15949,5890,0,182,15879,6158,0,182,-29939,-37478,0,183,-28885,-35745,0,183,-64543,37243,0,184,-66065,38242,0,184,-31163,-8168,0,185,-31785,-9000,0,185,62668,31669,0,186,61302,33183,0,186,-26549,-14402,0,187,-29492,-16224,0,187,-45852,18123,1,188,-44276,17612,0,188,28383,49334,0,189,29418,49906,0,189,35338,46872,0,190,36077,47408,0,190,3933,45648,0,191,3770,43946,0,191,62185,-794,0,192,64478,244,0,192,57451,35377,0,193,59434,34203,0,193,32013,48860,0,194,32357,48805,0,194,-5040,-33383,0,195,-5660,-33430,0,195,-4777,-34104,0,196,-6788,-34383,0,196,17929,-37205,0,197,17439,-37075,0,197,65853,11440,0,198,66461,11614,0,198,51838,-26765,0,199,52944,-27202,0,199,-47506,28203,0,200,-45773,28740,0,200,6223,-36862,0,201,5972,-35719,0,201,-10762,40369,0,202,-11551,40116,0,202,-24307,35122,0,203,-23142,35180,0,203,64742,18706,0,204,63427,18150,0,204,28481,-37191,0,205,28209,-36095,0,205,47970,-36874,0,206,48105,-38331,0,206,62919,-14680,0,207,64071,-14848,0,207,57490,-17710,0,208,10190,-1519,0,209,9939,-2386,0,209,47858,-11019,0,210,46737,-11030,0,210,47920,892,1,211,49083,1568,0,211,38823,29420,0,212,37923,30211,0,212,33681,19792,0,213,11261,-6153,1,214,24572,1535,0,215,24162,3262,0,215,-36846,9501,0,216,-36959,9429,0,216,7376,27697,1,217,8028,29420,0,217,5338,17471,0,218,5290,17214,0,218,48385,18531,0,219,46698,18819,0,219,37842,4118,0,220,37522,5169,0,220,12678,-8289,0,221,14136,-8979,0,221,38522,-25884,0,222,39372,-26840,0,222,75910,8871,0,223,74026,9533,0,223,87933,-22196,0,224,88051,-21133,0,224,562,-20223,1,225,42576,-438,1,226,44209,-166,0,226,-31132,-142,0,227,-30391,-41,0,227,50368,13020,0,228,50752,13392,0,228,3781,9322,0,229,3752,9165,0,229,21957,-2877,0,230,24039,-3560,0,230,32364,-4027,0,231,30134,-4596,0,231,40050,3732,0,232,38709,2277,0,232,553,-11564,0,233,764,-11715,0,233,61210,-8398,0,234,-4568,13923,0,235,12669,-16012,0,236,12343,-15811,0,236,9813,11250,0,237,9711,11507,0,237,11674,34197,0,238,11690,34156,0,238,2660,-12860,0,239,5893,-13113,0,239,70948,19592,0,240,73103,19532,0,240,29555,28266,1,241,29357,28157,0,241,16942,11845,1,242,18429,11650,0,242,29018,9607,0,243,29143,9656,0,243,-7726,-9249,0,244,-7579,-9379,0,244,4700,19016,0,245,4723,18556,0,245,7916,13650,0,246,7080,14727,0,246,34081,3080,0,247,34313,3147,0,247,19767,-3557,0,248,18323,-4014,0,248,77922,-18854,0,249,78937,-19268,0,249,19832,-33066,0,250,20068,-33109,0,250,2112,6662,0,251,1481,5769,0,251,32612,-22489,0,252,34516,-22316,0,252,36457,-23345,0,253,35855,-22495,0,253,24300,-5930,0,254,23163,-6525,0,254,30755,14321,0,255,29815,13123,0,255,4461,13803,0,256,3587,14459,0,256,-7428,20574,0,257,-9422,18718,0,258,-9598,18806,0,258,30033,-2870,1,259,29905,-4439,0,259,-15761,-15928,0,260,-16752,-15729,0,260,26771,41650,0,261,27146,42072,0,261,8754,-13919,0,262,9790,-13641,0,262,-24430,2058,0,263,-24290,466,0,263,7030,-318,0,264,7123,-275,0,264,57384,-12763,0,265,56557,-12803,0,265,402,16824,0,266,-3832,7923,0,267,-14025,27073,0,268,-14265,27027,0,268,6097,24181,0,269,6316,24026,0,269,-25545,-6596,1,270,-25630,-6657,0,270,-3731,-19215,1,271,-4674,-18701,0,271,-9140,24781,0,272,-9235,24683,0,272,43046,6164,0,273,44173,7191,0,273,-11562,-22110,0,274,-11967,-22182,0,274,-10622,10264,0,275,-10144,9776,0,275,-38010,18502,1,276,-37073,19059,0,276,68006,-32238,0,277,66080,-31840,0,277,20861,324,0,278]};/*/METRO*/
const MET=[];for(let i=0;i<METRO.e.length;i+=4)MET.push({x:METRO.e[i]/10,z:METRO.e[i+1]/10,g:METRO.e[i+2],n:METRO.n[METRO.e[i+3]]});
const MET_MM=MET.filter((m,i)=>!MET.slice(0,i).some(o=>o.n===m.n&&Math.hypot(o.x-m.x,o.z-m.z)<15));
let MM=null;
function metroInit(X){const THREE=X.THREE,L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0}),B=c=>new THREE.MeshBasicMaterial({color:c});
  const [c,x]=X.cnv(128,128);x.clearRect(0,0,128,128);x.fillStyle='#f2c230';x.beginPath();x.arc(64,64,62,0,7);x.fill();x.fillStyle='#1b2f6b';x.beginPath();x.arc(64,64,50,0,7);x.fill();
  x.fillStyle='#fff';x.font='900 70px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('M',64,68);
  const [c2,x2]=X.cnv(256,64);x2.fillStyle='#1b2f6b';x2.fillRect(0,0,256,64);x2.fillStyle='#fff';x2.font='800 40px Arial,sans-serif';x2.textAlign='center';x2.textBaseline='middle';x2.fillText('M É T R O',128,34);
  const [c3,x3]=X.cnv(256,48);x3.fillStyle='#f0d98a';x3.fillRect(0,0,256,48);x3.strokeStyle='#2f5a3a';x3.lineWidth=5;x3.strokeRect(3,3,250,42);x3.fillStyle='#24503a';x3.font='italic bold 26px Georgia,serif';x3.textAlign='center';x3.textBaseline='middle';x3.fillText('METROPOLITAIN',128,26,236);
  const tm=cv=>new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(cv),transparent:true});   // 앞면만: 뒤에서는 같은 판을 하나 더 돌려 붙여 글씨가 뒤집히지 않게
  MM={iron:L(0x2f5a3a,0x081a10),stone:L(0x9c9384),pole:L(0x3b3a40),hole:L(0x0c0a10),red:B(0xff4a2a),
    mSign:tm(c),metroSign:tm(c2),guiSign:tm(c3),
    holeG:new THREE.BoxGeometry(1.7,.02,3.2),barG:new THREE.BoxGeometry(.09,.09,3.4),balG:new THREE.BoxGeometry(.05,.8,.05),railB:new THREE.BoxGeometry(1.88,1,.08),postG:new THREE.CylinderGeometry(.06,.09,3,8),budG:new THREE.SphereGeometry(.16,10,8),
    wallG:new THREE.BoxGeometry(.22,1,3.4),wallB:new THREE.BoxGeometry(2.12,1,.22),capG:new THREE.BoxGeometry(.3,.08,3.5),thinG:new THREE.CylinderGeometry(.04,.04,1,6),
    poleG:new THREE.CylinderGeometry(.06,.07,3.3,8),discG:new THREE.CircleGeometry(.4,24),plateG:new THREE.PlaneGeometry(1.3,.42),guiG:new THREE.PlaneGeometry(1.75,.33),metroG:new THREE.PlaneGeometry(1.5,.38)};
  MM.budG.scale(1,1.5,1);
  for(const v of Object.values(MM))if(v.isMaterial||v.isBufferGeometry)v.userData.shared=1}
function plateMat(X,name){const THREE=X.THREE,[c,x]=X.cnv(256,84);x.fillStyle='#1b2f6b';x.fillRect(0,0,256,84);x.strokeStyle='#fff';x.lineWidth=4;x.strokeRect(4,4,248,76);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';
  const w=name.split(/[-–]/);if(w.length>1){x.font='bold 26px Arial,sans-serif';x.fillText(w[0].trim(),128,28,236);x.fillText(w.slice(1).join('-').trim(),128,58,236)}else{x.font='bold 28px Arial,sans-serif';x.fillText(name,128,43,236)}
  return new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c)})}
function* metroProps(TC,A,X){if(!MM||!X)return;const THREE=X.THREE,TR=TC.TR,plates={};let yn=0;
  for(const m of MET){if(m.x<TR.x0||m.x>=TR.x1||m.z<TR.z0||m.z>=TR.z1)continue;if(++yn%6===0)yield 'metro';
    const ok=(x,z)=>A.roadD(x,z)<-1.6&&!A.inBuilding(x,z,2.2);let px=m.x,pz=m.z;
    if(!ok(px,pz)){let f=null;for(let r=1;r<=12&&!f;r++)for(let k=0;k<16;k++){const a=k/16*Math.PI*2,x=m.x+Math.cos(a)*r,z=m.z+Math.sin(a)*r;if(ok(x,z)){f=[x,z];break}}if(!f)continue;[px,pz]=f}
    let bd=-1e9,ba=0;for(let k=0;k<16;k++){const a=k/16*Math.PI*2,d=A.roadD(px+Math.cos(a)*6,pz+Math.sin(a)*6);if(d>bd){bd=d;ba=a}}   // 가장 가까운 차도 쪽
    const g=new THREE.Group(),put=(geo,mat,x,y,z,rx,rz)=>{const o=new THREE.Mesh(geo,mat);o.position.set(x,y,z);if(rx)o.rotation.x=rx;if(rz)o.rotation.z=rz;g.add(o);return o},
      card=(geo,mat,x,y,z)=>{for(const r of [0,Math.PI]){const o=new THREE.Mesh(geo,mat);o.position.set(x,y,z);o.rotation.y=r;g.add(o)}};   // 양면 글씨판
    put(MM.holeG,MM.hole,0,.03,0);
    if(m.g){for(const e of [-.9,.9]){put(MM.barG,MM.iron,e,1,0);put(MM.barG,MM.iron,e,.15,0);for(let k=-3;k<=3;k++)put(MM.balG,MM.iron,e,.57,k*.55)}put(MM.railB,MM.iron,0,.5,1.7);   // 쇠 난간: 위아래 띠 + 가는 살
      for(const e of [-.9,.9]){put(MM.postG,MM.iron,e,1.5,-1.7,0,-e*.12);put(MM.budG,MM.red,e*.74,3.1,-1.7)}
      card(MM.guiG,MM.guiSign,0,2.6,-1.72)}
    else{for(const e of [-.95,.95]){put(MM.wallG,MM.stone,e,.5,0);put(MM.capG,MM.stone,e,1.03,0)}put(MM.wallB,MM.stone,0,.5,1.7);
      for(const e of [-.6,.6])put(MM.thinG,MM.pole,e,1.45,1.7);card(MM.metroG,MM.metroSign,0,2.05,1.7);
      put(MM.poleG,MM.pole,1.45,1.65,-1.6);card(MM.discG,MM.mSign,1.45,3.45,-1.6)}
    const pl=plates[m.n]||(plates[m.n]=plateMat(X,m.n));
    if(m.g)put(MM.thinG,MM.pole,1.55,1.1,-1.6).scale.y=2.2;
    card(MM.plateG,pl,1.45,m.g?2.35:2.75,-1.6);
    g.position.set(px,0,pz);g.rotation.y=Math.atan2(-Math.sin(ba),Math.cos(ba));   // 계단 긴 쪽을 차도와 나란히
    X.CUR.add(g);PROPS_AT.push(['metro',px,pz,m.n])}}
CX.mini=(ctx,P2,C,act)=>{ctx.font='900 15px Arial,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
  for(const m of MET_MM){if(Math.abs(m.x-act.x)>200||Math.abs(m.z-act.z)>200)continue;const [x,y]=P2(m.x,m.z);if(Math.hypot(x-C,y-C)>C-14)continue;
    ctx.fillStyle='#1b2f6b';ctx.strokeStyle='#fff';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ctx.fillText('M',x,y+.5)}};
// 위치 표시용 역 이름 줄이기(2026-12-03 사용자 선택): 18자 넘고 ' - '로 나뉘면 앞부분만 (Palais Royal - Musée du Louvre → Palais Royal). 이름판은 그대로 전체
const MSH=n=>n.length>18&&/ [-–—] /.test(n)?n.split(/ [-–—] /)[0]:n,MSHN={};for(const n of new Set(METRO.n)){const k=MSH(n);MSHN[k]=(MSHN[k]||0)+1}
const MSHORT=n=>{const k=MSH(n);return MSHN[k]>1&&k!==n?n:k};   // 줄인 이름이 다른 역과 겹치면(Boulogne, Michel-Ange) 전체 이름
CX.locExtra=(x,z)=>{let b=null,bd=60;for(const m of MET){const d=Math.hypot(m.x-x,m.z-z);if(d<bd){bd=d;b=m}}return b?' · Ⓜ '+MSHORT(b.n):''};
{const p0=CX.props;let XX=null;const i0=CX.init;CX.init=X=>{i0(X);XX=X;metroInit(X)};CX.props=function*(TC,A){yield* p0(TC,A);yield* metroProps(TC,A,XX)}}
return CX})();
