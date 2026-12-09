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
// 입구 자리·짝·들어가면 옮기기는 엔진 터널(city.js tunnels, NATURE_PLAN 12). 여기는 입구 모양만(portal:false)
let almaM=null;
function almaMouths(X){const T=X.tunnels;return [T[0],T[2],T[1],T[3]]}   // 엔진 순서(터널1 a·b, 터널2 a·b) → 동남, 동북, 서남, 서북
function almaBuild(X){const THREE=X.THREE,M=almaM=almaMouths(X);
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
}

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

/* ---------- 대형 건물 3곳(2026-12-08 사용자 선택, 시안 docs/mockups/paris_bigbuildings.html: 레 알 ① · 프렝탕 ② · 오데옹 ②) ----------
   레 알: 지도의 포럼 건물(1.7만㎡)을 유리 2층 건물 + 노란 잎 지붕 15장(높이 12~17m)으로 바꾼다. 밤에 유리 안쪽 불빛
   프렝탕: 오스만 대로 쪽 서쪽 건물(벽·지붕은 엔진 그대로) 위에 모서리 큰 돔 2개 + 가운데 작은 돔(회색 아연 + 금 줄)
   오데옹: 지도 건물을 돌 극장으로 바꾼다. 북쪽 광장 쪽 기둥 8개 현관 + 글씨, 양옆 1층 아치 회랑, 회색 지붕. 부딪힘은 지도 모양 그대로 */
const BB={};
function bbMats(X){if(BB.M)return BB.M;const THREE=X.THREE,L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const tex=(w,h,f,rx,ry)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new THREE.CanvasTexture(c);if(rx){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rx,ry)}return t};
  // 오데옹 벽: 창 2줄(낮 지도 / 밤 창만 빛나는 emissiveMap)
  const ow=(night)=>tex(128,128,(x,w,h)=>{x.fillStyle=night?'#000':'#d8cdb6';x.fillRect(0,0,w,h);for(const y of [18,72]){x.fillStyle=night?'#f0b860':'#4a5260';x.fillRect(48,y,32,40)}if(!night){x.fillStyle='#c4b89e';x.fillRect(0,62,w,5)}},1,1);
  const domeT=tex(256,64,(x,w,h)=>{x.fillStyle='#5a6a78';x.fillRect(0,0,w,h);x.fillStyle='#d8b048';for(let i=0;i<12;i++)x.fillRect(i*w/12,0,4,h);x.fillRect(0,h-8,w,8)});
  const lt=tex(64,64,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);x.fillStyle='#f0c070';for(let i=0;i<4;i++)x.fillRect(4+i*15,8,10,48)},1,1);
  BB.M={leaf:L(0x6e6026,{transparent:true,opacity:.9,side:THREE.DoubleSide,emissive:0x3a2c0c,emissiveIntensity:.3}),
    hGlass:L(0x6a7c86,{emissive:0xd8a860,emissiveMap:lt}),hFloor:L(0xb7ad98),post:L(0x5a5a5a),
    stone:L(0xe2d8c4),oWall:L(0xffffff,{map:ow(0),emissive:0xffffff,emissiveMap:ow(1)}),oRoof:L(0x4a5262),dark:L(0x2a2a30),
    dome:L(0xffffff,{map:domeT,emissive:0x302410}),drum:L(0xd8c9a6),gold:L(0xe0b040,{emissive:0x4a3408})};
  for(const k in BB.M)BB.M[k].userData.shared=1;
  CX.tiledMats.push(BB.M.hGlass,BB.M.oWall,BB.M.dome,BB.M.gold);   // 밤에만 빛(엔진이 낮 .12 ~ 밤 1)
  return BB.M}
const BB_HALLES=[1955,235],BB_PRINT=[531,-1104],BB_ODEON=[1337,1599];
function bbBuild(b,X){if(b.code!==0)return false;const c=bCen(b),A=bArea(b);
  if(A>15000&&A<20000&&near(c,BB_HALLES,15))return hallesBuild(b,X);
  if(A>2400&&A<3300&&near(c,BB_PRINT,12)){printempsBuild(b,X);return false}
  if(A>1800&&A<2300&&near(c,BB_ODEON,10))return odeonBuild(b,X);
  return false}
function hallesBuild(b,X){const THREE=X.THREE,M=bbMats(X),G=new THREE.Group(),P=b.pts;
  // 가장 긴 변 방향으로 지역 축(u 길이, v 폭)을 잡는다
  const ang=bAng(b),ux=Math.cos(ang),uz=Math.sin(ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;
  for(const p of P){const u=p[0]*ux+p[1]*uz,v=-p[0]*uz+p[1]*ux;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  const cu=(u0+u1)/2,cv=(v0+v1)/2,cx=cu*ux-cv*uz,cz=cu*uz+cv*ux;
  // 유리 2층 건물: 지도 모양 그대로 10m, 층 띠 2줄
  const sh=new THREE.Shape(P.map(p=>new THREE.Vector2(p[0],-p[1])));
  const eg=new THREE.ExtrudeGeometry(sh,{depth:10,bevelEnabled:false});eg.rotateX(-Math.PI/2);X.CUR.add(new THREE.Mesh(eg,M.hGlass));
  for(const y of [3.4,6.8,10]){const fg=new THREE.ExtrudeGeometry(sh,{depth:.4,bevelEnabled:false});fg.rotateX(-Math.PI/2);const f=new THREE.Mesh(fg,M.hFloor);f.position.y=y;X.CUR.add(f)}
  // 잎 지붕: 지역 좌표(x=u, z=v)에서 15장
  G.position.set(cx,0,cz);G.rotation.y=-ang;
  const RW=(u1-u0)*.98,RD=(v1-v0)*.98,N=15;
  for(let i=0;i<N;i++){const zz=-RD/2+RD*(i+.5)/N,dz=Math.abs(zz)/(RD/2);
    const geo=new THREE.PlaneGeometry(RW*(1-.25*dz*dz),RD/N*1.25,24,2),Q=geo.attributes.position;
    for(let k=0;k<Q.count;k++){const px=Q.getX(k),py=Q.getY(k),u=px/(RW/2);Q.setXYZ(k,px,16-3.5*(1-u*u)+Math.sin(u*Math.PI*1.5+i*.7)*1.2+py*.35,zz+py*.6)}
    geo.computeVertexNormals();G.add(new THREE.Mesh(geo,M.leaf))}
  const pg=new THREE.CylinderGeometry(.5,.7,13,8);
  for(const x of [-.4,-.15,.15,.4])for(const z of [-.38,.38]){const o=new THREE.Mesh(pg,M.post);o.position.set(x*RW,6.5,z*RD);G.add(o)}
  X.CUR.add(G);return true}
function printempsBuild(b,X){const THREE=X.THREE,M=bbMats(X),G=new THREE.Group(),H=b.h;
  // 오스만 대로 쪽(남) 둥근 모서리 두 곳 + 앞면 가운데(지도 모양에서 잼)
  const dome=(x,z,r,hh)=>{const add=(g,m,y)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);G.add(o);return o};
    add(new THREE.CylinderGeometry(r,r,hh*.45,20),M.drum,H+hh*.22);
    add(new THREE.SphereGeometry(r,20,10,0,Math.PI*2,0,Math.PI/2),M.dome,H+hh*.45).scale.y=hh*.9/r;
    add(new THREE.CylinderGeometry(r*.22,r*.25,hh*.35,10),M.gold,H+hh*1.53);
    add(new THREE.ConeGeometry(r*.12,hh*.3,8),M.gold,H+hh*1.85)};
  dome(499,-1097,7,15);dome(565,-1085,7,15);dome(533,-1094,4.5,9);
  X.CUR.add(G)}
function odeonBuild(b,X){const THREE=X.THREE,M=bbMats(X),G=new THREE.Group();
  const box=(x0,x1,y0,y1,z0,z1,m)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(x1-x0,y1-y0,z1-z0),m);o.position.set((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);G.add(o);return o};
  const X0=1318,X1=1353,Z0=1578,Z1=1634,H=15;
  // 벽 창 텍스처를 면 크기에 맞게(창 약 4m 간격)
  const wall=(w,h)=>{const m=M.oWall.clone();m.map=M.oWall.map.clone();m.emissiveMap=M.oWall.emissiveMap.clone();for(const t of [m.map,m.emissiveMap]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(Math.max(1,Math.round(w/4)),1);t.needsUpdate=true}CX.tiledMats.push(m);return m};
  const ws=wall(Z1-Z0,8),wf=wall(X1-X0,8);
  // 1층은 안쪽(양옆 3m 회랑), 2층부터 전체 폭
  box(X0+3,X1-3,0,7,Z0,Z1,M.stone);
  const up=box(X0,X1,7,H,Z0,Z1,[ws,ws,M.stone,M.stone,wf,wf]);up.material=[ws,ws,M.stone,M.stone,wf,wf];
  box(X0-.4,X1+.4,H,H+.8,Z0-.4,Z1+.4,M.stone);
  box(X0+3,X0+3.05,.5,6,Z0+1,Z1-1,M.dark);box(X1-3.05,X1-3,.5,6,Z0+1,Z1-1,M.dark);   // 회랑 안 그늘
  const col=new THREE.CylinderGeometry(.5,.55,6,10);
  for(const x of [X0+.6,X1-.6])for(let z=Z0+1;z<=Z1-1;z+=6.2){const o=new THREE.Mesh(col,M.stone);o.position.set(x,3,z);G.add(o)}
  // 지붕
  const rf=new THREE.Mesh(new THREE.CylinderGeometry(.5,1,1,4,1).rotateY(Math.PI/4),M.oRoof);rf.scale.set((X1-X0)*.72,6,(Z1-Z0)*.72);rf.position.set((X0+X1)/2,H+.8+3,(Z0+Z1)/2);G.add(rf);
  // 현관(북쪽): 기둥 8개, 위 돌보 + 글씨, 계단
  const PX0=1322,PX1=1349,PZ=1574.6,pc=new THREE.CylinderGeometry(.8,.9,11.4,12);
  for(let i=0;i<8;i++){const o=new THREE.Mesh(pc,M.stone);o.position.set(PX0+1+i*(PX1-PX0-2)/7,5.7+.4,PZ+.9);G.add(o)}
  box(PX0,PX1,11.8,13.6,PZ,Z0,M.stone);box(PX0-1,PX1+1,0,.4,PZ-2,Z0,M.stone);box(PX0,PX1,.4,.8,PZ-1,Z0,M.stone);
  {const [c,x]=X.cnv(512,48);x.fillStyle='#e2d8c4';x.fillRect(0,0,512,48);x.fillStyle='#3a3226';x.font='bold 30px serif';x.textAlign='center';x.fillText("THÉÂTRE DE L'ODÉON",256,35);
    const p=new THREE.Mesh(new THREE.PlaneGeometry(PX1-PX0-4,1.4),new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(c)}));p.rotation.y=Math.PI;p.position.set((PX0+PX1)/2,12.7,PZ-.03);G.add(p)}
  X.CUR.add(G);return true}
{const b0=CX.building;CX.building=(b,X)=>bbBuild(b,X)||b0(b,X)}

/* 메트로 출구 (2026-12-03 사용자 승인, 역마다 2개씩): 실제 자리(OSM, tools/paris/metro.py가 아래 METRO를 채운다)
   문화재 출구는 기마르 아치(초록 쇠 난간·기둥, 빨간 등, METROPOLITAIN 판), 나머지는 돌 난간 + 파란 MÉTRO 판 + 노란 테두리 M 기둥.
   둘 다 옆에 역 이름판. 미니맵에 M(15m 안 같은 역은 하나), 출구 60m 안이면 위치 표시 뒤에 "· Ⓜ 역 이름" */
/*METRO*/const METRO={"n":["Alma-Marceau","Argentine","Assemblée Nationale","Avenue Émile Zola","Bir-Hakeim","Boissière","Bonne Nouvelle","Bourse","Cadet","Cambronne","Cardinal Lemoine","Champs-Élysées - Clemenceau","Charles de Gaulle — Étoile","Chaussée d'Antin - La Fayette","Châtelet","Cité","Cluny-La Sorbonne","Commerce","Concorde","Dupleix","Duroc","Europe","Falguière","Franklin D. Roosevelt","George V","Grands Boulevards","Havre - Caumartin","Hôtel de Ville","Invalides","Iéna","Kléber","La Motte-Picquet - Grenelle","La Tour Maubourg","Le Peletier","Les Halles","Louvre - Rivoli","Mabillon","Maubert - Mutualité","Miromesnil","Montparnasse-Bienvenüe","Notre-Dame de Lorette","Notre-Dame des Champs","Odéon","Opéra","Palais Royal - Musée du Louvre","Place Monge","Poissonnière","Pont Neuf","Pyramides","Quatre Septembre","Rambuteau","Rennes","Richelieu - Drouot","Rue du Bac","Réaumur - Sébastopol","Saint-Augustin","Saint-François-Xavier","Saint-Georges","Saint-Germain-des-Prés","Saint-Lazare","Saint-Michel","Saint-Philippe du Roule","Saint-Placide","Saint-Sulpice","Sentier","Solférino","Strasbourg - Saint-Denis","Sèvres-Babylone","Sèvres-Lecourbe","Ségur","Ternes","Trinité d'Estienne d'Orves","Trocadéro","Tuileries","Vaneau","Varenne","École Militaire","Étienne Marcel"],"e":[-13756,-1007,0,0,-14634,-1155,0,0,-22851,-12655,0,1,-22786,-13005,0,1,404,3277,0,2,482,4129,0,2,-18503,18852,0,3,-18513,18717,0,3,-23051,10711,0,4,-22547,11709,0,4,-22163,-3282,0,5,19746,-7360,0,6,22065,-6877,0,6,14807,-5474,0,7,15615,-5237,0,7,17257,-13321,0,8,-13365,17943,0,9,-13397,18023,0,9,22947,19274,0,10,22681,19237,0,10,-5293,-3838,0,11,-5909,-3607,0,11,-18367,-11837,0,12,-17156,-10455,0,12,9223,-10111,0,13,8011,-11266,0,13,19447,4901,0,14,20715,7359,0,14,19505,9738,0,15,19729,9237,0,15,16863,13937,0,16,18092,14389,0,16,-19676,21451,0,17,-19534,21201,0,17,2364,-2769,0,18,897,-3320,0,18,-20171,14838,0,19,-20126,14750,0,19,-2477,18953,0,20,-3060,18785,0,20,1608,-16429,1,21,-2025,21532,0,22,-9534,-6643,0,23,-8031,-4963,0,23,-14613,-8664,0,24,-14671,-9124,0,24,16233,-8246,0,25,18584,-7878,0,25,5418,-10774,0,26,6099,-13005,0,26,24120,7924,0,27,21159,7558,0,27,-4388,3405,0,28,-4629,1753,0,28,-19531,-444,0,29,-19494,-1180,0,29,-20511,-10447,0,30,-19680,-8449,0,30,-16194,16656,0,31,-14990,14732,0,31,-7532,6890,0,32,-7399,6625,0,32,14406,-12151,0,33,18392,1161,0,34,19061,3770,0,34,14929,3657,0,35,11181,12251,0,36,10819,12321,0,36,20105,15331,0,37,20320,15572,0,37,-4525,-10585,0,38,-3456,-11067,0,38,2086,21905,0,39,11819,-13455,0,40,13267,-13535,0,40,6111,21520,0,41,6063,21258,0,41,13788,13022,0,42,15608,13476,0,42,8569,-7625,0,43,8930,-5934,0,43,11783,1755,1,44,10310,1485,0,44,23560,21589,0,45,21092,-14611,0,46,20989,-14759,0,46,15949,5890,0,47,15879,6158,0,47,10190,-1519,0,48,9939,-2386,0,48,11261,-6153,1,49,24572,1535,0,50,24162,3262,0,50,5338,17471,0,51,5290,17214,0,51,12678,-8289,0,52,14136,-8979,0,52,3781,9322,0,53,3752,9165,0,53,21957,-2877,0,54,24039,-3560,0,54,553,-11564,0,55,764,-11715,0,55,-4568,13923,0,56,12669,-16012,0,57,12343,-15811,0,57,9813,11250,0,58,9711,11507,0,58,2660,-12860,0,59,5893,-13113,0,59,16942,11845,1,60,18429,11650,0,60,-7726,-9249,0,61,-7579,-9379,0,61,4700,19016,0,62,4723,18556,0,62,7916,13650,0,63,7080,14727,0,63,19767,-3557,0,64,18323,-4014,0,64,2112,6662,0,65,1481,5769,0,65,24300,-5930,0,66,23163,-6525,0,66,4461,13803,0,67,3587,14459,0,67,-7428,20574,0,68,-9422,18718,0,69,-9598,18806,0,69,-15761,-15928,0,70,-16752,-15729,0,70,8754,-13919,0,71,9790,-13641,0,71,-24430,2058,0,72,-24290,466,0,72,7030,-318,0,73,7123,-275,0,73,402,16824,0,74,-3832,7923,0,75,-10622,10264,0,76,-10144,9776,0,76,20861,324,0,77]};/*/METRO*/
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
    holeG:new THREE.BoxGeometry(1.7,.02,3.2),barG:new THREE.BoxGeometry(.09,.09,3.4),balG:new THREE.BoxGeometry(.05,.8,.05),railB:new THREE.BoxGeometry(1.88,1,.08),postG:new THREE.CylinderGeometry(.06,.09,3.9,8),budG:new THREE.SphereGeometry(.23,10,8),
    wallG:new THREE.BoxGeometry(.22,1,3.4),wallB:new THREE.BoxGeometry(2.12,1,.22),capG:new THREE.BoxGeometry(.3,.08,3.5),thinG:new THREE.CylinderGeometry(.04,.04,1,6),
    poleG:new THREE.CylinderGeometry(.06,.07,5,8),discG:new THREE.CircleGeometry(.8,24),plateG:new THREE.PlaneGeometry(2.6,.84),guiG:new THREE.PlaneGeometry(3.5,.66),metroG:new THREE.PlaneGeometry(3,.76),bandG:new THREE.PlaneGeometry(2.7,.84)};
  MM.budG.scale(1,1.5,1);
  for(const v of Object.values(MM))if(v.isMaterial||v.isBufferGeometry)v.userData.shared=1}
function plateMat(X,name){const THREE=X.THREE,[c,x]=X.cnv(512,168);x.fillStyle='#1b2f6b';x.fillRect(0,0,512,168);x.strokeStyle='#fff';x.lineWidth=8;x.strokeRect(8,8,496,152);x.fillStyle='#fff';x.textAlign='center';x.textBaseline='middle';
  const w=name.split(/[-–]/);if(w.length>1){x.font='bold 52px Arial,sans-serif';x.fillText(w[0].trim(),256,56,472);x.fillText(w.slice(1).join('-').trim(),256,116,472)}else{x.font='bold 56px Arial,sans-serif';x.fillText(name,256,86,472)}
  return new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c)})}
// M 기둥 꼭대기 아래 역 이름 띠판(2026-12-08 사용자 선택, 시안 paris_metro_names ③): 남색 바탕, 노란 테두리, 흰 역 이름(긴 이름은 두 줄). 기마르 출구는 따로 이름판
function bandMat(X,name){const THREE=X.THREE,[c,x]=X.cnv(512,160);x.fillStyle='#1b2f6b';x.fillRect(0,0,512,160);x.strokeStyle='#f2c230';x.lineWidth=12;x.strokeRect(6,6,500,148);
  x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';const w=name.split(/ ?[-–—] ?/);
  const F=z=>'900 '+z+'px Roboto,"Helvetica Neue",Helvetica,Arial,sans-serif';   // 굵게·1.2배·잘 읽히는 글씨체(2026-12-08 사용자 요청)
  if(w.length>1&&name.length>14){x.font=F(60);x.fillText(w[0].trim(),256,50,484);x.fillText(w.slice(1).join(' - ').trim(),256,114,484)}
  else{x.font=F(77);x.fillText(name,256,84,484)}
  return new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c)})}
