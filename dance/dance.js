/* 댄스경연대회 엉덩이 춤(2026-12-13 사용자 요청 "새로운게임 댄스경연대회": 걸3 케이·베스·세리나가 옷을 바꿔 엉덩이 춤을 추고 평가받아 최고값을 찾음).
   Dance.load(인물 id, 모델 파일) → Promise(모델) / Dance.build(모델) → K / Dance.pose(K, t초, P, dt초)
   P = {speed: 1.40~1.70 (초당 흔드는 횟수, Hz), bounce: 0~1 (탄력도: 박자마다 출렁이며 튕기는 정도)}
   탄력도: 엉덩이 움직임(앞뒤 튕김·좌우 기울기·옆 밀기·위아래)을 용수철로 따라가게 한다. 0 = 부드럽게 바로 따라감, 1 = 박자마다 크게 넘쳤다가 출렁이며 돌아옴.
   기본 자세는 게임 베스 기술(index.html kayShake, HIPS 사용자 선택 B: 무릎 굽혀 앉고 상체 숙여 두 손을 무릎에)과 같다. lib/three.min.js가 먼저 있어야 한다 */
(function(){
const T=THREE,D=Math.PI/180,X=new T.Vector3(1,0,0),Y=new T.Vector3(0,1,0),Z=new T.Vector3(0,0,1);
const q1=new T.Quaternion(),q2=new T.Quaternion(),q3=new T.Quaternion(),v1=new T.Vector3(),v2=new T.Vector3();
const qa=(ax,r)=>q1.setFromAxisAngle(ax,r);
// 자세 값: sq 무릎 굽힘·ln 상체 숙임·pt 엉덩이 앞뒤 튕김·rl 좌우 기울기·tw 비틀기(도), sw 옆 밀기·bb 위아래(모델 단위, 케이 키 약 15.5)
const C={sq:36,ln:34,pt:15,rl:9,tw:6,sw:.32,bb:.42,hand:'knee'};
const cache={};
/* 케이 옷: index.html kayFit·kayModel과 같은 방식. fit={shape,tex,heels} → 티·반바지(와 noBase)를 빼고, 몸 삼각형 중 옷 속(hide)을 빼고, 옷 메시를 더함.
   치마는 무릎을 굽히면 깨지므로 index.html kaySkirt(골반·허벅지 무게 다시 나눔)를 그대로 옮겨 씀 */
/* 가운데 밑단은 골반 몫을 더 남김(CMID): 두 허벅지를 반반 따르면 다리를 벌릴 때 가운데가 가랑이로 끌려 올라가 접힘(2026-12-19 미도리댄스게임1, 미도리 칵테일) */const CMID=+(new URLSearchParams(location.search).get('cmid')||.7);
/* 두 다리를 한 통으로 감싸는 조각인가(2026-12-23 페이블37): 열린 테두리 가운데 골반 관절보다 아래에 있고 좌우 두 다리에 걸치며 그 조각의 맨 아래인 것(=밑단)이 있으면 치마.
   재킷·조끼(밑단이 골반 위), 스타킹·바지(다리마다 따로), 속살 조각(아래로 더 이어짐)은 아님 */
function isTube(m,hy,ln,hw,out){const P=m.pos,I=m.idx,K=new Map(),rep=new Int32Array(P.length);for(let i=0;i<P.length;i++){const k=Math.round(P[i][0]*1e3)+','+Math.round(P[i][1]*1e3)+','+Math.round(P[i][2]*1e3);let r=K.get(k);if(r==null){r=i;K.set(k,i)}rep[i]=r}
  const par=new Int32Array(P.length).map((_,i)=>i),fd=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x},ec=new Map(),N=P.length;
  for(let t=0;t<I.length;t+=3){const v=[rep[I[t]],rep[I[t+1]],rep[I[t+2]]];for(let e=0;e<3;e++){const a=v[e],b=v[(e+1)%3];if(a===b)continue;par[fd(a)]=fd(b);const k=a<b?a*N+b:b*N+a;ec.set(k,(ec.get(k)||0)+1)}}
  const cm=new Map();for(let i=0;i<N;i++)if(rep[i]===i){const r=fd(i),y=P[i][1];if(!(cm.get(r)<=y))cm.set(r,y)}
  const adj=new Map(),ad=(a,b)=>{let L=adj.get(a);if(!L)adj.set(a,L=[]);L.push(b)};for(const [k,c] of ec)if(c===1){const a=Math.floor(k/N),b=k%N;ad(a,b);ad(b,a)}
  const seen=new Set();for(const s of adj.keys()){if(seen.has(s))continue;const st=[s];seen.add(s);let n=0,sy=0,x0=9,x1=-9,y0=1e9;while(st.length){const u=st.pop(),p=P[u];n++;sy+=p[1];if(p[0]<x0)x0=p[0];if(p[0]>x1)x1=p[0];if(p[1]<y0)y0=p[1];for(const v of adj.get(u))if(!seen.has(v)){seen.add(v);st.push(v)}}
    if(n>=8&&sy/n<hy-.1*ln&&x0<-hw*.5&&x1>hw*.5&&cm.get(fd(s))>y0-.1*ln){if(!out)return true;out.push([fd(s),y0])}}if(out){out.fd=fd;out.rep=rep;return out.length>0}return false}
/* 치마 흔들림(2026-12-30 페이블39, 사용자 시안 승인 "네 가지 전부 적용" ③): 치마·원피스 밑단이 골반 움직임을 용수철로 늦게 따라감. 뼈·무게는 그대로 두고 꼭짓점 셰이더에서만 밀어서 치마 무게 고침(skirt·tubeSkirt)과 겹치지 않음.
   swayAttr: 치마 조각(밑단 고리가 두 다리를 한 통으로 감싸는 덩어리, isTube와 같은 기준)의 점마다 [밑단 쪽일수록 큰 세기, 몸 가운데에서 바깥 방향 x,z]. 엉덩이 관절 위는 0.
   셰이더: 민 방향 중 몸 안쪽으로 들어가는 몫은 버림(다리를 뚫지 않게 — 바깥·옆으로만 움직임). 시험: ?sway=0 끔, ?sway=2 두 배 */
const SWG=(x=>x?+x[1]:1)(/[?&]sway=([-\d.]+)/.exec(location.search));
const SWD=window.__swd=[];   /* 시험: 어느 조각이 왜 빠졌는지(콘솔에서 __swd) */
function swayAttr(M,m){if(!(SWG>0)||!m.idx||m.pants||/^(body|skin|heels|hair|eyes|brows|lashes|teeth|tongue|earrings|glasses|swords)$/.test(m.name))return null;
  const bh=n=>{const b=M.bones.find(b=>b.name===n);return b&&b.head},hL=bh('thigh_l'),hR=bh('thigh_r'),kL=bh('calf_l');if(!hL||!hR||!kL)return null;
  const hy=(hL[1]+hR[1])/2,ln=hy-kL[1],hw=Math.abs(hL[0]-hR[0])/2,cx=(hL[0]+hR[0])/2,cz=(hL[2]+hR[2])/2,P=m.pos,n=P.length;
  /* 바지·반바지는 밑단 고리가 다리마다 따로라 isTube에서 빠짐(가운데 점 세기는 몸에 붙는 통치마까지 빼서 쓰지 않음) */
  const L=[];if(!isTube(m,hy,ln,hw,L)){SWD.push(m.name+' 밑단 고리 없음');return null}const hem=new Map(L),A=new Float32Array(n*3),tight=m.tube?.45:1;let any=0;   // 몸에 붙는 통치마(승무원 치마)는 덜 흔들림
  for(let v=0;v<n;v++){const y0=hem.get(L.fd(L.rep[v]));if(y0==null)continue;const p=P[v],len=hy-y0;if(len<.12*ln||p[1]>=hy)continue;
    const t=Math.min(1,(hy-p[1])/len),dx=p[0]-cx,dz=p[2]-cz,r=Math.hypot(dx,dz)||1;A[3*v]=t*t*Math.min(1.8,len/(.6*ln))*tight;A[3*v+1]=dx/r;A[3*v+2]=dz/r;any=1}
  return any?A:null}
function swayMat(mat,M){if(mat.userData.sw)return;mat.userData.sw=1;const U=M.sway||(M.sway={a:{value:new T.Vector4()},b:{value:new T.Vector4()}});
  mat.onBeforeCompile=sh=>{sh.uniforms.uSwA=U.a;sh.uniforms.uSwB=U.b;sh.vertexShader='attribute vec3 aSw;uniform vec4 uSwA;uniform vec4 uSwB;\n'+sh.vertexShader.replace('#include <skinning_vertex>',`#include <skinning_vertex>
  if(aSw.x>0.){vec2 sn=aSw.yz,sd=uSwA.xz;sd-=sn*min(dot(sd,sn),0.);sd+=vec2(-sn.y,sn.x)*uSwA.w;sd+=sn*(uSwB.x+uSwB.z*sin(dot(sn,vec2(2.3,1.7))*3.+uSwB.y));transformed.xz+=sd*aSw.x;transformed.y+=aSw.x*uSwA.y;}`)};
  mat.customProgramCacheKey=()=>'sway'}
function skirt(M,O){const bi=n=>M.bones.findIndex(b=>b.name===n),pv=bi('pelvis'),tl=bi('thigh_l'),tr=bi('thigh_r'),ci=[bi('calf_l'),bi('calf_r')],sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),lp=(a,b,t)=>a+(b-a)*t;
  const hL=M.bones[tl].head,hR=M.bones[tr].head,kL=M.bones[ci[0]].head,hy=(hL[1]+hR[1])/2,ln=hy-kL[1],hw=Math.abs(hL[0]-hR[0])/2,sl=Math.sign(hL[0])||1,hz=(hL[2]+hR[2])/2;
  const OLD=/[?&]oldsk/.test(location.search);let any=0;for(const m of O.meshes){const SI=m.skinIndex,SW=m.skinWeight,P=m.pos,n=P.length;let skip=!!m.pants,cr=0,tube=false,low=false;   /* m.pants: 치마 아님(미도리 킥복싱 kbx 반바지·정강이) — 치마 무게 바꾸기·허벅지 다시 그리기 안 함 */
    if(!skip)for(let v=0;v<SI.length;v++)if(ci.includes(SI[v])&&SW[v]>.3&&P[v>>2][1]>kL[1]){skip=true;break}   // 무릎 위 점만 봄: 부츠가 붙은 옷(빈티지 드레스 mh2762)은 부츠의 종아리 무게 때문에 통째로 건너뛰어 밑단이 톱니로 깨졌음(2026-12-15)
    if(!skip){for(let v=0;v<n;v++)if(Math.abs(P[v][0])<.25&&P[v][2]>-.5&&P[v][2]<.8&&P[v][1]<hy)cr++;if(!OLD&&m.idx){tube=isTube(m,hy,ln,hw);if(tube)any=1;for(let v=0;v<n&&!low;v++)low=P[v][1]<hy-.03*ln}skip=cr>20}   /* 통치마면(몸에 붙는 승무원 치마처럼 무게는 안 바꾸더라도) 숨긴 허벅지 면 다시 그리기를 켬 */
    if(skip||(low&&!tube))continue;   /* 골반 아래로 내려오는데 통이 아닌 조각(스타킹·속살)은 치마 무게로 안 바꿈. 골반 위에서 끝나는 윗옷은 전처럼 바꿈 */const AI=SI.slice(),AW=SW.slice();let cnt=0;
    for(let v=0;v<n;v++){const o4=4*v;let q=0;const s4=[];for(let j=0;j<4;j++){const b=AI[o4+j];if(b===pv||b===tl||b===tr){q+=AW[o4+j];s4.push(j)}}
      if(q<.05)continue;cnt++;const x=P[v][0],y=P[v][1],z=P[v][2],fz=sm((z-hz+.1*ln)/(.3*ln)),H=sm((hy+lp(.05,.3,fz)*ln-y)/(lp(.5,.3,fz)*ln))*q*lp(CMID,1,sm(Math.abs(x)/(hw*.9))),shL=sm((sl*x+hw*.8)/(hw*1.6));
      for(const j of s4)AW[o4+j]=0;const free=s4.slice();for(let j=0;j<4&&free.length<3;j++)if(!free.includes(j)&&AW[o4+j]<.02){free.push(j);q+=AW[o4+j];AW[o4+j]=0}
      if(free.length<3){const lo=[0,1,2,3].filter(j=>!free.includes(j)).sort((a,b)=>AW[o4+a]-AW[o4+b]);while(free.length<3){const j=lo.shift();q+=AW[o4+j];AW[o4+j]=0;free.push(j)}}
      const Hq=Math.min(H,q),need=[pv,tl,tr],val=[q-Hq,Hq*shL,Hq*(1-shL)];free.slice(0,3).forEach((j,i)=>{AI[o4+j]=need[i];AW[o4+j]=val[i]})}
    if(cnt>50){m.skinIndex=AI;m.skinWeight=AW;if(OLD)any=1}}return any}   /* 예전에는 무게를 바꾼 조각이 하나라도 있으면(재킷·조끼·스타킹만 있어도) 켜져, 바지·반바지 옷에서 숨긴 허벅지 면이 다시 그려져 살이 뚫고 나왔음 */
