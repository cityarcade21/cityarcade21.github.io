/* 비크(아이슬란드) 전용 코드. 엔진 index.html이 city.js·map.js·terrain.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   화면 시안: docs/mockups/vik_look.html (2026-12-03 승인. 사용자가 장치 5가지 "전부 다" 고름)
   - 땅: terrain.js(Copernicus 높이)로 언덕·절벽 그물. 길과 건물 둘레는 평평(길은 엔진 그대로 높이 0). 엔진 보도 바닥은 숨긴다
   - 바다(어두운 물 + 밀려오는 흰 파도 띠), 검은 모래, 바다 위 기둥 바위(OSM islet. 가장 큰 것이 레이니스드랑아르)
   - 집: 박공지붕 작은 집(벽·지붕 색은 아이슬란드식), 언덕 위 빨간 지붕 흰 교회 2곳(비크 교회, 레이니르 교회)
   - 하늘: 실제 해 높이로 하늘 시각을 맞춘다(12월엔 낮에도 해가 지평선 위 3도 남짓이라 하루 종일 분홍빛). 북쪽 지평선에 산과 빙하(미르달스요쿨)
   - 오로라: NOAA SWPC 실시간 Kp 지수. 어둡고 맑을 때만 보인다. 날씨 칸에 해 지는 시각·바람·오로라 지수
   - 길가 노란 반사봉, 들판의 양 떼 + 가끔 길을 건너는 양 떼, 센 바람(실시간 풍속)에 차가 옆으로 밀림 + 주의 칸
   시험용 주소: ?kp=5 (오로라 지수 고정), ?wind=76,270,100 (엔진: 바람 km/h, 불어오는 방위, 돌풍 km/h), ?sheep=1 (양 떼 바로 나옴), ?hour=23 (엔진: 시각 고정) */
