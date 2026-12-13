// 손 메시 둥글게(어려운 일 23, 2026-12-14). scene15.js가 페이지에 넣는다: window.__HANDSMOOTH({side:'r',it:2,puff:0.006})
// 까닭: 게임 모델(chars/ember) 오른손은 삼각형 525개뿐이라 가까운 장면(pov·palm)에서 손끝이 각지고 뾰족해 보임
// 방법: 손뼈(hand·thumb·index·middle·ring·pinky) 무게가 0.5 넘는 삼각형만 골라 자리가 같은 꼭짓점을 하나로 묶고 Loop 나누기를 it번 함
//  - 손목 쪽 가장자리 꼭짓점은 그대로 두고 가장자리 변의 가운데 점은 곧은 가운데에 둠(나누지 않은 팔 쪽 면과 틈이 안 생김)
//  - UV는 모서리마다 곧게 섞고(이음매 유지), 피부 무게는 두 끝 평균, 법선은 묶은 꼭짓점에서 다시 계산(이음매에서도 매끈)
//  - puff: Loop 나누기는 살이 조금 마르므로 법선 쪽으로 그만큼 부풀림(모델 단위)
// 찍을 때만 메모리에서 바꾸며 게임 파일은 건드리지 않는다
window.__HANDSMOOTH=(o)=>{o=o||{};const {T,P}=window.__GP,K=P[0].K,side=o.side||'r',IT=o.it??2,PUFF=o.puff??0.006;
 const hb=new Set(Object.keys(K.B).filter(n=>n.endsWith('_'+side)&&/^(hand|thumb|index|middle|ring|pinky)/.test(n)).map(n=>K.B[n]));
 let done=0;K.root.traverse(me=>{if(!me.isSkinnedMesh||done)return;const g=me.geometry,A=g.attributes,sk=me.skeleton,si=A.skinIndex.array,sw=A.skinWeight.array,ps=A.position.array,uv=A.uv.array,nr=A.normal.array,ix=g.index.array,n0=A.position.count;
  const hw=i=>{let w=0;for(let q=0;q<4;q++)if(hb.has(sk.bones[si[i*4+q]]))w+=sw[i*4+q];return w>.5};
  const isH=new Uint8Array(n0);let hc=0;for(let i=0;i<n0;i++)if(hw(i)){isH[i]=1;hc++}if(!hc)return;
  const keep=[],tri=[];for(let t=0;t<ix.length;t+=3){if(isH[ix[t]]&&isH[ix[t+1]]&&isH[ix[t+2]])tri.push(ix[t],ix[t+1],ix[t+2]);else keep.push(ix[t],ix[t+1],ix[t+2])}
  // 묶기
  const wid=new Map(),key=i=>ps[i*3].toFixed(4)+','+ps[i*3+1].toFixed(4)+','+ps[i*3+2].toFixed(4);
  let V=[],WT=[],FX=[],ON=[];   // V 자리, WT 뼈→무게, FX 고정(가장자리), ON 원래 법선
  const used=new Set(keep);const w2=new Map();
  const wv=i=>{const k=key(i);let w=w2.get(k);if(w==null){w=V.length;w2.set(k,w);V.push([ps[i*3],ps[i*3+1],ps[i*3+2]]);const m={};for(let q=0;q<4;q++)if(sw[i*4+q]>0)m[si[i*4+q]]=(m[si[i*4+q]]||0)+sw[i*4+q];WT.push(m);FX.push(0);ON.push([nr[i*3],nr[i*3+1],nr[i*3+2]])}if(used.has(i))FX[w]=1;return w};
  let F=[],C=[];   // F 묶은 꼭짓점 3개씩, C 모서리 UV [u,v] 3개씩
  for(let t=0;t<tri.length;t+=3){for(let k=0;k<3;k++){const i=tri[t+k];F.push(wv(i));C.push([uv[i*2],uv[i*2+1]])}}
  // 팔 쪽 면이 같은 자리의 다른 꼭짓점(UV 이음매)을 쓰는 경우도 고정
  const kk=new Set();for(const i of used)if(isH[i])kk.add(key(i));for(const [k,w] of w2)if(kk.has(k))FX[w]=1;
  const ek=(a,b)=>a<b?a*1e6+b:b*1e6+a;
  for(let it=0;it<IT;it++){const nV=V.length,E=new Map();   // 변 → {a,b,opp[],m}
   for(let t=0;t<F.length;t+=3)for(let k=0;k<3;k++){const a=F[t+k],b=F[t+(k+1)%3],c=F[t+(k+2)%3],e=ek(a,b);let r=E.get(e);if(!r){r={a,b,opp:[],m:-1};E.set(e,r)}r.opp.push(c)}
   const nb=Array.from({length:nV},()=>[]),bd=new Uint8Array(nV);for(const r of E.values()){nb[r.a].push(r.b);nb[r.b].push(r.a);if(r.opp.length!=2){bd[r.a]=1;bd[r.b]=1}}
   const NV=V.map((p,i)=>{if(FX[i]||bd[i])return p.slice();const n=nb[i].length,be=n==3?3/16:3/(8*n),q=[p[0]*(1-n*be),p[1]*(1-n*be),p[2]*(1-n*be)];for(const j of nb[i]){q[0]+=V[j][0]*be;q[1]+=V[j][1]*be;q[2]+=V[j][2]*be}return q});
   for(const r of E.values()){const a=V[r.a],b=V[r.b];let p;if(r.opp.length==2&&!(FX[r.a]&&FX[r.b])){const c=V[r.opp[0]],d=V[r.opp[1]];p=[0,1,2].map(k=>.375*(a[k]+b[k])+.125*(c[k]+d[k]))}else p=[0,1,2].map(k=>.5*(a[k]+b[k]));
    r.m=NV.length;NV.push(p);const m={};for(const s of [WT[r.a],WT[r.b]])for(const k in s)m[k]=(m[k]||0)+s[k]*.5;WT.push(m);FX.push(FX[r.a]&&FX[r.b]&&r.opp.length!=2?1:0);ON.push([0,1,2].map(k=>ON[r.a][k]+ON[r.b][k]))}
   const NF=[],NC=[];for(let t=0;t<F.length;t+=3){const a=F[t],b=F[t+1],c=F[t+2],ab=E.get(ek(a,b)).m,bc=E.get(ek(b,c)).m,ca=E.get(ek(c,a)).m,ua=C[t],ub=C[t+1],uc=C[t+2],md=(x,y)=>[(x[0]+y[0])/2,(x[1]+y[1])/2],uab=md(ua,ub),ubc=md(ub,uc),uca=md(uc,ua);
    NF.push(a,ab,ca, ab,b,bc, ca,bc,c, ab,bc,ca);NC.push(ua,uab,uca, uab,ub,ubc, uca,ubc,uc, uab,ubc,uca)}
   V=NV;F=NF;C=NC}
  // 법선(묶은 꼭짓점, 넓이 가중)
  const N=V.map(()=>[0,0,0]);for(let t=0;t<F.length;t+=3){const a=V[F[t]],b=V[F[t+1]],c=V[F[t+2]],u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],w=[c[0]-a[0],c[1]-a[1],c[2]-a[2]],n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]];for(const i of [F[t],F[t+1],F[t+2]]){N[i][0]+=n[0];N[i][1]+=n[1];N[i][2]+=n[2]}}
  for(let i=0;i<V.length;i++){const n=FX[i]?ON[i]:N[i],l=Math.hypot(n[0],n[1],n[2])||1;N[i]=[n[0]/l,n[1]/l,n[2]/l];if(!FX[i]&&PUFF){V[i][0]+=N[i][0]*PUFF;V[i][1]+=N[i][1]*PUFF;V[i][2]+=N[i][2]*PUFF}}
  // 새 꼭짓점(묶은 꼭짓점 + UV)
  const vm=new Map(),nP=[],nU=[],nN=[],nI=[],nW=[],nx=[];
  for(let t=0;t<F.length;t++){const w=F[t],u=C[t],k=w+'|'+u[0].toFixed(5)+'|'+u[1].toFixed(5);let j=vm.get(k);if(j==null){j=n0+nP.length/3;vm.set(k,j);nP.push(...V[w]);nU.push(u[0],u[1]);nN.push(...N[w]);
    const e=Object.entries(WT[w]).sort((a,b)=>b[1]-a[1]).slice(0,4),s=e.reduce((x,y)=>x+y[1],0)||1;for(let q=0;q<4;q++){nI.push(e[q]?+e[q][0]:0);nW.push(e[q]?e[q][1]/s:0)}}nx.push(j)}
  const tot=n0+nP.length/3,cat=(a,b,Ty)=>{const r=new Ty(a.length+b.length);r.set(a);r.set(b,a.length);return r};
  g.setAttribute('position',new T.BufferAttribute(cat(ps,nP,Float32Array),3));g.setAttribute('uv',new T.BufferAttribute(cat(uv,nU,Float32Array),2));g.setAttribute('normal',new T.BufferAttribute(cat(nr,nN,Float32Array),3));
  g.setAttribute('skinIndex',new T.BufferAttribute(cat(si,nI,Uint16Array),4));g.setAttribute('skinWeight',new T.BufferAttribute(cat(sw,nW,Float32Array),4));
  g.setIndex(new T.BufferAttribute(new (tot>65535?Uint32Array:Uint16Array)(keep.concat(nx)),1));done=1;
  console.log('handsmooth',JSON.stringify({side,verts:hc,tris:tri.length/3,newVerts:nP.length/3,newTris:nx.length/3,fixed:FX.reduce((a,b)=>a+b,0)}))})};