/* 통치마(2026-12-18 어려운 일 32, 사용자 "치마가 쪼그릴 때 바지처럼 두 다리로 갈라짐", 메이 승무원 치마): 옷 파일의 메시에 tube:[높이,앞 z,뒤 골반 몫(없으면 0)]가 있으면
   ① 허벅지 몫을 좌우 반반으로(두 다리 평균을 따라 한 통으로 움직임 — 좌우를 자리로 나누면 다리마다 반쪽이 따라가 바지처럼 갈라짐)
   ② 치마 높이의 '높이' 비율 아래·앞쪽(z > 앞 z)은 골반 몫을 허벅지로 넘김(앞은 허벅지를 다 따라가야 무릎 굽힐 때 허벅지가 앞을 안 뚫고, 뒤는 골반 몫이 남아야 허벅지 뒤가 안 뚫음) */
const TBK=(x=>x?+x[1]:null)(/[?&]tbk=([-\d.]+)/.exec(location.search));
function tubeSkirt(M,O){const bi=n=>M.bones.findIndex(b=>b.name===n),pv=bi('pelvis'),tl=bi('thigh_l'),tr=bi('thigh_r'),sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);let hb=bi('skirt_tube_l');const hL=M.bones[tl].head,hR=M.bones[tr].head,hw=Math.abs(hL[0]-hR[0])/2,sl=Math.sign(hL[0])||1,cx=(hL[0]+hR[0])/2;
  for(const m of O.meshes){if(!m.tube)continue;if(hb<0&&!/[?&]notb/.test(location.search)){const h=[cx,(hL[1]+hR[1])/2,(hL[2]+hR[2])/2];hb=M.bones.length;for(const sd of ['l','r'])M.bones.push({name:'skirt_tube_'+sd,parent:'pelvis',head:h,tail:[h[0],h[1]-1,h[2]]})}const P=m.pos,n=P.length,SI=m.skinIndex.slice(),SW=m.skinWeight.slice(),[PC,FR,BK0=0]=m.tube,BK=TBK==null?BK0:TBK;let y0=1e9,y1=-1e9;for(const p of P){y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1])}
    for(let v=0;v<n;v++){const o4=4*v;let a=0,th=0;const ot=[];for(let j=0;j<4;j++){const b=SI[o4+j],w=SW[o4+j];if(b===pv)a+=w;else if(b===tl||b===tr)th+=w;else if(w>0)ot.push([b,w])}
      if(a+th<=0)continue;const mv=a*(1-sm((P[v][1]-(y0+(y1-y0)*PC))/((y1-y0)*.3)))*sm((P[v][2]-FR)/.6);a-=mv;th+=mv;{const lo=1-sm((P[v][1]-(y0+(y1-y0)*PC))/((y1-y0)*.3)),bk=BK*(a+th)*lo*(1-sm((P[v][2]-FR)/.6));if(a<bk){th-=bk-a;a=bk}}   /* BK: 뒤쪽 아래는 골반 몫이 적어도 이만큼(원래 승무원 치마는 밑단이 허벅지만 따라가 뒤 허벅지가 뚫음) */
      const wl=hb<0?.5:sm((sl*(P[v][0]-cx)+hw*1.2)/(hw*2.4)),o=(hb<0?[[pv,a],[tl,th/2],[tr,th/2]]:[[pv,a],[hb,th*wl],[hb+1,th*(1-wl)]]).concat(ot).sort((x,y)=>y[1]-x[1]).slice(0,4);let t=0;for(const e of o)t+=e[1];for(let j=0;j<4;j++){SI[o4+j]=o[j]?o[j][0]:0;SW[o4+j]=o[j]?o[j][1]/t:0}}
    m.skinIndex=SI;m.skinWeight=SW}}