function* metroProps(TC,A,X){if(!MM||!X)return;const THREE=X.THREE,TR=TC.TR,plates={},boards={};let yn=0;
  for(const m of MET){if(m.x<TR.x0||m.x>=TR.x1||m.z<TR.z0||m.z>=TR.z1)continue;if(++yn%6===0)yield 'metro';
    const ok=(x,z)=>A.roadD(x,z)<-1.6&&!A.inBuilding(x,z,2.2);let px=m.x,pz=m.z;
    if(!ok(px,pz)){let f=null;for(let r=1;r<=12&&!f;r++)for(let k=0;k<16;k++){const a=k/16*Math.PI*2,x=m.x+Math.cos(a)*r,z=m.z+Math.sin(a)*r;if(ok(x,z)){f=[x,z];break}}if(!f)continue;[px,pz]=f}
    let bd=-1e9,ba=0;for(let k=0;k<16;k++){const a=k/16*Math.PI*2,d=A.roadD(px+Math.cos(a)*6,pz+Math.sin(a)*6);if(d>bd){bd=d;ba=a}}   // 가장 가까운 차도 쪽
    const g=new THREE.Group(),put=(geo,mat,x,y,z,rx,rz)=>{const o=new THREE.Mesh(geo,mat);o.position.set(x,y,z);if(rx)o.rotation.x=rx;if(rz)o.rotation.z=rz;g.add(o);return o},
      card=(geo,mat,x,y,z)=>{for(const r of [0,Math.PI]){const o=new THREE.Mesh(geo,mat);o.position.set(x,y,z);o.rotation.y=r;g.add(o)}};   // 양면 글씨판
    put(MM.holeG,MM.hole,0,.03,0);
    if(m.g){for(const e of [-.9,.9]){put(MM.barG,MM.iron,e,1,0);put(MM.barG,MM.iron,e,.15,0);for(let k=-3;k<=3;k++)put(MM.balG,MM.iron,e,.57,k*.55)}put(MM.railB,MM.iron,0,.5,1.7);   // 쇠 난간: 위아래 띠 + 가는 살
      for(const e of [-.9,.9]){put(MM.postG,MM.iron,e,1.95,-1.7,0,-e*.12);put(MM.budG,MM.red,e*.68,4,-1.7)}
      card(MM.guiG,MM.guiSign,0,3.5,-1.72)}
    else{for(const e of [-.95,.95]){put(MM.wallG,MM.stone,e,.5,0);put(MM.capG,MM.stone,e,1.03,0)}put(MM.wallB,MM.stone,0,.5,1.7);
      for(const e of [-.6,.6])put(MM.thinG,MM.pole,e,1.17,1.7).scale.y=2.33;card(MM.metroG,MM.metroSign,0,2.33,1.7);
      put(MM.poleG,MM.pole,1.45,2.5,-1.6);card(MM.discG,MM.mSign,1.45,5.7,-1.6);card(MM.bandG,boards[m.n]||(boards[m.n]=bandMat(X,m.n)),1.45,4.42,-1.6)}
    if(m.g){const pl=plates[m.n]||(plates[m.n]=plateMat(X,m.n));   // 기마르 출구만 따로 이름판(표지판 2배, 2026-12-08 시안 paris_metro_signs ③)
      put(MM.thinG,MM.pole,1.95,1.43,-1.6).scale.y=2.85;card(MM.plateG,pl,1.85,2.85,-1.6)}
    g.position.set(px,0,pz);g.rotation.y=Math.atan2(-Math.sin(ba),Math.cos(ba));   // 계단 긴 쪽을 차도와 나란히
    X.CUR.add(g);PROPS_AT.push(['metro',px,pz,m.n])}}
// 미니맵: 메트로 M 동그라미 + RER 파란 네모(2026-12-09 paris8 사용자 요청), 가까이 볼 때(300m)는 역 이름을 작게. 같은 역 출구가 여럿이면 이름은 한 번만
//   RER 역 자리는 OSM railway=station(network RER) 가운데, 뤽상부르는 게임 속 RER 입구(MCD.rer) 자리
const RER_MM=[['Charles de Gaulle-Étoile',-1877,-1135],['Champ de Mars - Tour Eiffel',-2251,806],['Pont de l\'Alma',-1502,161],['Invalides',-488,130],['Musée d\'Orsay',396,377],
  ['Haussmann - Saint-Lazare',600,-1216],['Auber',684,-907],['Châtelet - Les Halles',1944,261],['Saint-Michel Notre-Dame',1852,1177],['Luxembourg',1491,1899]].map(([n,x,z])=>({n,x,z}));
CX.mini=(ctx,P2,C,act)=>{ctx.textAlign='center';ctx.textBaseline='middle';
  const [ox,oy]=P2(act.x,act.z),[qx,qy]=P2(act.x+100,act.z),near=Math.hypot(qx-ox,qy-oy)>30,named=new Set(),lab=[];   // near: 100m가 30px 넘게 보이면(300m 보기) 이름도
  const inC=(x,y)=>Math.hypot(x-C,y-C)<=C-14;
  for(const m of MET_MM){if(Math.abs(m.x-act.x)>200||Math.abs(m.z-act.z)>200)continue;const [x,y]=P2(m.x,m.z);if(!inC(x,y))continue;
    ctx.font='900 15px Arial,sans-serif';ctx.fillStyle='#1b2f6b';ctx.strokeStyle='#fff';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(x,y,11,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#fff';ctx.fillText('M',x,y+.5);
    if(near&&!named.has(m.n)){named.add(m.n);lab.push([MSHORT(m.n),x,y])}}
  for(const r of RER_MM){if(Math.abs(r.x-act.x)>200||Math.abs(r.z-act.z)>200)continue;const [x,y]=P2(r.x,r.z);if(!inC(x,y))continue;
    ctx.fillStyle='#2a5fb8';ctx.strokeStyle='#fff';ctx.lineWidth=2.5;ctx.beginPath();if(ctx.roundRect)ctx.roundRect(x-15,y-9,30,18,4);else ctx.rect(x-15,y-9,30,18);ctx.fill();ctx.stroke();
    ctx.font='900 11px Arial,sans-serif';ctx.fillStyle='#fff';ctx.fillText('RER',x,y+.5);if(near)lab.push([MSHORT(r.n),x,y])}
  ctx.font='700 10px Arial,sans-serif';ctx.lineJoin='round';
  for(const [t,x,y] of lab){ctx.strokeStyle='rgba(10,12,30,.9)';ctx.lineWidth=3;ctx.strokeText(t,x,y+19);ctx.fillStyle='#fff';ctx.fillText(t,x,y+19)}};
// 위치 표시용 역 이름 줄이기(2026-12-03 사용자 선택): 18자 넘고 ' - '로 나뉘면 앞부분만 (Palais Royal - Musée du Louvre → Palais Royal). 이름판은 그대로 전체
const MSH=n=>n.length>18&&/ [-–—] /.test(n)?n.split(/ [-–—] /)[0]:n,MSHN={};for(const n of new Set(METRO.n)){const k=MSH(n);MSHN[k]=(MSHN[k]||0)+1}
const MSHORT=n=>{const k=MSH(n);return MSHN[k]>1&&k!==n?n:k};   // 줄인 이름이 다른 역과 겹치면(Boulogne, Michel-Ange) 전체 이름
CX.locExtra=(x,z)=>{let b=null,bd=60;for(const m of MET){const d=Math.hypot(m.x-x,m.z-z);if(d<bd){bd=d;b=m}}return b?' · Ⓜ '+MSHORT(b.n):''};
{const p0=CX.props;let XX=null;const i0=CX.init;CX.init=X=>{i0(X);XX=X;metroInit(X)};CX.props=function*(TC,A){yield* p0(TC,A);yield* metroProps(TC,A,XX)}}
/* ---------- 관광객 무리(2026-12-07 사용자 승인 시안 docs/mockups/paris_crowds.html ②: 명소마다 약 80명 고르게, 차가 다가오면 흩어져 피함) ----------
   점(spot): 중심 둘레 r 안 빈 땅(차도·건물 밖)에 서성이는 사람. 줄(line): 거리 인도를 따라 걷는 사람, 내 근처 150m 안에서만 돌려 쓴다
   명소마다 InstancedMesh 묶음을 따로 두고 내 차에서 320m 넘으면 숨기고 움직이지 않는다(휴대폰 부담). 칸(tiles) 건물이 들어온 뒤 만들려고 230m 안에 들어오면 만든다
   시험: window.__crowd (명소별 사람 수) */
const CROWD_SPOTS=[
  {k:'eiffel',lon:2.29452,lat:48.85826,r:45,n:80},{k:'trocadero',lon:2.2886,lat:48.8619,r:42,n:80},{k:'arc',lon:2.29502,lat:48.87378,r:30,r0:9,n:80},
  {k:'louvre',lon:2.3358,lat:48.8610,r:60,n:80},{k:'notredame',lon:2.3478,lat:48.8536,r:42,n:80},{k:'opera',lon:2.3317,lat:48.8715,r:26,n:80},
  {k:'stmichel',lon:2.3437,lat:48.8532,r:26,n:80},{k:'concorde',lon:2.3212,lat:48.8656,r:60,n:80},
  {k:'luxembourg',lon:2.3372,lat:48.8467,r:110,n:80},{k:'stlazare',lon:2.3250,lat:48.8758,r:38,n:80},   // 뤽상부르 공원 연못 둘레·궁전 앞, 생라자르역 앞 광장(2026-12-07 지도 남·북쪽 넓힘)
  {k:'champs',line:[[2.2965,48.8733],[2.3030,48.8714],[2.3100,48.8692]],w:30,n:80},{k:'rivoli',line:[[2.3240,48.8655],[2.3335,48.8628],[2.3420,48.8600],[2.3470,48.8584]],w:25,n:80}];
let CRW=null;
function crowdInit(X){const THREE=X.THREE,mat=new THREE.MeshLambertMaterial({color:0xffffff}),
  G={torso:new THREE.BoxGeometry(.44,.62,.26).translate(0,.31,0),head:new THREE.SphereGeometry(.13,8,6),legL:new THREE.BoxGeometry(.15,.84,.17).translate(0,-.42,0),legR:new THREE.BoxGeometry(.15,.84,.17).translate(0,-.42,0),
    armL:new THREE.BoxGeometry(.11,.6,.11).translate(0,-.3,0),armR:new THREE.BoxGeometry(.11,.6,.11).translate(0,-.3,0),phone:new THREE.BoxGeometry(.09,.15,.02)};
  CRW={X,THREE,mat,G,spots:CROWD_SPOTS.map(c=>{const o=Object.assign({},c);if(c.line){o.pts=c.line.map(([a,b])=>X.LL(a,b));o.x=o.pts[0][0];o.z=o.pts[0][1]}else if(c.hall){const [x,z]=hallW(HALL.L/2,0);o.x=x;o.z=z;o.r=HALL.L/2;o.ok=hallPlat}else{const [x,z]=c.k==='eiffel'&&X.MT.eiffel?[X.MT.eiffel[0]/10,X.MT.eiffel[1]/10]:X.LL(c.lon,c.lat);o.x=x;o.z=z}return o}),
    _o:new THREE.Object3D(),_c:new THREE.Object3D(),_m:new THREE.Matrix4()};window.__crowd={};window.__crowdSpots=CRW.spots}
const CL_SHIRT=[0xd94a4a,0x3a6fd8,0xf2c14e,0xf4f1ea,0x2a2a2e,0x4caf7a,0xe8833a,0x9b59b6,0x1abc9c,0xd8d2c8,0x8fd3ff,0xe85fb5,0x7a2a3a,0x24418f],CL_PANTS=[0x23283a,0x2c3a5a,0x1a1a20,0x5a4a3a,0x6a6a70,0xc8b898,0x3a5a8a],CL_SKIN=[0xf1c9a8,0xd9a07a,0xa8704a,0x6a4430,0xe8b896];
const crowdFree=(X,x,z)=>X.roadD(x,z)<-.6&&!X.inBuilding(x,z,.5)&&!(X.inWater&&(X.inWater(x,z)||X.inWater(x+1,z)||X.inWater(x-1,z)||X.inWater(x,z+1)||X.inWater(x,z-1)));
function linePt(S,t){const P=S.pts;let L=0;const seg=[];for(let i=1;i<P.length;i++){const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);seg.push(l);L+=l}
  let d=t*L;for(let i=0;i<seg.length;i++){if(d<=seg[i]||i===seg.length-1){const u=Math.min(1,d/seg[i]),a=P[i],b=P[i+1],dx=(b[0]-a[0])/seg[i],dz=(b[1]-a[1])/seg[i];return {x:a[0]+(b[0]-a[0])*u,z:a[1]+(b[1]-a[1])*u,dx,dz,L}}d-=seg[i]}}
function lineNear(S,x,z){let best=null;for(let k=0;k<=60;k++){const p=linePt(S,k/60),d=Math.hypot(p.x-x,p.z-z);if(!best||d<best.d)best={t:k/60,d,L:p.L}}return best}
function crowdSpotPlace(S,q,X,R,near){   // 사람 하나 자리 잡기. 줄은 near(내 근처 t) 둘레 ±150m
  for(let k=0;k<30;k++){let x,z,h;
    if(S.pts){const L=S.len,t=Math.min(1,Math.max(0,near+(R()-.5)*300/L)),p=linePt(S,t),o=(R()<.5?-1:1)*(8+R()*(S.w-8));x=p.x-p.dz*o;z=p.z+p.dx*o;h=Math.atan2(p.dx,p.dz)+(R()<.5?0:Math.PI)}
    else{const a=R()*6.283,d=(S.r0||0)+Math.pow(R(),.8)*(S.r-(S.r0||0));x=S.x+Math.cos(a)*d;z=S.z+Math.sin(a)*d;h=R()*6.283}
    if(crowdFree(X,x,z)&&(!S.ok||S.ok(x,z))){Object.assign(q,{hx:x,hz:z,x,z,h,ok:true});return true}}
  q.ok=false;return false}
function crowdBuild(S){const {X,THREE,mat,G}=CRW,N=S.n,M={};for(const k in G){const m=new THREE.InstancedMesh(G[k],mat,N);m.instanceMatrix.setUsage(THREE.DynamicDrawUsage);m.frustumCulled=false;X.scene.add(m);M[k]=m}
  const R=Math.random,c=new THREE.Color();S.M=M;S.ppl=[];if(S.pts){S.len=linePt(S,1).L}
  const near=S.pts?lineNear(S,CRW.px,CRW.pz).t:0;let ok=0;
  for(let i=0;i<N;i++){const q={i,ph:R()*6.3,sp:S.pts?.9+R()*.5:0,kind:S.pts?'walk':R()<.3?'photo':R()<.55?'mill':'stand',dir:R()<.5?-1:1,fx:0,fz:0,flee:0};
    crowdSpotPlace(S,q,X,R,near);if(q.ok)ok++;S.ppl.push(q);
    const sh=CL_SHIRT[(R()*CL_SHIRT.length)|0];M.torso.setColorAt(i,c.setHex(sh));M.armL.setColorAt(i,c);M.armR.setColorAt(i,c);
    const pa=CL_PANTS[(R()*CL_PANTS.length)|0];M.legL.setColorAt(i,c.setHex(pa));M.legR.setColorAt(i,c);M.head.setColorAt(i,c.setHex(CL_SKIN[(R()*CL_SKIN.length)|0]));M.phone.setColorAt(i,c.setHex(0x111114))}
  for(const k in M)if(M[k].instanceColor)M[k].instanceColor.needsUpdate=true;
  window.__crowd[S.k]=ok}
function crowdTick(dt,T){if(!CRW)return;const P=T.player;if(!P)return;const {X,_o,_c,_m}=CRW,px=CRW.px=P.x,pz=CRW.pz=P.z,car=!T.onFoot,spd=Math.hypot(P.vx||0,P.vz||0),fx=spd>.5?P.vx/spd:Math.sin(P.h),fz=spd>.5?P.vz/spd:Math.cos(P.h);
  dt=Math.min(dt,.1);
  for(const S of CRW.spots){let d;if(S.pts){const n=lineNear(S,px,pz);d=n.d;S._near=n.t}else d=Math.hypot(S.x-px,S.z-pz)-(S.r||0);
    if(!S.M){if(d<230&&(S.wait=(S.wait||0)+dt)>1.2)crowdBuild(S);continue}
    const vis=d<320;if(S.M.torso.visible!==vis)for(const k in S.M)S.M[k].visible=vis;if(!vis)continue;
    for(const q of S.ppl){
      if(S.pts&&(!q.ok||Math.hypot(q.x-px,q.z-pz)>170)){crowdSpotPlace(S,q,X,Math.random,S._near);if(q.ok&&Math.hypot(q.x-px,q.z-pz)<60)q.ok=false}
      if(!q.ok){_o.position.set(0,-50,0);_o.scale.set(.001,.001,.001);_o.updateMatrix();for(const k in S.M)S.M[k].setMatrixAt(q.i,_o.matrix);_o.scale.set(1,1,1);continue}
      // 차가 다가오면 옆으로 흩어짐: 내 차 앞 22m·옆 3.5m 안, 또는 6m 안
      const rx=q.x-px,rz=q.z-pz,ahead=rx*fx+rz*fz,side=rx*fz-rz*fx;
      if(car&&spd>2&&((ahead>-2&&ahead<22&&Math.abs(side)<3.5)||Math.hypot(rx,rz)<6)){const s=side>=0?1:-1;q.fx=fz*s;q.fz=-fx*s;q.flee=1.4;q.up=Math.random()<.5}
      let walk=0;
      if(q.flee>0){q.flee-=dt;const v=4.5;const nx=q.x+q.fx*v*dt,nz=q.z+q.fz*v*dt;if(crowdFree(X,nx,nz)||!crowdFree(X,q.x,q.z)){q.x=nx;q.z=nz}q.h=Math.atan2(q.fx,q.fz);walk=2.2}
      else if(S.pts){const hd=q.h;const nx=q.x+Math.sin(hd)*q.sp*dt,nz=q.z+Math.cos(hd)*q.sp*dt;
        if(crowdFree(X,nx,nz)){q.x=nx;q.z=nz;walk=1}else{q.h+=Math.PI}}
      else{const bx=q.hx-q.x,bz=q.hz-q.z,bd=Math.hypot(bx,bz);
        if(bd>.6){q.h=Math.atan2(bx,bz);const v=Math.min(1.1,bd);q.x+=bx/bd*v*dt;q.z+=bz/bd*v*dt;walk=1}
        else if(q.kind==='mill'){q.ph2=(q.ph2||0)+dt;if(q.ph2>4+q.i%5){q.ph2=0;const a=Math.random()*6.283;const nx=q.hx+Math.cos(a)*2.5,nz=q.hz+Math.sin(a)*2.5;if(crowdFree(X,nx,nz)&&(!S.ok||S.ok(nx,nz))){q.hx=nx;q.hz=nz}}}}
      q.ph+=dt*(walk?5.5*walk/1.4:1.2);
      const sw=walk?Math.sin(q.ph)*.55*Math.min(1.6,walk):0,breath=walk?0:Math.sin(q.ph)*.04,fl=q.flee>0;
      _o.position.set(q.x,S.hall&&hallPlat(q.x,q.z)?.3:0,q.z);_o.rotation.set(0,q.h+(walk?0:Math.sin(q.ph*.3+q.i)*.25),0);_o.updateMatrix();
      const part=(m,x,y,z,rx)=>{_c.position.set(x,y,z);_c.rotation.set(rx,0,0);_c.updateMatrix();_m.multiplyMatrices(_o.matrix,_c.matrix);m.setMatrixAt(q.i,_m)};
      const M=S.M,ph=!fl&&!walk&&q.kind==='photo';
      part(M.torso,0,.86,0,0);part(M.head,0,1.62,0,breath);part(M.legL,-.1,.86,0,sw);part(M.legR,.1,.86,0,-sw);
      part(M.armL,-.29,1.44,0,fl&&q.up?2.6:-sw*.8);part(M.armR,.29,1.44,0,fl&&q.up?2.8:ph?-2.2:sw*.8);
      if(ph)part(M.phone,.3,1.9,.42,-.3);else{_c.position.set(0,-50,0);_c.updateMatrix();_m.multiplyMatrices(_o.matrix,_c.matrix);M.phone.setMatrixAt(q.i,_m)}}
    for(const k in S.M)S.M[k].instanceMatrix.needsUpdate=true}}
{const i0=CX.init;CX.init=X=>{i0(X);crowdInit(X)}}
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);crowdTick(dt,T)})(CX.tick);
/* ---------- 생라자르역 대합실(2026-12-07 사용자 승인 시안 docs/mockups/paris_stlazare_hall.html ① 큰 아치 지붕 하나) ----------
   지도의 역 건물(칸 t_0_-4, 면적 약 2.7만㎡, 앞면 (247,-1373)~(448,-1409))을 대신해 철골 아치 지붕(폭 100m, 길이 125m, 꼭대기 27m)을 세운다
   앞(남쪽) 14m는 대합실 바닥, 그 뒤로 플랫폼 7줄·선로 6줄, 기차 5대. 아치 안(b.open)은 걸어 다닐 수 있고 기차는 따로 건물로 넣어 막는다(엔진 inBuilding의 open, XAPI.bldAdd)
   아치 밖 나머지 역 땅은 자갈 바닥(들어갈 수 없음). 유리는 밤에 안쪽 빛(CX.tiledMats) */
