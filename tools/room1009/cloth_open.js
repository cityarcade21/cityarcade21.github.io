// 옷 앞자락 벌리기 일반판(2026-12-17 룸1009호12, 사용자 "파자마나 로브는 벌려서 보여줄 수 있는지?" → 후보 A~D). coat_open.js(릴스3 세리나 코트)와 같은 방법을
//  옷마다 값(O)을 주어 씀: 몸통 뼈에 붙은 앞쪽 점(높이 Y0~Y1에서 켜지고 Y2~Y3에서 꺼짐, 옆 HX 안쪽)을 옆구리 세로축(x=±HX, z=HZ)을 돌쩌귀 삼아 바깥 앞으로 MAX도 돌리고 SLIDE만큼 옆으로 밂.
//  HH: 돌쩌귀 x(0이면 몸통 가운데 세로축 → 앞자락이 몸을 따라 옆으로 감겨 감, 가운·잠옷), W0~W1: 무게가 줄어드는 옆 자리(소매·옆구리는 그대로)
//  ClothOpen.prep(옷 조각 mesh, 뼈 이름 배열, O) → C,  ClothOpen.set(C, 0~1)
window.ClothOpen=(()=>{const TORSO=/^(pelvis|spine_0[123]|clavicle_[lr]|neck_01|breast_[lr])$/,sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
 function prep(mesh,names,O){const g=mesh.geometry,pos=g.attributes.position,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,n=pos.count,base=Float32Array.from(pos.array),wt=new Float32Array(n),side=new Int8Array(n);
  for(let i=0;i<n;i++){let best=-1,bw=-1;for(let k=0;k<4;k++){const w=sw.array[i*4+k];if(w>bw){bw=w;best=si.array[i*4+k]}}
   const x=base[i*3],y=base[i*3+1],z=base[i*3+2];if(!TORSO.test(names[best]||''))continue;
   const wy=sm(O.Y0,O.Y1,y)*(1-sm(O.Y2,O.Y3,y)),wz=sm(O.Z0??-.3,O.Z1??.5,z),wx=1-sm(O.W0??(O.HX-.2),O.W1??(O.HX+.4),Math.abs(x));wt[i]=wy*wz*wx;side[i]=x>=0?1:-1}
  const ix=g.index,idx0=Uint32Array.from(ix.array),cut=Uint32Array.from(idx0);   // 가운데를 가로지르는 삼각형은 벌릴 때 지움(CUT)
  for(let t=0;t<cut.length;t+=3){const a=cut[t],b=cut[t+1],c=cut[t+2];if(Math.max(wt[a],wt[b],wt[c])>.02&&!(side[a]===side[b]&&side[b]===side[c]))cut[t]=cut[t+1]=cut[t+2]=a}
  const m0=mesh.material;mesh.material=Array.isArray(m0)?m0.map(m=>{m=m.clone();m.side=2;return m}):Object.assign(m0.clone(),{side:2});   // 양면: 벌린 자락 안쪽이 뚫려 보이지 않게
  return {mesh,g,pos,base,wt,side,ix,idx0,cut,O,o:0}}
 function set(C,o){const {pos,base,wt,side,O}=C,a=pos.array;
  for(let i=0;i<wt.length;i++){const i3=i*3;if(!wt[i]){a[i3]=base[i3];a[i3+1]=base[i3+1];a[i3+2]=base[i3+2];continue}
   const s=side[i],f=s*o*wt[i]*O.MAX*Math.PI/180,hx=s*(O.HH??O.HX),dx=base[i3]-hx,dz=base[i3+2]-O.HZ,c=Math.cos(f),sn=Math.sin(f);
   a[i3]=hx+dx*c+dz*sn+s*O.SLIDE*o*wt[i];a[i3+1]=base[i3+1];a[i3+2]=O.HZ-dx*sn+dz*c;if(O.KZ)a[i3+2]=Math.max(a[i3+2],base[i3+2]-O.KZ*0)}   // KZ: 자락이 원래보다 몸 쪽으로 들어가지 않게(가운 목선 귀퉁이에 몸이 뚫고 나오던 것)
  const want=o>0&&O.CUT?C.cut:C.idx0;if(C.ix.array.length===want.length)C.ix.array.set(want);C.ix.needsUpdate=true;pos.needsUpdate=true;C.g.computeVertexNormals();C.o=o}
 // 자락 끝 점: 그 쪽(s ±1)에서 무게가 큰 점 중 높이 gy에 가깝고 가운데에 가장 가까운 점(벌어진 자락 끝, 손이 쥘 곳)
 function edge(C,s,gy){let bi=-1,bx=1e9;for(let i=0;i<C.wt.length;i++){if(C.side[i]!==s||C.wt[i]<.6)continue;const d=Math.abs(C.base[i*3+1]-gy)*3+Math.abs(C.base[i*3]);if(d<bx){bx=d;bi=i}}return bi}
 // 그 점의 지금 세계 자리(뼈 변형 포함)
 function world(C,i,v){v.fromBufferAttribute(C.pos,i);(C.mesh.applyBoneTransform||C.mesh.boneTransform).call(C.mesh,i,v);return C.mesh.localToWorld(v)}
 // 끌어올리기(2026-12-17 룸1009호13, 사용자 "크롭티를 잡아 끌어올려서 가슴을 보여줄 수 있는지"): 앞자락(z 앞쪽)의 밑단~H2 사이를 위로 모아 밑단이 H에 오게 함.
 //  올라가는 동안 천은 그 높이의 원래 옷 앞면(가장 앞 z)보다 BZ만큼 앞에 있게 해 몸을 뚫지 않음. O = {H, H2, BZ, Z0, Z1}
 function liftPrep(mesh,O){const g=mesh.geometry,pos=g.attributes.position,n=pos.count,base=Float32Array.from(pos.array),wf=new Float32Array(n);let ymin=1e9;
  const G=new Map(),key=(x,y)=>Math.round(x*10)+','+Math.round(y*10);
  for(let i=0;i<n;i++){const x=base[i*3],y=base[i*3+1],z=base[i*3+2];ymin=Math.min(ymin,y);wf[i]=sm(O.Z0??-.4,O.Z1??.5,z);if(z>0){const k=key(x,y);if(!(G.get(k)>z))G.set(k,z)}}
  const front=(x,y)=>{let m=-1e9;for(let dx=-1;dx<=1;dx++)for(let dy=-1;dy<=1;dy++){const v=G.get((Math.round(x*10)+dx)+','+(Math.round(y*10)+dy));if(v>m)m=v}return m};
  const m0=mesh.material;mesh.material=Array.isArray(m0)?m0.map(m=>{m=m.clone();m.side=2;return m}):Object.assign(m0.clone(),{side:2});
  return {mesh,g,pos,base,wf,O,ymin,front,o:0,lift:1}}
 function liftSet(C,o){const {pos,base,wf,O,ymin}=C,a=pos.array,H=O.H,H2=O.H2??O.H+.35;
  for(let i=0;i<wf.length;i++){const i3=i*3,x=base[i3],y=base[i3+1],z=base[i3+2],w=wf[i]*o;if(w<=0||y>=H2){a[i3]=x;a[i3+1]=y;a[i3+2]=z;continue}
   const y1=H+(y-ymin)/(H2-ymin)*(H2-H),yy=y+(y1-y)*w;let zz=z;if(z>0){const f=C.front(x,yy);if(f>-1e8)zz=Math.max(z,f+(O.BZ??.05)*w)}
   a[i3]=x;a[i3+1]=yy;a[i3+2]=zz}
  pos.needsUpdate=true;C.g.computeVertexNormals();C.o=o}
 // 밑단 쥘 점: 앞쪽(z>.5)에서 가장 아래, 옆 x가 sx에 가까운 점
 function hem(C,s,sx){let bi=-1,bx=1e9;for(let i=0;i<C.wf.length;i++){const x=C.base[i*3],y=C.base[i*3+1],z=C.base[i*3+2];if(z<.5||Math.sign(x)!==s)continue;const d=(y-C.ymin)*4+Math.abs(Math.abs(x)-sx);if(d<bx){bx=d;bi=i}}return bi}
 return {prep,set,edge,world,liftPrep,liftSet,hem}})();