/* 긴 드레스(베스 longtee) 종아리 깨짐(2026-12-13 사용자 "종아리깨짐개선"): 원래 무게는 무릎에서 허벅지→종아리가 1칸 만에 바뀌어 무릎을 굽히면 뒤쪽이 톱니로 찢어지고 종아리 살이 비침.
   골반·허벅지·종아리 몫의 합은 그대로 두고 위치로만 다시 나눔: 높이(엉덩이→골반·허벅지, 무릎 위 .3~아래 .3 허벅지 길이에서 허벅지→종아리, 뒤쪽은 .8까지 넓게 = 무릎 뒤 오금에 접혀 들지 않고 엉덩이→종아리로 한 판), 좌우(가운데 반반). 발 몫은 종아리로 넘김(밑단 톱니), 드레스 속 다리 살은 안 그림 */
function longW(M,m,body){const bi=n=>M.bones.findIndex(b=>b.name===n),pv=bi('pelvis'),TH=[bi('thigh_l'),bi('thigh_r')],CF=[bi('calf_l'),bi('calf_r')],FT=[bi('foot_l'),bi('foot_r')],LEG=[pv,...TH,...CF,...FT],sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
  const hL=M.bones[TH[0]].head,hR=M.bones[TH[1]].head,hy=(hL[1]+hR[1])/2,ky=M.bones[CF[0]].head[1],ln=hy-ky,hw=Math.abs(hL[0]-hR[0])/2,sl=Math.sign(hL[0])||1;
  const SI=m.skinIndex.slice(),SW=m.skinWeight.slice(),P=m.pos;let hem=1e9;
  for(let v=0;v<P.length;v++){const o=4*v;let q=0;for(let j=0;j<4;j++)if(LEG.includes(SI[o+j]))q+=SW[o+j];if(q<.05)continue;const y=P[v][1];if(y>hy+.1*ln)continue;if(y<hem)hem=y;
    const H=sm((hy+.05*ln-y)/(.45*ln)),fb=sm((M.bones[CF[0]].head[2]-.1-P[v][2])/.8),cw=(.3+.5*fb)*ln,Cf=sm((ky+.1*fb*ln+cw-y)/(2*cw)),lw=hw*(.8+.8*Cf)*(+(/[?&]ltw=([-\d.]+)/.exec(location.search)||[0,5])[1]),sL=sm((sl*P[v][0]+lw)/(2*lw));
    const oth=[];for(let j=0;j<4;j++)if(!LEG.includes(SI[o+j])&&SW[o+j]>0)oth.push([SI[o+j],SW[o+j]]);oth.sort((a,b)=>b[1]-a[1]);
    const need=Cf>0?[[TH[0],q*(1-Cf)*sL],[TH[1],q*(1-Cf)*(1-sL)],[CF[0],q*Cf*sL],[CF[1],q*Cf*(1-sL)]]:[[pv,q*(1-H)],[TH[0],q*H*sL],[TH[1],q*H*(1-sL)]];
    const keep=oth.slice(0,4-need.length);let lost=oth.slice(4-need.length).reduce((a,b)=>a+b[1],0);const all=need.concat(keep);if(lost)all[0][1]+=lost;
    for(let j=0;j<4;j++){SI[o+j]=all[j]?all[j][0]:0;SW[o+j]=all[j]?all[j][1]:0}}
  m.skinIndex=SI;m.skinWeight=SW;
  m._cut=(B,I)=>{const lw=v=>{let s=0;for(let j=0;j<4;j++)if(LEG.includes(B.skinIndex[4*v+j])&&B.skinIndex[4*v+j]!==pv)s+=B.skinWeight[4*v+j];return s},lo=hem+.08*ln,hi=hy-.3*ln,idx=[];   // 옷 속 다리 살 면 빼기(케이는 숨김 뒤 몸 면에도 씀)
    const ok=v=>lw(v)>.6&&B.pos[v][1]>lo&&B.pos[v][1]<hi;for(let t=0;t<I.length;t+=3){const a=I[t],b=I[t+1],c=I[t+2];if(ok(a)+ok(b)+ok(c)<1)idx.push(a,b,c)}return idx};
  if(body)body.idx=m._cut(body,body.idx)}
const UNDER=['offknit','bikiniwide','hoodie','cocktail'],SLV=['offknit'];   // 옷 속 살(<옷>_under.json, tools/dance_under_skin.py): 팔을 들면 드러나는 겨드랑이·위팔 살. 게임 옷 skin 조각에는 없음(어려운 일 20)
const TOPFLAT={midori:{cocktail:['cocktail',1,1.2,.45]}};   // 끈 없는 옷 윗단 펴기: 인물 → 옷 종류 → [옷 메시 이름, 세기, 띠 폭, 위로 섞는 폭] (아래 '끈 없는 옷 윗단 펴기')
const SMOOTH={hoodie:{},officer:{},kal:{},turtleneck:{body:1,col:[5.3,5.9],nk:.12},longtee:{tm:.3,col:[5.3,5.9],nk:.12}};   // 소매가 몸판과 한 조각인 옷: 어깨 둘레 무게 폄(sleevefix.js SleeveSmooth)
/* 기본 옷 반바지(hero_game.json shorts) 밑단 톱니: 밑단 점마다 골반·허벅지 몫이 제각각이라 엉덩이춤에서 밑단이 들쭉날쭉 찢기고 허벅지 살이 뚫고 나옴
   → 골반·허벅지 몫의 합은 그대로, 높이로만 다시 나눔(엉덩이 관절 위 a 허벅지 길이부터 아래 b까지 골반→그쪽 허벅지, 가운데는 반반) */
function shortsW(M,m,yb){const bi=n=>M.bones.findIndex(b=>b.name===n),pv=bi('pelvis'),tl=bi('thigh_l'),tr=bi('thigh_r'),sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),q0=(/[?&]sh=([-\d.,]+)/.exec(location.search)||[0,'.2,.5,.5'])[1].split(',').map(Number);
  const hL=M.bones[tl].head,hR=M.bones[tr].head,hy=(hL[1]+hR[1])/2,hz=(hL[2]+hR[2])/2,ln=hy-M.bones[bi('calf_l')].head[1],sl=Math.sign(hL[0])||1,SI=m.skinIndex,SW=m.skinWeight,P=m.pos;
  for(let v=0;v<P.length;v++){const o=4*v;let q=0;const oth=[];for(let j=0;j<4;j++){const b=SI[o+j];if(b===pv||b===tl||b===tr)q+=SW[o+j];else if(SW[o+j]>0)oth.push([b,SW[o+j]])}if(q<.05)continue;
    const H=sm((hy+q0[0]*ln-P[v][1])/(q0[1]*ln)),sL=sm((sl*P[v][0]+q0[2])/(2*q0[2])),all=[[pv,q*(1-H)],[tl,q*H*sL],[tr,q*H*(1-sL)]],k=sm((P[v][2]-hz+(+(/[?&]shz=([-\d.]+)/.exec(location.search)||[0,.6])[1]))/.5)*(yb==null?1:sm((P[v][1]-yb)/.5)),acc={};if(!(k>0))continue;   /* 앞쪽만(뒤 밑단은 원래 무게가 깨끗함) */
    for(const [b,w] of all)acc[b]=(acc[b]||0)+w*k;for(const [b,w] of oth)acc[b]=(acc[b]||0)+w*k;for(let j=0;j<4;j++)if(SW[o+j]>0)acc[SI[o+j]]=(acc[SI[o+j]]||0)+SW[o+j]*(1-k);
    const top=Object.entries(acc).sort((x,y)=>y[1]-x[1]).slice(0,4),t=top.reduce((a,x)=>a+x[1],0);for(let j=0;j<4;j++){SI[o+j]=top[j]?+top[j][0]:0;SW[o+j]=top[j]?top[j][1]/t:0}}}
