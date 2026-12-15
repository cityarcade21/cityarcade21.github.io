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
/* 웃음 올림(2026-12-15 댄스게임8 "슬프거나 화난 표정만 있고 무표정이나 즐거운 표정이 안 보임"): 세리나는 입꼬리 당김 unit이 옆으로만 당겨 웃어도 입꼬리가 안 올라감.
   입꼬리 당김이 가장 큰 점 둘레(입꼬리)를 위로, 그 위 볼을 조금 올리는 unit 'smile-up'을 몸 morph에 만들어 붙인다(입꼬리 당김 값과 같이 씀).
   FaceNorm.addSmile(meshMorph, pos(쉬는 자리 Float32Array), up, cheek) */
FaceNorm.addSmile=function(morph,pos,up,cheek){const U=morph['mouth-corner-puller'];if(!U||morph['smile-up'])return;
 let mx=0;const L=U.i.map((i,n)=>{const m=Math.hypot(U.d[3*n],U.d[3*n+1],U.d[3*n+2]);if(m>mx)mx=m;return [i,m]});
 const C=[[0,0,0,0],[0,0,0,0]];for(const [i,m] of L)if(m>mx*.6){const s=pos[3*i]>0?0:1;C[s][0]+=pos[3*i];C[s][1]+=pos[3*i+1];C[s][2]+=pos[3*i+2];C[s][3]++}
 const P=C.map(c=>[c[0]/c[3],c[1]/c[3],c[2]/c[3]]),hw=Math.abs(P[0][0]-P[1][0])/2,R=hw*1.1,RC=hw*1.3,sm=t=>t<=0?0:t>=1?1:t*t*(3-2*t);
 const I=[],D=[];for(let i=0;i<pos.length/3;i++){const x=pos[3*i],y=pos[3*i+1],z=pos[3*i+2],c=P[x>0?0:1];
  const dc=Math.hypot(x-c[0],(y-c[1])*1.3,z-c[2]),w1=sm(1-dc/R);   // 입꼬리
  const dk=Math.hypot(x-c[0]*1.25,y-(c[1]+hw*.9),(z-c[2])*.7),w2=sm(1-dk/RC);   // 볼
  const dy=up*hw*w1+cheek*hw*w2;if(dy>1e-5){I.push(i);D.push(c[0]*.06*w1*up,dy,-.15*dy)}}
 morph['smile-up']={i:I,d:D}};
