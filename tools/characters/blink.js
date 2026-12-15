/* 눈 깜빡임(2026-12-14 비키니10, 사용자 "말하는 사람 말고는 돌처럼 서 있어 어색" → 고개 돌리기·작은 움직임·깜빡임).
   게임용 인물 모델에는 눈꺼풀 뼈가 없어서, 입(mouth.js)처럼 몸(body) 점을 직접 옮긴다.
   눈 구멍 = 몸 면의 가장자리 변(삼각형 하나만 붙은 변) 가운데 눈알(eyes) 가운데 가까이 있는 고리. 고리의 위 줄(윗눈꺼풀 선)을 아래 줄까지 내리고,
   그 위 살은 멀어질수록 덜 내린다. 내린 점이 눈알 속으로 들어가지 않게 눈알 둘레 밖으로 민다. 위 속눈썹(lashes)도 같이 내린다.
   입(mouth.js)의 set이 눈가 점까지 원래 자리로 되돌리므로, 프레임마다 입 set 다음에 부른다(bl.force=1이면 0일 때도 씀).
   쓰는 법: const bl=Blink.setup(M,{body:bodyGeo,lashes:lashGeo}); bl.set(0 뜸 ~ 1 감음). 몸이 두 겹(수영복 고해상도 몸 bikini)이면 {name:'bikini',body:그 geometry}로 하나 더 만든다; Blink.at(t,seed) = 그 시각 감은 정도(2~5초마다 0.15초) */
(function(){
const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
function setup(M,geos){
  const mb=M.meshes.find(q=>q.name===(geos.name||'body')),me=M.meshes.find(q=>q.name==='eyes');if(!mb||!me||!geos.body)return null;
  const P=mb.pos,n=P.length,key=p=>Math.round(p[0]*5e3)+','+Math.round(p[1]*5e3)+','+Math.round(p[2]*5e3);
  // 눈알 두 개: x 부호로 나눠 가운데·반지름
  const eyes=[-1,1].map(s=>{const q=me.pos.filter(p=>Math.sign(p[0])===s);const c=[0,1,2].map(k=>q.reduce((a,p)=>a+p[k],0)/q.length);
    const r=Math.max(...q.map(p=>Math.hypot(p[0]-c[0],p[1]-c[1],p[2]-c[2])));return {s,c,r}});
  // 눈 구멍 고리: 눈알 가운데에서 가장 가까운 몸 점이 속한 덩어리(눈구멍 속 면, 삼각형 번호로 이어진 것)와 바깥 얼굴이 같은 자리에서 만나는 점들
  const par=new Int32Array(n).map((_,i)=>i),find=x=>{while(par[x]!==x){par[x]=par[par[x]];x=par[x]}return x};
  for(let t=0;t<mb.idx.length;t+=3){const a=find(mb.idx[t]);par[find(mb.idx[t+1])]=a;par[find(mb.idx[t+2])]=a}
  const at={};for(let i=0;i<n;i++)(at[key(P[i])]||(at[key(P[i])]=[])).push(i);
  const D=[],LD=[],o0b=geos.body.attributes.position.array.slice(),info=[];
  for(const E of eyes){const {c,r}=E;
    let ni=0,nd=1e9;for(let i=0;i<n;i++){const d=Math.hypot(P[i][0]-c[0],P[i][1]-c[1],P[i][2]-c[2]);if(d<nd){nd=d;ni=i}}const so=find(ni);
    const ring=[];for(const k in at){const L=at[k];if(L.some(i=>find(i)===so)&&L.some(i=>find(i)!==so)){const p=P[L[0]];if(Math.hypot(p[0]-c[0],p[1]-c[1])<2*r)ring.push(p)}}
    if(ring.length<6){info.push('ring '+ring.length);continue}
    const x0=Math.min(...ring.map(p=>p[0])),x1=Math.max(...ring.map(p=>p[0])),xc=(x0+x1)/2,hw=(x1-x0)/2,yc=ring.reduce((a,p)=>a+p[1],0)/ring.length;
    const line=up=>{const q=ring.filter(p=>up?p[1]>=yc:p[1]<yc).map(p=>[p[0],p[1]]).sort((a,b)=>a[0]-b[0]);return x=>{if(!q.length)return yc;if(x<=q[0][0])return q[0][1];for(let k=1;k<q.length;k++)if(x<=q[k][0]){const a=q[k-1],b=q[k];return b[0]-a[0]<1e-9?b[1]:a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])}return q[q.length-1][1]}};
    const yU=line(1),yL=line(0),open=Math.max(...ring.map(p=>p[1]))-Math.min(...ring.map(p=>p[1]));
    info.push(`eye ${E.s} ring ${ring.length} w ${(2*hw).toFixed(3)} open ${open.toFixed(3)}`);
    // 윗눈꺼풀 살: 눈 구멍 위쪽, 가로는 눈 폭 안, 위로 멀어질수록 덜 움직임
    for(let i=0;i<n;i++){const p=P[i],dx=(p[0]-xc)/hw;if(Math.abs(dx)>1.15||p[2]<c[2]-.1*r)continue;const u=yU(p[0]),du=p[1]-u;
      if(du<-.15*open||du>1.4*open)continue;const w=(1-sm(.0,1.4*open,du))*(1-sm(.75,1.15,Math.abs(dx)));if(w<.02)continue;
      const gap=Math.max(0,u-yL(p[0]));D.push(i,-w*gap*.97,w)}
    // 위 속눈썹
    if(geos.lashes){const ml=M.meshes.find(q=>q.name==='lashes');if(ml)ml.pos.forEach((p,i)=>{const dx=(p[0]-xc)/hw;if(Math.abs(dx)>1.3||p[1]<yc)return;const gap=Math.max(0,yU(p[0])-yL(p[0]));LD.push(i,-gap*.97*(1-sm(.9,1.3,Math.abs(dx))))})}
    E.xc=xc}
  const A=geos.body.attributes.position,LA=geos.lashes&&geos.lashes.attributes.position,o0l=LA&&LA.array.slice(),EZ=eyes;
  const bl={info,b:0,set(b){b=Math.min(1,Math.max(0,b||0));if(b===0&&bl.b===0&&!bl.force)return;bl.b=b;const a=A.array;
    for(let j=0;j<D.length;j+=3){const k=D[j]*3;let x=o0b[k],y=o0b[k+1]+D[j+1]*b,z=o0b[k+2];
      // 눈알 속으로 들어가지 않게: 눈알 가운데에서 반지름 1.04배 밖으로
      const E=EZ[x<0?0:1];if(E&&b>0){const vx=x-E.c[0],vy=y-E.c[1],vz=z-E.c[2],d=Math.hypot(vx,vy,vz),R=E.r*1.04;if(d<R&&vz>0){const zz=Math.sqrt(Math.max(0,R*R-vx*vx-vy*vy));if(zz>vz)z=E.c[2]+zz}}
      a[k]=x;a[k+1]=y;a[k+2]=z}
    A.needsUpdate=true;if(LA&&b===bl.lb)return;bl.lb=b;if(LA){const l=LA.array;for(let j=0;j<LD.length;j+=2){const k=LD[j]*3;l[k+1]=o0l[k+1]+LD[j+1]*b}LA.needsUpdate=true}}};
  bl.o0=o0b;bl.o0l=o0l;bl.nD=D.length/3;bl.nL=LD.length/2;info.push("lid "+bl.nD+" lash "+bl.nL);return bl}