/* 재킷 속옷 정리(승무원 유니폼·장교 군복, 2026-12-13 세리나비키니4): 엉덩이춤에서 ① 셔츠 뒤판이 재킷 등을 뚫고 흰 얼룩으로 비침 → 뒤판(재킷 뒷깃 윗단 아래)은 안 그림 ② 치마·바지 허리단이 재킷 밑단을 뚫고 구멍처럼 비침 → 재킷 밑단 위쪽 허리단을 몸 안쪽으로 조금 당김 */
const ACLC={mijin:[-30,.65,52]};   // 인물별 팔 들 때 쇄골 올림(hips.js·moves.js AUTOCL 기본 [-30,.35,28]). 미진은 어깨 위 살이 얇아 어깨 끝이 처져 보여 더 올림(2026-12-27 페이블38, 사용자 C 고름)
const TUCK={kal:['jacket','sshirt','skirt'],officer:['offjk','offsh','offpt']};
function tuck(O,[jk,sh,bt]){const f=n=>O.meshes.find(m=>m.name===n),J=f(jk),S=f(sh),B=f(bt),sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),q=(/[?&]tk=([\d.,]+)/.exec(location.search)||[0,'.12,.3'])[1].split(',').map(Number);
  if(S){let jt=-1e9;if(J)for(const p of J.pos)if(p[2]<0&&Math.abs(p[0])<.6&&p[1]>jt)jt=p[1];const I=S.idx,P=S.pos,k=[];for(let t=0;t<I.length;t+=3){const a=P[I[t]],b=P[I[t+1]],c=P[I[t+2]];if(!(a[2]<-.1&&b[2]<-.1&&c[2]<-.1&&Math.max(a[1],b[1],c[1])<jt-.05))k.push(I[t],I[t+1],I[t+2])}S.idx=k}
  if(J&&B){let hem=1e9,zc=0,n=0;for(const p of J.pos)if(p[1]<hem)hem=p[1];for(const p of B.pos)if(p[1]>hem){zc+=p[2];n++}zc/=Math.max(n,1);
    for(const p of B.pos){const g=1-q[0]*sm((p[1]-hem+.05)/q[1]);p[0]*=g;p[2]=zc+(p[2]-zc)*g}delete B.n}}
/* 바지 속 살(검정 슬랙스·와이드 팬츠·군복 바지, 2026-12-13 세리나비키니4): 엉덩이춤에서 엉덩이 옆 살이 바지를 뚫고 점으로 비침 → 바지 윗단 .5 아래~밑단 .5 위 사이의 살 면은 안 그림(바지가 늘 덮는 곳) */
const PANTS={brasuit:'bspants',bikiniwide:'bkpants',officer:'offpt'};
for(const k of ['dA','dC','dD','nA','nB','nD']){TUCK['uni_'+k]=['vest','offsh','offpt'];SMOOTH['uni_'+k]={};PANTS['uni_'+k]='offpt'}for(const k of ['dB','nC']){TUCK['uni_'+k]=['vest','sshirt','skirt'];SMOOTH['uni_'+k]={}}   // 메이 딜러·간호사복(2026-12-18 메이8): 장교복·승무원복을 나눠 만든 옷이라 같은 보정(재킷 → vest)
function inPants(O,name,pos,idx){const B=O.meshes.find(m=>m.name===name);if(!B)return idx;let lo=1e9,hi=-1e9;for(const p of B.pos){if(p[1]<lo)lo=p[1];if(p[1]>hi)hi=p[1]}lo+=.5;hi-=.5;const out=[],ok=v=>pos[v][1]>lo&&pos[v][1]<hi&&Math.abs(pos[v][0])<3;
  for(let t=0;t<idx.length;t+=3)if(!(ok(idx[t])&&ok(idx[t+1])&&ok(idx[t+2])))out.push(idx[t],idx[t+1],idx[t+2]);return out}
const DS=['shorts','tee','suit','skirt','gown','longtee','offjk','offpt','halter'];
/* 출렁이는 뼈 더하기(2026-12-15 댄스게임5 사용자: 세리나 가슴 뼈 새로 만들기 1번, "엉덩이도 살짝 흔들리기"). 모델 파일은 고치지 않고 불러올 때만:
   SOFT[인물] 가장 튀어나온 자리(apex, 모델 좌표 — 몸·옷 속 살에서 잼)에서 몸 안쪽(n) depth만큼 들어간 곳에 뼈를 두고, 그 둘레 R 안의 점(몸·옷 모두 같은 식이라 옷과 살이 함께 움직임)에
   wmax까지 무게를 줌(가운데에서 멀수록 부드럽게 줄고, 안쪽 반은 안 줌). 케이·베스 가슴은 원래 뼈가 있어 엉덩이만. 흔드는 건 index.html danceJig */
const SOFT={kay:{butt:1},midori:{butt:1,breast:1},eugene:{butt:1,breast:1},laura:{butt:1,breast:1},bess:{butt:[.471,1.121,-1.09]},ember:{butt:1,breast:1},mayparker:{butt:1,breast:1}},
  SOFTP={butt:{par:'pelvis',n:[0,0,1],depth:.6,R:1.05,w:.75},breast:{par:'spine_03',n:[0,0,-1],depth:.45,R:.8,w:.85}},
  SOFTA={butt:{r0:.3,R:.95,w:.7},breast:{r0:.5,R:1.1,w:.9}};   /* 자동 자리일 때 무게: 꼭짓점(apex)에서 r0까지 w 그대로, R까지 부드럽게 0 — 케이 MakeHuman 가슴 뼈 무게(꼭짓점 .5까지 .9, 1.1에서 0)를 본뜸 */
/* 값 1 = 자리를 그 모델 몸에서 자동으로 찾음(2026-12-20 사용자 "전원 가슴·엉덩이 흔들리는지 체크해서 수정": 메이 몸이 바뀌어 손으로 적은 자리가 가슴에 거의 안 닿았고, 케이·세리나·미도리 엉덩이 자리도 몸 밖으로 어긋나 있었음).
   보이는 몸(옷 속 살 skin, 없으면 body)에서 가슴은 spine_03 높이 안의 가장 앞 점, 엉덩이는 골반 둘레의 가장 뒤 점 */
function softApex(k,sg,M){const NO=['eyes','brows','lashes','hair','heels','shoes','glasses','earrings'];for(const bd of [M.meshes.find(m=>m.name==='skin'),M.meshes.find(m=>m.name==='body'),{pos:[].concat(...M.meshes.filter(m=>!NO.includes(m.name)).map(m=>m.pos))}]){const a=bd&&softApex1(k,sg,M,bd);if(a)return a}return null}   /* 옷 속 살(skin)에 그 자리가 없으면(바지 옷은 다리·엉덩이 살을 뺌) 바탕 몸에서, 그래도 없으면(세리나 장교복: 몸이 옷 밑을 잘라 냄) 옷 겉면에서 */
function softApex1(k,sg,M,bd){const bn=n=>M.bones.find(b=>b.name===n);let best=null,bv=-1e9;
  if(k==='breast'){const s3=bn('spine_03');for(const p of bd.pos){const x=p[0]*sg;if(x<.25||x>1.3||p[1]<s3.head[1]+.3||p[1]>s3.tail[1])continue;if(p[2]>bv){bv=p[2];best=p}}}
  else{const pv=bn('pelvis');for(const p of bd.pos){const x=p[0]*sg;if(x<.2||x>1.1||p[1]<pv.head[1]-.9||p[1]>pv.head[1]+.5)continue;if(-p[2]>bv){bv=-p[2];best=p}}}
  return best&&best.slice()}
function softBones(id,M){const S=SOFT[id],out=[];if(!S)return out;let bones=M.bones.slice();
  for(const k in S)for(const sg of [1,-1]){const name=k+'_'+(sg>0?'l':'r');if(bones.some(b=>b.name===name))continue;const q=SOFTP[k],a=S[k]===1?softApex(k,sg,M):[sg*S[k][0],S[k][1],S[k][2]];if(!a)continue;const c=a.map((v,i)=>v+q.n[i]*q.depth);
    bones.push({name,parent:q.par,head:c,tail:a});out.push(Object.assign({i:bones.length-1,a,c,n:q.n,R:q.R,w:q.w,sg},S[k]===1?{A:SOFTA[k]}:{}))}
  M.bones=bones;return out}
function softSkin(m,SB){if(!SB.length)return [m.skinIndex,m.skinWeight];const SI=Uint16Array.from(m.skinIndex),SW=Float32Array.from(m.skinWeight),P=m.pos;
  for(let v=0;v<P.length;v++){const p=P[v];for(const b of SB){const dx=p[0]-b.c[0],dy=p[1]-b.c[1],dz=p[2]-b.c[2];let w;
      const out=-(dx*b.n[0]+dy*b.n[1]+dz*b.n[2]);if(out<-.1)continue;
      if(b.A){if(p[0]*b.sg<0)continue;const da=Math.hypot(p[0]-b.a[0],p[1]-b.a[1],p[2]-b.a[2]);if(da>=b.A.R)continue;let x=da<=b.A.r0?1:1-(da-b.A.r0)/(b.A.R-b.A.r0);x=x*x*(3-2*x)*Math.min(1,(out+.1)/.3)*Math.min(1,p[0]*b.sg/.15);w=b.A.w*x}
      else{const d=Math.hypot(dx,dy,dz);if(d>=b.R)continue;let x=1-d/b.R;x=x*x*(3-2*x)*Math.min(1,(out+.1)/.3);w=b.w*x}if(w<.01)continue;
      const o=4*v;let k=0;for(let j=1;j<4;j++)if(SW[o+j]<SW[o+k])k=j;const fr=SW[o+k],rest=1-fr;for(let j=0;j<4;j++)if(j!==k)SW[o+j]=rest>1e-6?SW[o+j]*(1-w)/rest:(1-w)/3;SI[o+k]=b.i;SW[o+k]=w}}
  return [SI,SW]}