const HALL={F:[347.5,-1394],th:Math.atan2(-.176,-.985),W:100,L:125,C:14};
HALL.s=Math.sin(HALL.th);HALL.c=Math.cos(HALL.th);
const hallW=(u,v)=>[HALL.F[0]+HALL.s*u+HALL.c*v,HALL.F[1]+HALL.c*u-HALL.s*v];
const hallL=(x,z)=>{const dx=x-HALL.F[0],dz=z-HALL.F[1];return [dx*HALL.s+dz*HALL.c,dx*HALL.c-dz*HALL.s]};
const hallIn=(x,z,m)=>{const [u,v]=hallL(x,z);m=m||0;return u>-2-m&&u<HALL.L+m&&Math.abs(v)<HALL.W/2+m};
// 플랫폼·선로 줄(가로 v): 가장자리 4m, 플랫폼 8m와 선로 6m 번갈아
const HALL_LANES=(()=>{const a=[];let v=-HALL.W/2+4;for(let i=0;i<13;i++){const w=i%2?6:8;a.push({v0:v,v1:v+w,plat:!(i%2)});v+=w}return a})();
const hallPlat=(x,z)=>{const [u,v]=hallL(x,z);if(u<-2||u>HALL.L||Math.abs(v)>HALL.W/2)return false;if(u<HALL.C)return true;for(const l of HALL_LANES)if(v>=l.v0&&v<l.v1)return l.plat;return true};
const HALL_TRAINS=[[1,22,110,0x1f4fa8],[3,30,118,0x2a8a5a],[5,18,104,0x1f4fa8],[9,26,112,0xc43a3a],[11,34,120,0x1f4fa8]];   // [선로 줄 번호, 앞 u, 뒤 u, 띠 색]
let hallColDone=false;
function hallMatch(b){if(b.code!==0||bArea(b)<20000)return false;const c=bCen(b);return near(c,[320,-1500],90)&&hallIn(...HALL.F)}
function hallBuild(b,X){if(!hallMatch(b))return false;const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  b.open=(x,z)=>hallIn(x,z,1.2);   // 아치 안은 건물이 아님
  if(!HALL.M){HALL.M={iron:L(0x3d4652),glass:L(0xcfe3f2,{transparent:true,opacity:.32,side:THREE.DoubleSide,emissive:0xc8a868,depthWrite:false}),plat:L(0x3c3833),ball:L(0x4a443c,{side:THREE.DoubleSide}),rail:L(0x8a8a90),body:L(0xf1f1ee),roofT:L(0xc9ccd2),win:L(0x1c2533,{emissive:0x8a7a50}),yel:L(0x8a7a2a),stone:L(0x463f36)};
    CX.tiledMats.push(HALL.M.glass,HALL.M.win)}
  const M=HALL.M,{W,L:HL,C}=HALL;
  // 역 땅 전체: 자갈 바닥(역 모양 그대로)
  {const sh=new THREE.Shape(b.pts.map(p=>new THREE.Vector2(p[0],-p[1])));const g=new THREE.ShapeGeometry(sh);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,M.ball);m.position.y=.03;X.CUR.add(m)}
  // 아치 안은 지역 좌표(u 앞뒤, v 옆)로 만든다
  G.position.set(HALL.F[0],0,HALL.F[1]);G.rotation.y=HALL.th;
  const box=(w,h,d,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);o.position.set(x,y,z);G.add(o);return o};
  // 바닥: 대합실 + 플랫폼(조금 높게), 노란 선
  box(W,.3,C+2,M.stone,0,.15,C/2-1);
  for(const l of HALL_LANES){const cv=(l.v0+l.v1)/2,w=l.v1-l.v0;
    if(l.plat){box(w,.3,HL-C,M.plat,cv,.15,C+(HL-C)/2);for(const e of [l.v0+.25,l.v1-.25])box(.4,.31,HL-C,M.yel,e,.155,C+(HL-C)/2)}
    else for(const r of [-.72,.72])box(.08,.12,HL-C,M.rail,cv+r,.12,C+(HL-C)/2);box(6,.05,HL-C,M.ball,cv,.06,C+(HL-C)/2)}
  // 아치: 반타원(폭 W, 기둥 9m 위로 18m 솟음). 갈빗대 10m마다, 세로 도리 16줄, 유리 껍질
  const SP=9,RISE=18,arc=t=>[-Math.cos(t)*W/2,SP+Math.sin(t)*RISE];
  {const g=new THREE.CylinderGeometry(1,1,HL,32,1,true,-Math.PI/2,Math.PI);g.rotateX(-Math.PI/2);g.scale(W/2,RISE,1);const m=new THREE.Mesh(g,M.glass);m.position.set(0,SP,HL/2);m.renderOrder=2;G.add(m)}
  const N=24,ribs=Math.floor(HL/10)+1,rib=new THREE.InstancedMesh(new THREE.BoxGeometry(.5,.7,.5),M.iron,ribs*N+17*1+ribs*2),o=new THREE.Object3D();let k=0;
  for(let r=0;r<ribs;r++){const u=Math.min(HL,r*10);for(let i=0;i<N;i++){const [a0,b0]=arc(Math.PI*i/N),[a1,b1]=arc(Math.PI*(i+1)/N),len=Math.hypot(a1-a0,b1-b0);
      o.position.set((a0+a1)/2,(b0+b1)/2,u);o.rotation.set(0,0,Math.atan2(b1-b0,a1-a0));o.scale.set(len/.5,1,1);o.updateMatrix();rib.setMatrixAt(k++,o.matrix)}
    for(const sd of [-1,1]){o.position.set(sd*W/2,SP/2,u);o.rotation.set(0,0,0);o.scale.set(1.4,SP/.7,1.4);o.updateMatrix();rib.setMatrixAt(k++,o.matrix)}}   // 기둥
  for(let i=0;i<=16;i++){const [a,bb]=arc(Math.PI*i/16);o.position.set(a,bb+.3,HL/2);o.rotation.set(0,0,0);o.scale.set(.6,.5,HL/.5);o.updateMatrix();rib.setMatrixAt(k++,o.matrix)}   // 도리
  rib.count=k;G.add(rib);
  // 앞(남쪽) 박공: 아치 아래 높이 9m 위는 유리 부채, 아래는 돌 기둥 사이로 열림
  {const sh=new THREE.Shape();sh.moveTo(-W/2,SP);for(let i=0;i<=N;i++){const [a,bb]=arc(Math.PI*i/N);sh.lineTo(a,bb)}sh.lineTo(-W/2,SP);
    const g=new THREE.ShapeGeometry(sh),m=new THREE.Mesh(g,M.glass);m.position.z=0;G.add(m);
    for(const v of [-50,-31.25,-12.5,12.5,31.25,50])box(1.6,SP,1.6,M.stone,v,SP/2,0);box(W+2,1.2,1.8,M.stone,0,SP+.2,0)}
  // 밤 조명(2026-12-08 사용자 선택: 시안 paris_stlazare_night ② 긴 흰 조명 줄): 플랫폼 위 6.5m에 5m짜리 흰 등을 9m마다, 아치까지 매단 줄 둘, 바닥에 차가운 빛 웅덩이
  //   진짜 조명은 쓰지 않는다(휴대폰 무게). 등·웅덩이는 emissive를 CX.tiledMats에 넣어 밤에만 밝아진다(엔진이 낮 .12 ~ 밤 1)
  if(!M.strip){M.strip=L(0x5a5e66,{emissive:0xeef6ff});
    const [pc,px]=X.cnv(64,64),gr=px.createRadialGradient(32,32,0,32,32,32);gr.addColorStop(0,'#fff');gr.addColorStop(.5,'#666');gr.addColorStop(1,'#000');px.fillStyle=gr;px.fillRect(0,0,64,64);
    M.pool=new THREE.MeshLambertMaterial({color:0,emissive:0x9ab4d8,emissiveMap:new THREE.CanvasTexture(pc),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false});
    CX.tiledMats.push(M.strip,M.pool)}
  {const SL=[];for(const l of HALL_LANES)if(l.plat)for(let u=C+5;u<HL-4;u+=9)SL.push([(l.v0+l.v1)/2,u+2.5]);
    const st=new THREE.InstancedMesh(new THREE.BoxGeometry(.3,.12,5),M.strip,SL.length),hg=new THREE.InstancedMesh(new THREE.BoxGeometry(.04,1,.04),M.iron,SL.length*2),
      pl=new THREE.InstancedMesh(new THREE.PlaneGeometry(5,8).rotateX(-Math.PI/2),M.pool,SL.length);
    SL.forEach(([v,u],i)=>{o.rotation.set(0,0,0);o.scale.set(1,1,1);o.position.set(v,6.5,u);o.updateMatrix();st.setMatrixAt(i,o.matrix);
      o.position.set(v,.33,u);o.updateMatrix();pl.setMatrixAt(i,o.matrix);
      const top=SP+RISE*Math.sqrt(Math.max(0,1-(v/(W/2))**2)),h=top-6.56;
      for(const d of [-2,2]){o.position.set(v,6.56+h/2,u+d);o.scale.set(1,h,1);o.updateMatrix();hg.setMatrixAt(i*2+(d>0),o.matrix)}});
    pl.renderOrder=1;G.add(st,hg,pl)}
  // 기차
  const cvs=document.createElement('canvas');cvs.width=512;cvs.height=128;
  for(const [li,u0,u1,stripe] of HALL_TRAINS){const l=HALL_LANES[li],cv=(l.v0+l.v1)/2,len=u1-u0,cu=(u0+u1)/2,st=L(stripe);
    box(3,3.9,len,M.body,cv,.35+1.95,cu);box(2.6,.35,len,M.roofT,cv,4.42,cu);
    for(const sd of [-1,1]){box(.05,.45,len,st,cv+sd*1.51,1.45,cu);for(let u=u0+3;u<u1-3;u+=6.5)box(.05,1.1,3.6,M.win,cv+sd*1.51,2.9,u+1.8)}
    box(2.2,1.1,.06,M.win,cv,3,u0-.02);box(3,.45,.05,st,cv,1.45,u0-.03);
    if(!hallColDone){const P=[[-1.6,u0-.3],[1.6,u0-.3],[1.6,u1],[-1.6,u1]].map(([dv,u])=>hallW(u,cv+dv));X.bldAdd({h:4.5,code:0,pts:P})}}
  hallColDone=true;
  // 출발 안내판(양면)
  {const [c,x]=X.cnv(512,160);x.fillStyle='#0b1220';x.fillRect(0,0,512,160);x.strokeStyle='#556';x.lineWidth=6;x.strokeRect(3,3,506,154);x.fillStyle='#ffd23f';x.font='bold 30px monospace';x.fillText('DEPARTURES',22,40);
    x.fillStyle='#fff';x.font='22px monospace';['14:05  ROUEN       2','14:12  VERSAILLES  5','14:20  LE HAVRE    8','14:31  CERGY      11'].forEach((t,i)=>x.fillText(t,22,72+i*24));
    const tx=new THREE.CanvasTexture(c),m=new THREE.MeshBasicMaterial({map:tx,side:THREE.DoubleSide}),p=new THREE.Mesh(new THREE.PlaneGeometry(9,2.8),m);p.position.set(0,7.6,10);G.add(p);
    box(.08,4,.08,M.iron,-3.5,11,10);box(.08,4,.08,M.iron,3.5,11,10)}
  X.CUR.add(G);return true}
window.__hallW=hallW;   // 시험용: 대합실 지역 좌표 → 게임 좌표
{const b0=CX.building;CX.building=(b,X)=>hallBuild(b,X)||b0(b,X)}
{const g0=CX.groundY;CX.groundY=(x,z)=>hallPlat(x,z)?.3:g0?g0(x,z):0}   // 대합실 바닥·플랫폼은 30cm 높음(선로로 내려설 수 있음)
CROWD_SPOTS.push({k:'lazarehall',hall:1,n:80});
// ---------- 콩코르드 광장 오벨리스크(2026-12-08 사용자 선택, 시안 paris_obelisk ③): 분홍 화강암 23m + 금 꼭대기 + 받침 9m(금 그림) + 울타리, 남북 분수 2개, 금빛 등 기둥 8개 ----------
const OBL={lon:2.32115,lat:48.86548,fN:[2.32122,48.86605],fS:[2.32110,48.86490]};
function obeliskBuild(X){const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{})),[ox,oz]=X.LL(OBL.lon,OBL.lat);
  const add=(g,m,x,y,z)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);G.add(o);return o};
  const [gc,gx]=X.cnv(64,512);gx.fillStyle='#b8806a';gx.fillRect(0,0,64,512);gx.fillStyle='rgba(60,30,20,.55)';
  for(const cx of [14,32,50])for(let y=10;y<506;y+=9){const k=(y*7+cx*3)%6;if(k==0)gx.fillRect(cx-3,y,6,6);else if(k==1){gx.beginPath();gx.arc(cx,y+3,3,0,7);gx.fill()}else if(k==2)gx.fillRect(cx-4,y+2,8,2);
    else if(k==3){gx.beginPath();gx.moveTo(cx-3,y+6);gx.lineTo(cx,y);gx.lineTo(cx+3,y+6);gx.fill()}else if(k==4)gx.fillRect(cx-1,y,2,7);else gx.fillRect(cx-3,y+1,6,4)}
  gx.fillStyle='rgba(90,50,35,.35)';gx.fillRect(22,0,2,512);gx.fillRect(41,0,2,512);
  const [bc,bx]=X.cnv(128,128);bx.fillStyle='#8a8a8c';bx.fillRect(0,0,128,128);bx.strokeStyle=bx.fillStyle='#d8b048';bx.lineWidth=2;bx.strokeRect(16,18,96,84);
  bx.beginPath();bx.moveTo(30,85);bx.lineTo(98,85);bx.stroke();bx.fillRect(58,38,8,46);bx.beginPath();bx.moveTo(58,38);bx.lineTo(62,30);bx.lineTo(66,38);bx.fill();for(let i=0;i<5;i++){bx.beginPath();bx.arc(34+i*15,92,3,0,7);bx.fill()}
  const gold=L(0xd8b048,{emissive:0x302408}),grey=L(0x8a8a8c),base=L(0xffffff,{map:new THREE.CanvasTexture(bc)}),ob=L(0xffffff,{map:new THREE.CanvasTexture(gc)}),iron=L(0x1a1c1e),st=L(0x6a6a6a),
    water=L(0x6a9ab8,{transparent:true,opacity:.85,emissive:0x1a3a58}),fall=new THREE.MeshBasicMaterial({color:0xc8e0f0,transparent:true,opacity:.3,side:THREE.DoubleSide,depthWrite:false}),
    lampM=L(0x1e2a22),globe=L(0xf0e8d0,{emissive:0xffd890}),fig=L(0x2a3a30);
  CX.tiledMats.push(globe,water);   // 밤에만 등·분수 물이 밝게(엔진이 낮 .12 ~ 밤 1)
  // 받침 3단 + 기둥 + 금 꼭대기
  add(new THREE.BoxGeometry(9,1,9),grey,ox,.5,oz);add(new THREE.BoxGeometry(7.4,1,7.4),grey,ox,1.5,oz);add(new THREE.BoxGeometry(5,5.6,5),base,ox,4.8,oz);
  add(new THREE.BoxGeometry(6,.8,6),grey,ox,8,oz);add(new THREE.BoxGeometry(4.2,.8,4.2),grey,ox,8.8,oz);
  const H=23,y0=9.2;add(new THREE.CylinderGeometry(1.55/Math.SQRT2,2.4/Math.SQRT2,H,4,1,true).rotateY(Math.PI/4),ob,ox,y0+H/2,oz);
  add(new THREE.ConeGeometry(1.55/Math.SQRT2,2.2,4).rotateY(Math.PI/4),gold,ox,y0+H+1.1,oz);
  for(let i=0;i<32;i++){const a=i/32*Math.PI*2;add(new THREE.CylinderGeometry(.06,.06,1.1,4),iron,ox+Math.cos(a)*7.5,.55,oz+Math.sin(a)*7.5)}
  const rr=add(new THREE.TorusGeometry(7.5,.05,4,48),iron,ox,1.05,oz);rr.rotation.x=Math.PI/2;
  CX.solids=CX.solids||[];CX.solids.push([ox,oz,7.6]);
  const off=(x,z,r)=>{try{return X.roadD(x,z)<-r}catch(e){return true}};
  // 분수(남·북): 3단 물받이, 금 기둥, 둘레 인물상 6개, 물줄기
  const fpos=[];for(const [lo,la] of [OBL.fN,OBL.fS]){let [fx,fz]=X.LL(lo,la),ok=off(fx,fz,8.6);   // 차도에 걸리면 오벨리스크 쪽·바깥쪽으로 2m씩 옮겨 봄, 끝내 안 되면 뺌
    if(!ok){const dx=fx-ox,dz=fz-oz,d=Math.hypot(dx,dz);for(const t of [-2,2,-4,4,-6,6,-8,8,-10,10,-12,12,-14,14,-16,16,-18,18,-20,20]){const x=fx+dx/d*t,z=fz+dz/d*t;if(Math.hypot(x-ox,z-oz)>18&&off(x,z,8.6)){fx=x;fz=z;ok=true;break}}}
    if(!ok&&fpos.length){let bd=0;for(let r=30;r<=60;r+=5)for(let k=0;k<24;k++){const an=k/24*Math.PI*2,x=ox+Math.cos(an)*r,z=oz+Math.sin(an)*r,d=Math.hypot(x-fpos[0][0],z-fpos[0][1]);if(d>bd&&off(x,z,8.6)){bd=d;fx=x;fz=z;ok=true}}}   // 남쪽 자리가 차도면 광장 안에서 북쪽 분수와 가장 먼 빈자리
    if(!ok)continue;fpos.push([+fx.toFixed(1),+fz.toFixed(1)]);
    add(new THREE.CylinderGeometry(8,8.2,.9,32),st,fx,.45,fz);add(new THREE.CylinderGeometry(7.6,7.6,.1,32),water,fx,.85,fz);
    add(new THREE.CylinderGeometry(.6,.9,4,12),st,fx,2.6,fz);add(new THREE.CylinderGeometry(3.4,1.2,.8,24),st,fx,4.6,fz);
    add(new THREE.CylinderGeometry(.35,.5,2.4,10),gold,fx,6.1,fz);add(new THREE.CylinderGeometry(1.8,.6,.6,20),gold,fx,7.4,fz);
    for(let i=0;i<6;i++){const a=i/6*Math.PI*2;add(new THREE.CylinderGeometry(.35,.5,1.8,6),fig,fx+Math.cos(a)*6.4,1.8,fz+Math.sin(a)*6.4)}
    add(new THREE.ConeGeometry(.5,2.2,8,1,true),water,fx,8.8,fz);add(new THREE.CylinderGeometry(3.4,3.6,3.6,24,1,true),fall,fx,2.6,fz);
    CX.solids.push([fx,fz,8.3])}
  // 등 기둥 8개: 오벨리스크 둘레, 차도 위면 건너뜀
  let nl=0;for(let i=0;i<8;i++){const a=i/8*Math.PI*2+Math.PI/8;let x=ox+Math.cos(a)*22,z=oz+Math.sin(a)*22;if(!off(x,z,1))continue;nl++;
    add(new THREE.CylinderGeometry(.35,.5,8,10),lampM,x,4,z);add(new THREE.CylinderGeometry(.42,.42,.8,10),gold,x,5,z);
    for(const s of [-1,1])add(new THREE.SphereGeometry(.45,8,6),globe,x+s*.9,8.3,z);add(new THREE.SphereGeometry(.5,8,6),globe,x,8.9,z);CX.solids.push([x,z,.6])}
  X.scene.add(G);window.__obl={x:ox,z:oz,lamps:nl,fount:fpos,on:[[ox,oz],X.LL(...OBL.fN),X.LL(...OBL.fS)].map(([x,z])=>+X.roadD(x,z).toFixed(1))}}   // 시험용
{const i0=CX.init;CX.init=X=>{i0(X);obeliskBuild(X)}}
// ---------- 생미셸 분수(시안 paris_stmichel_shakespeare A③: 돌 정면·붉은 기둥 4·청동 미카엘·바위 폭포·날개 용 2·수반, 밤 금빛) + 셰익스피어 서점(B②: 초록 가게 앞면·노란 간판·책 창·2층 덧문·책 수레·벤치·나무) (2026-12-08 사용자 선택) ----------
// 지도 건물의 가장 가까운 벽(점 P에서 3m 안)을 찾아 그 벽 앞에 붙인다. 지역 축: x=벽 따라, z=바깥쪽, y=위. 건물은 엔진 그대로 둠
const SM_F={p:[1698.8,1197],w:15},SM_S={p:[1949,1261.5],w:11};
function smWall(b,P,need){const Q=b.pts,c=bCen(b);let best=null,bd=3;
  for(let i=0;i<Q.length;i++){const a=Q[i],e=Q[(i+1)%Q.length],dx=e[0]-a[0],dz=e[1]-a[1],L=Math.hypot(dx,dz);if(L<need*.6)continue;
    let t=((P[0]-a[0])*dx+(P[1]-a[1])*dz)/(L*L);t=Math.max(0,Math.min(1,t));const qx=a[0]+dx*t,qz=a[1]+dz*t,d=Math.hypot(P[0]-qx,P[1]-qz);
    if(d<bd){bd=d;let nx=dz/L,nz=-dx/L;const mx=(a[0]+e[0])/2,mz=(a[1]+e[1])/2;if((c[0]-mx)*nx+(c[1]-mz)*nz>0){nx=-nx;nz=-nz}
      const tc=Math.max(need/2/L,Math.min(1-need/2/L,t));best={x:a[0]+dx*tc,z:a[1]+dz*tc,nx,nz,L}}}
  return best}