window.CITY_X=(()=>{
const CX={};
const QS=new URLSearchParams(location.search);
const D2R=Math.PI/180,LAT=63.4188,LON=-19.0055;
const T=window.CITY_TERRAIN;
const ss=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
let XA=null;   // 엔진 도구(init에서 받음)

// ---------- 해: 엔진 sunAt(city.js sky:'sun', NATURE_PLAN 1·2. 하늘 시각·해 자리는 엔진이 정함) ----------
const sunAt=h=>XA.sunAt(h);
const lerpPts=(v,P)=>{if(v<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(v<=P[i][0]){const [a,A]=P[i-1],[b,B]=P[i];return A+(B-A)*(v-a)/(b-a)}return P[P.length-1][1]};
CX.env=(k,h)=>{AUR.dark=1-k.day;AUR.wx=XA?XA.ENV.wx:'clear'};   // 하늘 연결(엔진 표준 CX.env(k,h)): 오로라 어둠
const hm=t=>{t=((t%24)+24)%24;const H=Math.floor(t),M=Math.floor((t-H)*60);return String(H).padStart(2,'0')+':'+String(M).padStart(2,'0')};
// 날씨 칸 덧붙임: 해 뜨는/지는 시각, 바람, (어두울 때) 오로라 지수
CX.wxExtra=(h,k)=>{const s=sunAt(h),E=XA&&XA.ENV;let o='';
  if(s.rise!=null)o+=`<span class="vx">${h>=s.rise&&h<s.set?'SUNSET '+hm(s.set):'SUNRISE '+hm(s.rise)}</span>`;
  const wm=windMS();if(wm!=null)o+=`<span class="vx${wm>=15?' warn':''}">WIND ${Math.round(wm)} m/s</span>`;
  if(k.day<.4)o+=`<span class="vx aur">AURORA KP ${AUR.kp==null?'…':AUR.kp.toFixed(1)}</span>`;
  return o};
CX.stName=n=>n||'';   // 아이슬란드 이름 그대로(Austurvegur, Víkurbraut ...)

// ---------- 하늘 지평선: 북쪽에 산과 빙하 (하늘 그림 1024×512, 지평선 y=256. x=768이 북쪽, 512가 동쪽) ----------
const RIDGE=(()=>{let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;const a=[];for(let i=0;i<1024;i++)a.push(r());
  const sm=[];for(let i=0;i<1024;i++){let t=0;for(let k=-6;k<=6;k++)t+=a[(i+k+1024)%1024];sm.push(t/13)}return sm})();
function skyPaint(x,k){const C=window.THREE?new THREE.Color():null;const mix=(a,b,t)=>C?'#'+C.set(a).lerp(new THREE.Color(b),t).getHexString():a;
  const day=k.day,mtn=mix(k.s[5],'#05070a',.45-day*.15),ice=mix(k.s[3],'#f4f8fc',.25+day*.6),iceSh=mix(ice,k.s[2],.35);
  const bear=x=>((768-x)/1024*360+360)%360;   // 그림 x → 방위(북 0, 동 90)
  const hill=[],glac=[];
  for(let px=0;px<1024;px+=2){const b=bear(px),bb=b>180?b-360:b;   // -180~180
    let m=0,g=0;
    if(bb>-75&&bb<75)m=6+14*ss(-75,-30,bb)*(1-ss(40,75,bb))+RIDGE[px]*16;          // 북쪽 산줄기
    if(bb>-10&&bb<85){g=22*Math.pow(Math.sin(Math.PI*(bb+10)/95),.6)+RIDGE[(px*3)%1024]*4}   // 빙하 둥근 덮개(북북서~동)
    if(bb>=75&&bb<120)m=Math.max(m,2+RIDGE[px]*3);                                   // 동쪽 모래 벌판(미르달스산두르)
    if(bb<=-75&&bb>-120)m=Math.max(m,4+RIDGE[px]*6);                                // 서쪽 낮은 언덕(디르홀레이 쪽)
    hill.push([px,m]);glac.push([px,g])}
  x.fillStyle=ice;x.beginPath();x.moveTo(0,258);for(const [px,g] of glac)x.lineTo(px,256-g);x.lineTo(1024,258);x.closePath();x.fill();
  x.fillStyle=iceSh;x.globalAlpha=.5;x.beginPath();x.moveTo(0,258);for(const [px,g] of glac)x.lineTo(px,256-g*.55);x.lineTo(1024,258);x.closePath();x.fill();x.globalAlpha=1;
  x.fillStyle=mtn;x.beginPath();x.moveTo(0,262);for(const [px,m] of hill)x.lineTo(px,256-m);x.lineTo(1024,262);x.closePath();x.fill()}
CX.skyPaint=skyPaint;

// ---------- 오로라 (NOAA SWPC 실시간 Kp) ----------
const AUR={kp:QS.has('kp')?+QS.get('kp'):null,dark:0,wx:'clear',mesh:null,u:null,level:0};
async function fetchKp(){if(QS.has('kp'))return;
  try{const o=JSON.parse(localStorage.getItem('ca-kp')||'null');if(o&&Date.now()-o.t<20*60e3){AUR.kp=o.kp;return}}catch(e){}
  for(const [url,get] of [['https://services.swpc.noaa.gov/json/planetary_k_index_1m.json',a=>a[a.length-1].estimated_kp??a[a.length-1].kp_index],
                          ['https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json',a=>{const l=a[a.length-1];return Array.isArray(l)?+l[1]:+l.Kp}]]){
    try{const r=await fetch(url);if(!r.ok)continue;const v=+get(await r.json());if(isFinite(v)){AUR.kp=v;try{localStorage.setItem('ca-kp',JSON.stringify({t:Date.now(),kp:v}))}catch(e){}return}}catch(e){}}}
fetchKp();setInterval(fetchKp,10*60e3);
// Kp → 밝기. 비크(북위 63도)는 Kp 2쯤부터 희미하게 보인다. 구름·비·눈이면 가려진다
const kpLevel=kp=>kp==null?0:lerpPts(kp,[[1,0],[2,.3],[3,.6],[4,.85],[5,1]]);
function auroraInit(THREE){
  const u={t:{value:0},a:{value:0}};AUR.u=u;
  const g=new THREE.CylinderGeometry(900,900,380,120,1,true,Math.PI-1.9,3.8);g.translate(0,200,0);   // 북쪽 반원(-z), 지평선 위 1~23도(휴대폰 세로 화면 위쪽에 들어오게)
  const m=new THREE.ShaderMaterial({uniforms:u,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,
    vertexShader:'varying vec2 vU;void main(){vU=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader:`uniform float t,a;varying vec2 vU;
      float n(float x){return sin(x)*.5+.5;}
      void main(){float x=vU.x*24.,y=vU.y;
        float wav=.06*sin(x*.7+t*.11)+.04*sin(x*1.9-t*.23)+.02*sin(x*5.3+t*.5);
        float base=.12+wav;                       // 커튼 아래 가장자리
        float curt=pow(n(x*3.1+t*.3+sin(x*.9+t*.07)*3.),3.)*.7+pow(n(x*7.7-t*.45),4.)*.5+.25;
        float edge=smoothstep(base-.015,base+.02,y)*(1.-smoothstep(base+.05,base+.75,y));
        float band=smoothstep(0.,.18,vU.x)*(1.-smoothstep(.82,1.,vU.x))*(.55+.45*n(x*.35+t*.05));
        vec3 green=vec3(.25,1.,.55),pink=vec3(.75,.35,1.);
        vec3 col=mix(green,pink,smoothstep(base+.18,base+.6,y))+vec3(.5,1.,.7)*smoothstep(base+.03,base,y)*.6;
        gl_FragColor=vec4(col*curt*edge*band*a,1.);}`});
  const mesh=new THREE.Mesh(g,m);mesh.renderOrder=-.5;mesh.frustumCulled=false;
  mesh.onBeforeRender=()=>{u.t.value=performance.now()/1000;auroraStep()};
  window.__sky.add(mesh);AUR.mesh=mesh}
function auroraStep(){if(!AUR.mesh)return;const w=AUR.wx,cl=w==='clear'?1:w==='cloudy'?.3:w==='fog'?.15:0;
  const target=kpLevel(AUR.kp)*ss(.55,.9,AUR.dark)*cl;AUR.level+=(target-AUR.level)*.02;AUR.u.a.value=AUR.level*.85}

// ---------- 땅 ----------
let TH=null,TC=null;
function tH(x,z){if(!TH)return 0;const fx=(x-T.x0)/T.step,fz=(z-T.z0)/T.step,i=Math.floor(fx),j=Math.floor(fz);if(i<0||j<0||i>=T.nx-1||j>=T.nz-1)return 0;
  const a=fx-i,b=fz-j,k=j*T.nx+i;return ((TH[k]*(1-a)+TH[k+1]*a)*(1-b)+(TH[k+T.nx]*(1-a)+TH[k+T.nx+1]*a)*b)/8}
function terrainInit(X){const THREE=X.THREE;if(!T)return;
  const b64=s=>{const r=atob(s),u=new Uint8Array(r.length);for(let i=0;i<r.length;i++)u[i]=r.charCodeAt(i);return u};
  TH=new Int16Array(b64(T.h).buffer);TC=b64(T.c);
  const mon=new Date().getUTCMonth(),snowLine=[150,200,280,400,9e9,9e9,9e9,9e9,9e9,400,250,150][mon];   // 겨울엔 높은 곳에 눈
  const [cv,cx]=X.cnv(128,128);cx.fillStyle='#fff';cx.fillRect(0,0,128,128);let sd=5;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(let i=0;i<5000;i++){const v=Math.floor(150+rnd()*105);cx.fillStyle=`rgb(${v},${v},${v})`;cx.fillRect(rnd()*128,rnd()*128,1+rnd()*2,1+rnd()*2)}
  const tex=new THREE.CanvasTexture(cv);tex.wrapS=tex.wrapT=THREE.RepeatWrapping;tex.anisotropy=X.aniso;
  const mat=new THREE.MeshLambertMaterial({map:tex,vertexColors:true});
  const COL=[new THREE.Color('#5e6a3c'),new THREE.Color('#5b5852'),new THREE.Color('#1a1a1c'),new THREE.Color('#1a1a1c')],moss=new THREE.Color('#47603a'),cliff=new THREE.Color('#2f2d2b'),snow=new THREE.Color('#d6dce2'),c=new THREE.Color();
  const nx=T.nx,nz=T.nz,S=T.step,H=(i,j)=>TH[j*nx+i]/8,CH=36;
  for(let J=0;J<nz-1;J+=CH)for(let I=0;I<nx-1;I+=CH){
    const i1=Math.min(nx-1,I+CH),j1=Math.min(nz-1,J+CH),w=i1-I+1,pos=[],col=[],uv=[],idx=[];
    for(let j=J;j<=j1;j++)for(let i=I;i<=i1;i++){const h=H(i,j),x=T.x0+i*S,z=T.z0+j*S;pos.push(x,h-.03,z);uv.push(x/7,z/7);
      const sl=Math.hypot(H(Math.min(nx-1,i+1),j)-H(Math.max(0,i-1),j),H(i,Math.min(nz-1,j+1))-H(i,Math.max(0,j-1)))/(2*S);   // 기울기
      const k=TC[j*nx+i];c.copy(COL[k]);if(k===0)c.lerp(moss,.5*Math.sin(x*.013+z*.017)*.5+.25);
      if(k<2)c.lerp(cliff,ss(.55,1.1,sl));if(h>snowLine-80)c.lerp(snow,ss(snowLine-80,snowLine+60,h)*(1-ss(.9,1.4,sl)*.6));
      col.push(c.r,c.g,c.b)}
    for(let j=0;j<j1-J;j++)for(let i=0;i<i1-I;i++){const a=j*w+i,b=a+1,d=a+w,e=d+1,gi=J+j,gk=I+i;
      if(TC[gi*nx+gk]===3&&TC[gi*nx+gk+1]===3&&TC[(gi+1)*nx+gk]===3&&TC[(gi+1)*nx+gk+1]===3)continue;   // 바다 칸은 빼기
      idx.push(a,d,b,b,d,e)}
    if(!idx.length)continue;
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));
    g.setIndex(idx);g.computeVertexNormals();g.computeBoundingSphere();const m=new THREE.Mesh(g,mat);m.renderOrder=2;X.scene.add(m)}
  CX.terrainMat=mat}

// ---------- 바다·파도·기둥 바위 ----------
function seaInit(X){const THREE=X.THREE,N=X.MT.nat;if(!N||!N.sea||!N.sea.length)return;
  const P=[];for(let i=0;i<N.sea.length;i+=2)P.push([N.sea[i]/10,N.sea[i+1]/10]);
  const tri=THREE.ShapeUtils.triangulateShape(P.map(q=>new THREE.Vector2(q[0],q[1])),[]),pos=[];
  for(const t of tri){let [a,b,c]=t.map(k=>P[k]);if((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])>0)[b,c]=[c,b];for(const q of [a,b,c])pos.push(q[0],.35,q[1])}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.computeVertexNormals();
  const seaMat=new THREE.MeshPhongMaterial({color:0x1d2a33,emissive:0x05080b,specular:0x8fa6b8,shininess:40});   // 엔진 물(높이 .03)보다 높게 깔아 겹쳐 깜빡이지 않게
  const sea=new THREE.Mesh(g,seaMat);sea.renderOrder=2;X.scene.add(sea);
  // 흰 파도 띠 3줄: 해안선(바다 다각형의 2번째 점~끝에서 4번째 점)을 따라, 바다 쪽으로 밀려왔다 빠진다
  const C=P.slice(1,P.length-3),U={t:{value:0}},fp=[],fn=[],fph=[],fw=[],fi=[];
  for(let r=0;r<3;r++)for(let i=0;i<C.length-1;i++){const a=C[i],b=C[i+1],dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz);if(L<1)continue;
    const nx=-dz/L,nz=dx/L;   // 서→동으로 갈 때 오른쪽(남쪽) = 바다 쪽
    const o0=4+r*14,ww=2.2+r*.6,ph=r*2.1,base=fp.length/3;
    for(const [q,o] of [[a,o0],[b,o0],[b,o0+ww],[a,o0+ww]]){fp.push(q[0]+nx*o,.42,q[1]+nz*o);fn.push(nx,nz);fph.push(ph+(q[0]+q[1])*.004)}
    fi.push(base,base+2,base+1,base,base+3,base+2)}
  const fg=new THREE.BufferGeometry();fg.setAttribute('position',new THREE.Float32BufferAttribute(fp,3));fg.setAttribute('aN',new THREE.Float32BufferAttribute(fn,2));fg.setAttribute('aPh',new THREE.Float32BufferAttribute(fph,1));fg.setIndex(fi);
  fg.setAttribute('normal',new THREE.Float32BufferAttribute(fp.map((v,i)=>i%3===1?1:0),3));
  const fm=new THREE.MeshLambertMaterial({color:0xe8f0f4,emissive:0x1a2228,transparent:true,opacity:.7,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3});
  fm.onBeforeCompile=sh=>{sh.uniforms.uT=U.t;sh.vertexShader='uniform float uT;attribute vec2 aN;attribute float aPh;\n'+sh.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position;float s=sin(uT*.45+aPh);transformed.xz+=aN*(s*7.+5.);')};
  const foam=new THREE.Mesh(fg,fm);foam.renderOrder=3;foam.frustumCulled=false;foam.onBeforeRender=()=>{U.t.value=performance.now()/1000};X.scene.add(foam);
  // 기둥 바위: 넓이가 클수록 높게(가장 큰 레이니스드랑아르 약 60m). 위로 갈수록 좁아지는 두 단
  const [bc,bx]=X.cnv(128,256);bx.fillStyle='#2a2a2c';bx.fillRect(0,0,128,256);for(let i=0;i<128;i+=6){bx.fillStyle=`rgba(${i%12?0:255},${i%12?0:255},${i%12?0:255},${i%12?.35:.05})`;bx.fillRect(i,0,2,256)}
  for(let i=0;i<900;i++){bx.fillStyle=Math.random()<.5?'rgba(0,0,0,.2)':'rgba(255,255,255,.05)';bx.fillRect(Math.random()*128,Math.random()*256,2,3)}
  const bt=new THREE.CanvasTexture(bc);bt.wrapS=bt.wrapT=THREE.RepeatWrapping;
  const sp=[],su=[],sn=[];CX.stacks=[];
  for(const f of N.stack){const R=[];for(let i=0;i<f.length;i+=2)R.push([f[i]/10,f[i+1]/10]);if(R.length<3)continue;
    let A=0,cx=0,cz=0;for(let i=0;i<R.length;i++){const a=R[i],b=R[(i+1)%R.length];A+=a[0]*b[1]-b[0]*a[1];cx+=a[0];cz+=a[1]}A=Math.abs(A)/2;cx/=R.length;cz/=R.length;
    const h=Math.min(62,4+Math.sqrt(A)*2.2);CX.stacks.push({x:cx,z:cz,h:+h.toFixed(1),area:Math.round(A)});
    const tiers=[[-4,0,1],[0,h*.55,1],[h*.55,h,.62]];let u0=0;
    for(const [y0,y1,sc] of tiers.slice(1).concat([[-4,0,1]])){u0=0;
      for(let i=0;i<R.length;i++){const a=R[i],b=R[(i+1)%R.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);
        const s0=y0<=0?1:.78,s1=y1===0?1:y1===h?.45:.8,A0=[cx+(a[0]-cx)*s0,cz+(a[1]-cz)*s0],B0=[cx+(b[0]-cx)*s0,cz+(b[1]-cz)*s0],A1=[cx+(a[0]-cx)*s1,cz+(a[1]-cz)*s1],B1=[cx+(b[0]-cx)*s1,cz+(b[1]-cz)*s1];
        const v=[[A0,y0,u0],[B0,y0,u0+L/8],[B1,y1,u0+L/8],[A0,y0,u0],[B1,y1,u0+L/8],[A1,y1,u0]];
        const nx=(b[1]-a[1])/L,nz=-(b[0]-a[0])/L;
        for(const [q,y,uu] of v){sp.push(q[0],y,q[1]);su.push(uu,y/16);sn.push(nx,.3,nz)}u0+=L/8}}}
  if(sp.length){const sg2=new THREE.BufferGeometry();sg2.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));sg2.setAttribute('uv',new THREE.Float32BufferAttribute(su,2));sg2.setAttribute('normal',new THREE.Float32BufferAttribute(sn,3));
    const m=new THREE.Mesh(sg2,new THREE.MeshLambertMaterial({map:bt,color:0x8a8a8a,side:THREE.DoubleSide}));X.scene.add(m)}}

// ---------- 집과 교회 ----------
const CHURCHES=[[-19.00282,63.42051,'vik',5.5],[-19.0476,63.41886,'reynis',3]];   // [경도, 위도, 이름, 둔덕 높이 m]. 길이 평평해서 교회는 작은 풀 둔덕 위에 세운다
let HB=null;   // 집 그물을 모으는 곳 {w:벽, r:지붕, g:유리(밤 불빛)}
const WALLC=['#f1efe9','#f1efe9','#ece6d6','#f1efe9','#b0342b','#e2b33c','#9ab8cc','#c7cbcc','#3a3f45','#f1efe9','#e9dfc8'],ROOFC=['#9c2b23','#3d5a48','#2a2d31','#4b5157','#9c2b23','#2f4f6f','#2a2d31','#7a2520'];
function houseMats(X){const THREE=X.THREE;
  // 골함석 벽(세로 골) + 창문. 8m × 6m 한 장. 불 켜진 창은 emissive 그림
  const [a,x]=X.cnv(256,192),[b,y]=X.cnv(256,192);x.fillStyle='#ffffff';x.fillRect(0,0,256,192);y.fillStyle='#000';y.fillRect(0,0,256,192);
  for(let i=0;i<256;i+=4){x.fillStyle='rgba(0,0,0,.10)';x.fillRect(i,0,1.5,192)}
  let sd=3;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(const row of [0,1])for(const col of [0,1,2]){const wx=18+col*84,wy=row?28:122,ww=40,wh=44;
    x.fillStyle='#f6f6f2';x.fillRect(wx-4,wy-4,ww+8,wh+8);x.fillStyle='#24303c';x.fillRect(wx,wy,ww,wh);x.fillStyle='#f6f6f2';x.fillRect(wx+ww/2-2,wy,4,wh);
    if(r()<.55){y.fillStyle=r()<.7?'#ffd08a':'#fff2d6';y.fillRect(wx,wy,ww,wh);y.fillStyle='#000';y.fillRect(wx+ww/2-2,wy,4,wh)}}
  const t1=new THREE.CanvasTexture(a),t2=new THREE.CanvasTexture(b);for(const t of [t1,t2]){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=X.aniso}
  const wall=new THREE.MeshLambertMaterial({map:t1,emissive:0xffffff,emissiveMap:t2,vertexColors:true});
  const [rc,rx]=X.cnv(64,64);rx.fillStyle='#fff';rx.fillRect(0,0,64,64);for(let i=0;i<64;i+=5){rx.fillStyle='rgba(0,0,0,.18)';rx.fillRect(i,0,2,64)}
  const rt=new THREE.CanvasTexture(rc);rt.wrapS=rt.wrapT=THREE.RepeatWrapping;
  const roof=new THREE.MeshLambertMaterial({map:rt,vertexColors:true,side:THREE.DoubleSide});
  return {wall,roof}}
// 윤곽에서 긴 변 방향의 사각형을 구한다
function rectOf(P){let best=0,ang=0;for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L>best){best=L;ang=Math.atan2(b[1]-a[1],b[0]-a[0])}}
  const ux=Math.cos(ang),uz=Math.sin(ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const q of P){const u=q[0]*ux+q[1]*uz,v=-q[0]*uz+q[1]*ux;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  if(u1-u0<v1-v0){const t=[u0,u1];[u0,u1]=[v0,v1];[v0,v1]=[-t[1],-t[0]];return rectFrom(-uz,ux,u0,u1,v0,v1)}   // 길이가 긴 쪽을 u로
  return rectFrom(ux,uz,u0,u1,v0,v1)}
function rectFrom(ux,uz,u0,u1,v0,v1){const W=(u,v)=>[u*ux-v*uz,u*uz+v*ux];return {ux,uz,L:u1-u0,Wd:v1-v0,c:W((u0+u1)/2,(v0+v1)/2),W,u0,u1,v0,v1}}
const _c=window.THREE?new THREE.Color():null;
function pushQuad(B,a,b,c,d,col,uv){const n=norm(a,b,c);for(const [p,t] of [[a,uv[0]],[b,uv[1]],[c,uv[2]],[a,uv[0]],[c,uv[2]],[d,uv[3]]]){B.p.push(...p);B.n.push(...n);B.c.push(col.r,col.g,col.b);B.u.push(...t)}}
function pushTri(B,a,b,c,col,uv){const n=norm(a,b,c);for(const [p,t] of [[a,uv[0]],[b,uv[1]],[c,uv[2]]]){B.p.push(...p);B.n.push(...n);B.c.push(col.r,col.g,col.b);B.u.push(...t)}}
function norm(a,b,c){const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2];let x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx;const L=Math.hypot(x,y,z)||1;return [x/L,y/L,z/L]}
// 박공지붕 집. y0 바닥 높이, hw 벽 높이, rh 지붕 높이
function gable(R,y0,hw,rh,wc,rc,ov){const {W,u0,u1,v0,v1}=R,o=ov||.35,P=(u,v,y)=>{const q=W(u,v);return [q[0],y,q[1]]};
  const vm=(v0+v1)/2,L=u1-u0,Wd=v1-v0;
  const a=P(u0,v0,y0),b=P(u1,v0,y0),c=P(u1,v1,y0),d=P(u0,v1,y0),A=P(u0,v0,y0+hw),B=P(u1,v0,y0+hw),C=P(u1,v1,y0+hw),Dd=P(u0,v1,y0+hw);
  const uvw=(s0,s1,h0,h1)=>[[s0/8,h0/6],[s1/8,h0/6],[s1/8,h1/6],[s0/8,h1/6]];
  pushQuad(HB.w,a,b,B,A,wc,uvw(0,L,0,hw));pushQuad(HB.w,c,d,Dd,C,wc,uvw(0,L,0,hw));pushQuad(HB.w,b,c,C,B,wc,uvw(0,Wd,0,hw));pushQuad(HB.w,d,a,A,Dd,wc,uvw(0,Wd,0,hw));
  const r0=P(u0,vm,y0+hw+rh),r1=P(u1,vm,y0+hw+rh);
  pushTri(HB.w,B,C,r1,wc,[[0,hw/6],[Wd/8,hw/6],[Wd/16,hw/6]]);pushTri(HB.w,Dd,A,r0,wc,[[0,hw/6],[Wd/8,hw/6],[Wd/16,hw/6]]);   // 박공 세모(창 없는 줄)
  const k=rh/(Wd/2),E=(u,v)=>P(u,v,y0+hw-o*k),A2=E(u0-o,v0-o),B2=E(u1+o,v0-o),C2=E(u1+o,v1+o),D2=E(u0-o,v1+o),R0=P(u0-o,vm,y0+hw+rh),R1=P(u1+o,vm,y0+hw+rh);
  const sl=Math.hypot(Wd/2+o,rh+o*k);
  pushQuad(HB.r,A2,B2,R1,R0,rc,[[0,0],[L/2,0],[L/2,sl/2],[0,sl/2]]);pushQuad(HB.r,C2,D2,R0,R1,rc,[[0,0],[L/2,0],[L/2,sl/2],[0,sl/2]])}
function church(R,y0,X){const white=new X.THREE.Color('#f4f4f0'),red=new X.THREE.Color('#a32b25');
  const L=R.L,Wd=R.Wd;gable(R,y0,Math.min(5.5,Wd*.55),Wd*.55,white,red,.4);
  // 탑: 한쪽 끝에 정사각형 탑 + 빨간 뾰족 지붕
  const s=Math.min(3.4,Wd*.5),u=R.u0+s/2+.2,v=(R.v0+R.v1)/2,P=(du,dv,y)=>{const q=R.W(u+du,v+dv);return [q[0],y,q[1]]},th=Math.min(5.5,Wd*.55)+Wd*.55+3.5;
  const c=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>[a*s/2,b*s/2]);
  for(let i=0;i<4;i++){const [a1,b1]=c[i],[a2,b2]=c[(i+1)%4];pushQuad(HB.w,P(a1,b1,y0),P(a2,b2,y0),P(a2,b2,y0+th),P(a1,b1,y0+th),white,[[0,0],[s/8,0],[s/8,0],[0,0]])}
  for(let i=0;i<4;i++){const [a1,b1]=c[i],[a2,b2]=c[(i+1)%4];pushTri(HB.r,P(a1*1.15,b1*1.15,y0+th),P(a2*1.15,b2*1.15,y0+th),P(0,0,y0+th+s*2.6),red,[[0,0],[1,0],[.5,1]])}
  const q=R.W(u,v);return {x:q[0],z:q[1],y:y0+th}}
CX.churches=[];
CX.building=(b,X)=>{if(!HB)return false;const P=b.pts;let cx=0,cz=0;for(const q of P){cx+=q[0];cz+=q[1]}cx/=P.length;cz/=P.length;
  for(const [lo,la,id,mh] of CHURCHES){const [x,z]=X.LL(lo,la);if(Math.hypot(cx-x,cz-z)<14){const R=rectOf(P),y=tH(cx,cz)+mh,top=church(R,y,X);
    CX.churches.push({id,x:cx,z:cz,y,top,mound:{x:R.c[0],z:R.c[1],r:Math.hypot(R.L,R.Wd)/2+1.5,h:mh,base:tH(cx,cz)}});return true}}
  let A=0;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length];A+=a[0]*c[1]-c[0]*a[1]}A=Math.abs(A)/2;
  if(A>1400||b.h>16){if(Math.hypot(cx,cz)>TOWN_R)b.noShop=true;return false}   // 큰 건물(호텔·창고)은 엔진 평지붕. 마을 밖 창고엔 상점 간판을 안 붙인다
  const R=rectOf(P);if(R.Wd<2.5){if(Math.hypot(cx,cz)>TOWN_R)b.noShop=true;return false}
  const r=Math.abs(Math.sin(cx*12.9898+cz*78.233)*43758.5453)%1,r2=Math.abs(Math.sin(cx*39.3468+cz*11.135)*24634.6345)%1;
  const hw=Math.max(2.8,Math.min(7.5,b.h-1.8)),rh=Math.min(4.2,R.Wd*(A>500?.14:.36));
  gable(R,0,hw,rh,_c.set(WALLC[Math.floor(r*WALLC.length)]).clone(),_c.set(ROOFC[Math.floor(r2*ROOFC.length)]).clone());return true};
CX.wallMat=(b,h,X)=>X.pick(CX.bigMats);   // 큰 건물: 흰·회색 벽에 창
CX.roofMat=(b,X)=>CX.flatRoof;

// ---------- 반사봉, 양 ----------
let SAMPLES=null;   // 달리는 길 위 4m마다 [x,z,dx,dz,반폭]
function roadSamples(X){const M=X.MT,nd=M.nodes,o=[];for(const e of M.edges){if(!e[6])continue;const a=e[0],b=e[1],q=[[nd[2*a]/10,nd[2*a+1]/10]];for(let i=7;i<e.length;i+=2)q.push([e[i]/10,e[i+1]/10]);q.push([nd[2*b]/10,nd[2*b+1]/10]);
  for(let i=1;i<q.length;i++){const [ax,az]=q[i-1],[bx,bz]=q[i],L=Math.hypot(bx-ax,bz-az);if(L<.1)continue;const dx=(bx-ax)/L,dz=(bz-az)/L;for(let s=0;s<L;s+=4)o.push([ax+dx*s,az+dz*s,dx,dz,e[2]/20,e[5]])}}
  return o}
const TOWN_R=480;   // 원점(마을 중심)에서 이 안은 마을(반사봉·양 떼 없음)
function polesInit(X){const THREE=X.THREE,pts=[];let acc=0,last=null;
  for(const s of SAMPLES){if(last&&Math.hypot(s[0]-last[0],s[1]-last[1])<8)acc+=4;else acc=0;last=s;if(acc%48)continue;if(Math.hypot(s[0],s[1])<TOWN_R)continue;
    for(const sd of [-1,1]){const x=s[0]-s[3]*sd*(s[4]+1.1),z=s[1]+s[2]*sd*(s[4]+1.1);if(X.roadD(x,z)>-.5||X.inBuilding(x,z,1))continue;pts.push([x,z,Math.atan2(s[2],s[3])])}}
  const n=pts.length;if(!n)return;
  const mk=(g,m)=>{const im=new THREE.InstancedMesh(g,m,n);const o=new THREE.Object3D();pts.forEach((p,i)=>{o.position.set(p[0],0,p[1]);o.rotation.y=p[2];o.updateMatrix();im.setMatrixAt(i,o.matrix)});X.scene.add(im);return im};
  mk(new THREE.BoxGeometry(.11,1.05,.11).translate(0,.525,0),new THREE.MeshLambertMaterial({color:0xe6c93a,emissive:0x2a2206}));
  mk(new THREE.BoxGeometry(.12,.2,.12).translate(0,.98,0),new THREE.MeshLambertMaterial({color:0x111111}));
  mk(new THREE.BoxGeometry(.13,.08,.06).translate(0,.92,0),new THREE.MeshBasicMaterial({color:0xd8dde2}));   // 반사판(밤에 전조등에 빛나 보이게)
  CX.poles=n}
// 양 모양 하나(흰 털, 검은 머리·다리). 털 색은 instanceColor로 곱한다
function sheepGeo(THREE){const parts=[],add=(g,col,m)=>{g.applyMatrix4(m);const n=g.toNonIndexed();const c=new THREE.Color(col),a=[];for(let i=0;i<n.attributes.position.count;i++)a.push(c.r,c.g,c.b);n.setAttribute('color',new THREE.Float32BufferAttribute(a,3));parts.push(n)},M=new THREE.Matrix4();
  add(new THREE.SphereGeometry(.5,10,7),'#ffffff',M.clone().makeScale(1.15,.85,.75).setPosition(0,.75,0));
  add(new THREE.BoxGeometry(.22,.26,.34),'#1c1a18',M.clone().makeTranslation(0,1.0,.0).multiply(new THREE.Matrix4().makeTranslation(.62,0,0)));
  for(const [x,z] of [[.32,.2],[.32,-.2],[-.32,.2],[-.32,-.2]])add(new THREE.BoxGeometry(.08,.5,.08),'#1c1a18',M.clone().makeTranslation(x,.25,z));
  let cnt=0;for(const p of parts)cnt+=p.attributes.position.count;const pos=new Float32Array(cnt*3),nor=new Float32Array(cnt*3),col=new Float32Array(cnt*3);let o=0;
  for(const p of parts){pos.set(p.attributes.position.array,o*3);nor.set(p.attributes.normal.array,o*3);col.set(p.attributes.color.array,o*3);o+=p.attributes.position.count}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setAttribute('color',new THREE.BufferAttribute(col,3));g.rotateY(-Math.PI/2);return g}   // 머리가 +z(앞)
const WOOL=['#f2efe6','#f2efe6','#ece6d8','#f2efe6','#5a4636','#2c2622','#d8d0c0'];
const SH={field:null,flock:null,list:[],state:'wait',cd:QS.has('sheep')?2:30,banner:0,hit:0,pass:0};
function sheepInit(X){const THREE=X.THREE,g=sheepGeo(THREE),m=new THREE.MeshLambertMaterial({vertexColors:true});
  // 들판의 양: 마을 밖 길에서 20~120m, 풀밭·평평한 곳
  const pts=[];let sd=77;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  for(let k=0;k<4000&&pts.length<140;k++){const s=SAMPLES[Math.floor(r()*SAMPLES.length)];if(Math.hypot(s[0],s[1])<TOWN_R+100)continue;
    const sd2=r()<.5?-1:1,d=s[4]+20+r()*100,x=s[0]-s[3]*sd2*d,z=s[1]+s[2]*sd2*d;if(!TC||X.roadD(x,z)>-8||X.inBuilding(x,z,4))continue;
    const fx=Math.round((x-T.x0)/T.step),fz=Math.round((z-T.z0)/T.step);if(TC[fz*T.nx+fx]!==0||tH(x,z)>25)continue;
    const n=2+Math.floor(r()*5);for(let i=0;i<n;i++)pts.push([x+(r()-.5)*14,z+(r()-.5)*14,r()*6.28,Math.floor(r()*WOOL.length)])}
  const f=new THREE.InstancedMesh(g,m,pts.length),o=new THREE.Object3D(),c=new THREE.Color();
  pts.forEach((p,i)=>{o.position.set(p[0],tH(p[0],p[1]),p[1]);o.rotation.set(0,p[2],0);o.scale.setScalar(.9+((i*37)%10)/40);o.updateMatrix();f.setMatrixAt(i,o.matrix);f.setColorAt(i,c.set(WOOL[p[3]]))});
  X.scene.add(f);SH.field=f;CX.fieldSheep=pts.length;
  // 길 건너는 양 떼(9마리까지). 색은 count를 0으로 줄이기 전에 넣는다(색 칸 수가 그때 count로 정해진다)
  const fl=new THREE.InstancedMesh(g,m,9);fl.frustumCulled=false;for(let i=0;i<9;i++)fl.setColorAt(i,c.set(WOOL[i%WOOL.length]));fl.count=0;X.scene.add(fl);SH.flock=fl}
// 차 앞 길 위에 양 떼를 세운다(한쪽 길가에서 반대쪽 길가로 건넌다)
function sheepSpawn(p){const fx=Math.sin(p.h),fz=Math.cos(p.h),ax=p.x+fx*90,az=p.z+fz*90;let best=null,bd=1e9;
  for(const s of SAMPLES){const d=(s[0]-ax)**2+(s[1]-az)**2;if(d<bd){bd=d;best=s}}
  if(!best||bd>18*18||Math.abs(best[2]*fx+best[3]*fz)<.6||Math.hypot(best[0],best[1])<TOWN_R)return false;
  const sd=Math.random()<.5?-1:1,nx=-best[3]*sd,nz=best[2]*sd,n=5+Math.floor(Math.random()*4),W=best[4];SH.list=[];
  for(let i=0;i<n;i++){const along=(Math.random()-.5)*10;SH.list.push({x:best[0]+nx*(W+5+Math.random()*4)+best[2]*along,z:best[1]+nz*(W+5+Math.random()*4)+best[3]*along,
    tx:best[0]-nx*(W+9+Math.random()*6)+best[2]*along,tz:best[1]-nz*(W+9+Math.random()*6)+best[3]*along,wait:i*.7+Math.random()*.8,sp:1.1+Math.random()*.6,y:0,vy:0,h:0})}
  SH.cx=best[0];SH.cz=best[1];SH.flock.count=n;SH.state='cross';SH.age=0;SH.pass=0;return true}
function sheepStep(dt,TK){const p=TK.player;if(!SH.flock)return;const sp=Math.hypot(p.vx||0,p.vz||0);
  if(SH.state==='wait'){SH.cd-=dt;if(SH.cd<=0){if(!TK.onFoot&&sp>6&&Math.hypot(p.x,p.z)>TOWN_R&&sheepSpawn(p))return;SH.cd=3}return}
  SH.age+=dt;const o=new THREE.Object3D();let moving=0,near=1e9;
  SH.list.forEach((s,i)=>{if(SH.age>s.wait){const dx=s.tx-s.x,dz=s.tz-s.z,L=Math.hypot(dx,dz);if(L>.3){moving++;const st=Math.min(L,s.sp*dt);s.x+=dx/L*st;s.z+=dz/L*st;s.h=Math.atan2(dx,dz)}}else moving++;
    const d=Math.hypot(s.x-p.x,s.z-p.z);near=Math.min(near,d);
    if(d<2.4&&sp>3&&!TK.onFoot&&s.vy===0&&s.y===0){s.vy=4;const a=Math.atan2(s.x-p.x,s.z-p.z);s.tx=s.x+Math.sin(a)*12;s.tz=s.z+Math.cos(a)*12;s.sp=4;p.vx*=.55;p.vz*=.55;SH.hit++;bannerShow('BAAA! Easy on the sheep','',2.2)}
    if(s.vy||s.y>0){s.vy-=12*dt;s.y=Math.max(0,s.y+s.vy*dt);if(s.y===0)s.vy=0}
    o.position.set(s.x,s.y,s.z);o.rotation.set(0,s.h,0);o.updateMatrix();SH.flock.setMatrixAt(i,o.matrix)});
  SH.flock.instanceMatrix.needsUpdate=true;
  const dc=Math.hypot(SH.cx-p.x,SH.cz-p.z);
  if(moving&&dc<170&&dc>3)bannerShow('SHEEP CROSSING · SLOW DOWN','',.3);
  if((!moving&&SH.age>20&&dc>160)||SH.age>90){SH.flock.count=0;SH.state='wait';SH.cd=60+Math.random()*60}}

// ---------- 바람: 센 바람이면 차가 옆으로 밀린다 ----------
const WD={t:0,warnCD:4};
const windMS=()=>{const w=XA&&XA.ENV.wind;return w?w.s/3.6:null};   // 엔진 바람은 km/h 객체 {s,d,g}(엘 찰텐 세션과 같은 꼴). 비크는 m/s로 보여 준다
function windStep(dt,TK){const E=XA.ENV,p=TK.player;WD.t+=dt;const w=windMS();if(w==null||TK.onFoot)return;
  if(w>=15){WD.warnCD-=dt;if(WD.warnCD<=0){WD.warnCD=90;bannerShow('STRONG WIND '+Math.round(w)+' m/s','The car drifts sideways · hold the wheel',6,'warn')}}
  return;   // 미는 것은 엔진 표준 style.windPush(2026-12-04 사용자 선택, 엘 찰텐과 같은 돌풍 모델). 아래는 예전 비크 방식(안 씀)
  if(w<12)return;const sp=Math.hypot(p.vx,p.vz);if(sp<3)return;
  const wa=(E.wind.d||0)*D2R,tx=-Math.sin(wa),tz=Math.cos(wa),g=.65+.35*Math.sin(WD.t*.9)+.25*Math.sin(WD.t*2.3+1);   // 돌풍
  const fx=Math.sin(p.h),fz=Math.cos(p.h),dot=tx*fx+tz*fz,lx=tx-dot*fx,lz=tz-dot*fz,acc=Math.min(1.6,(w-11)*.11)*Math.max(0,g)*Math.min(1,sp/12);
  p.vx+=lx*acc*dt;p.vz+=lz*acc*dt;WD.push=+(Math.hypot(lx,lz)*acc).toFixed(2)}

// ---------- 길 표지판 (시안 B: 흰 판, 검은 테두리·글자) ----------
// [경도, 위도, 운전자가 달리는 방위(도), 글자 줄]. 거리는 지도 길 그물로 잰 값(서쪽 입구→레이니스퍄라 10.2km, 215번 갈림길→6km)
const SIGNS=[[-19.0128,63.4216,135,['Vík í Mýrdal']],
             [-19.0122,63.4213,315,['Reynisfjara 10']],
             [-18.9860,63.4178,270,['Vík í Mýrdal']],
             [-19.0470,63.4538,200,['215','Reynisfjara 6']]];
CX.signs=[];
function signsInit(X){const THREE=X.THREE;
  for(const [lo,la,deg,lines] of SIGNS){const [ax,az]=X.LL(lo,la);let best=null,bd=1e9;for(const s of SAMPLES){const d=(s[0]-ax)**2+(s[1]-az)**2;if(d<bd){bd=d;best=s}}if(!best)continue;
    const bx=Math.sin(deg*D2R),bz=-Math.cos(deg*D2R),sg=best[2]*bx+best[3]*bz>=0?1:-1,fx=best[2]*sg,fz=best[3]*sg,rx=-fz,rz=fx,off=best[4]+2.4;
    const x=best[0]+rx*off,z=best[1]+rz*off;signAt(X,x,z,fx,fz,lines);CX.signs.push({x:Math.round(x),z:Math.round(z),text:lines.join(' / '),rx:best[0],rz:best[1],fx,fz})}}
// 흰 판 표지판 하나: (x,z)에 세우고 앞면이 (-fx,-fz) 쪽(다가오는 운전자)을 본다
function signAt(X,x,z,fx,fz,lines){const THREE=X.THREE;{
    const [c,g]=X.cnv(512,lines.length>1?256:160),H=c.height;g.fillStyle='#f7f7f2';g.fillRect(0,0,512,H);g.strokeStyle='#111';g.lineWidth=10;g.strokeRect(12,12,488,H-24);
    g.fillStyle='#111';g.textAlign='center';g.textBaseline='middle';
    lines.forEach((t,i)=>{const big=i===0;g.font=(big?'bold 64px':'bold 52px')+' Arial,sans-serif';g.fillText(t,256,lines.length>1?(i?175:82):H/2,460)});
    const tex=new THREE.CanvasTexture(c);tex.anisotropy=X.aniso;const w=3.2,h=w*H/512;
    const board=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshLambertMaterial({map:tex,emissive:0x1a1a1a}));
    const back=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshLambertMaterial({color:0x6a6e72}));back.rotation.y=Math.PI;back.position.z=-.02;
    const grp=new THREE.Group();grp.add(board,back);const pg=new THREE.CylinderGeometry(.05,.05,2.2+h,8),pm=new THREE.MeshLambertMaterial({color:0x8a8e92});
    for(const px of [-w*.35,w*.35]){const po=new THREE.Mesh(pg,pm);po.position.set(px,-(2.2+h)/2+h/2,-.05);grp.add(po)}
    board.position.y=0;grp.position.set(x,2.2+h/2,z);grp.rotation.y=Math.atan2(-fx,-fz);X.scene.add(grp)}}

// ---------- 전망 자리 C안 (2026-12-04 사용자 승인, 시안 docs/mockups/vik_viewpoint_c.html) ----------
// 카메라는 엔진(city.js viewpoints, NATURE_PLAN 11). 여기서는 자갈 주차장·VIEWPOINT 표지판·120m 알림·2초 세기·도장($150, 한 곳 한 번)·4곳 보너스($500)·미니맵 노란 점
const VPKEY='vik-viewpoints',VPG={got:new Set(),pts:[],told:0};
try{for(const n of JSON.parse(localStorage.getItem(VPKEY)||'[]'))VPG.got.add(n)}catch(e){}
function vpInit(X){const THREE=X.THREE,[gc,gx]=X.cnv(128,128);gx.fillStyle='#77736a';gx.fillRect(0,0,128,128);
  for(let i=0;i<2500;i++){const r=Math.random();gx.fillStyle=r<.4?'rgba(40,36,30,.35)':r<.75?'rgba(210,205,195,.3)':'rgba(120,115,105,.5)';gx.fillRect(Math.random()*128,Math.random()*128,1+Math.random()*2,1+Math.random()*2)}
  const gt=new THREE.CanvasTexture(gc);gt.wrapS=gt.wrapT=THREE.RepeatWrapping;const gm=new THREE.MeshLambertMaterial({map:gt,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1});
  for(const v of (window.CITY.viewpoints||[])){const [x,z]=X.LL(v.lon,v.lat);let best=null,bd=1e9,cx=0,cz=0,cn=0;
    for(const s of SAMPLES){const d=(s[0]-x)**2+(s[1]-z)**2;if(d<bd){bd=d;best=s}if(d<30*30){cx+=s[0];cz+=s[1];cn++}}if(!best)continue;
    let fx=best[2],fz=best[3];if(cn){cx/=cn;cz/=cn;if((x-cx)*fx+(z-cz)*fz<0){fx=-fx;fz=-fz}}   // 다가오는 방향(막다른 길이면 끝 쪽)
    const rx=-fz,rz=fx,W=best[4];
    // 자갈 주차장: 길 오른쪽에 붙은 둥근 마당(반지름 12m)
    const px=best[0]+rx*(W+9),pz=best[1]+rz*(W+9),pos=[],uv=[],n=24;
    for(let k=0;k<n;k++){const a0=k/n*6.283,a1=(k+1)/n*6.283;for(const q of [[px,pz],[px+Math.cos(a1)*12,pz+Math.sin(a1)*12],[px+Math.cos(a0)*12,pz+Math.sin(a0)*12]]){pos.push(q[0],.01,q[1]);uv.push(q[0]/6,q[1]/6)}}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.computeVertexNormals();
    const m=new THREE.Mesh(g,gm);m.renderOrder=1;X.scene.add(m);
    signAt(X,px+rx*7+fx*4,pz+rz*7+fz*4,fx,fz,['VIEWPOINT',v.n]);
    VPG.pts.push({n:v.n,x,z,r:v.r||30,px,pz})}
  CX.vps=VPG.pts.length}
CX.viewpoint=(vp,T)=>{if(VPG.got.has(vp.n))return;VPG.got.add(vp.n);try{localStorage.setItem(VPKEY,JSON.stringify([...VPG.got]))}catch(e){}
  const k=VPG.got.size,N=VPG.pts.length;T.cash+=150;T.sfx&&T.sfx('cash');T.toast(vp.n+' · STAMP '+k+' / '+N,'+$150 · Drive off any time to continue');
  if(k>=N)setTimeout(()=>{T.cash+=500;T.toast('VÍK EXPLORER','All '+N+' viewpoints · +$500')},3500)};
function vpStep(TK){if(TK.onFoot||!VPG.pts.length)return;const p=TK.player,vp=window.__vp;let best=null,bd=1e9;
  for(const v of VPG.pts){const d=Math.hypot(p.x-v.x,p.z-v.z);if(d<bd){bd=d;best=v}}
  if(!best||bd>120||(vp&&vp.on))return;
  if(bd>best.r)bannerShow('VIEWPOINT · '+Math.round(bd)+' m',VPG.got.has(best.n)?best.n+' · stamp collected':best.n,.3);
  else{const t=vp?vp.t:0;bannerShow(t>0?'Hold still · '+Math.max(0,2-t).toFixed(1)+'s':'Stop here to look',best.n,.3)}}
CX.mini=(ctx,P2,C,act)=>{ctx.font='900 13px Arial,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';
  VPG.pts.forEach((v,i)=>{const [x,y]=P2(v.x,v.z);if(Math.hypot(x-C,y-C)>C-12)return;const g=VPG.got.has(v.n);
    ctx.fillStyle=g?'#8dffbe':'#ffd23f';ctx.strokeStyle='#111';ctx.lineWidth=2;ctx.beginPath();ctx.arc(x,y,10,0,7);ctx.fill();ctx.stroke();ctx.fillStyle='#111';ctx.fillText(g?'✓':String(i+1),x,y+.5)})};

// ---------- 화면 위 알림 칸(양 떼, 센 바람) ----------
let BN=null;
function bannerInit(){const st=document.createElement('style');st.textContent=`
#wx .vx{font:800 11px var(--f-body,Arial);color:#d8e6ff;letter-spacing:.04em;text-shadow:0 1px 3px #000,0 0 8px #000}#wx .vx.warn{color:#ffb15a}#wx .vx.aur{color:#8dffbe}
#vkBan{position:absolute;left:50%;top:30%;transform:translateX(-50%);padding:10px 18px;border-radius:14px;background:rgba(0,0,0,.78);border:1px solid rgba(255,210,63,.5);color:#ffd23f;font:900 15px var(--f-body,Arial);letter-spacing:.04em;text-align:center;opacity:0;transition:opacity .35s;pointer-events:none;z-index:6;white-space:nowrap}
#vkBan small{display:block;font:600 12px var(--f-body,Arial);color:#e8e8e8;margin-top:3px;letter-spacing:.02em}#vkBan.warn{color:#ff9f43;border-color:rgba(255,159,67,.6)}`;
  document.head.appendChild(st);BN=document.createElement('div');BN.id='vkBan';(document.getElementById('hud')||document.body).appendChild(BN);BN.t=0}
function bannerShow(a,b,t,cls){if(!BN)return;const html=a+(b?'<small>'+b+'</small>':'');if(BN.html!==html){BN.html=html;BN.innerHTML=html}BN.className=cls||'';BN.t=Math.max(BN.t,t);BN.style.opacity=1}
function bannerStep(dt){if(!BN||BN.t<=0)return;BN.t-=dt;if(BN.t<=0)BN.style.opacity=0}

// ---------- 시골길 가로등 끄기: 엔진 가로등(기둥·등·빛 웅덩이 InstancedMesh) 가운데 마을 밖 것은 크기 0으로 (엔진은 그대로) ----------
function ruralLamps(X){const THREE=X.THREE,M=new THREE.Matrix4(),P=new THREE.Vector3(),Z=new THREE.Matrix4().makeScale(0,0,0);let off=0,keep=0;
  const isLamp=m=>{const c=m.material&&m.material.color&&m.material.color.getHex();return c===0x2c2635&&m.geometry.type==='CylinderGeometry'||c===0xffe2b8||c===0xff9a5c&&m.material.blending===THREE.AdditiveBlending};
  X.scene.traverse(m=>{if(!m.isInstancedMesh||!isLamp(m))return;
    for(let i=0;i<m.count;i++){m.getMatrixAt(i,M);P.setFromMatrixPosition(M);if(Math.hypot(P.x,P.z)>TOWN_R+60){m.setMatrixAt(i,Z);off++}else keep++}
    m.instanceMatrix.needsUpdate=true});
  CX.lamps={off,keep}}

// ---------- 엔진이 부르는 자리 ----------
CX.init=X=>{XA=X;const THREE=X.THREE;
  if(X.GROUND.walk)X.GROUND.walk.visible=false;   // 보도 바닥 대신 땅 그물
  ruralLamps(X);
  terrainInit(X);seaInit(X);auroraInit(THREE);SAMPLES=roadSamples(X);polesInit(X);signsInit(X);vpInit(X);sheepInit(X);bannerInit();
  // 교회 둔덕: 가운데는 평평하고 가장자리로 부드럽게 내려간다(길 쪽은 길 2m 앞에서 끝)
  for(const c of CX.churches){const M=c.mound,pos=[],col=[],idx=[],NR=8,NA=40,cc=new THREE.Color('#4f6338');
    for(let r=0;r<=NR;r++)for(let a=0;a<NA;a++){const an=a/NA*Math.PI*2,dx=Math.cos(an),dz=Math.sin(an);let R=M.r+r/NR*9;
      for(let k=0;k<20;k++){const d=X.roadD(M.x+dx*R,M.z+dz*R);if(d<-2)break;R*=.93}
      const t=r/NR,y=M.base+M.h*(1-t*t*(3-2*t))-.05,rr=r===0?M.r:R;pos.push(M.x+dx*rr,y,M.z+dz*rr);col.push(cc.r,cc.g,cc.b)}
    for(let r=0;r<NR;r++)for(let a=0;a<NA;a++){const i=r*NA+a,j=r*NA+(a+1)%NA;idx.push(i,j,i+NA,j,j+NA,i+NA)}
    const cap=pos.length/3;pos.push(M.x,M.base+M.h-.05,M.z);col.push(cc.r,cc.g,cc.b);for(let a=0;a<NA;a++)idx.push(cap,(a+1)%NA,a);
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(pos.filter((v,i)=>i%3!==1).map(v=>v/7),2));
    g.setIndex(idx);g.computeVertexNormals();const mm=(CX.terrainMat||new THREE.MeshLambertMaterial({vertexColors:true})).clone();mm.side=THREE.DoubleSide;X.scene.add(new THREE.Mesh(g,mm))}
  // 교회 밤 불빛
  for(const c of CX.churches){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:X.texGlow,color:0xffd9a0,transparent:true,opacity:.35,depthWrite:false}));sp.position.set(c.x,c.y+5,c.z);sp.scale.set(22,16,1);X.scene.add(sp);c.glow=sp}
  window.__vik={get kp(){return AUR.kp},get aurora(){return AUR.level},get sheep(){return {state:SH.state,n:SH.flock?SH.flock.count:0,hit:SH.hit,field:CX.fieldSheep,at:SH.state==='cross'?[Math.round(SH.cx),Math.round(SH.cz)]:null}},get wind(){return {w:windMS(),dir:X.ENV.wind&&X.ENV.wind.d,push:WD.push||0}},
    poles:()=>CX.poles,signs:()=>CX.signs,lamps:()=>CX.lamps,viewpoints:()=>VPG.pts.map(v=>({n:v.n,x:Math.round(v.x),z:Math.round(v.z),got:VPG.got.has(v.n)})),stacks:()=>CX.stacks,churches:()=>CX.churches.map(c=>({id:c.id,x:Math.round(c.x),z:Math.round(c.z),y:+c.y.toFixed(1)})),sun:h=>sunAt(h??X.localHour()),skyHour:h=>X.skyHour(h),tH,spawnSheep:()=>{SH.cd=0;SH.state='wait'},seeSign:i=>{const g=CX.signs[i];WARP=[g.rx-g.fx*30,g.rz-g.fz*30,Math.PI-Math.atan2(g.fx,g.fz)]},warp:(lo,la,deg)=>{const [x,z]=X.LL(lo,la);WARP=[x,z,(deg||0)*D2R]}}};   // warp: 시험용(차를 경위도로 옮김, 방향 도: 0 북 90 동)
// 집 재질은 건물보다 먼저 있어야 한다: 엔진은 건물을 init보다 먼저 만든다 → 첫 building 호출 때 만든다
const _b=CX.building;CX.building=(b,X)=>{if(!HB){XA=XA||X;const m=houseMats(X);HB={w:{p:[],n:[],c:[],u:[]},r:{p:[],n:[],c:[],u:[]},m};CX.tiledMats=[m.wall];
  CX.bigMats=[X.windowMat('#d8d8d2',X.WARM,.35,41),X.windowMat('#b9bdbf',X.WARM,.3,42),X.windowMat('#e8e4da',X.MIX,.32,43)];CX.flatRoof=new X.THREE.MeshLambertMaterial({color:0x3a3e44});CX.tiledMats.push(...CX.bigMats)}
  if(!TH&&T)terrainDecode();return _b(b,X)};
function terrainDecode(){const b64=s=>{const r=atob(s),u=new Uint8Array(r.length);for(let i=0;i<r.length;i++)u[i]=r.charCodeAt(i);return u};TH=new Int16Array(b64(T.h).buffer);TC=b64(T.c)}
CX.afterLandmarks=X=>{if(!HB)return;const THREE=X.THREE;
  for(const [B,m] of [[HB.w,HB.m.wall],[HB.r,HB.m.roof]]){if(!B.p.length)continue;const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(B.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(B.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(B.c,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(B.u,2));
    g.computeBoundingSphere();const hm=new THREE.Mesh(g,m);hm.renderOrder=1;X.scene.add(hm)}   // renderOrder 1: 엔진 묶기(색 정보를 버림)에서 빼기
  CX.houses=HB.w.p.length/18|0};
let WARP=null;
CX.tick=(dt,TK)=>{if(WARP){TK.warp(WARP[0],WARP[1],Math.PI-WARP[2]);WARP=null}sheepStep(dt,TK);windStep(dt,TK);vpStep(TK);bannerStep(dt);
  const n=XA.ENV.last?1-XA.ENV.last.day:0;for(const c of CX.churches)if(c.glow)c.glow.material.opacity=.4*n};
return CX;
})();