function load(id,file,fit){const BARE=!!(fit&&fit.bare);if(BARE&&!fit.shape)fit=null;   /* shape가 있으면(케이·세리나 mh140) 그 옷의 skin(옷 밑 몸)만 씀 */   /* BODY 모드(2026-12-19 사용자 요청): 옷·신발 메시를 빼고 맨몸으로 */
  const AC=(fit&&fit.acc)||[],key=id+'/'+file+'/'+(BARE?'bare':fit?fit.id:'')+'/'+AC.join(',');if(cache[key])return cache[key];const dir='../chars/'+id+'/';
  return cache[key]=Promise.all([fetch(dir+file).then(r=>r.json()),fit&&fit.shape!=='tee'?fetch(dir+'outfits/'+fit.shape+'.json').then(r=>r.json()):null,
    fit&&UNDER.includes(fit.shape)&&id!=='midori'&&id!=='mayparker'&&id!=='eugene'?fetch(dir+'outfits/'+fit.shape+'_under.json').then(r=>r.json()).catch(()=>null):null,
    Promise.all(AC.map(a=>fetch(dir+'outfits/acc/'+a+'.json').then(r=>r.json()).catch(()=>null)))]).then(([M0,O,U,A])=>new Promise((res,rej)=>{if(BARE){if(O){O.meshes=O.meshes.filter(m=>m.name==='skin');delete O.heel}for(const m of M0.meshes)if(m.feetIdx)m.idx=m.idx.concat(m.feetIdx)}if(O&&U){const sk=O.meshes.find(m=>m.name==='skin'),u=U.meshes[0],km={},re=[],ky=p=>Math.round(p[0]*1e3)+','+Math.round(p[1]*1e3)+','+Math.round((p[2]||0)*1e3)+';';   // 옷 속 살을 skin 조각에 이어 붙임(같은 자리 점은 하나로 → 빛이 이어짐)
      sk.pos.forEach((p,i)=>{km[ky(p)+ky(sk.uv[i])]=i});u.pos.forEach((p,i)=>{const k=ky(p)+ky(u.uv[i]);if(k in km)re[i]=km[k];else{re[i]=km[k]=sk.pos.length;sk.pos.push(p);sk.uv.push(u.uv[i]);for(let j=0;j<4;j++){sk.skinIndex.push(u.skinIndex[i*4+j]);sk.skinWeight.push(u.skinWeight[i*4+j])}}});
      for(const v of u.idx)sk.idx.push(re[v]);delete sk.n}
    const M={bones:M0.bones,meshes:M0.meshes,heel:BARE?null:(M0.heel||null),G:[]};if(ACLC[id])M.ACL=ACLC[id];if(!O&&id==='kay'&&!/[?&]nosh/.test(location.search)){const sh=M0.meshes.find(m=>m.name==='shorts');if(sh){shortsW(M0,sh);const bd=M0.meshes.find(m=>m.name==='body'),bw=/[?&]bw=([-\d.]+)/.exec(location.search);if(bd&&!/[?&]nobw/.test(location.search))shortsW(M0,bd,bw?+bw[1]:-1.5)}}if(O&&TUCK[fit.shape]&&!/[?&]notuck/.test(location.search))tuck(O,TUCK[fit.shape]);if(O&&PANTS[fit.shape]&&!/[?&]nopants/.test(location.search)){const sk=O.meshes.find(m=>m.name==='skin');if(sk)sk.idx=inPants(O,PANTS[fit.shape],sk.pos,sk.idx)}const SK=O&&(skirt(M0,O)||O.cover)&&!/[?&]nocov/.test(location.search);   /* O.cover: 치마가 아니어도 숨긴 허벅지 면을 다시 그림(메이 teeset — 숨김 목록이 반바지 밑단보다 아래까지라 안 그리면 밑단에 틈) */if(O&&!/[?&]notube/.test(location.search))tubeSkirt(M0,O);const MS=[];
    // 옷 깨짐 처리(2026-12-13 사용자 "옷깨짐 패치 및 개선", clothfix.js = Room1009과 같음): 어깨 둘레 몸 무게 펴기 + 옷은 가까운 몸 점의 편 무게를 받음.
    //  베스는 Room1009 엉덩이춤처럼 옷은 원래 무게(wA)로 되돌리고 몸만 폄, 분홍 드레스는 소매 밑 위팔 구멍 메움
    if(window.ClothFix&&!/[?&]nofix/.test(location.search)&&!(id==='ember'&&file==='bikini_game.json')&&!(fit&&fit.shape==='bikiniwide'))try{   // 세리나 회색 비키니는 빼 둠: 몸 무게 펴기가 맨팔을 각지게 하고 홀터 끈을 살 속에 묻음(2026-12-13 비키니수정)
      ClothFix.bessSmooth(M0);const BW=M0._MW&&M0._MW.body;
      if(id==='bess'){for(const m of M0.meshes)if(m.wA){m.skinIndex=m.wA[0];m.skinWeight=m.wA[1]}if(file==='longtee_game.json'&&!O&&!/[?&]nolong/.test(location.search))longW(M0,M0.meshes.find(m=>m.name==='longtee'),M0.meshes.find(m=>m.name==='body'));if(file==='longtee_game.json'&&window.SleeveSmooth&&/[?&]bl=/.test(location.search)){   /* 베스 롱드레스 어깨 펴기는 시험용(?bl=횟수,반경,소매끝,몸,깃)으로만: 어떤 값도 앞 어깨에 틈·뒤 소매 들뜸이 생겨 원래가 가장 나음(세리나비키니4) */const lt={meshes:[M0.meshes.find(m=>m.name==='longtee')]},bd=M0.meshes.find(m=>m.name==='body');const qb=(/[?&]bl=([\d.,]+)/.exec(location.search)||[0,'8,1.4,.3,0,0'])[1].split(',').map(Number);SleeveSmooth(M0,lt,qb[0],qb[1],{tm:qb[2],body:qb[3]});if(qb[4]){CollarFollow(M0,lt,5.3,5.9);bd.idx=NeckHide(M0,lt,bd,bd.idx,.12)}}if(file==='hero_game.json')ClothFix.bessArmFill(M0)}
      else if(O&&SLV.includes(fit.shape)&&window.SleeveFix&&SleeveFix(M0,O)){}   // 따로 떨어진 소매가 있는 옷(오프숄더 니트): 소매·몸판 무게를 따로 고침(어려운 일 20)
      else if(BW){for(const m of M0.meshes)if(!/^(body|eyes|brows|lashes|hair|earrings)$/.test(m.name))ClothFix.kayClothW(BW,m);if(O)for(const m of O.meshes)ClothFix.kayClothW(BW,m);const so=O&&SMOOTH[fit.shape];if(so&&window.SleeveSmooth){const q=/[?&]ss=([\d.]+),([\d.]+)/.exec(location.search),qc=/[?&]col=([\d.]+),([\d.]+)/.exec(location.search),qt=/[?&]tm=([\d.]+)/.exec(location.search);if(!q||+q[1])SleeveSmooth(M0,O,q?+q[1]:8,q?+q[2]:1.4,qt?Object.assign({},so,{tm:+qt[1]}):so);const cc=qc?[+qc[1],+qc[2]]:so.col;if(cc&&cc[1]>cc[0])CollarFollow(M0,O,cc[0],cc[1])}}}catch(e){console.warn('clothfix',e)}
    /* 끈 없는 옷 윗단 펴기(2026-12-20 페이블36, 미도리 칵테일 "두 팔 들면 윗단 옆 모서리가 겨드랑이로 뾰족하게 끌려 올라감"): 윗단 띠의 옷 점과, 그 옷에 가까운 몸 점(숨긴 면 경계 포함)의 팔·쇄골 무게를 같이 줄여 몸통으로 돌림.
       옷만 줄이면 숨긴 몸 자리가 비어 구멍이 나므로 몸도 같은 식으로 줄여 경계가 윗단과 같이 움직이게 함. 시험: ?tf=세기(0이면 끔),띠 폭,위로 섞는 폭 */
    if(O&&TOPFLAT[id]&&TOPFLAT[id][fit.shape]&&!/[?&]nofix/.test(location.search)){const q=(/[?&]tf=([-\d.,]+)/.exec(location.search)||[0,''])[1].split(',').filter(x=>x!=='').map(Number),T=TOPFLAT[id][fit.shape],S=q.length?q[0]:T[1],BAND=q[1]||T[2],UP=q[2]||T[3],dm=O.meshes.find(m=>m.name===T[0]),bd=M0.meshes.find(m=>m.name==='body');
      if(S>0&&dm&&bd){const nm=M0.bones.map(b=>b.name),ARM=nm.map(n=>/^(upperarm|lowerarm|clavicle)/.test(n)),sp=nm.indexOf('spine_03'),sm=t=>{t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)};let top=-1e9;for(const p of dm.pos)top=Math.max(top,p[1]);
        const cut=(m,i,k)=>{if(k<=0)return;const SI=m.skinIndex,SW=m.skinWeight;let a=0,o=0;for(let j=0;j<4;j++)(ARM[SI[4*i+j]]?a+=SW[4*i+j]:o+=SW[4*i+j]);if(a<=0)return;const fr=a*k;if(o>0){for(let j=0;j<4;j++)SW[4*i+j]*=ARM[SI[4*i+j]]?1-k:1+fr/o}else{let mj=0;for(let j=1;j<4;j++)if(SW[4*i+j]<SW[4*i+mj])mj=j;for(let j=0;j<4;j++)SW[4*i+j]*=1-k;SI[4*i+mj]=sp;SW[4*i+mj]+=fr}};
        const kd=[],ring=[];for(let i=0;i<dm.pos.length;i++){const y=dm.pos[i][1],k=S*sm((y-(top-BAND))/(BAND*.6));kd.push(k);if(k>0)ring.push(dm.pos[i])}
        for(let i=0;i<bd.pos.length;i++){const p=bd.pos[i];if(p[1]<top-BAND||p[1]>top+UP)continue;let d=1e9;for(const r of ring){const e=(r[0]-p[0])**2+(r[1]-p[1])**2+(r[2]-p[2])**2;if(e<d)d=e}d=Math.sqrt(d);cut(bd,i,S*sm((p[1]-(top-BAND))/(BAND*.6))*(1-sm((p[1]-top)/UP))*(1-sm((d-.15)/.35)))}
        for(let i=0;i<dm.pos.length;i++)cut(dm,i,kd[i])}}
    if((id==='kay'||id==='mayparker'||id==='midori'||id==='eugene')&&O&&fit.shape==='longtee'&&!/[?&]nolong/.test(location.search)){const lt=O.meshes.find(m=>m.name==='longtee');if(lt){const S0=(id==='mayparker'||id==='midori'||id==='eugene')&&lt.skinIndex.slice(),W0=S0&&lt.skinWeight.slice();longW(M0,lt,O.meshes.find(m=>m.name==='skin'));if(S0){const pz=M0.bones[M0.bones.findIndex(b=>b.name==='pelvis')].head[2]+(+(/[?&]ltz=([-\d.]+)/.exec(location.search)||[0,0])[1]);const TB=n=>M0.bones[M0.bones.findIndex(b=>b.name===n)].head[1],ty=TB('thigh_l')-(+(/[?&]lty=([-\d.]+)/.exec(location.search)||[0,.5])[1])*(TB('thigh_l')-TB('calf_l'));for(let v=0;v<lt.pos.length;v++)if(lt.pos[v][2]>pz&&lt.pos[v][1]>ty)for(let j=0;j<4;j++){lt.skinIndex[4*v+j]=S0[4*v+j];lt.skinWeight[4*v+j]=W0[4*v+j]}}}}   /* 메이·미도리(2026-12-17 메이5 "롱드레스 뒤 천 조각"): 케이 다리 무게를 뒤쪽 천에만(앞쪽까지 바꾸면 골반 앞에 살이 비침) */   // 케이 롱드레스 종아리 깨짐: 베스와 같은 다리 무게 고침(2026-12-15 댄스게임4)
    for(const m of M0.meshes){if(/_seat$/.test(m.name))continue;if(BARE&&!/^(body|eyes|brows|lashes|hair|teeth|tongue|earrings|glasses)$/.test(m.name))continue;if(id==='kay'&&m.name==='earrings'&&!m.tex)continue;if(m.name==='earrings'&&A.some(D=>D&&D.noEar))continue;
      if(O&&(m.name==='tee'||m.name==='shorts'||(O.noBase||[]).includes(m.name)))continue;let idx=m.idx;
      if(O&&m.name==='body'){const hd=new Uint8Array(idx.length/3),H=O.hide;for(let i=0;i<H.length;i+=2)hd.fill(1,H[i],H[i]+H[i+1]);
        if(SK&&!O.noCover){/* noCover: 몸에 붙는 반바지 옷(미도리 teeset)은 숨긴 허벅지 면을 다시 그리지 않음 — 다시 그리면 반바지 앞으로 살이 뚫고 나옴(2026-12-23 페이블36) */const DENSE=id==='midori'||id==='mayparker'||id==='eugene'||id==='laura';/* 촘촘한 몸 인물 */const bi=['thigh_l','thigh_r','calf_l','calf_r'].map(n=>M0.bones.findIndex(b=>b.name===n)),w=v=>{let a=0;for(let j=0;j<4;j++)if(bi.includes(m.skinIndex[4*v+j]))a+=m.skinWeight[4*v+j];return a},hy=M0.bones[bi[0]].head[1],lk=hy-M0.bones[bi[2]].head[1];let hem=9;   // 치마 속에 숨긴 허벅지 면을 다시 그림(Room1009 K.cover와 같음, skirt-fix 스킬): 엉덩이춤에서 밑단이 들리면 숨긴 면의 들쭉날쭉한 경계가 앞 가운데 톱니로 보였음
          for(const o of O.meshes)if(!/^(skin|heels)$/.test(o.name))for(const p of o.pos)if(p[1]<hem&&p[1]>hy-lk*1.05)hem=p[1];const yk=Math.max(hy-.4*lk,hem+.3*lk);
          const hz=M0.bones[bi[0]].head[2],kz=M0.bones[bi[2]].head[2],FR=/[?&]covall/.test(location.search)?0:DENSE,fr=q=>q[2]>hz+(kz-hz)*(hy-q[1])/lk;   /* 촘촘한 몸은 허벅지 앞쪽 절반만 다시 그림(카지노 kay.js cov.fr와 같음): 뒤쪽까지 그리면 몸에 붙는 치마(미도리 승무원 kal) 엉덩이 밑으로 살이 줄처럼 비침(2026-12-23 페이블37) */
          for(let t=0;t<hd.length;t++)if(hd[t]&&m.pos[m.idx[t*3]][1]<yk&&(!FR||fr(m.pos[m.idx[t*3]]))&&Math.min(w(m.idx[t*3]),w(m.idx[t*3+1]),w(m.idx[t*3+2]))>(DENSE?.3:.6))hd[t]=0;
          if(DENSE)for(let t=0;t<hd.length;t++)if(!hd[t]){const a=m.idx[t*3],b=m.idx[t*3+1],c=m.idx[t*3+2],P=m.pos;if(Math.max(P[a][1],P[b][1],P[c][1])<yk&&Math.min(P[a][1],P[b][1],P[c][1])>hem-.25*lk&&Math.max(Math.abs(P[a][0]),Math.abs(P[b][0]),Math.abs(P[c][0]))<.6&&Math.min(w(a),w(b),w(c))<=.3)hd[t]=1}   // 다리 사이에 혼자 떠 보이던 살 조각(숨김 목록 밖의 사타구니 면)도 숨김
          }   // 미도리는 .3: 촘촘한 몸은 허벅지 위쪽 무게가 골반과 넓게 섞여 .6으로는 숨긴 면이 안 돌아와 밑단 아래 허벅지에 톱니가 보였음(2026-12-17 어려운 일 29)

        idx=[];for(let t=0;t<hd.length;t++)if(!hd[t])idx.push(m.idx[t*3],m.idx[t*3+1],m.idx[t*3+2]);{const lt=(id==='kay'||id==='mayparker'||id==='midori'||id==='eugene')&&O.meshes.find(x=>x.name==='longtee');if(lt&&lt._cut)idx=lt._cut(m,idx)}if(PANTS[fit.shape]&&!/[?&]nopants/.test(location.search))idx=inPants(O,PANTS[fit.shape],m.pos,idx);if(window.NeckHide&&SMOOTH[fit.shape]&&SMOOTH[fit.shape].nk!=null&&!/[?&]nonk/.test(location.search))idx=NeckHide(M0,O,m,idx,SMOOTH[fit.shape].nk)}
      if(O&&m.name==='body'&&O.bodyFeet)idx=idx.concat(O.bodyFeet);/* bodyFeet: 하이힐 옷이면 몸에 채운 진짜 발 중 구두 밖 면(tools/heel_feet.py) */
      MS.push({m,idx,tex:m.tex,ds:!!m.alpha||DS.includes(m.name)})}
    if(O){M.heel=O.heel||null;M.meshes=M0.meshes.concat(O.meshes);for(const m of O.meshes)MS.push({m,idx:m.idx,tex:m.name==='skin'?'body.jpg':'outfits/'+(m.name==='heels'?(fit.heels||m.tex):typeof fit.tex==='object'?fit.tex[m.name]:fit.tex),ds:!!m.double})}
    // 소품(모자·목걸이·귀걸이·장갑, tools/dance_acc.py): 원래 무게 그대로 더함(2026-12-14 사용자 시안 A '춤마다 소품 무작위')
    for(const D of A)if(D&&D.squash){const [yc,k]=D.squash;for(const m of M0.meshes)if(m.name==='hair')m.pos=m.pos.map(p=>p[1]>yc?[p[0],yc+(p[1]-yc)*k,p[2]]:p)}   // 모자: 머리카락 윗부분을 눌러 모자를 뚫지 않게
    for(const D of A)if(D)for(const m of D.meshes){M.meshes=M.meshes.concat([m]);MS.push({m,idx:m.idx,tex:'outfits/acc/'+m.tex,ds:!!m.double})}
    const SB=softBones(id,M);
    const L=new T.TextureLoader(),MC={};let pend=1;const done=()=>{if(--pend===0)res(M)};
    for(const {m,idx,tex,ds} of MS){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(m.pos.flat(),3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv.flat(),2));g.setIndex(idx);
      if(m.n)g.setAttribute('normal',new T.Float32BufferAttribute(m.n,3));else g.computeVertexNormals();
      {const [SI,SW]=softSkin(m,SB);g.setAttribute('skinIndex',new T.Uint16BufferAttribute(SI,4));g.setAttribute('skinWeight',new T.Float32BufferAttribute(SW,4))}
      const sa=swayAttr(M0,m);if(sa)g.setAttribute('aSw',new T.Float32BufferAttribute(sa,3));
      const hair=m.name==='hair',k=tex+(ds?'|2':'');let mat=MC[k];
      if(!mat){pend++;const t=L.load(((id==='midori'||id==='mayparker'||id==='eugene')&&/^outfits\//.test(tex)?'../chars/kay/':dir)+tex,done,undefined,rej);t.encoding=T.sRGBEncoding;t.anisotropy=4;if(m.wrapU)t.wrapS=T.RepeatWrapping;   /* 그림판 좌우 끝을 넘는 면(game_uv_wrap_split.py) */
        mat=MC[k]=new T.MeshLambertMaterial({map:t,skinning:true,side:ds?T.DoubleSide:T.FrontSide,transparent:!!m.alpha&&!hair,alphaTest:hair?.55:m.alpha?(m.sheer?.02:.35):0,depthWrite:!m.alpha||hair,emissive:0x262626,emissiveMap:t});if(m.name==='heels'){mat.polygonOffset=true;mat.polygonOffsetFactor=-4;mat.polygonOffsetUnits=-40}/* 하이힐: 몸 진짜 발(bodyFeet)이 구두 입구에서 살과 겹치므로 구두를 조금 앞으로 당겨 그림(tools/heel_feet.py) */}
      if(sa)swayMat(mat,M);
      M.G.push({g,mat,order:m.order||0,name:m.name})}
    done()}))}