function smGroup(X,w){const G=new X.THREE.Group();G.position.set(w.x,0,w.z);G.rotation.y=Math.atan2(w.nx,w.nz);X.CUR.add(G);return G}   // 지역 +z가 바깥쪽
let SMM=null;
function smMats(X){if(SMM)return SMM;const THREE=X.THREE,L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const [sc,sx]=X.cnv(1024,128);sx.fillStyle='#1f5a3a';sx.fillRect(0,0,1024,128);sx.strokeStyle='#e9c23a';sx.lineWidth=8;sx.strokeRect(8,8,1008,112);
  sx.fillStyle='#f2c230';sx.font='bold 64px Georgia,"Times New Roman",serif';sx.textAlign='center';sx.textBaseline='middle';sx.fillText('SHAKESPEARE AND COMPANY',512,68,980);
  const [bc,bx]=X.cnv(256,256);bx.fillStyle='#3a2c22';bx.fillRect(0,0,256,256);const BC=['#b5523b','#3b6fb5','#e0c060','#6a9a5a','#8a4a8a','#d8d0c0','#2a4a6a'];
  for(let r=0;r<4;r++){bx.fillStyle='#7a5a3a';bx.fillRect(0,r*64+56,256,8);for(let x=4,k=r*3;x<250;k++){const w=6+(k*7)%7;bx.fillStyle=BC[k%7];bx.fillRect(x,r*64+8+(k%3)*3,w,48-(k%3)*3);x+=w+1}}
  const [uc,ux]=X.cnv(256,128);ux.fillStyle='#d9c6a0';ux.fillRect(0,0,256,128);for(const x of [24,104,184]){ux.fillStyle='#1f5a3a';ux.fillRect(x-14,24,12,80);ux.fillRect(x+50,24,12,80);ux.fillStyle='#4e5a70';ux.fillRect(x,24,48,80);ux.fillStyle='#e8e0cc';ux.fillRect(x-4,104,56,6)}
  const books=L(0xffffff,{map:new THREE.CanvasTexture(bc),emissive:0xffb860});
  SMM={stone:L(0xc4b392,{emissive:0x7a5a2a}),stone2:L(0xab9a78,{emissive:0x6a4a20}),red:L(0x9b3b33,{emissive:0x3a1208}),bronze:L(0x3f5a4c,{emissive:0x1a2418}),rock:L(0x8f8778,{emissive:0x3a3020}),
    water:L(0x6aa8d6,{transparent:true,opacity:.85,emissive:0x2a5a80}),fall:new THREE.MeshBasicMaterial({color:0xd8ecf8,transparent:true,opacity:.55,side:THREE.DoubleSide,depthWrite:false}),
    green:L(0x1f5a3a),sign:new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sc)}),books,upper:L(0xffffff,{map:new THREE.CanvasTexture(uc)}),wood:L(0x7a5a3a),trunk:L(0x5a4630),leaf:L(0x3fae74),iron:L(0x2a2a2e)};
  CX.tiledMats.push(SMM.stone,SMM.stone2,SMM.red,SMM.bronze,SMM.rock,SMM.water,books);   // 밤에만 금빛(분수)·창 불빛(서점), 엔진이 낮 .12 ~ 밤 1
  for(const v of Object.values(SMM))v.userData.shared=1;return SMM}
function fountainSM(X,w){const THREE=X.THREE,M=smMats(X),G=smGroup(X,w),W=Math.min(15,w.L);
  const box=(sx,sy,sz,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(sx,sy,sz),m);o.position.set(x,y,z);G.add(o);return o};
  const add=(g,m,x,y,z)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);G.add(o);return o};
  box(W,21,.6,M.stone,0,10.5,.3);box(W+.6,1.2,1.1,M.stone2,0,21.4,.55);box(W+.2,.6,1,M.stone2,0,3.3,.5);   // 정면 판·위 띠·아래 띠
  const ps=new THREE.Shape();ps.moveTo(-W/2-.3,0);ps.lineTo(W/2+.3,0);ps.lineTo(0,3.6);ps.lineTo(-W/2-.3,0);const pg=new THREE.ExtrudeGeometry(ps,{depth:.9,bevelEnabled:false});add(pg,M.stone2,0,22,.1);   // 박공
  box(2.6,1.2,.2,M.bronze,0,23.2,1.05);   // 꼭대기 문장판
  const ns=new THREE.Shape();ns.moveTo(-3.4,0);ns.lineTo(3.4,0);ns.lineTo(3.4,12);ns.absarc(0,12,3.4,0,Math.PI,false);ns.lineTo(-3.4,0);add(new THREE.ExtrudeGeometry(ns,{depth:.1,bevelEnabled:false}),M.stone2,0,3.6,.62);   // 아치 니치
  for(const dx of [-W/2+1.4,-W/2+3.4,W/2-3.4,W/2-1.4]){add(new THREE.CylinderGeometry(.45,.5,16.4,12),M.red,dx,12,1.1);box(1.3,.5,1.3,M.stone2,dx,20.5,1.1);box(1.3,.5,1.3,M.stone2,dx,3.8,1.1);
    add(new THREE.SphereGeometry(.5,8,8),M.bronze,dx,22.8,1.1).scale.y=2.2}   // 붉은 기둥 4 + 위 조각
  // 청동 미카엘: 몸·머리·날개 2·칼, 발밑 악마
  add(new THREE.SphereGeometry(.9,12,10),M.bronze,0,12.4,1).scale.y=2.4;add(new THREE.SphereGeometry(.5,10,8),M.bronze,0,15.2,1);
  for(const s of [-1,1]){const wg=box(3.2,.9,.15,M.bronze,s*1.7,14.6,.9);wg.rotation.z=s*.55}
  box(.12,4,.12,M.bronze,1.1,15,1.2).rotation.z=-.35;add(new THREE.SphereGeometry(1.4,12,8),M.bronze,0,9.4,1.1).scale.set(1.3,.6,.8);
  // 바위 폭포 + 물줄기
  const rk=add(new THREE.CylinderGeometry(1.2,3.4,5.6,6),M.rock,0,6.3,1.4);rk.scale.z=.5;
  for(let i=0;i<5;i++)box(.35,5,.05,M.fall,-1.6+i*.8,6,2.2);
  // 수반 2단 + 물
  box(11,.8,2.6,M.stone2,0,.4,1.9);box(W-1,.7,5,M.stone2,0,.35,3.6);box(W-1.8,.1,4.2,M.water,0,.72,3.6);
  // 날개 용 2마리 + 물 뿜기
  for(const s of [-1,1]){const dx=s*(W/2-1.8);add(new THREE.SphereGeometry(.9,10,8),M.bronze,dx,1.5,3.6).scale.set(1.6,.8,1);add(new THREE.SphereGeometry(.45,8,6),M.bronze,dx-s*1.5,2.1,3.8);
    const wg=box(.12,1.8,1.2,M.bronze,dx+s*.3,2.6,3.4);wg.rotation.z=-s*.4;
    const cv=new THREE.QuadraticBezierCurve3(new THREE.Vector3(dx-s*1.9,2.1,3.9),new THREE.Vector3(dx-s*3.4,3.4,4.2),new THREE.Vector3(dx-s*4.2,.8,4.4));
    G.add(new THREE.Mesh(new THREE.TubeGeometry(cv,10,.09,5),M.fall))}
  CX.solids=CX.solids||[];if(!fountainSM.done){fountainSM.done=1;for(const u of [-4.5,0,4.5]){const lx=u,lz=3.6;CX.solids.push([w.x+lx*w.nz+lz*w.nx,w.z-lx*w.nx+lz*w.nz,2.6])}}
  window.__fsm={x:+w.x.toFixed(1),z:+w.z.toFixed(1),nx:+w.nx.toFixed(2),nz:+w.nz.toFixed(2),L:+w.L.toFixed(1)}}
function shakespeareSM(X,w){const THREE=X.THREE,M=smMats(X),G=smGroup(X,w),W=Math.min(11,w.L-.4);
  const box=(sx,sy,sz,m,x,y,z)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(sx,sy,sz),m);o.position.set(x,y,z);G.add(o);return o};
  box(W,4.4,.3,M.green,0,2.2,.15);box(W-.3,.8,.12,M.sign,0,3.85,.36);   // 초록 앞면 + 간판
  const n=3,ww=(W-1.2)/n;for(let i=0;i<n;i++){const x=-W/2+.6+ww*(i+.5);box(ww-.5,2.5,.06,M.books,x,1.85,.33)}   // 책 창 3칸(밤에 불빛)
  box(W,3.4,.2,M.upper,0,6.1,.1);   // 2층 덧문 창
  // 책 수레·초록 벤치·작은 나무(인도 쪽)
  box(2.2,.9,.9,M.wood,-W/2+1.8,.9,1.3);box(2.1,.35,.8,M.books,-W/2+1.8,1.5,1.3);for(const s of [-1,1])box(.08,.9,.08,M.iron,-W/2+1.8+s*.9,.45,1.3);
  box(2,.12,.5,M.green,1,.55,1.4);box(2,.5,.08,M.green,1,.9,1.15);for(const s of [-1,1])box(.08,.55,.4,M.iron,1+s*.9,.27,1.4);
  const tr=new THREE.Mesh(new THREE.CylinderGeometry(.12,.16,3,6),M.trunk);tr.position.set(W/2-.6,1.5,2.2);G.add(tr);
  const lf=new THREE.Mesh(new THREE.IcosahedronGeometry(1.4,0),M.leaf);lf.position.set(W/2-.6,3.6,2.2);G.add(lf);
  window.__ssm={x:+w.x.toFixed(1),z:+w.z.toFixed(1),nx:+w.nx.toFixed(2),nz:+w.nz.toFixed(2),L:+w.L.toFixed(1)}}
{const b0=CX.building;CX.building=(b,X)=>{const c=bCen(b);
  if(near(c,SM_F.p,25)){const w=smWall(b,SM_F.p,SM_F.w);if(w)fountainSM(X,w)}
  if(near(c,SM_S.p,25)){const w=smWall(b,SM_S.p,SM_S.w);if(w)shakespeareSM(X,w)}
  return b0(b,X)}}
// ---------- 뤽상부르 공원(2026-12-08 사용자 선택, 시안 paris_luxembourg ④): 자갈 바닥·잔디 화단·꽃 테두리, 큰 연못 돌 테두리·분수·장난감 돛단배,
//   궁전 가운데 돔(시계·기둥)·양끝 높은 지붕·바지라르 길 입구 돔, 마로니에 숲, 초록 철제 의자, 테라스 난간·왕비 석상, 쌍등 가로등(밤에 빛남) ----------
// 좌표는 게임 m(map.js 0.1m ÷ 10). 경계는 둘레 길 가운데 선(바지라르·메디치·생미셸·오귀스트 콩트·아사스·기느메르)을 안으로 10m 줄인 것
const LUX={edge:[[883,1700],[968,1670],[1051,1646],[1132,1628],[1232,1626],[1313,1639],[1358,1648],[1364,1680],[1387,1723],[1435,1806],[1452,1856],[1446,1958],[1369,2177],[1354,2220],[1260,2186],[1171,2178],[907,2169],[866,2106],[870,2033],[876,1877]],
  AX:1224,BC:[1223,1888],PAR:[1126,1792,1322,1998],
  lawns:[[1140,1846,1182,1986],[1266,1846,1308,1986],[1150,1800,1204,1838],[1244,1800,1298,1838],[1206,2012,1242,2160],[896,1765,982,1900],[896,1960,982,2095]]};
const luxIn=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
function luxInset(P,d){let A=0;for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length];A+=a[0]*b[1]-b[0]*a[1]}const s=A>0?1:-1,n=P.length,L=[];
  for(let i=0;i<n;i++){const a=P[i],b=P[(i+1)%n],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz),nx=-dz/l*s,nz=dx/l*s;L.push([a[0]+nx*d,a[1]+nz*d,dx,dz])}   // 안쪽으로 민 변(점+방향)
  const out=[];for(let i=0;i<n;i++){const p=L[(i+n-1)%n],q=L[i],den=p[2]*q[3]-p[3]*q[2];if(Math.abs(den)<1e-6){out.push([q[0],q[1]]);continue}
    const t=((q[0]-p[0])*q[3]-(q[1]-p[1])*q[2])/den;out.push([p[0]+p[2]*t,p[1]+p[3]*t])}return out}
function luxMerge(THREE,parts){let n=0;const G=parts.map(([g,x,y,z,ry])=>{g=g.index?g.toNonIndexed():g;if(ry)g.rotateY(ry);g.translate(x||0,y||0,z||0);n+=g.attributes.position.count;return g});
  const P=new Float32Array(n*3),N=new Float32Array(n*3);let o=0;for(const g of G){P.set(g.attributes.position.array,o*3);N.set(g.attributes.normal.array,o*3);o+=g.attributes.position.count}
  const r=new THREE.BufferGeometry();r.setAttribute('position',new THREE.BufferAttribute(P,3));r.setAttribute('normal',new THREE.BufferAttribute(N,3));return r}
