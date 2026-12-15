/* 표정 법선(2026-12-15 댄스게임8 "세리나 표정 이미지 안어색개선"): 표정으로 얼굴 점이 움직이면 빛이 따라가게 법선을 고친다.
   예전 방법(눈 둘레 점만 computeVertexNormals)은 그 둘레 경계가 네모 얼룩으로, 얼굴 전체에 쓰면 uv 이음매에 줄이 생겼다.
   → 같은 자리 점(uv 이음매)을 하나로 묶어 면 법선을 모으고, 쉬는 얼굴에서 같은 방법으로 잰 값과의 차이만 원래 법선에 더한다.
   움직이지 않은 곳은 원래 법선 그대로라 경계가 생기지 않는다. FaceNorm.apply(geometry, morph(unit→{i,d}), p0(쉬는 자리)) */
window.FaceNorm={
 prep(g,morph,p0){const U=g.userData;if(U.FN)return U.FN;const S=new Set();for(const k in morph)for(const i of morph[k].i)S.add(i);
  const n=p0.length/3,key=new Map(),grp=new Int32Array(n);let G=0;for(let i=0;i<n;i++){const k=Math.round(p0[3*i]*2e3)+','+Math.round(p0[3*i+1]*2e3)+','+Math.round(p0[3*i+2]*2e3);let v=key.get(k);if(v===undefined){v=G++;key.set(k,v)}grp[i]=v}
  const SG=new Set();for(const i of S)SG.add(grp[i]);const ix=g.index.array,T=[];for(let t=0;t<ix.length;t+=3)if(SG.has(grp[ix[t]])||SG.has(grp[ix[t+1]])||SG.has(grp[ix[t+2]]))T.push(ix[t],ix[t+1],ix[t+2]);
  const F={S:[...S],grp,G,T:Int32Array.from(T),n0:Float32Array.from(g.attributes.normal.array)};F.r0=this.calc(F,p0);U.FN=F;return F},
 calc(F,p){const A=new Float32Array(F.G*3),T=F.T;for(let t=0;t<T.length;t+=3){const a=3*T[t],b=3*T[t+1],c=3*T[t+2];
   const ux=p[b]-p[a],uy=p[b+1]-p[a+1],uz=p[b+2]-p[a+2],vx=p[c]-p[a],vy=p[c+1]-p[a+1],vz=p[c+2]-p[a+2],nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nz=ux*vy-uy*vx;
   for(const q of [T[t],T[t+1],T[t+2]]){const j=3*F.grp[q];A[j]+=nx;A[j+1]+=ny;A[j+2]+=nz}}
  const R=new Float32Array(F.S.length*3);F.S.forEach((i,k)=>{const j=3*F.grp[i],l=Math.hypot(A[j],A[j+1],A[j+2])||1;R[3*k]=A[j]/l;R[3*k+1]=A[j+1]/l;R[3*k+2]=A[j+2]/l});return R},
 apply(g,morph,p0){const F=this.prep(g,morph,p0),R=this.calc(F,g.attributes.position.array),m=g.attributes.normal.array;
  F.S.forEach((i,k)=>{const x=F.n0[3*i]+R[3*k]-F.r0[3*k],y=F.n0[3*i+1]+R[3*k+1]-F.r0[3*k+1],z=F.n0[3*i+2]+R[3*k+2]-F.r0[3*k+2],l=Math.hypot(x,y,z)||1;m[3*i]=x/l;m[3*i+1]=y/l;m[3*i+2]=z/l});
  g.attributes.normal.needsUpdate=true}};