function build(M){const root=new T.Group(),B={},BD={},bones=[];
  for(const bd of M.bones){const bn=new T.Bone();BD[bd.name]=bd;const ph=bd.parent?BD[bd.parent].head:[0,0,0];bn.position.set(bd.head[0]-ph[0],bd.head[1]-ph[1],bd.head[2]-ph[2]);(bd.parent?B[bd.parent]:root).add(bn);if(!B[bd.name])B[bd.name]=bn;bones.push(bn)}   /* 같은 이름 뼈가 두 벌이면 첫 번째를 씀(케이 breast_l·r: 옷은 앞 것에 묶여 있어 뒤 것을 흔들면 안 보였음, 2026-12-19) */
  root.updateMatrixWorld(true);const sk=new T.Skeleton(bones),len=n=>{const b=BD[n];return Math.hypot(b.tail[0]-b.head[0],b.tail[1]-b.head[1],b.tail[2]-b.head[2])};
  for(const o of M.G){const me=new T.SkinnedMesh(o.g,o.mat);me.frustumCulled=false;me.name=o.name;me.renderOrder=o.order;root.add(me);me.updateMatrixWorld(true);me.bind(sk,me.matrixWorld)}
  let top=-1e9,bot=1e9;for(const m of M.meshes)if(m.name!=='swords')for(const p of m.pos){if(p[1]>top)top=p[1];if(p[1]<bot)bot=p[1]}
  return {root,B,py:B.pelvis.position.y,px:B.pelvis.position.x,LL:len('thigh_l')+len('calf_l'),top,bot,heel:M.heel||null,acl:M.ACL||null,s:null,sway:M.sway||null}}