let LUXS=null;
function luxBuild(X){const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);if(ry)o.rotation.y=ry;G.add(o);return o};
  let seed=77;const R=()=>((seed=(seed*16807)%2147483647)/2147483647);
  const rd=(x,z)=>{try{return X.roadD(x,z)}catch(e){return -99}},bld=(x,z,m)=>{try{return X.inBuilding(x,z,m)}catch(e){return false}},wat=(x,z)=>{try{return X.inWater&&X.inWater(x,z)}catch(e){return false}};
  const IN=luxInset(LUX.edge,10),inPark=(x,z)=>luxIn(IN,x,z);
  const inR=(r,x,z,m)=>{m=m||0;return x>r[0]-m&&x<r[2]+m&&z>r[1]-m&&z<r[3]+m};
  const tex=(w,h,f,rep)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso;return t};
  // 1) 바닥: 모래색 자갈(공원 전체) + 줄무늬 잔디 화단
  const grav=tex(128,128,(x,w,h)=>{x.fillStyle='#f2e2b8';x.fillRect(0,0,w,h);for(let i=0;i<900;i++){x.fillStyle=R()<.5?'rgba(120,96,60,.18)':'rgba(255,248,225,.25)';x.fillRect(R()*w,R()*h,2,2)}});
  const lawnT=tex(128,128,(x,w,h)=>{for(let i=0;i<4;i++){x.fillStyle=i%2?'#6cc060':'#7ad06c';x.fillRect(i*32,0,32,h)}for(let i=0;i<700;i++){x.fillStyle=R()<.5?'rgba(20,60,20,.15)':'rgba(200,240,160,.12)';x.fillRect(R()*w,R()*h,1,3)}});
  const flatGeo=(tris,y,s)=>{const P=[],U=[],Nn=[];for(const t of tris)for(const p of t){P.push(p[0],y,p[1]);U.push(p[0]/s,p[1]/s);Nn.push(0,1,0)}const g=new THREE.BufferGeometry();
    g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('normal',new THREE.Float32BufferAttribute(Nn,3));return g};
  const gm=(map,f)=>L(0xffffff,{map,emissive:0x2a2418,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:f,polygonOffsetUnits:f});
  {const H=[];for(const w of (X.MT.water||[])){const f=Array.isArray(w[0])?w[0]:w,r=[];for(let i=0;i<f.length;i+=2)r.push([f[i]/10,f[i+1]/10]);if(r.length>2&&Math.hypot(r[0][0]-r[r.length-1][0],r[0][1]-r[r.length-1][1])<.5)r.pop();if(r.length>2&&r.every(q=>inPark(q[0],q[1])))H.push(r)}   // 연못·분수 물은 구멍으로 남긴다
    const V=q=>new THREE.Vector2(q[0],q[1]),all=IN.concat(...H);let tri=[];try{tri=THREE.ShapeUtils.triangulateShape(IN.map(V),H.map(h=>h.map(V)))}catch(e){}
    add(flatGeo(tri.map(t=>t.map(i=>all[i])),.012,7),gm(grav,-1),0,0,0);
    const lt=[];for(const r of LUX.lawns){const a=[r[0],r[1]],b=[r[2],r[1]],c=[r[2],r[3]],d=[r[0],r[3]];lt.push([a,b,c],[a,c,d])}
    add(flatGeo(lt,.03,9),gm(lawnT,-1.2),0,0,0)}
  // 2) 큰 연못: 돌 테두리 + 가운데 분수 물줄기
  const stone=L(0xe8dcc0),jetM=L(0xeaf6ff,{transparent:true,opacity:.75,emissive:0x9ac8f0,depthWrite:false}),sprayM=new THREE.MeshBasicMaterial({color:0xd8ecff,transparent:true,opacity:.28,side:THREE.DoubleSide,depthWrite:false});
  let bc=LUX.BC,ring=null;
  for(const w of (X.MT.water||[])){const f=Array.isArray(w[0])?w[0]:w;let sx=0,sz=0;for(let i=0;i<f.length;i+=2){sx+=f[i];sz+=f[i+1]}const cx=sx/(f.length/2)/10,cz=sz/(f.length/2)/10;
    if(Math.hypot(cx-LUX.BC[0],cz-LUX.BC[1])<20){bc=[cx,cz];ring=[];for(let i=0;i<f.length;i+=2)ring.push([f[i]/10,f[i+1]/10])}}
  if(ring){if(ring.length>2&&Math.hypot(ring[0][0]-ring[ring.length-1][0],ring[0][1]-ring[ring.length-1][1])<.5)ring.pop();
    for(let i=0;i<ring.length;i++){const a=ring[i],b=ring[(i+1)%ring.length],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz),mx=(a[0]+b[0])/2,mz=(a[1]+b[1])/2,ox=mx-bc[0],oz=mz-bc[1],ol=Math.hypot(ox,oz)||1;
      add(new THREE.BoxGeometry(l+1.3,.7,1.3),stone,mx+ox/ol*.55,.35,mz+oz/ol*.55,-Math.atan2(dz,dx))}}
  add(new THREE.CylinderGeometry(1.6,2,.8,16),stone,bc[0],.4,bc[1]);add(new THREE.CylinderGeometry(.7,.9,1.2,12),stone,bc[0],1.2,bc[1]);
  add(new THREE.CylinderGeometry(.12,.45,9,10,1,true),jetM,bc[0],6.2,bc[1]);add(new THREE.CylinderGeometry(.6,3.6,6,20,1,true),sprayM,bc[0],4,bc[1]);
  CX.tiledMats.push(jetM);
  // 3) 궁전: 가운데 돔 파빌리온(시계·기둥·박공), 양끝 파빌리온 높은 지붕, 북쪽 입구 돔. 엔진 건물 위에 덧붙인다
  {const pal=palMats?palMats[0]:stone,zinc=zincMat||L(0x323a48),gold=L(0xd8b048,{emissive:0x302408});
    const pbox=(x0,x1,z0,z1,h)=>{const w=x1-x0,d=z1-z0,g=new THREE.BoxGeometry(w,h,d),uv=g.attributes.uv,fw=[d,d,w,w,w,w],fh=[h,h,d,d,h,h];
      for(let f=0;f<6;f++)for(let k=0;k<4;k++){const i=f*4+k;uv.setXY(i,uv.getX(i)*fw[f]/32,uv.getY(i)*fh[f]/48)}
      return add(g,pal,(x0+x1)/2,h/2,(z0+z1)/2)};
    const roof4=(cx,cz,w,d,y,h,steps)=>{for(let i=0;i<steps;i++){const a=i/steps,b=(i+1)/steps,k=t=>Math.cos(t*Math.PI/2)**.7,
      g=new THREE.CylinderGeometry(Math.SQRT1_2*k(b),Math.SQRT1_2*k(a),h/steps,4,1).rotateY(Math.PI/4);g.scale(w,1,d);add(g,zinc,cx,y+h*(a+b)/2,cz)}};
    // 가운데(남쪽 정원 쪽)
    pbox(1212,1245,1762,1789,26);roof4(1228.5,1775.5,34,28,26,9,4);
    add(new THREE.BoxGeometry(2.2,2.6,2.2),zinc,1228.5,36.3,1775.5);add(new THREE.ConeGeometry(1.6,2.6,4).rotateY(Math.PI/4),zinc,1228.5,38.9,1775.5);add(new THREE.SphereGeometry(.4,8,6),gold,1228.5,40.4,1775.5);
    {const [c,x]=X.cnv(128,128);x.fillStyle='#f4eedc';x.beginPath();x.arc(64,64,60,0,7);x.fill();x.strokeStyle='#c9a040';x.lineWidth=8;x.stroke();x.fillStyle='#2a2a2a';
      for(let i=0;i<12;i++){const a=i/12*Math.PI*2;x.fillRect(64+Math.cos(a)*46-3,64+Math.sin(a)*46-3,6,6)}x.lineWidth=6;x.strokeStyle='#2a2a2a';x.beginPath();x.moveTo(64,64);x.lineTo(64,26);x.moveTo(64,64);x.lineTo(90,70);x.stroke();
      const cm=L(0xffffff,{map:new THREE.CanvasTexture(c),emissive:0xffe0a0,emissiveIntensity:.3});CX.tiledMats.push(cm);add(new THREE.CircleGeometry(2.6,24),cm,1228.5,21.5,1789.15)}
    const hon=L(0xbfae8a);add(new THREE.BoxGeometry(18,1.2,1.2),hon,1228.5,17.6,1789.6);   // 처마
    {const s=new THREE.Shape();s.moveTo(-9,0);s.lineTo(9,0);s.lineTo(0,3.2);s.lineTo(-9,0);add(new THREE.ExtrudeGeometry(s,{depth:1,bevelEnabled:false}),hon,1228.5,18.2,1789)}   // 박공
    for(let i=0;i<6;i++){const x=1221+i*3;add(new THREE.CylinderGeometry(.42,.48,15.5,10),hon,x,9.6,1789.9)}
    add(new THREE.BoxGeometry(26,.8,3),stone,1228.5,.4,1791.2);add(new THREE.BoxGeometry(22,.8,3),stone,1228.5,1.2,1791.2);   // 계단
    // 양끝 파빌리온
    for(const [x0,x1] of [[1184,1204],[1253,1274]]){pbox(x0,x1,1758,1785,25);roof4((x0+x1)/2,1771.5,x1-x0+1,28,25,10,3);add(new THREE.BoxGeometry(x1-x0+1,.8,28),stone,(x0+x1)/2,25,1771.5)}
    // 북쪽 입구(바지라르 길): 둥근 북통 + 돔 + 작은 탑
    add(new THREE.CylinderGeometry(5.6,6,4,20),stone,1234,23.4,1645);add(new THREE.SphereGeometry(5.8,20,10,0,Math.PI*2,0,Math.PI/2),zinc,1234,25.4,1645);
    add(new THREE.CylinderGeometry(.9,1.1,2.4,10),stone,1234,32.1,1645);add(new THREE.SphereGeometry(.5,8,6),gold,1234,33.7,1645)}
  // 4) 테라스 난간 + 왕비 석상(서·동 줄과 남쪽 줄, 가운데 계단 자리는 비움)
  const P=LUX.PAR,balG=luxMerge(THREE,[[new THREE.BoxGeometry(4,.18,.45),0,1.02,0],[new THREE.BoxGeometry(4,.2,.55),0,.1,0],...[-1.6,-.8,0,.8,1.6].map(u=>[new THREE.CylinderGeometry(.11,.16,.8,6),u,.6,0])]);
  const bal=[];for(let z=P[1]+4;z<P[3];z+=4){bal.push([P[0],z,Math.PI/2],[P[2],z,Math.PI/2])}for(let x=P[0]+2;x<P[2]-1;x+=4){if(Math.abs(x-LUX.AX)<16)continue;bal.push([x,P[3],0])}
  const statG=luxMerge(THREE,[[new THREE.BoxGeometry(1.3,1.8,1.3),0,.9,0],[new THREE.BoxGeometry(1.5,.2,1.5),0,1.9,0],[new THREE.CylinderGeometry(.35,.6,2,8),0,3,0],[new THREE.SphereGeometry(.3,8,6),0,4.25,0],[new THREE.CylinderGeometry(.3,.15,.25,8),0,4.6,0]]);
  const stat=[];for(let z=P[1]+12;z<P[3]-4;z+=19)stat.push([P[0]-1.4,z,Math.PI/2],[P[2]+1.4,z,-Math.PI/2]);
  // 5) 꽃 테두리(화단 4개 둘레)
  const flw=[];for(const r of LUX.lawns.slice(0,4)){const per=[[r[0],r[1],r[2],r[1]],[r[2],r[1],r[2],r[3]],[r[2],r[3],r[0],r[3]],[r[0],r[3],r[0],r[1]]];
    for(const [a,b,c,d] of per){const l=Math.hypot(c-a,d-b);for(let t=0;t<l;t+=1.1){const k=t/l;flw.push([a+(c-a)*k,b+(d-b)*k])}}}
  // 6) 의자: 연못 둘레 + 화단 가장자리
  const chairs=[];for(let i=0;i<72;i++){const a=i/72*Math.PI*2+R()*.03,r=32.5+R()*2.5,x=bc[0]+Math.cos(a)*r,z=bc[1]+Math.sin(a)*r;if(inR(LUX.lawns[0],x,z,.6)||inR(LUX.lawns[1],x,z,.6))continue;chairs.push([x,z,Math.atan2(bc[0]-x,bc[1]-z)+(R()-.5)*.8])}
  for(let i=0;i<40;i++){const r=LUX.lawns[i%4],side=R()<.5,x=side?(R()<.5?r[0]-1.6:r[2]+1.6):r[0]+R()*(r[2]-r[0]),z=side?r[1]+R()*(r[3]-r[1]):(R()<.5?r[1]-1.6:r[3]+1.6);chairs.push([x,z,R()*6.3])}
  const chairG=luxMerge(THREE,[[new THREE.BoxGeometry(.5,.05,.48),0,.46,0],[new THREE.BoxGeometry(.5,.5,.05),0,.72,-.23],...[[-.22,-.2],[.22,-.2],[-.22,.2],[.22,.2]].map(([a,b])=>[new THREE.CylinderGeometry(.02,.02,.46,4),a,.23,b]),[new THREE.BoxGeometry(.05,.05,.44),-.24,.66,0],[new THREE.BoxGeometry(.05,.05,.44),.24,.66,0]]);
  // 7) 쌍등 가로등: 연못 둘레 8 + 남쪽 길 양옆
  const lamps=[];for(let i=0;i<8;i++){const a=i/8*Math.PI*2+Math.PI/8;lamps.push([bc[0]+Math.cos(a)*38,bc[1]+Math.sin(a)*38])}
  for(let z=2016;z<2165;z+=24)lamps.push([LUX.AX-22,z],[LUX.AX+22,z]);for(const x of [P[0]+6,P[2]-6])for(const z of [P[1]+4,P[3]-4])lamps.push([x,z]);
  const lampG=luxMerge(THREE,[[new THREE.CylinderGeometry(.09,.16,4,8),0,2,0],[new THREE.CylinderGeometry(.22,.26,.5,8),0,.25,0],[new THREE.BoxGeometry(1.5,.08,.08),0,4,0],...[-.7,.7].map(u=>[new THREE.CylinderGeometry(.03,.03,.25,4),u,4.1,0])]);
  const globeG=luxMerge(THREE,[-.7,.7].map(u=>[new THREE.BoxGeometry(.34,.5,.34),u,4.45,0]));
  // 8) 마로니에: 숲(격자), 남쪽 길 가로수 줄, 서쪽 영국식 정원 잔디밭에 몇 그루
  const trees=[],okT=(x,z)=>inPark(x,z)&&rd(x,z)<-6&&!bld(x,z,3.5)&&!wat(x,z)&&!wat(x+5,z)&&!wat(x-5,z)&&!wat(x,z+5)&&!wat(x,z-5);
  const busy=(x,z)=>inR([P[0]-10,P[1]-14,P[2]+10,P[3]+10],x,z)||inR([1150,1610,1295,1792],x,z)||inR([1310,1745,1385,1780],x,z)||inR([LUX.AX-30,P[3],LUX.AX+30,2200],x,z)||LUX.lawns.slice(5).some(r=>inR(r,x,z,2));
  for(let x=870;x<1500;x+=12)for(let z=1630;z<2230;z+=12){const jx=x+(R()-.5)*2,jz=z+(R()-.5)*2;if(!busy(jx,jz)&&okT(jx,jz))trees.push([jx,jz,.85+R()*.35])}
  for(let z=2010;z<2172;z+=9)for(const x of [LUX.AX-27,LUX.AX+27])if(okT(x,z))trees.push([x,z,.9+R()*.2]);
  for(const r of LUX.lawns.slice(5))for(let i=0;i<9;i++){const x=r[0]+4+R()*(r[2]-r[0]-8),z=r[1]+4+R()*(r[3]-r[1]-8);if(okT(x,z))trees.push([x,z,1+R()*.5])}
  // 인스턴스로 그리기(같은 모양은 한 번에)
  const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_s=new THREE.Vector3(),_p=new THREE.Vector3(),_e=new THREE.Euler(),_c=new THREE.Color();
  const inst=(geo,mat,list,f)=>{const m=new THREE.InstancedMesh(geo,mat,Math.max(1,list.length));m.count=list.length;list.forEach((it,i)=>{f(it,_p,_e,_s,i);_q.setFromEuler(_e);_m.compose(_p,_q,_s);m.setMatrixAt(i,_m)});m.frustumCulled=false;G.add(m);return m};
  const one=(p,e,s,x,y,z,ry,k)=>{p.set(x,y,z);e.set(0,ry||0,0);s.set(k||1,k||1,k||1)};
  inst(balG,stone,bal,(b,p,e,s)=>one(p,e,s,b[0],0,b[1],b[2]));
  inst(statG,L(0xf2ede2),stat,(b,p,e,s)=>one(p,e,s,b[0],0,b[1],b[2]));
  const fm=inst(new THREE.IcosahedronGeometry(.32,0),L(0xffffff),flw,(b,p,e,s,i)=>{one(p,e,s,b[0],.3,b[1],0,.8+R()*.5)});
  {const cols=[0xe84a6a,0xf2b134,0xfafafa,0xb45ee0,0xff7a3a];for(let i=0;i<flw.length;i++)fm.setColorAt(i,_c.setHex(cols[(i*7+(i>>3))%5]))}
  inst(chairG,L(0x2e6e48),chairs,(b,p,e,s)=>one(p,e,s,b[0],0,b[1],b[2]));
  const ironM=L(0x1d2420),globeM=L(0xf6eed6,{emissive:0xffd890});CX.tiledMats.push(globeM);
  inst(lampG,ironM,lamps,(b,p,e,s)=>one(p,e,s,b[0],0,b[1],0));inst(globeG,globeM,lamps,(b,p,e,s)=>one(p,e,s,b[0],0,b[1],0));
  inst(new THREE.CylinderGeometry(.22,.34,3.4,6),L(0x4a3a2c),trees,(b,p,e,s)=>{p.set(b[0],1.7*b[2],b[1]);e.set(0,0,0);s.set(b[2],b[2],b[2])});
  const crown=inst(new THREE.IcosahedronGeometry(3.4,1),L(0xffffff),trees,(b,p,e,s,i)=>{p.set(b[0],(3.4+3.2)*b[2],b[1]);e.set(0,R()*6,0);s.set(b[2],b[2]*1.12,b[2])});
  for(let i=0;i<trees.length;i++)crown.setColorAt(i,_c.setHSL(.3+R()*.04,.38+R()*.1,.17+R()*.06));
  CX.solids=CX.solids||[];for(const t of trees)CX.solids.push([t[0],t[1],.45*t[2]]);for(const l of lamps)CX.solids.push([l[0],l[1],.3]);for(const s of stat)CX.solids.push([s[0],s[1],.9]);
  // 9) 장난감 돛단배(연못 위를 천천히 돈다)
  const boats=[];for(let i=0;i<7;i++)boats.push({r:6+R()*14,a:R()*6.3,w:(R()<.5?-1:1)*(.04+R()*.05)});
  const hullG=luxMerge(THREE,[[new THREE.BoxGeometry(.9,.22,.32),0,.14,0],[new THREE.CylinderGeometry(.02,.02,1.1,4),0,.75,0]]),sail=new THREE.Shape();sail.moveTo(0,0);sail.lineTo(0,.95);sail.lineTo(.55,0);sail.lineTo(0,0);
  const hullM=inst(hullG,L(0x7a4a2a),boats,()=>{}),sailM=inst(new THREE.ShapeGeometry(sail).translate(.03,.3,0),L(0xffffff,{side:THREE.DoubleSide}),boats,()=>{});
  {const cols=[0xe84a4a,0x2b6be0,0xf2b134,0xffffff,0x2aa860,0xe0e0e0,0xd04090];boats.forEach((b,i)=>sailM.setColorAt(i,_c.setHex(cols[i])))}
  // 10) 밤 조명: 궁전 남쪽 정면을 아래에서 비추는 빛 + 가로등 불빛 번짐(밤에만, luxTick이 globeM 밝기를 보고 맞춘다)
  const glowT=(f)=>{const [c,x]=X.cnv(64,64);f(x);return new THREE.CanvasTexture(c)};
  const washT=glowT(x=>{const g=x.createLinearGradient(0,64,0,0);g.addColorStop(0,'rgba(255,200,120,1)');g.addColorStop(.6,'rgba(255,190,110,.45)');g.addColorStop(1,'rgba(255,180,100,0)');x.fillStyle=g;x.fillRect(0,0,64,64)});
  const haloT=glowT(x=>{const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,220,150,1)');g.addColorStop(.35,'rgba(255,200,120,.45)');g.addColorStop(1,'rgba(255,190,110,0)');x.fillStyle=g;x.fillRect(0,0,64,64)});
  const washM=new THREE.MeshBasicMaterial({map:washT,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide});
  for(const [x0,x1,z] of [[1160,1212,1785.6],[1245,1279,1785.6],[1212,1245,1790.2]]){const w=add(new THREE.PlaneGeometry(x1-x0,22),washM,(x0+x1)/2,11,z);w.renderOrder=2}
  const hp=[];for(const l of lamps)for(const u of [-.7,.7])hp.push(l[0]+u,4.45,l[1]);hp.push(bc[0],5,bc[1]);
  const hg=new THREE.BufferGeometry();hg.setAttribute('position',new THREE.Float32BufferAttribute(hp,3));
  const haloM=new THREE.PointsMaterial({map:haloT,size:3.2,sizeAttenuation:true,transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false});
  const halo=new THREE.Points(hg,haloM);halo.frustumCulled=false;halo.renderOrder=3;G.add(halo);
  X.scene.add(G);
  LUXS={G,bc,boats,hullM,sailM,_m,_q,_s,_p,_e,cx:LUX.AX,cz:1900,globeM,washM,haloM,sprayM};
  window.__lux={trees:trees.length,chairs:chairs.length,lamps:lamps.length,flowers:flw.length,statues:stat.length,ring:!!ring,bc:bc.map(v=>+v.toFixed(1)),
    edgeRoad:Math.max(...IN.map(q=>rd(q[0],q[1])).map(v=>+v.toFixed(1))),bad:IN.map((q,i)=>[i,q.map(Math.round),+rd(q[0],q[1]).toFixed(1)]).filter(a=>a[2]>-1)}}   // 시험용: edgeRoad가 0보다 작아야 자갈이 길을 덮지 않는다