// 시각 t에 감은 정도. seed마다 2~5초 간격(가끔 두 번 연달아), 한 번에 0.16초(빨리 감고 조금 천천히 뜸)
function at(t,seed){let s=(seed||1)*9301+49297,x=.3+((s%233280)/233280)*1.5;const rnd=()=>{s=(s*9301+49297)%233280;return s/233280};
  while(x<t+1){const d=t-x;if(d>=0&&d<.16)return d<.06?sm(0,.06,d):1-sm(.06,.16,d);x+=rnd()<.15?.28:2+rnd()*3}return 0}

/* 눈동자 돌리기(2026-12-14 비키니10 "시선처리"): 눈알(eyes) 점을 눈마다 맞춘 구의 가운데를 축으로 돌린다. 고개보다 먼저, 빨리 움직이는 데 쓴다.
   const ey=Blink.eyes(M,eyesGeo); ey.set(좌우 각도(도, +는 인물의 왼쪽=+x), 위아래 각도(도, +는 위)) */
function fit(q){const N=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]],y=[0,0,0,0];for(const p of q){const r=[2*p[0],2*p[1],2*p[2],1],b=p[0]*p[0]+p[1]*p[1]+p[2]*p[2];for(let a=0;a<4;a++){y[a]+=r[a]*b;for(let c=0;c<4;c++)N[a][c]+=r[a]*r[c]}}
  for(let i=0;i<4;i++)for(let k=i+1;k<4;k++){const f=N[k][i]/N[i][i];for(let c=i;c<4;c++)N[k][c]-=f*N[i][c];y[k]-=f*y[i]}const x=[0,0,0,0];for(let i=3;i>=0;i--){let s=y[i];for(let c=i+1;c<4;c++)s-=N[i][c]*x[c];x[i]=s/N[i][i]}return x.slice(0,3)}
function eyes(M,geo){const me=M.meshes.find(q=>q.name==='eyes');if(!me||!geo)return null;const A=geo.attributes.position,o0=A.array.slice(),side=me.pos.map(p=>p[0]>0?1:0),C=[0,1].map(s=>fit(me.pos.filter((p,i)=>side[i]===s)));
  // 눈알 점과 geometry 점의 차이(모양 바꿈이 들어간 경우)는 그대로 두고, 돌림 축만 맞춘 가운데를 씀
  const ey={y:0,p:0,set(yd,pd){if(Math.abs(yd-ey.y)<.05&&Math.abs(pd-ey.p)<.05)return;ey.y=yd;ey.p=pd;const a=A.array,cy=Math.cos(yd*Math.PI/180),sy=Math.sin(yd*Math.PI/180),cp=Math.cos(pd*Math.PI/180),sp=Math.sin(pd*Math.PI/180);
    for(let i=0;i<side.length;i++){const c=C[side[i]],k=i*3;let x=o0[k]-c[0],y=o0[k+1]-c[1],z=o0[k+2]-c[2];const y2=y*cp+z*sp,z2=-y*sp+z*cp;y=y2;z=z2;const x2=x*cy+z*sy,z3=-x*sy+z*cy;a[k]=x2+c[0];a[k+1]=y+c[1];a[k+2]=z3+c[2]}A.needsUpdate=true}};return ey}
const api={setup,at,eyes};if(typeof window!=='undefined')window.Blink=api;if(typeof module!=='undefined')module.exports=api;
})();