// 팔 뼈 bn이 자식 cn 쪽으로 d(몸 기준 방향)를 가리키게(index.html aimBone과 같음)
function aim(K,bn,cn,d,wt){const b=K.B[bn],c=K.B[cn];K.root.updateMatrixWorld(true);b.getWorldPosition(v1);c.getWorldPosition(v2);
  const cur=v2.sub(v1).normalize(),tg=v1.set(d[0],d[1],d[2]).normalize().applyQuaternion(K.root.getWorldQuaternion(q3));
  q1.setFromUnitVectors(cur,tg);b.getWorldQuaternion(q2);q1.multiply(q2);b.parent.getWorldQuaternion(q3).invert();q3.multiply(q1);b.quaternion.slerp(q3,wt)}
// 용수철: 목표 x를 따라가는 값. 고유 박자 w(라디안/초), 감쇠비 z. 1/240초 간격으로 나눠 계산
function spring(S,k,x,w,z,dt){const s=S[k]||(S[k]={p:x,v:0});const n=Math.max(1,Math.round(dt*240)),h=dt/n;
  for(let i=0;i<n;i++){const a=w*w*(x-s.p)-2*z*w*s.v;s.v+=a*h;s.p+=s.v*h}return s.p}
const hit=(x,k)=>Math.tanh(k*x)/Math.tanh(k);   // 사인을 각지게(박자마다 탁 치고 머묾)
function pose(K,t,P,dt){const B=K.B,c=Object.assign({},C,P.c||{}),f=P.speed||1.55,e=Math.max(0,Math.min(1,P.bounce==null?.5:P.bounce)),in1=Math.min(1,t/0.8),ein=in1*in1*(3-2*in1);
  const S=K.s||(K.s={}),ph=t*f*2*Math.PI,w=2*Math.PI*f*2.4,z=1-.86*e;   // 용수철 박자는 춤 박자의 2.4배, 탄력도가 클수록 덜 멈춤
  const sh=1.6+3.4*(1-e);   // 탄력도가 낮으면 목표도 부드럽게, 높으면 각지게 쳐서 튕김이 보이게
  const pt=spring(S,'pt',hit(Math.sin(ph),sh),w,z,dt),rl=spring(S,'rl',hit(Math.sin(ph/2),sh*.6),w*.8,z,dt),
        sw=spring(S,'sw',Math.sin(ph/2),w*.7,Math.min(1,z+.2),dt),bb=spring(S,'bb',Math.abs(Math.sin(ph)),w,z,dt);
  const sq=c.sq*D*ein,ln=c.ln*D*ein,PT=c.pt*D*pt*ein,RL=c.rl*D*rl*ein,TW=c.tw*D*Math.sin(ph/2)*ein,SW=c.sw*sw*ein,BB=c.bb*bb*ein,LL=K.LL;
  B.pelvis.position.y=K.py-LL*(1-Math.cos(sq))-BB;B.pelvis.position.x=K.px+SW;
  B.pelvis.quaternion.setFromAxisAngle(Y,TW).multiply(qa(Z,RL)).multiply(q2.setFromAxisAngle(X,-PT));   // -PT: 엉덩이를 뒤로 내밂
  const la=Math.asin(Math.max(-.5,Math.min(.5,SW/LL)));
  for(const sd of ['l','r']){const sg=sd==='l'?1:-1;
    B['thigh_'+sd].quaternion.setFromAxisAngle(Z,-RL-la).multiply(qa(X,-sq+PT)).multiply(q2.setFromAxisAngle(Z,-sg*3*D));
    B['calf_'+sd].quaternion.setFromAxisAngle(X,2*sq);B['foot_'+sd].quaternion.setFromAxisAngle(X,-sq).multiply(qa(Z,la));
    if(K.heel){B['foot_'+sd].quaternion.multiply(qa(X,K.heel.foot*D));if(B['ball_'+sd])B['ball_'+sd].quaternion.setFromAxisAngle(X,-(K.heel.toe||K.heel.foot)*D)}}
  K.root.position.y=(K.y0||0)+(K.heel?K.heel.lift/.11:0);
  B.spine_01.quaternion.setFromAxisAngle(Z,-RL*.7).multiply(qa(X,ln*.6+PT*.8)).multiply(q2.setFromAxisAngle(Y,-TW*.6));
  B.spine_02.quaternion.setFromAxisAngle(Z,-RL*.3).multiply(qa(X,ln*.4));
  B.head.quaternion.setFromAxisAngle(Z,RL*.3).multiply(qa(X,-ln*.5));
  if(c.hand==='knee'){aim(K,'upperarm_r','lowerarm_r',[-.12,-.75,.65],ein);aim(K,'lowerarm_r','hand_r',[.05,-.95,.3],ein);aim(K,'upperarm_l','lowerarm_l',[.12,-.75,.65],ein);aim(K,'lowerarm_l','hand_l',[-.05,-.95,.3],ein)}
  // 가슴 출렁임: 몸통 흔들림을 용수철로 늦게 따라감(게임 kayJig보다 단순)
  if(B.breast_l){const j=spring(S,'bj',bb,w*1.3,.18+.3*(1-e),dt)-bb;for(const sd of ['l','r']){const bn=B['breast_'+sd];if(!bn.r0)bn.r0=bn.position.clone();bn.position.copy(bn.r0);bn.position.y+=j*.25*ein}}
  K.root.updateMatrixWorld(true);tube(K)}