function luxTick(dt,T){const S=LUXS;if(!S||!T.player)return;const d=Math.hypot(T.player.x-S.cx,T.player.z-S.cz);S.G.visible=d<1300;if(!S.G.visible)return;{const n=Math.max(0,Math.min(1,(S.globeM.emissiveIntensity-.3)/.6));S.washM.opacity=.9*n;S.haloM.opacity=.9*n;S.sprayM.opacity=.28-.14*n}if(d>500)return;
  const {_m,_q,_s,_p,_e}=S;S.boats.forEach((b,i)=>{b.a+=b.w*dt;const x=S.bc[0]+Math.cos(b.a)*b.r,z=S.bc[1]+Math.sin(b.a)*b.r*.9;_p.set(x,.04+Math.sin(b.a*7)*.02,z);_e.set(0,-b.a-(b.w>0?0:Math.PI),Math.sin(b.a*5)*.05);_q.setFromEuler(_e);_s.set(1,1,1);_m.compose(_p,_q,_s);S.hullM.setMatrixAt(i,_m);S.sailM.setMatrixAt(i,_m)});
  S.hullM.instanceMatrix.needsUpdate=S.sailM.instanceMatrix.needsUpdate=true}
{const i0=CX.init;CX.init=X=>{i0(X);try{luxBuild(X)}catch(e){console.error('lux',e)}}}
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);luxTick(dt,T)})(CX.tick);
// ---------- 뤽상부르역 앞(에드몽 로스탕 광장) 맥도날드 + RER 입구(2026-12-08 사용자 선택, 시안 paris_mcdo_rer ②): 빨간 차양·노란 M 띠, 모서리 세로 간판,
//   보도에 RER 계단 입구(난간 3면)와 둥근 RER·B 표지 기둥. 간판·진열창은 밤에 빛남 ----------
const MCD={faces:[[[1498.3,1862.4],[1491.9,1879.2],[1506,1876]]],corner:[1498.3,1862.4],rer:[1486,1902],kiosk:[[1508.5,1861.8],[1495,1867]]};
let MCDK=null;   // 모퉁이 단층 건물(엔진이면 TABAC 가게)을 맥도날드 단층 매장으로: CX.building에서 만들 때 쓸 재질
function mcdBuild(X){const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o};
  const tex=(w,h,f)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const M=(x,cx,cy,s,col)=>{x.strokeStyle=col;x.lineWidth=s*.34;x.lineCap='round';x.beginPath();x.moveTo(cx-s,cy+s*.9);x.quadraticCurveTo(cx-s*.85,cy-s,cx-s*.45,cy-s);x.quadraticCurveTo(cx-s*.1,cy-s,cx,cy+s*.15);x.quadraticCurveTo(cx+s*.1,cy-s,cx+s*.45,cy-s);x.quadraticCurveTo(cx+s*.85,cy-s,cx+s,cy+s*.9);x.stroke()};
  const red=0xd81f26,yel='#ffc72c';
  const band=(len)=>{const n=Math.max(1,Math.round(len/7)),t=tex(256*n,40,(x,w,h)=>{x.fillStyle='#d81f26';x.fillRect(0,0,w,h);for(let i=0;i<n;i++){M(x,i*256+40,21,13,yel);x.fillStyle=yel;x.font='bold 26px Arial,sans-serif';x.textBaseline='middle';x.fillText("McDonald's",i*256+70,22)}});
    const m=L(0xffffff,{map:t,emissive:0xffffff,emissiveMap:t});CX.tiledMats.push(m);return m};
  const glassT=tex(128,64,(x,w,h)=>{x.fillStyle='#8fa8b8';x.fillRect(0,0,w,h);x.fillStyle='#c8302e';x.fillRect(10,8,40,12);x.fillRect(70,8,40,12);x.fillStyle='#e8d27a';x.fillRect(12,10,36,3);x.fillRect(72,10,36,3);
    x.fillStyle='#5a3a2a';x.fillRect(0,46,w,18);x.fillStyle='#2a2d33';for(let i=0;i<=4;i++)x.fillRect(i*31,0,3,h)});
  const glowT=tex(128,64,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);x.fillStyle='#ffd8a0';x.fillRect(4,4,w-8,h-8);x.fillStyle='#000';for(let i=0;i<=4;i++)x.fillRect(i*31,0,3,h)});
  const glass=L(0xffffff,{map:glassT,emissive:0xffffff,emissiveMap:glowT});CX.tiledMats.push(glass);
  const awn=L(red),iron=L(0x1c1d20);MCDK={band,glass,awn,L};
  for(const [A,B,C] of MCD.faces){let dx=B[0]-A[0],dz=B[1]-A[1];const len=Math.hypot(dx,dz);dx/=len;dz/=len;let nx=-dz,nz=dx;const mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2;if((mx-C[0])*nx+(mz-C[1])*nz<0){nx=-nx;nz=-nz}
    const ry=Math.atan2(nx,nz),w=len-.4;   // 판(PlaneGeometry)의 앞(+z)이 바깥을 보게
    add(new THREE.PlaneGeometry(w-.4,2.9),glass,mx+nx*.07,1.55,mz+nz*.07,ry);
    const a=add(new THREE.BoxGeometry(w,.08,1.4),awn,mx+nx*.72,3.55,mz+nz*.72,ry);a.rotateX(.32);   // 바깥으로 내려가는 차양
    add(new THREE.PlaneGeometry(w,.55),band(w),mx+nx*1.42,3.1,mz+nz*1.42,ry);
    for(const s of [-1,1])add(new THREE.BoxGeometry(.06,.55,1.4),awn,mx+dx*s*w/2+nx*.72,3.3,mz+dz*s*w/2+nz*.72,ry)}
  // 모서리 세로 간판(양면 M 3개)
  {const t=tex(64,256,(x,w,h)=>{x.fillStyle='#d81f26';x.fillRect(0,0,w,h);x.strokeStyle=yel;x.lineWidth=4;x.strokeRect(3,3,w-6,h-6);for(let i=0;i<3;i++)M(x,32,50+i*78,20,yel)}),m=L(0xffffff,{map:t,emissive:0xffffff,emissiveMap:t});CX.tiledMats.push(m);
    const [cx,cz]=MCD.corner,ox=-.62,oz=-.78,px=cx+ox*1.1,pz=cz+oz*1.1,ry=Math.atan2(-oz,ox);   // 모서리에서 바깥(북서쪽)으로
    add(new THREE.BoxGeometry(.4,4.2,1.1),awn,px,7.4,pz,ry);for(const s of [-1,1]){const p=add(new THREE.PlaneGeometry(1.0,4.0),m,px+Math.cos(ry)*.21*s,7.4,pz-Math.sin(ry)*.21*s,ry+Math.PI/2*s)}
    add(new THREE.BoxGeometry(.08,.08,1.2),iron,px-ox*.3,9.2,pz-oz*.3,ry)}
  // RER 입구: 보도에서 길과 나란하게 놓을 자리 찾기
  const rd=(x,z)=>{try{return X.roadD(x,z)}catch(e){return -99}};
  let best=null;for(let i=-20;i<=20;i++)for(let j=-20;j<=20;j++){const x=MCD.rer[0]+i,z=MCD.rer[1]+j,d=rd(x,z);if(d>-1.6||d<-3.8)continue;if(X.inBuilding(x,z,1.4))continue;
    const e=.6,gx=rd(x+e,z)-rd(x-e,z),gz=rd(x,z+e)-rd(x,z-e),gl=Math.hypot(gx,gz)||1,tx=-gz/gl,tz=gx/gl;let ok=true;for(const k of [-3.3,3.3]){const q=rd(x+tx*k,z+tz*k);if(q>-1.4||X.inBuilding(x+tx*k,z+tz*k,1.3))ok=false}
    if(!ok)continue;const sc=Math.hypot(i,j);if(!best||sc<best.sc)best={x,z,tx,tz,sc,d}}
  if(best){const {x,z,tx,tz}=best,ry=Math.atan2(tx,tz),Lh=2.7,Wh=1.25;
    const stT=tex(64,128,(c,w,h)=>{c.fillStyle='#24232a';c.fillRect(0,0,w,h);for(let i=0;i<12;i++){c.fillStyle=`rgb(${60+i*5},${58+i*5},${66+i*5})`;c.fillRect(0,i*10.6,w,3)}});
    const st=add(new THREE.PlaneGeometry(Wh*2,Lh*2),L(0xffffff,{map:stT,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}),x,.035,z,0);st.rotation.set(-Math.PI/2,0,ry,'YXZ');
    const rail=(ax,az,bx,bz)=>{const l=Math.hypot(bx-ax,bz-az),r=Math.atan2(bx-ax,bz-az);add(new THREE.BoxGeometry(.06,.06,l),iron,(ax+bx)/2,1.05,(az+bz)/2,r);
      for(let k=0;k<=Math.round(l/.5);k++){const t=k/Math.round(l/.5);add(new THREE.BoxGeometry(.03,1.05,.03),iron,ax+(bx-ax)*t,.52,az+(bz-az)*t,r)}
      for(let k=0;k<=Math.ceil(l);k++){const t=k/Math.ceil(l);CX.solids.push([ax+(bx-ax)*t,az+(bz-az)*t,.25])}};
    const nx=-tz,nz=tx,P=(u,v)=>[x+tx*u+nx*v,z+tz*u+nz*v];
    rail(...P(-Lh,-Wh),...P(Lh,-Wh));rail(...P(-Lh,Wh),...P(Lh,Wh));rail(...P(Lh,-Wh),...P(Lh,Wh));   // 계단 입구(-Lh 쪽)는 열어 둔다
    const [px,pz]=P(-Lh-.5,Wh+.4);add(new THREE.CylinderGeometry(.07,.09,3.6,8),iron,px,1.8,pz);CX.solids.push([px,pz,.3]);
    const disc=(txt,bg,r,fs)=>{const t=tex(128,128,(c,w,h)=>{c.fillStyle='#fff';c.beginPath();c.arc(64,64,63,0,7);c.fill();c.fillStyle=bg;c.beginPath();c.arc(64,64,56,0,7);c.fill();c.fillStyle='#fff';c.font=`bold ${fs}px Arial,sans-serif`;c.textAlign='center';c.textBaseline='middle';c.fillText(txt,64,68)});
      const m=L(0xffffff,{map:t,transparent:true,alphaTest:.5,side:THREE.DoubleSide,emissive:0xffffff,emissiveMap:t});CX.tiledMats.push(m);return [new THREE.CircleGeometry(r,24),m]};
    const [dg,dm]=disc('RER','#1f4fa0',.55,46),[bg,bm]=disc('B','#5291ce',.28,70),ry2=Math.atan2(nx,nz);dm.side=bm.side=THREE.FrontSide;
    for(const k of [0,1]){const r=ry2+k*Math.PI,o=k?-.02:.02;add(dg,dm,px+nx*o,3.75,pz+nz*o,r);add(bg,bm,px+tx*.62+nx*o,3.3,pz+tz*.62+nz*o,r)}}
  X.scene.add(G);window.__mcd={rer:best?[+best.x.toFixed(1),+best.z.toFixed(1),+best.d.toFixed(1)]:null}}
{const i0=CX.init;CX.init=X=>{i0(X);try{mcdBuild(X)}catch(e){console.error('mcd',e)}}}
function mcdKiosk(b,X){if(b.h>12&&near(bCen(b),[1506,1876],3))b.noShop=true;   // 모퉁이 큰 건물: 엔진 1층 가게(TABAC 등)를 끄고 맥도날드 진열창만
  if(!MCDK||b.h>12||!MCD.kiosk.some(k=>near(bCen(b),k,2.5)))return false;const THREE=X.THREE,G=new THREE.Group(),P=b.pts,{band,glass,awn,L}=MCDK,H=4.3;
  let cx=0,cz=0;for(const p of P){cx+=p[0];cz+=p[1]}cx/=P.length;cz/=P.length;
  const sh=new THREE.Shape(P.map(p=>new THREE.Vector2(p[0],-p[1])));const body=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:H,bevelEnabled:false}).rotateX(-Math.PI/2),L(0x3a3236));G.add(body);
  const roof=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.25,bevelEnabled:false}).rotateX(-Math.PI/2),awn);roof.position.y=H;G.add(roof);
  for(let i=0;i<P.length;i++){const A=P[i],B=P[(i+1)%P.length];let dx=B[0]-A[0],dz=B[1]-A[1];const len=Math.hypot(dx,dz);if(len<1.5)continue;dx/=len;dz/=len;let nx=-dz,nz=dx;const mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2;if((mx-cx)*nx+(mz-cz)*nz<0){nx=-nx;nz=-nz}
    const ry=Math.atan2(nx,nz),pl=(w,h,m,y,o)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);q.position.set(mx+nx*o,y,mz+nz*o);q.rotation.y=ry;G.add(q)};
    pl(len-.5,2.8,glass,1.5,.03);pl(len,.95,band(len),3.75,.03)}
  X.CUR.add(G);window.__mcdK=1;return true}
{const b0=CX.building;CX.building=(b,X)=>mcdKiosk(b,X)||b0(b,X)}
// ---------- 맥도날드 길 건너편(북쪽) 단층 건물을 Quick으로(2026-12-08 사용자 선택, 시안 paris_quick ④): 빨간 띠·흰 QUICK 글씨·진열창,
//   지붕 위 빨간 간판 상자, 앞 보도 테라스(흰 파라솔·빨간 의자). 보도가 좁으면 테라스는 들어가는 만큼만. 간판·진열창은 밤에 빛남 ----------
const QK={cen:[1513.1,1831.5],face:[[1509.9,1836.1],[1522.3,1840.1]]};let QKK=null;
function qkBuild(X){const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o};
  const tex=(w,h,f)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const RED='#e2231a',word=(x,cx,cy,fs)=>{x.fillStyle='#fff';x.font=`italic bold ${fs}px Arial,sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText('QUICK',cx,cy)};
  const band=(len)=>{const n=Math.max(1,Math.round(len/6)),t=tex(256*n,40,(x,w,h)=>{x.fillStyle=RED;x.fillRect(0,0,w,h);for(let i=0;i<n;i++)word(x,i*256+128,22,28)});
    const m=L(0xffffff,{map:t,emissive:0xffffff,emissiveMap:t});CX.tiledMats.push(m);return m};
  const glassT=tex(128,64,(x,w,h)=>{x.fillStyle='#9fb6c4';x.fillRect(0,0,w,h);x.fillStyle=RED;x.fillRect(8,8,48,10);x.fillRect(72,8,48,10);x.fillStyle='#3a2a2a';x.fillRect(0,48,w,16);x.fillStyle='#2a2d33';for(let i=0;i<=4;i++)x.fillRect(i*31,0,3,h)});
  const glowT=tex(128,64,(x,w,h)=>{x.fillStyle='#000';x.fillRect(0,0,w,h);x.fillStyle='#ffe2b0';x.fillRect(4,4,w-8,h-8);x.fillStyle='#000';for(let i=0;i<=4;i++)x.fillRect(i*31,0,3,h)});
  const glass=L(0xffffff,{map:glassT,emissive:0xffffff,emissiveMap:glowT});CX.tiledMats.push(glass);
  const awn=L(0xe2231a),iron=L(0x1c1d20);QKK={band,glass,awn,L};
  const [A,B]=QK.face;let dx=B[0]-A[0],dz=B[1]-A[1];const len=Math.hypot(dx,dz);dx/=len;dz/=len;const nx=-dz,nz=dx,ry=Math.atan2(nx,nz),mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2;
  // 지붕 간판: 앞면 위 지붕에 다리 2개로 세운 빨간 상자(앞뒤 QUICK)
  const sT=tex(256,80,(x,w,h)=>{x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle=RED;x.fillRect(7,7,w-14,h-14);word(x,128,42,54)});
  const sM=L(0xffffff,{map:sT,emissive:0xffffff,emissiveMap:sT});CX.tiledMats.push(sM);
  const sx=mx-nx*1.4,sz=mz-nz*1.4,SY=4.55+1.6;
  add(new THREE.BoxGeometry(5.2,1.6,.35),[awn,awn,awn,awn,sM,sM],sx,SY,sz,ry);
  for(const k of [-1.7,1.7])add(new THREE.BoxGeometry(.12,.9,.12),iron,sx+dx*k,4.55+.4,sz+dz*k);
  // 테라스: 파라솔 2개(탁자 1·의자 2). 보도 한가운데쯤 두고 차도·건물과 겹치면 뺀다
  const rd=(x,z)=>{try{return X.roadD(x,z)}catch(e){return -99}};let placed=0;
  const pole=L(0xd8d8d8),cloth=L(0xf7f7f2,{side:THREE.DoubleSide}),chair=L(0xe2231a);
  for(const t of [.28,.72]){let ok=null;for(const o of [2.2,1.9,1.6]){const x=A[0]+(B[0]-A[0])*t+nx*o,z=A[1]+(B[1]-A[1])*t+nz*o;if(rd(x,z)<-1.4&&rd(x+nx*1.1,z+nz*1.1)<-.4&&!X.inBuilding(x,z,1.0)){ok=[x,z];break}}
    if(!ok)continue;const [x,z]=ok;placed++;
    add(new THREE.CylinderGeometry(.04,.04,2.4,6),pole,x,1.2,z);add(new THREE.ConeGeometry(1.35,.5,8,1,true),cloth,x,2.45,z);
    add(new THREE.CylinderGeometry(.38,.38,.04,12),chair,x,.74,z);
    for(const s of [-1,1]){const cx=x+dx*.62*s,cz=z+dz*.62*s;add(new THREE.BoxGeometry(.42,.05,.42),chair,cx,.45,cz,ry);add(new THREE.BoxGeometry(.06,.45,.42),chair,cx+dx*.2*s,.68,cz+dz*.2*s,ry);
      for(const q of [[-.17,-.17],[.17,-.17],[-.17,.17],[.17,.17]])add(new THREE.BoxGeometry(.03,.45,.03),iron,cx+dx*q[0]+nx*q[1],.22,cz+dz*q[0]+nz*q[1])}
    CX.solids.push([x,z,.5])}
  X.scene.add(G);window.__qk={terrace:placed}}
{const i0=CX.init;CX.init=X=>{i0(X);try{qkBuild(X)}catch(e){console.error('qk',e)}}}
// ---------- Hôtel du Brésil(10 Rue Le Goff, 2026-12-09 paris8 사용자 선택 시안 paris_bresil ④, 실제 사진 docs/mockups/paris_bresil_ref.jpg):
//   길 쪽 벽(10.3m)에 초록 세로 간판 HOTEL·du Brésil, 1층 호텔 입구(초록 문틀·유리문·금빛 글씨)·화분 2, 프로이트 기념판,
//   밤엔 간판·로비 불빛·문 앞 바닥 빛, 호텔 앞 차도 가장자리에 노란 점선 택시 자리와 가방 든 손님 2명 ----------
const BRS={face:[[1524.4,1945.6],[1529.2,1936.5]]};let BRSL=null;
function brsBuild(X){const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o};
  const tex=(w,h,f)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const GRN='#1f4a32',GOLD='#d8b65a';
  const [A,B]=BRS.face;let dx=B[0]-A[0],dz=B[1]-A[1];const len=Math.hypot(dx,dz);dx/=len;dz/=len;const nx=-dz,nz=dx,ry=Math.atan2(nx,nz),at=(t,o)=>[A[0]+(B[0]-A[0])*t+nx*o,A[1]+(B[1]-A[1])*t+nz*o];
  // 1층 정면(문 가운데)
  const fd=(x,w,h,night)=>{x.fillStyle=night?'#000':'#a89c82';x.fillRect(0,0,w,h);
    for(const wx of [40,330]){x.fillStyle=night?'#ffcf80':'#3a4652';x.fillRect(wx,70,140,150);x.fillStyle=night?'#000':'#2a2d33';x.fillRect(wx+68,70,4,150)}
    x.fillStyle=night?'#000':GRN;x.fillRect(205,20,100,236);x.fillStyle=night?'#ffe2a0':'#8fa6b4';x.fillRect(217,76,76,180);x.fillStyle=night?'#000':GRN;x.fillRect(253,76,4,180);
    x.fillStyle=night?'#000':GRN;x.fillRect(110,14,290,46);x.fillStyle=night?'#ffe08a':GOLD;x.font='bold 30px Georgia,serif';x.textAlign='center';x.textBaseline='middle';x.fillText('HÔTEL DU BRÉSIL',255,38)};
  const fT=tex(512,256,(x,w,h)=>fd(x,w,h,false)),fE=tex(512,256,(x,w,h)=>fd(x,w,h,true));
  const fM=L(0xffffff,{map:fT,emissive:0xffffff,emissiveMap:fE});CX.tiledMats.push(fM);
  {const [x,z]=at(.5,.12);add(new THREE.PlaneGeometry(len-.6,4.2),fM,x,2.1,z,ry)}
  // 프로이트 기념판(문 오른쪽 위)
  {const pT=tex(128,80,(x,w,h)=>{x.fillStyle='#e6e0d2';x.fillRect(0,0,w,h);x.fillStyle='#333';x.font='bold 13px Georgia,serif';x.textAlign='center';x.fillText('SIGMUND FREUD',64,22);x.font='9px Georgia,serif';x.fillText('HABITA CETTE MAISON',64,44);x.font='bold 12px Georgia,serif';x.fillText('1885 - 1886',64,66)});
    const [x,z]=at(.72,.14);add(new THREE.PlaneGeometry(.7,.44),L(0xbbbbbb,{map:pT}),x,4.75,z,ry)}
  // 화분 2(문 양옆 보도)
  const pot=L(0x5a3a26),bush=L(0x3f7a3a);for(const t of [.33,.67]){const [x,z]=at(t,.55);add(new THREE.CylinderGeometry(.28,.22,.55,10),pot,x,.28,z);add(new THREE.SphereGeometry(.45,10,8),bush,x,.9,z);CX.solids.push([x,z,.4])}
  // 세로 간판: 벽에서 튀어나온 초록 판(길 따라 양쪽에서 보이게), 밤엔 금빛 글씨가 빛남
  {const sd=(x,w,h,night)=>{x.fillStyle=night?'#000':GRN;x.fillRect(0,0,w,h);x.strokeStyle=night?'#ffe08a':'#c9a64a';x.lineWidth=5;x.strokeRect(4,4,w-8,h-8);
      x.fillStyle=night?'#fff1a8':'#e2c04a';x.font='900 52px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';'HOTEL'.split('').forEach((c,k)=>x.fillText(c,w/2,44+k*78))};
    const sT=tex(96,400,(x,w,h)=>sd(x,w,h,false)),sE=tex(96,400,(x,w,h)=>sd(x,w,h,true)),sM=L(0xffffff,{map:sT,emissive:0xffffff,emissiveMap:sE});CX.tiledMats.push(sM);
    const pd=(x,w,h,night)=>{x.fillStyle=night?'#000':GRN;x.fillRect(0,0,w,h);x.fillStyle=night?'#fff1a8':'#e2c04a';x.font='italic bold 22px Georgia,serif';x.textAlign='center';x.textBaseline='middle';x.fillText('du Brésil',w/2,h/2+1)};
    const pT=tex(128,40,(x,w,h)=>pd(x,w,h,false)),pE=tex(128,40,(x,w,h)=>pd(x,w,h,true)),pM=L(0xffffff,{map:pT,emissive:0xffffff,emissiveMap:pE});CX.tiledMats.push(pM);
    const g=L(0x1f4a32),iron=L(0x1c1d20),[x,z]=at(.2,.75),ry2=ry+Math.PI/2;
    add(new THREE.BoxGeometry(1.1,4.6,.2),[g,g,g,g,sM,sM],x,9.6,z,ry2);add(new THREE.BoxGeometry(1.3,.5,.12),[g,g,g,g,pM,pM],x,6.95,z,ry2);
    for(const y of [7.6,11.6]){const [bx,bz]=at(.2,.3);add(new THREE.BoxGeometry(.06,.06,.6),iron,bx,y,bz,ry)}}
  // 밤 문 앞 바닥 빛
  const glow=new THREE.MeshBasicMaterial({color:0xffd98a,transparent:true,opacity:0,depthWrite:false});{const [x,z]=at(.5,1.6);const o=add(new THREE.CircleGeometry(2.2,24),glow,x,.04,z);o.rotation.x=-Math.PI/2;o.scale.set(1.4,1,1)}
  // 택시 자리: 차도 가장자리(보도 턱 밖) 노란 점선 네모 + TAXI 글씨
  const rd=(x,z)=>{try{return X.roadD(x,z)}catch(e){return -99}};let cO=2.1;for(let o=1;o<5;o+=.1){const [x,z]=at(.5,o);if(rd(x,z)>0){cO=o;break}}
  const yl=new THREE.MeshBasicMaterial({color:0xf2c230});const zL=8,zW=2.1,c0=.5-zL/2/len,c1=.5+zL/2/len;
  for(let k=0;k<=10;k+=2)for(const o of [cO+.15,cO+.15+zW]){const t=c0+(c1-c0)*(k+.5)/11,[x,z]=at(t,o);add(new THREE.BoxGeometry(.13,.02,zL/11),yl,x,.03,z,ry+Math.PI/2)}
  for(const t of [c0,c1])for(let k=0;k<3;k+=2){const [x,z]=at(t,cO+.15+zW*(k+.5)/3);add(new THREE.BoxGeometry(zW/3,.02,.13),yl,x,.03,z,ry+Math.PI/2)}
  {const tT=tex(128,48,(x,w,h)=>{x.clearRect(0,0,w,h);x.fillStyle='#f2c230';x.font='900 40px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('TAXI',w/2,h/2+2)});
    const [x,z]=at(.5,cO+.15+zW/2);const o=add(new THREE.PlaneGeometry(2.6,.95),new THREE.MeshBasicMaterial({map:tT,transparent:true,depthWrite:false}),x,.035,z);o.rotation.order='YXZ';o.rotation.set(-Math.PI/2,ry+Math.PI/2,0)}
  // 가방 든 손님 2명(보도, 택시 자리 앞)
  const skin=L(0xe0b89a),bag=L(0x2a2a2a);for(const [t,col,f] of [[.36,0xc0392b,1],[.64,0x2e6bb0,-1]]){const [x,z]=at(t,Math.max(1.1,cO-.9)),m=L(col);
    add(new THREE.CylinderGeometry(.2,.24,.95,8),L(0x2a2d3a),x,.48,z);add(new THREE.CylinderGeometry(.24,.22,.7,8),m,x,1.3,z);add(new THREE.SphereGeometry(.17,10,8),skin,x,1.83,z);
    add(new THREE.BoxGeometry(.42,.62,.24),bag,x+dx*.45*f,.33,z+dz*.45*f,ry);add(new THREE.BoxGeometry(.04,.28,.04),bag,x+dx*.45*f,.78,z+dz*.45*f);CX.solids.push([x,z,.35])}
  X.scene.add(G);BRSL={glow};lmkEI(X);window.__brs={curb:+cO.toFixed(2)}}
{const i0=CX.init;CX.init=X=>{i0(X);try{brsBuild(X)}catch(e){console.error('brs',e)}}}
{const b0=CX.building;CX.building=(b,X)=>{if(b.h>12&&near(bCen(b),[1522.5,1937.4],2.5))b.noShop=true;return b0(b,X)}}   // 호텔 건물: 엔진 1층 가게 끄기
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(BRSL&&T.ENV){const n=T.ENV.night?.38:0;if(BRSL.glow.opacity!==n)BRSL.glow.opacity=n}})(CX.tick);
// ---------- 리볼리 거리 맥도날드(184 Rue de Rivoli, 에셸 거리 모퉁이, 2026-12-09 paris8 사용자 선택 시안 paris_rivoli_mcdo ③, 실제 사진 docs/mockups/paris_rivoli_mcdo_ref.jpg):
//   아케이드 1층(18.9m)을 돌 아치 3개로 덮고 아치 안에 짙은 회색 틀 유리 가게(어두운 띠 흰 McDonald's·유리 흰 M·메뉴판),
//   아치 위 금빛 McDonald's 글씨, 기둥에 노란 M 세로 간판, 밤엔 가게 안·글씨가 빛나고 아케이드 바닥에 빛 ----------
const RMC={face:[[950.3,66.2],[967.3,74.5]],cen:[959.2,54.0]};let RMCL=null;
function rmcBuild(X){const THREE=X.THREE,G=new THREE.Group(),L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  const add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o};
  const tex=(w,h,f)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return t};
  const [A,B]=RMC.face;let dx=B[0]-A[0],dz=B[1]-A[1];const len=Math.hypot(dx,dz);dx/=len;dz/=len;const nx=-dz,nz=dx,ry=Math.atan2(nx,nz),at=(t,o)=>[A[0]+(B[0]-A[0])*t+nx*o,A[1]+(B[1]-A[1])*t+nz*o];
  const H=5.6,N=3,TW=1024,TH=Math.round(TW*H/len);
  const fd=(x,w,h,night)=>{x.fillStyle=night?'#000':'#7a7262';x.fillRect(0,0,w,h);const aw=w/N;
    for(let i=0;i<N;i++){const x0=i*aw,cx=x0+aw/2,r=aw*.36,top=h*.42;
      x.fillStyle=night?'#2a2216':'#3a3834';x.beginPath();x.moveTo(cx-r,h);x.lineTo(cx-r,top);x.arc(cx,top,r,Math.PI,0);x.lineTo(cx+r,h);x.fill();   // 아케이드 안쪽 그늘
      const gw=r*1.45,gx=cx-gw/2,by=h*.5;
      x.fillStyle=night?'#000':'#2c2e33';x.fillRect(gx-6,by,gw+12,h-by);x.fillStyle=night?'#000':'#2c2e33';x.fillRect(gx-6,by-26,gw+12,26);
      x.fillStyle=night?'#ffffff':'#c8c8c8';x.font='bold 19px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText("McDonald's",cx,by-12);
      x.fillStyle=night?'#f3d9a0':'#3e4c56';x.fillRect(gx,by+4,gw,h-by-4);
      for(let k=0;k<3;k++){x.fillStyle=night?'#ff8a3a':'#b8963a';x.fillRect(gx+10+k*(gw-20)/3,by+12,(gw-20)/3-6,16)}
      if(i===1){x.fillStyle=night?'#000':'#2c2e33';x.fillRect(cx-2,by+4,4,h-by-4)}
      x.fillStyle=night?'#ffffff':'#b8bcc0';x.font='900 64px Arial,sans-serif';x.fillText('M',cx,by+(h-by)*.55)}
    x.fillStyle=night?'#000':'#6a6252';x.fillRect(0,0,w,6)};
  const fT=tex(TW,TH,(x,w,h)=>fd(x,w,h,false)),fE=tex(TW,TH,(x,w,h)=>fd(x,w,h,true));
  const fM=L(0xffffff,{map:fT,emissive:0xffffff,emissiveMap:fE});CX.tiledMats.push(fM);
  {const [x,z]=at(.5,.1);add(new THREE.PlaneGeometry(len,H),fM,x,H/2,z,ry)}
  // 아치 위 금빛 글씨
  {const gd=(x,w,h,night)=>{x.clearRect(0,0,w,h);x.fillStyle=night?'#ffe08a':'#b8963a';x.font='bold 44px Georgia,serif';x.textAlign='center';x.textBaseline='middle';x.fillText("M c D o n a l d ' s",w/2,h/2+2)};
    const gT=tex(512,64,(x,w,h)=>gd(x,w,h,false)),gE=tex(512,64,(x,w,h)=>gd(x,w,h,true));const gM=L(0xffffff,{map:gT,emissive:0xffffff,emissiveMap:gE,transparent:true});CX.tiledMats.push(gM);
    const [x,z]=at(.5,.12);add(new THREE.PlaneGeometry(6,.75),gM,x,H+.55,z,ry)}
  // 기둥 세로 M 간판(첫째·둘째 아치 사이 기둥)
  {const md=(x,w,h,night)=>{x.fillStyle=night?'#000':'#2c2e33';x.fillRect(0,0,w,h);x.fillStyle=night?'#ffd400':'#e0b800';x.font='900 84px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('M',w/2,h/2+4)};
    const mT=tex(96,128,(x,w,h)=>md(x,w,h,false)),mE=tex(96,128,(x,w,h)=>md(x,w,h,true)),mM=L(0xffffff,{map:mT,emissive:0xffffff,emissiveMap:mE});CX.tiledMats.push(mM);
    const g=L(0x2c2e33),[x,z]=at(1/N,.55);add(new THREE.BoxGeometry(.75,1.0,.14),[g,g,g,g,mM,mM],x,4.3,z,ry+Math.PI/2);const [bx,bz]=at(1/N,.2);add(new THREE.BoxGeometry(.05,.05,.4),L(0x1c1d20),bx,4.3,bz,ry)}
  // 밤 아케이드 바닥 빛
  const glow=new THREE.MeshBasicMaterial({color:0xffd98a,transparent:true,opacity:0,depthWrite:false});{const [x,z]=at(.5,1.6);const o=add(new THREE.PlaneGeometry(len-1,3),glow,x,.04,z);o.rotation.order='YXZ';o.rotation.set(-Math.PI/2,ry,0)}
  X.scene.add(G);RMCL={glow};lmkEI(X)}
{const i0=CX.init;CX.init=X=>{i0(X);try{rmcBuild(X)}catch(e){console.error('rmc',e)}}}
{const b0=CX.building;CX.building=(b,X)=>{if(b.h>12&&near(bCen(b),RMC.cen,2.5))b.noShop=true;return b0(b,X)}}   // 맥도날드 건물: 엔진 1층 가게 끄기
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(RMCL&&T.ENV){const n=T.ENV.night?.3:0;if(RMCL.glow.opacity!==n)RMCL.glow.opacity=n}})(CX.tick);
function qkKiosk(b,X){if(!QKK||b.h>12||!near(bCen(b),QK.cen,2.5))return false;const THREE=X.THREE,G=new THREE.Group(),P=b.pts,{band,glass,awn,L}=QKK,H=4.3;
  const inP=(x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],q=P[j];if((a[1]>z)!=(q[1]>z)&&x<(q[0]-a[0])*(z-a[1])/(q[1]-a[1])+a[0])c=!c}return c};
  const sh=new THREE.Shape(P.map(p=>new THREE.Vector2(p[0],-p[1])));G.add(new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:H,bevelEnabled:false}).rotateX(-Math.PI/2),L(0x3a3236)));
  const roof=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.25,bevelEnabled:false}).rotateX(-Math.PI/2),awn);roof.position.y=H;G.add(roof);
  for(let i=0;i<P.length;i++){const A=P[i],B=P[(i+1)%P.length];let dx=B[0]-A[0],dz=B[1]-A[1];const len=Math.hypot(dx,dz);if(len<2.5)continue;dx/=len;dz/=len;let nx=-dz,nz=dx;const mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2;if(inP(mx+nx*.3,mz+nz*.3)){nx=-nx;nz=-nz}
    const ry=Math.atan2(nx,nz),pl=(w,h,m,y,o)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),m);q.position.set(mx+nx*o,y,mz+nz*o);q.rotation.y=ry;G.add(q)};
    pl(len-.5,2.8,glass,1.5,.03);pl(len,.95,band(len),3.75,.03)}
  X.CUR.add(G);window.__qkK=1;return true}
{const b0=CX.building;CX.building=(b,X)=>qkKiosk(b,X)||b0(b,X)}
// ---------- 2026-12-08 paris7 사용자 선택: 시청(시안 paris_hdv ④), 알렉상드르 3세 다리+프티 팔레(paris_alex ③), 브리오슈 도레(paris_bri ②) ----------
// 공용: 건물 윤곽 그대로 벽을 세우고(무늬 한 장을 가로로 되풀이), 평지붕을 덮는다. 낮 .12 ~ 밤 1 빛(CX.tiledMats)
const LMK={hdv:{c:[2345.7,837.4],U:[.940,.342],hu:44.6,hv:71.85},pp:{c:[-405.9,-222.7],U:[.997,.078],hu:44.8,hv:64.8},
  bri:{a:[1488.5,1881.6],b:[1491.6,1891.4]},bridge:{p:[-509,37],d:[.0787,-.9969]}};
const lmkTex=(X,w,h,f)=>{const [c,x]=X.cnv(w,h);f(x,w,h);const t=new X.THREE.CanvasTexture(c);t.anisotropy=X.aniso;t.wrapS=X.THREE.RepeatWrapping;return t};
function lmkWalls(b,X,G,mat,tile,roofMat){const THREE=X.THREE,P=b.pts,h=b.h,pos=[],uv=[];let u0=0;
  for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],L=Math.hypot(c[0]-a[0],c[1]-a[1]);if(L<.05)continue;const u1=u0+L/tile;
    pos.push(a[0],0,a[1],c[0],0,c[1],c[0],h,c[1],a[0],0,a[1],c[0],h,c[1],a[0],h,a[1]);uv.push(u0,0,u1,0,u1,1,u0,0,u1,1,u0,1);u0=u1}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.computeVertexNormals();
  G.add(new THREE.Mesh(g,mat));const sh=new THREE.Shape(P.map(p=>new THREE.Vector2(p[0],-p[1])));const r=new THREE.Mesh(new THREE.ShapeGeometry(sh).rotateX(-Math.PI/2),roofMat);r.position.y=h;G.add(r)}
const lmkAt=(L,u,v)=>[L.c[0]+L.U[0]*u-L.U[1]*v,L.c[1]+L.U[1]*u+L.U[0]*v];   // 직사각형 틀 좌표(u: 깊이, v: 정면 따라)
function lmkPrism(THREE,len,w,ht){const s=new THREE.Shape([new THREE.Vector2(-w/2,0),new THREE.Vector2(w/2,0),new THREE.Vector2(0,ht)]);return new THREE.ExtrudeGeometry(s,{depth:len,bevelEnabled:false}).translate(0,0,-len/2)}
let LMKM=null;
function lmkMats(X){if(LMKM)return LMKM;const THREE=X.THREE,L=(c,o)=>new THREE.MeshLambertMaterial(Object.assign({color:c},o||{}));
  // 시청 벽: 3층 반원 아치 창 + 벽감 + 띠, 밤엔 돌이 금빛으로 비침(emissive)
  const hw=(x,w,h,night)=>{x.fillStyle=night?'#6a5022':'#efe4cc';x.fillRect(0,0,w,h);if(night){const g=x.createLinearGradient(0,h,0,0);g.addColorStop(0,'#d9a650');g.addColorStop(1,'#5a4320');x.fillStyle=g;x.fillRect(0,0,w,h)}
    for(let r=0;r<3;r++){const y=h-(r+1)*h/3.4;x.fillStyle=night?'#a07a36':'#cbbd9c';x.fillRect(0,y+h/3.4-6,w,6);
      for(let i=0;i<4;i++){const cx=16+i*64;x.fillStyle=night?'#ffd98a':'#56627a';x.beginPath();x.moveTo(cx,y+90);x.lineTo(cx,y+30);x.arc(cx+11,y+30,11,Math.PI,0);x.lineTo(cx+22,y+90);x.fill();
        if(r<2){x.fillStyle=night?'#8a6a30':'#d5c7a8';x.beginPath();x.moveTo(cx+38,y+80);x.lineTo(cx+38,y+44);x.arc(cx+44,y+44,6,Math.PI,0);x.lineTo(cx+50,y+80);x.fill()}}}
    x.fillStyle=night?'#000':'#b9a988';x.fillRect(0,0,w,10)};
  const hT=lmkTex(X,256,420,(x,w,h)=>hw(x,w,h,0)),hE=lmkTex(X,256,420,(x,w,h)=>hw(x,w,h,1));
  const hdvWall=L(0x6e675a,{map:hT,emissive:0xffffff,emissiveMap:hE,side:THREE.DoubleSide});
  // 프티 팔레 벽: 크림 돌 + 큰 아치 창 한 줄 + 위 띠
  const pw=(x,w,h,night)=>{x.fillStyle=night?'#3a3226':'#f1e8d2';x.fillRect(0,0,w,h);x.fillStyle=night?'#4a3e2a':'#d9ccb0';x.fillRect(0,0,w,40);x.fillRect(0,h-30,w,30);
    x.fillStyle=night?'#ffd98a':'#6a7486';x.beginPath();x.moveTo(30,h-60);x.lineTo(30,150);x.arc(64,150,34,Math.PI,0);x.lineTo(98,h-60);x.fill();x.fillStyle=night?'#4a3e2a':'#e6dcc4';x.fillRect(110,60,16,h-90)};
  const pT=lmkTex(X,128,400,(x,w,h)=>pw(x,w,h,0)),pE=lmkTex(X,128,400,(x,w,h)=>pw(x,w,h,1));
  const ppWall=L(0x726b5e,{map:pT,emissive:0xffffff,emissiveMap:pE,side:THREE.DoubleSide});
  const slate=L(0x323a4c),flat=L(0x5a5f68),stone=L(0x746c5c),gold=L(0xd6a92a,{emissive:0xffb020}),iron=L(0x1c1d20),glow=L(0xfff4d6,{emissive:0xffffff}),dome=L(0x3c4650);
  CX.tiledMats.push(hdvWall,ppWall,gold,glow);
  return LMKM={hdvWall,ppWall,slate,flat,stone,gold,iron,glow,dome,L}}
function lmkBuilding(b,X){if(b.h<15)return false;const cen=bCen(b),isH=near(cen,[2341.1,849],3),isP=near(cen,[-403,-223],3);if(!isH&&!isP)return false;
  const THREE=X.THREE,M=lmkMats(X),G=new THREE.Group(),add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o};
  if(isH){const L=LMK.hdv,h=b.h,ry=Math.atan2(L.U[0],L.U[1]);lmkWalls(b,X,G,M.hdvWall,16,M.flat);
    // 둘레 슬레이트 지붕(삼각 기둥 4면)
    for(const [u,v,len,rot] of [[-L.hu+6,0,L.hv*2,0],[L.hu-6,0,L.hv*2,0],[0,-L.hv+6,L.hu*2,1],[0,L.hv-6,L.hu*2,1]]){const [x,z]=lmkAt(L,u,v);add(lmkPrism(THREE,len,12,7),M.slate,x,h,z,rot?ry:ry+Math.PI/2)}
    // 정자 지붕(모퉁이 4 + 시계탑 양옆 2): 네모뿔
    for(const [u,v] of [[-L.hu+8,-L.hv+8],[-L.hu+8,L.hv-8],[L.hu-8,-L.hv+8],[L.hu-8,L.hv-8],[-L.hu+8,-22],[-L.hu+8,22]]){const [x,z]=lmkAt(L,u,v);add(new THREE.BoxGeometry(16,4,16),M.hdvWall,x,h+2,z,ry);add(new THREE.ConeGeometry(11.3,13,4),M.slate,x,h+4+6.5,z,ry+Math.PI/4)}
    // 가운데 시계탑 + 종탑 + 첨탑, 시계 판(정면), 국기 3개
    const [tx,tz]=lmkAt(L,-L.hu+7,0),nx=-L.U[0],nz=-L.U[1];add(new THREE.BoxGeometry(14,12,14),M.hdvWall,tx,h+6,tz,ry);add(new THREE.ConeGeometry(9.9,10,4),M.slate,tx,h+12+5,tz,ry+Math.PI/4);
    add(new THREE.BoxGeometry(3.4,5,3.4),M.stone,tx,h+22+2.5,tz,ry);add(new THREE.ConeGeometry(2.6,7,4),M.slate,tx,h+27+3.5,tz,ry+Math.PI/4);add(new THREE.SphereGeometry(.45,8,6),M.gold,tx,h+31,tz);
    const cT=lmkTex(X,128,128,(x,w,hh)=>{x.fillStyle='#fff6d8';x.beginPath();x.arc(64,64,60,0,7);x.fill();x.strokeStyle='#222';x.lineWidth=6;x.stroke();x.fillStyle='#222';for(let i=0;i<12;i++){const a=i/12*Math.PI*2;x.fillRect(64+Math.sin(a)*48-3,64-Math.cos(a)*48-3,6,6)}});
    const cM=L0(THREE,{map:cT,emissive:0xffffff,emissiveMap:cT,transparent:true});CX.tiledMats.push(cM);add(new THREE.CircleGeometry(3.2,24),cM,tx+nx*7.05,h+7,tz+nz*7.05,ry+Math.PI);clockHands(THREE,G,tx+nx*7.05,h+7,tz+nz*7.05,ry+Math.PI,3.2);
    const fT=lmkTex(X,96,64,(x)=>{x.fillStyle='#1f3fa0';x.fillRect(0,0,32,64);x.fillStyle='#fff';x.fillRect(32,0,32,64);x.fillStyle='#e0262e';x.fillRect(64,0,32,64)});const fM=L0(THREE,{map:fT,side:THREE.DoubleSide});
    for(const k of [-4,0,4]){const q=lmkAt(L,-L.hu-1.2,k);add(new THREE.CylinderGeometry(.08,.08,6,6),M.iron,q[0],h-3+3,q[1]);add(new THREE.PlaneGeometry(2.4,1.6),fM,q[0]-L.U[1]*1.25,h+2.1,q[1]+L.U[0]*1.25,ry)}
    // 정문(가운데 아래 아치)
    const [ex,ez]=lmkAt(L,-L.hu-.08,0);add(new THREE.PlaneGeometry(6,8),M.iron,ex,4,ez,ry+Math.PI)}
  else{const L=LMK.pp,h=b.h,ry=Math.atan2(L.U[0],L.U[1]),P=b.pts;lmkWalls(b,X,G,M.ppWall,8,M.flat);
    // 서쪽 면까지 거리(틀 v 위치에서 -U 방향으로 윤곽과 만나는 곳)
    const faceAt=v=>{const [ox,oz]=lmkAt(L,0,v),dx=-L.U[0],dz=-L.U[1];let best=null;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],ex=c[0]-a[0],ez=c[1]-a[1],den=dx*ez-dz*ex;if(Math.abs(den)<1e-6)continue;
      const t=((a[0]-ox)*ez-(a[1]-oz)*ex)/den,s=((a[0]-ox)*dz-(a[1]-oz)*dx)/den;if(t>0&&s>=0&&s<=1&&(best==null||t>best))best=t}return best};
    // 기둥 줄(정문 양옆)
    const colG=new THREE.CylinderGeometry(.5,.55,12,10);
    for(let v=-56;v<=56;v+=4.6){if(Math.abs(v)<10)continue;const t=faceAt(v);if(t==null)continue;const [x,z]=lmkAt(L,-t-1.3,v);add(colG,M.stone,x,6.6,z);add(new THREE.BoxGeometry(1.4,.6,1.4),M.stone,x,.3,z,ry)}
    // 정문: 앞으로 나온 문간 + 금빛 아치 문 + 돔
    const t0=faceAt(0)||L.hu,[gx,gz]=lmkAt(L,-t0-1.6,0);add(new THREE.BoxGeometry(20,h+1.5,3.2),M.stone,gx,(h+1.5)/2,gz,ry);
    const gT=lmkTex(X,128,192,(x,w,hh)=>{x.fillStyle='#2a2220';x.fillRect(0,0,w,hh);x.fillStyle='#d6a92a';x.beginPath();x.moveTo(10,hh);x.lineTo(10,64);x.arc(64,64,54,Math.PI,0);x.lineTo(118,hh);x.fill();
      x.fillStyle='#2a2220';for(let i=0;i<9;i++)x.fillRect(16+i*12,70,4,hh-70);for(let i=0;i<5;i++)x.fillRect(10,90+i*20,108,3)});
    const gM=L0(THREE,{color:0x707070,map:gT,emissive:0xffffff,emissiveMap:gT});CX.tiledMats.push(gM);add(new THREE.PlaneGeometry(9,13.5),gM,gx-L.U[0]*1.62,6.75,gz-L.U[1]*1.62,ry+Math.PI);
    const [dx2,dz2]=lmkAt(L,-t0+8,0);add(new THREE.CylinderGeometry(9.5,9.5,4,24),M.stone,dx2,h+2,dz2);add(new THREE.SphereGeometry(9.5,24,12,0,Math.PI*2,0,Math.PI/2),M.dome,dx2,h+4,dz2);
    add(new THREE.CylinderGeometry(1.2,1.2,3,10),M.stone,dx2,h+14.5,dz2);add(new THREE.SphereGeometry(.8,8,6),M.gold,dx2,h+16.6,dz2)}
  lmkEI(X);X.CUR.add(G);return true}
const lmkEI=X=>{let k=null;try{k=X.ENV&&X.ENV.last}catch(e){}const e=k?.12+k.win*.88:.12;for(const m of CX.tiledMats)if(m.__lmk!==e&&m.emissive){m.emissiveIntensity=e}};   // 새로 만든 빛 재질도 지금 시각 밝기로(엔진은 시각이 바뀔 때만 맞춤)
const L0=(THREE,o)=>new THREE.MeshLambertMaterial(Object.assign({color:0xffffff},o));
{const b0=CX.building;CX.building=(b,X)=>lmkBuilding(b,X)||b0(b,X)}
// 시청 앞 광장(분수 2·쌍등 가로등), 알렉상드르 3세 다리(금빛 말 기둥 4·가로등·난간), 브리오슈 도레(맥도날드 옆 빈 벽)
function lmkInit(X){const THREE=X.THREE,M=lmkMats(X),G=new THREE.Group(),add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o};
  const rd=(x,z)=>{try{return X.roadD(x,z)}catch(e){return -99}},free=(x,z,r)=>rd(x,z)<-r&&!X.inBuilding(x,z,r);const info={};
  const lamp2=(x,z,hgt)=>{add(new THREE.CylinderGeometry(.09,.13,hgt,8),M.iron,x,hgt/2,z);add(new THREE.BoxGeometry(1.6,.08,.08),M.iron,x,hgt-.2,z);for(const s of [-.8,.8])add(new THREE.SphereGeometry(.28,10,8),M.glow,x+s,hgt,z);CX.solids.push([x,z,.3])};
  // 시청 광장
  {const L=LMK.hdv;let nf=0,nl=0;for(const v of [-34,34]){const [x,z]=lmkAt(L,-L.hu-34,v);if(!free(x,z,6))continue;nf++;
      add(new THREE.CylinderGeometry(5.5,5.8,.7,24),M.stone,x,.35,z);add(new THREE.CylinderGeometry(5,5,.05,24),L0(THREE,{color:0x7fb0d0}),x,.68,z);add(new THREE.CylinderGeometry(.5,.8,2.4,10),M.stone,x,1.6,z);add(new THREE.CylinderGeometry(1.4,.3,.4,12),M.stone,x,2.9,z);
      add(new THREE.ConeGeometry(.5,1.6,8,1,true),L0(THREE,{color:0xdff0fa,transparent:true,opacity:.7}),x,3.8,z);CX.solids.push([x,z,5.6])}
    for(let v=-60;v<=60;v+=20){const [x,z]=lmkAt(L,-L.hu-14,v);if(!free(x,z,1))continue;lamp2(x,z,4.6);nl++}info.hdv=[nf,nl]}
  // 다리: 물 위 구간 찾기
  {const B=LMK.bridge,Q=t=>[B.p[0]+B.d[0]*t,B.p[1]+B.d[1]*t],nx=-B.d[1],nz=B.d[0];let t0=null,t1=null;for(let t=-80;t<=160;t+=1){const [x,z]=Q(t);if(X.inWater(x,z)){if(t0==null)t0=t;t1=t}}
    if(t0!=null){const tm=(t0+t1)/2,[mx,mz]=Q(tm);let hw=6;for(let w=4;w<40;w+=.5){if(rd(mx+nx*w,mz+nz*w)<0&&rd(mx-nx*w,mz-nz*w)<0){hw=w;break}}
      const ry=Math.atan2(B.d[0],B.d[1]);
      const horse=(x,y,z,r)=>{const g=new THREE.Group();const p=(geo,px,py,pz,rx,rz)=>{const o=new THREE.Mesh(geo,M.gold);o.position.set(px,py,pz);o.rotation.set(rx||0,0,rz||0);g.add(o)};
        p(new THREE.BoxGeometry(.9,.9,2.2),0,0,0);p(new THREE.BoxGeometry(.5,1.1,.5),0,.8,.9,-.5);p(new THREE.BoxGeometry(.4,.45,.8),0,1.35,1.3);for(const s of [-1,1]){p(new THREE.BoxGeometry(.18,1.2,.18),s*.3,-.9,.75);p(new THREE.BoxGeometry(.18,1.2,.18),s*.3,-.9,-.75);
        p(new THREE.BoxGeometry(2.4,.08,1.1),s*1.4,.9,-.1,0,s*.55)}p(new THREE.BoxGeometry(.4,1.6,.4),0,1.4,-.3);g.position.set(x,y,z);g.rotation.y=r;G.add(g)};
      for(const [t,sg] of [[t0-5,1],[t1+5,-1]])for(const s of [-1,1]){const [cx,cz]=Q(t),x=cx+nx*s*(hw+3.5),z=cz+nz*s*(hw+3.5);
        add(new THREE.BoxGeometry(5.5,7,5.5),M.stone,x,3.5,z,ry);add(new THREE.BoxGeometry(3,10,3),M.stone,x,12,z,ry);add(new THREE.BoxGeometry(4,1,4),M.stone,x,17.5,z,ry);horse(x,19.6,z,ry+(sg>0?Math.PI:0));CX.solids.push([x,z,3.4])}
      for(let t=t0+3;t<=t1-3;t+=13)for(const s of [-1,1]){const [cx,cz]=Q(t),x=cx+nx*s*(hw-.4),z=cz+nz*s*(hw-.4);add(new THREE.CylinderGeometry(.1,.16,5,8),M.iron,x,2.5,z);add(new THREE.BoxGeometry(.06,.06,1.4),M.iron,x,4.5,z,ry);
        for(const k of [-.7,0,.7])add(new THREE.SphereGeometry(.26,10,8),M.glow,x+B.d[0]*k,k?4.6:5.2,z+B.d[1]*k);CX.solids.push([x,z,.3])}
      for(const s of [-1,1]){const [ax,az]=Q(t0-3),[bx,bz]=Q(t1+3),len=t1-t0+6;add(new THREE.BoxGeometry(.12,.12,len),M.iron,(ax+bx)/2+nx*s*(hw-.1),1.05,(az+bz)/2+nz*s*(hw-.1),ry);add(new THREE.BoxGeometry(.05,.9,len),L0(THREE,{color:0x1c1d20,transparent:true,opacity:.6}),(ax+bx)/2+nx*s*(hw-.1),.55,(az+bz)/2+nz*s*(hw-.1),ry)}
      info.bridge=[t0,t1,hw]}}
  // 브리오슈 도레: 크림 간판판(빨간 글씨) + 빨강·흰 줄무늬 차양 + 빵 진열창
  {const {a:A,b:Bp}=LMK.bri;let dx=Bp[0]-A[0],dz=Bp[1]-A[1];const len=Math.hypot(dx,dz);dx/=len;dz/=len;const nx=-dz,nz=dx,ry=Math.atan2(nx,nz),mx=(A[0]+Bp[0])/2,mz=(A[1]+Bp[1])/2,at=(o,y,w,h,m)=>add(new THREE.PlaneGeometry(w,h),m,mx+nx*o,y,mz+nz*o,ry);
    const sT=lmkTex(X,512,48,(x,w,h)=>{x.fillStyle='#f5ecd6';x.fillRect(0,0,w,h);x.strokeStyle='#9c1b24';x.lineWidth=4;x.strokeRect(2,2,w-4,h-4);x.fillStyle='#9c1b24';x.font='bold 34px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('BRIOCHE DORÉE',w/2,26)});
    const sM=L0(THREE,{color:0xc8c8c8,map:sT,emissive:0xffffff,emissiveMap:sT});const wT=lmkTex(X,256,64,(x,w,h)=>{x.fillStyle='#cfe3ee';x.fillRect(0,0,w,h);x.fillStyle='#7a5030';x.fillRect(0,40,w,24);x.fillStyle='#d79a3c';for(let i=0;i<14;i++){x.beginPath();x.ellipse(10+i*18,38,7,4,0,0,7);x.fill()}x.fillStyle='#333';x.fillRect(126,0,4,h)});
    const wE=lmkTex(X,256,64,(x,w,h)=>{x.fillStyle='#ffe2a8';x.fillRect(0,0,w,h);x.fillStyle='#000';x.fillRect(126,0,4,h)});const wM=L0(THREE,{color:0x707070,map:wT,emissive:0xffffff,emissiveMap:wE});
    const aT=lmkTex(X,256,16,(x,w,h)=>{for(let i=0;i<16;i++){x.fillStyle=i%2?'#ffffff':'#c8202a';x.fillRect(i*16,0,16,h)}});const aM=L0(THREE,{map:aT,side:THREE.DoubleSide});CX.tiledMats.push(sM,wM);
    at(.1,1.55,len-.8,2.6,wM);add(new THREE.BoxGeometry(len-.4,.95,.15),[sM,sM,sM,sM,sM,sM].map((m,i)=>i==4?sM:L0(THREE,{color:0xf5ecd6})),mx+nx*.12,4.0,mz+nz*.12,ry);
    const aw=add(new THREE.PlaneGeometry(len-.2,1.3),aM,mx+nx*.68,3.2,mz+nz*.68,ry);aw.rotation.order='YXZ';aw.rotation.x=-1.05;info.bri=1}
  lmkEI(X);X.scene.add(G);window.__lmk=info}
{const i0=CX.init;CX.init=X=>{i0(X);try{lmkInit(X)}catch(e){console.error('lmk',e)}}}
// ---------- 생라자르역 정면(2026-12-09 사용자 선택, 시안 paris_stlazare_front2 ④): 호텔(테르미뉘스) 뒤 역 앞 건물을 역 정면으로.
//   돌 벽(1층 큰 아치 입구·위 2층 창·띠), 로마 마당 쪽 시계 정자, 1층 앞 쇠·유리 차양, 호텔↔역 지붕 덮인 구름다리,
//   아르망 조각(아브르 마당 시계 더미·로마 마당 가방 더미, 약 5m), 밤엔 호텔 지붕 조명등이 정면을 비춤(벽 금빛) ----------
// 시계 바늘(시청·생라자르): 게임 시각(파리 현지 시각, ?hour= 이면 그 시각)에 맞춰 돈다. 판은 바늘 없이 그리고 바늘은 따로 만든 막대
const CLK=[];
function clockHands(THREE,G,x,y,z,ry,R){const g=new THREE.Group();g.position.set(x,y,z);g.rotation.y=ry;const m=new THREE.MeshBasicMaterial({color:0x1a1612});
  const hand=(len,w,dz)=>{const b=new THREE.BoxGeometry(w,len,.06);b.translate(0,len/2-len*.12,dz);const o=new THREE.Mesh(b,m);g.add(o);return o};
  const H=hand(R*.55,R*.09,.06),Mn=hand(R*.82,R*.06,.1);const cap=new THREE.Mesh(new THREE.CylinderGeometry(R*.07,R*.07,.1,10),m);cap.rotation.x=Math.PI/2;cap.position.z=.13;g.add(cap);
  G.add(g);CLK.push({H,M:Mn,p:[x,y,z,ry]});clkSet(-1)}
let clkT=0;
function clkSet(fh){let h=fh;if(h==null||h<0){try{const p=new Intl.DateTimeFormat('en-US',{timeZone:'Europe/Paris',hour12:false,hour:'2-digit',minute:'2-digit'}).formatToParts(new Date());h=(+p.find(q=>q.type==='hour').value%24)+(+p.find(q=>q.type==='minute').value)/60}catch(e){h=12}}
  for(const c of CLK){c.H.rotation.z=-(h%12)/12*Math.PI*2;c.M.rotation.z=-(h%1)*Math.PI*2}}
CX.tick=(prev=>(dt,T)=>{prev&&prev(dt,T);if(!CLK.length)return;clkT-=dt;if(clkT>0)return;clkT=1;const f=T.ENV&&T.ENV.fixedHour;clkSet(f==null?-1:f)})(CX.tick);
const SLF={cen:[352,-1357],hotel:-80,clockV:78};
function slFaceAt(P,v){const [ox,oz]=hallW(0,v),[ax,az]=hallW(-1,v),dx=ax-ox,dz=az-oz;let best=null;
  for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],ex=c[0]-a[0],ez=c[1]-a[1],den=dx*ez-dz*ex;if(Math.abs(den)<1e-6)continue;
    const t=((a[0]-ox)*ez-(a[1]-oz)*ex)/den,s=((a[0]-ox)*dz-(a[1]-oz)*dx)/den;if(t>0&&s>=0&&s<=1&&(best==null||t>best))best=t}return best}
let SLM=null;
function slMats(X){if(SLM)return SLM;const THREE=X.THREE;
  const sw=(x,w,h,night)=>{x.fillStyle=night?'#5a4422':'#e3d5b4';x.fillRect(0,0,w,h);if(night){const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#c99a48');g.addColorStop(1,'#6a5226');x.fillStyle=g;x.fillRect(0,0,w,h)}
    x.fillStyle=night?'#2a2010':'#b9ab88';x.fillRect(0,0,w,12);x.fillRect(0,h*.62,w,8);
    for(let r=0;r<2;r++)for(let i=0;i<2;i++){x.fillStyle=night?'#ffd98a':'#56627a';x.fillRect(22+i*64,30+r*80,22,50);x.fillStyle=night?'#a07a36':'#cfc1a0';x.fillRect(18+i*64,82+r*80,30,5)}
    x.fillStyle=night?'#ffcf70':'#3c4250';x.beginPath();x.moveTo(14,h);x.lineTo(14,h*.78);x.arc(64,h*.78,50,Math.PI,0);x.lineTo(114,h);x.fill();x.fillStyle=night?'#6a5226':'#2a2d33';for(const q of [46,82])x.fillRect(q,h*.74,3,h*.26)};
  const T=lmkTex(X,128,420,(x,w,h)=>sw(x,w,h,0)),E=lmkTex(X,128,420,(x,w,h)=>sw(x,w,h,1));
  const wall=new THREE.MeshLambertMaterial({color:0x8c8474,map:T,emissive:0xffffff,emissiveMap:E,side:THREE.DoubleSide});CX.tiledMats.push(wall);
  return SLM={wall}}
function slBuilding(b,X){if(b.h<20||!near(bCen(b),SLF.cen,3))return false;const THREE=X.THREE,M=lmkMats(X),W2=slMats(X).wall,G=new THREE.Group(),P=b.pts,h=b.h,
    add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o},ry=Math.atan2(-HALL.s,-HALL.c);   // ry: 바깥(남쪽, -u)을 보는 방향
  lmkWalls(b,X,G,W2,9,M.flat);
  // 1층 앞 차양(정면 따라 6m마다 이음)
  const glassM=new THREE.MeshLambertMaterial({color:0x7f95a8,transparent:true,opacity:.75,side:THREE.DoubleSide});
  for(let v=-104;v<=104;v+=6){const t=slFaceAt(P,v);if(t==null||t<55)continue;const [x,z]=hallW(-t-1.6,v);const c=add(new THREE.BoxGeometry(6.1,.12,3.2),glassM,x,5.6,z,ry);c.rotation.order='YXZ';c.rotation.x=-.12;
    const [px,pz]=hallW(-t-3,v);add(new THREE.BoxGeometry(.12,5.5,.12),M.iron,px,2.75,pz);CX.solids.push([px,pz,.25]);add(new THREE.SphereGeometry(.2,8,6),M.glow,px,5.2,pz)}
  // 시계 정자(로마 마당 쪽)
  {const v=SLF.clockV,t=slFaceAt(P,v)||66,[x,z]=hallW(-t-1.2,v);add(new THREE.BoxGeometry(22,h+9,2.6),W2,x,(h+9)/2,z,ry);
    const [rx,rz]=hallW(-t+4,v);add(new THREE.CylinderGeometry(7,12,6,4,1),M.slate,rx,h+12,rz,ry+Math.PI/4);
    const cT=lmkTex(X,128,128,(x2)=>{x2.fillStyle='#fff6d8';x2.beginPath();x2.arc(64,64,60,0,7);x2.fill();x2.strokeStyle='#2a2420';x2.lineWidth=8;x2.stroke();x2.fillStyle='#222';for(let i=0;i<12;i++){const a=i/12*Math.PI*2;x2.fillRect(64+Math.sin(a)*48-3,64-Math.cos(a)*48-3,6,6)}});
    const cM=new THREE.MeshLambertMaterial({color:0xb0b0b0,map:cT,emissive:0xffffff,emissiveMap:cT,transparent:true});CX.tiledMats.push(cM);
    const [cx,cz]=hallW(-t-2.55,v);add(new THREE.CircleGeometry(3.6,32),cM,cx,h+3.5,cz,ry);add(new THREE.TorusGeometry(3.7,.25,6,32),M.iron,cx,h+3.5,cz,ry);clockHands(THREE,G,cx,h+3.5,cz,ry,3.6)}
  lmkEI(X);X.CUR.add(G);return true}
{const b0=CX.building;CX.building=(b,X)=>slBuilding(b,X)||b0(b,X)}
function slInit(X){const THREE=X.THREE,M=lmkMats(X),G=new THREE.Group(),add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=ry||0;G.add(o);return o},ry=Math.atan2(-HALL.s,-HALL.c);
  const rd=(x,z)=>{try{return X.roadD(x,z)}catch(e){return -99}},free=(x,z,r)=>rd(x,z)<-r&&!X.inBuilding(x,z,r),info={};
  // 구름다리: 호텔 북쪽 면(u≈-80) → 역 정면(u≈-66), 6~9.5m 높이
  {const [x,z]=hallW(-73,0);add(new THREE.BoxGeometry(4.2,3.2,16),new THREE.MeshLambertMaterial({color:0x4a5462}),x,7.6,z,ry);add(new THREE.BoxGeometry(4.6,.3,16.4),M.slate,x,9.35,z,ry);
    const wT=lmkTex(X,256,32,(c)=>{c.fillStyle='#3a4250';c.fillRect(0,0,256,32);for(let i=0;i<10;i++){c.fillStyle='#a9c0d0';c.fillRect(6+i*25,6,16,20)}});const wE=lmkTex(X,256,32,(c)=>{c.fillStyle='#000';c.fillRect(0,0,256,32);for(let i=0;i<10;i++){c.fillStyle='#ffd98a';c.fillRect(6+i*25,6,16,20)}});
    const wM=new THREE.MeshLambertMaterial({color:0x909090,map:wT,emissive:0xffffff,emissiveMap:wE,side:THREE.DoubleSide});CX.tiledMats.push(wM);
    for(const s of [-1,1]){const [px,pz]=hallW(-73,s*2.12);add(new THREE.PlaneGeometry(15.6,2.2),wM,px,7.7,pz,ry+Math.PI/2)}}
  // 아르망 조각: 시계 더미(아브르 마당, 동쪽 -v), 가방 더미(로마 마당, 서쪽 +v)
  const spot=(u0,v0)=>{for(let r=0;r<20;r+=2)for(let a=0;a<8;a++){const u=u0+Math.cos(a)*r,v=v0+Math.sin(a)*r,[x,z]=hallW(u,v);if(free(x,z,2.5))return [x,z]}return null};
  const ck=spot(-92,-68);if(ck){const [x,z]=ck,face=new THREE.MeshLambertMaterial({color:0xd8d2c2}),rim=M.iron;
    for(let i=0;i<14;i++){const y=.6+i*.33,r=.55+((i*37)%5)*.08,a=i*1.7,o=new THREE.Group();o.position.set(x+Math.cos(a)*.35,y,z+Math.sin(a)*.35);o.rotation.set(.2*Math.sin(i),a,.25*Math.cos(i*1.3));
      const d=new THREE.Mesh(new THREE.CylinderGeometry(r,r,.22,16),face);d.rotation.x=Math.PI/2;o.add(d);const t=new THREE.Mesh(new THREE.TorusGeometry(r,.05,4,16),rim);o.add(t);G.add(o)}
    add(new THREE.CylinderGeometry(1.2,1.3,.5,12),M.stone,x,.25,z);CX.solids.push([x,z,1.3]);info.clocks=1}
  const sc=spot(-92,68);if(sc){const [x,z]=sc,cols=[0x7a4a2a,0x3a4a6a,0x8a2a2a,0x5a5a3a,0x2a2a2a];
    for(let i=0;i<13;i++){const y=.7+i*.34,m=new THREE.MeshLambertMaterial({color:cols[i%5]});const o=add(new THREE.BoxGeometry(1.4-((i*13)%4)*.1,.3,.85),m,x+Math.sin(i*2.3)*.2,y,z+Math.cos(i*1.7)*.2,i*.9)}
    add(new THREE.CylinderGeometry(1.1,1.2,.5,12),M.stone,x,.25,z);CX.solids.push([x,z,1.2]);info.bags=1}
  // 호텔 지붕 조명등(역 정면 쪽 끝, 밤에 빛남)
  for(let v=-40;v<=40;v+=10){const [x,z]=hallW(-81.5,v);add(new THREE.BoxGeometry(.6,.5,.6),M.iron,x,23.9,z);add(new THREE.SphereGeometry(.28,8,6),M.glow,x,24.3,z)}
  lmkEI(X);X.scene.add(G);window.__sl=info}
{const i0=CX.init;CX.init=X=>{i0(X);try{slInit(X)}catch(e){console.error('sl',e)}}}
return CX})();