/* 치마 흔들림 갱신(매 프레임, 자세를 다 잡은 뒤): 골반 자리·방향을 용수철이 늦게 따라가고, 그 처짐을 셰이더에 넘김 */
const _sw=new T.Vector3(),_sq=new T.Quaternion();
function sway(K,dt){const U=K.sway;if(!U)return;K.root.updateMatrixWorld(true);const B=K.B.pelvis;B.getWorldPosition(v1);B.getWorldQuaternion(q1);_sw.set(1,0,0).applyQuaternion(q1);const yaw=Math.atan2(-_sw.z,_sw.x),sc=K.root.getWorldScale(_sw).x||1;
  let s=K.sw;if(!s||!(dt>0)||dt>.2||s.q.distanceTo(v1)>3*sc){s=K.sw={q:v1.clone(),v:new T.Vector3(),y0:yaw,yu:0,ya:0,yv:0,t:0};if(!(dt>0))dt=0}
  let d=yaw-s.y0;d-=Math.round(d/(2*Math.PI))*2*Math.PI;s.yu+=d;s.y0=yaw;s.t+=dt;
  const n=Math.max(1,Math.round(dt*240)),h=dt/n,w=9,z=.2;for(let i=0;i<n&&dt>0;i++){s.v.x+=(w*w*(v1.x-s.q.x)-2*z*w*s.v.x)*h;s.v.y+=(w*w*(v1.y-s.q.y)-2*z*w*s.v.y)*h;s.v.z+=(w*w*(v1.z-s.q.z)-2*z*w*s.v.z)*h;s.q.addScaledVector(s.v,h);s.yv+=(w*w*(s.yu-s.ya)-2*z*w*s.yv)*h;s.ya+=s.yv*h}
  _sw.copy(s.q).sub(v1).divideScalar(sc).applyQuaternion(K.root.getWorldQuaternion(_sq).invert());const cl=x=>.9*Math.tanh(x/.9),tw=cl((s.ya-s.yu)*1.6),sp=Math.min(1,s.v.length()/sc/6);
  U.a.value.set(cl(_sw.x)*SWG,Math.max(0,cl(_sw.y))*.5*SWG,cl(_sw.z)*SWG,tw*SWG);U.b.value.set((Math.max(0,cl(_sw.y))*.6+Math.min(.5,tw*tw*.8))*SWG,s.t*9,.05*sp*SWG,0)}
function stand(K,t){const B=K.B,w=Math.sin(t*1.3+(K.ph||0));B.pelvis.position.set(K.px+.12*w,K.py,B.pelvis.position.z);B.pelvis.quaternion.setFromAxisAngle(Z,.02*w);
  for(const sd of ['l','r']){B['thigh_'+sd].quaternion.setFromAxisAngle(Z,-.02*w);B['calf_'+sd].quaternion.identity();B['foot_'+sd].quaternion.identity();
    if(K.heel){B['foot_'+sd].quaternion.setFromAxisAngle(X,K.heel.foot*D);if(B['ball_'+sd])B['ball_'+sd].quaternion.setFromAxisAngle(X,-(K.heel.toe||K.heel.foot)*D)}}
  K.root.position.y=(K.y0||0)+(K.heel?K.heel.lift/.11:0);B.spine_01.quaternion.setFromAxisAngle(Z,-.015*w);B.spine_02.quaternion.identity();B.head.quaternion.setFromAxisAngle(Z,.02*w);
  for(const s of ['l','r']){const g=s==='l'?1:-1;aim(K,'upperarm_'+s,'lowerarm_'+s,[.2*g,-1,.04],1);aim(K,'lowerarm_'+s,'hand_'+s,[.1*g,-1,.14],1)}
  K.root.updateMatrixWorld(true);tube(K)}
/* 통치마 뼈(2026-12-24 페이블37, 사용자 "승무원 치마 앞 밑단이 한쪽은 들리고 한쪽은 처짐"): 치마가 두 허벅지를 그대로 따라가면 다리의 옆 기울기·비틀림까지 따라 돌아
   뒤(골반을 따름)와 어긋나 밑단이 비뚤어짐 → 골반에 붙인 뼈 skirt_tube가 두 허벅지 평균의 앞뒤 굽힘은 돌려서, 옆 기울기는 돌리지 않고 옆으로 밀어서(기울이기 — 밑단 높이는 그대로, 다리는 치마 안에 남음) 따라가고,
   치마의 허벅지 몫은 이 뼈에 묶음(tubeSkirt). 자세 함수 끝마다 부름(pose·stand·hips.js·moves.js). ?notb 로 끔(예전처럼 두 허벅지 반반) */
const _tm=new T.Matrix4(),TUBE_ROLL=+(/[?&]tbr=([-\d.]+)/.exec(location.search)||[0,0])[1];   /* 옆 기울기 중 치마를 돌려서 따라가는 몫(0=밀기만). 올리면 앞 밑단이 더 수평이지만 앞 허벅지에 살 구멍 */
function tube(K){if(!K.B.skirt_tube_l)return;const a=K.B.thigh_l.quaternion,b=K.B.thigh_r.quaternion,g=a.dot(b)<0?-1:1;q1.set(g*a.x+b.x,g*a.y+b.y,g*a.z+b.z,g*a.w+b.w).normalize();
  v1.set(0,-1,0).applyQuaternion(q1);const th=Math.atan2(-v1.z,-v1.y),rz=TUBE_ROLL*Math.atan2(v1.x,Math.hypot(v1.y,v1.z)),ax=v1.x;
  const sl=Math.sign(K.B.thigh_l.position.x-K.B.thigh_r.position.x)||1;
  for(const sd of ['l','r']){const h=K.B['skirt_tube_'+sd];v1.set(0,-1,0).applyQuaternion(K.B['thigh_'+sd].quaternion);h.matrixAutoUpdate=false;const out=Math.max(0,(sd==='l'?sl:-sl)*(v1.x-ax))*(sd==='l'?sl:-sl);   /* 다리가 평균보다 바깥으로 벌어질 때만 그쪽 반을 더 밂(안으로 모일 때 따라가면 치마가 허벅지보다 좁아져 살이 뚫음) */
    h.matrix.makeRotationZ(rz).multiply(_tm.makeRotationX(th)).multiply(_tm.set(1,-(ax+out-TUBE_ROLL*ax),0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1)).setPosition(h.position);h.updateMatrixWorld(true)}}
window.Dance={load,build,pose,stand,aim,tube,sway,swayAttr,swayMat,C};/* swayAttr·swayMat: 카지노(casino/kay.js)도 같은 치마 흔들림을 씀 */
})();
