// 옷 앞자락 벌리기 일반판(2026-12-17 룸1009호12, 사용자 "파자마나 로브는 벌려서 보여줄 수 있는지?" → 후보 A~D). coat_open.js(릴스3 세리나 코트)와 같은 방법을
//  옷마다 값(O)을 주어 씀: 몸통 뼈에 붙은 앞쪽 점(높이 Y0~Y1에서 켜지고 Y2~Y3에서 꺼짐, 옆 HX 안쪽)을 옆구리 세로축(x=±HX, z=HZ)을 돌쩌귀 삼아 바깥 앞으로 MAX도 돌리고 SLIDE만큼 옆으로 밂.
//  HH: 돌쩌귀 x(0이면 몸통 가운데 세로축 → 앞자락이 몸을 따라 옆으로 감겨 감, 가운·잠옷), W0~W1: 무게가 줄어드는 옆 자리(소매·옆구리는 그대로)
//  ClothOpen.prep(옷 조각 mesh, 뼈 이름 배열, O) → C,  ClothOpen.set(C, 0~1)
window.ClothOpen=(()=>{const TORSO=/^(pelvis|spine_0[123]|clavicle_[lr]|neck_01|breast_[lr])$/,sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
 function prep(mesh,names,O){const g=mesh.geometry,pos=g.attributes.position,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,n=pos.count,base=Float32Array.from(pos.array),wt=new Float32Array(n),side=new Int8Array(n);
  for(let i=0;i<n;i++){let best=-1,bw=-1;for(let k=0;k<4;k++){const w=sw.array[i*4+k];if(w>bw){bw=w;best=si.array[i*4+k]}}
   const x=base[i*3],y=base[i*3+1],z=base[i*3+2];if(O.FOLD){if(Math.abs(x)<O.XE&&z>0){wt[i]=sm(O.Y0,O.Y1,y)*(1-sm(O.Y2,O.Y3,y));side[i]=x>=0?1:-1}continue}if(!TORSO.test(names[best]||''))continue;
   const wy=sm(O.Y0,O.Y1,y)*(1-sm(O.Y2,O.Y3,y)),wz=sm(O.Z0??-.3,O.Z1??.5,z),wx=1-sm(O.W0??(O.HX-.2),O.W1??(O.HX+.4),Math.abs(x));wt[i]=wy*wz*wx;side[i]=x>=0?1:-1}
  const ix=g.index,idx0=Uint32Array.from(ix.array),cut=Uint32Array.from(idx0);   // 가운데를 가로지르는 삼각형은 벌릴 때 지움(CUT)
  for(let t=0;t<cut.length;t+=3){const a=cut[t],b=cut[t+1],c=cut[t+2];if(Math.max(wt[a],wt[b],wt[c])>.02&&!(side[a]===side[b]&&side[b]===side[c]))cut[t]=cut[t+1]=cut[t+2]=a}
  const m0=mesh.material;mesh.material=Array.isArray(m0)?m0.map(m=>{m=m.clone();m.side=2;return m}):Object.assign(m0.clone(),{side:2});   // 양면: 벌린 자락 안쪽이 뚫려 보이지 않게
  let fold=null;if(O.FOLD){   // FOLD(2026-12-23 페이블36, 사용자 "케이잠옷벌리기도 다깨짐"): 자락을 살 속에 묻지 않고, 옆구리 선(|x|=XE)을 돌쩌귀 삼아 바깥 앞(FA도)으로 접어 세움(길이는 FC배로 줄임).
   //  가는 길에는 늘 몸 앞면(BODY 점들로 만든 높이판)보다 BM만큼 앞에 있게 해 살을 뚫지 않음. 뼈 이름으로 고르지 않고 자리(|x|<XE, 높이, 앞쪽)로 골라 겨드랑이 점이 빠져 찢어지지 않게.
   const XE=O.XE,Q=1/.08,W=Math.ceil(6*Q),Hn=Math.ceil(8*Q),G=new Float32Array(W*Hn).fill(-9),bp=O.BODY||[],gi=(x,y)=>Math.min(W-1,Math.max(0,Math.round((x+3)*Q)))+W*Math.min(Hn-1,Math.max(0,Math.round(y*Q)));
   for(let i=0;i<bp.length;i+=3){if(bp[i+2]<0||Math.abs(bp[i])>3)continue;const k=gi(bp[i],bp[i+1]);if(bp[i+2]>G[k])G[k]=bp[i+2]}
   const G2=new Float32Array(G.length);for(let y=0;y<Hn;y++)for(let x=0;x<W;x++){let m=-9;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const X=x+dx,Y=y+dy;if(X>=0&&X<W&&Y>=0&&Y<Hn&&G[X+W*Y]>m)m=G[X+W*Y]}G2[x+W*y]=m}   // 칸 둘레 9칸 중 가장 앞(성긴 자리·모서리에서 모자라지 않게)
   const bf=(x,y)=>{const fx=Math.min(W-1.001,Math.max(0,(x+3)*Q)),fy=Math.min(Hn-1.001,Math.max(0,y*Q)),x0=fx|0,y0=fy|0,tx=fx-x0,ty=fy-y0,a=G2[x0+W*y0],b=G2[x0+1+W*y0],c=G2[x0+W*(y0+1)],d=G2[x0+1+W*(y0+1)];return (a*(1-tx)+b*tx)*(1-ty)+(c*(1-tx)+d*tx)*ty};
   const zs=new Map(),zn=new Map();let u0=9;for(let i=0;i<n;i++){const u=Math.abs(base[i*3]),y=base[i*3+1],z=base[i*3+2];if(z>0&&Math.abs(u-XE)<.15){const k=Math.round(y/.15);zs.set(k,(zs.get(k)||0)+z);zn.set(k,(zn.get(k)||0)+1)}if(wt[i]>.9&&u<u0)u0=u}
   const zk=k=>{for(let d=0;d<40;d++){for(const q of [k+d,k-d])if(zn.get(q))return zs.get(q)/zn.get(q)}return 0},zH=y=>{const f=y/.15,k=Math.floor(f),t=f-k;return zk(k)*(1-t)+zk(k+1)*t};
   const wy=y=>sm(O.Y0,O.Y1,y)*(1-sm(O.Y2,O.Y3,y)),fa=(O.FA??55)*Math.PI/180,fc=O.FC??.55,cx=Math.cos(fa)*fc,cz=Math.sin(fa)*fc;
   fold={bf,zH,cx,cz,u0,xe:(y,o)=>{const t=o*wy(y);return t<.03?0:Math.min(XE,u0+(XE+(XE-u0)*cx-u0)*t+(O.RV??.3))}}}   // xe: 그 높이에서 지금 자락 끝 자리(+.15) = 그 안쪽 몸을 보이게 할 너비
  return {mesh,g,pos,base,wt,side,ix,idx0,cut,O,o:0,fold}}
 function set(C,o){const {pos,base,wt,side,O}=C,a=pos.array;
  if(C.fold){const F=C.fold,XE=O.XE,BM=O.BM??.05;for(let i=0;i<wt.length;i++){const i3=i*3,x=base[i3],y=base[i3+1],z=base[i3+2],t=o*wt[i];if(!(t>0)){a[i3]=x;a[i3+1]=y;a[i3+2]=z;continue}
    const s=side[i],r=XE-Math.abs(x),k=sm(0,.2,r)*t,xx=x+(s*(XE+r*F.cx)-x)*k;let zz=z+(F.zH(y)+r*F.cz-z)*k;const b=F.bf(xx,y);if(b>-8)zz=Math.max(zz,z+(b+BM-z)*sm(0,.25,r)*Math.min(1,t*6));a[i3]=xx;a[i3+1]=y;a[i3+2]=zz}
   const want=o>0&&O.CUT?C.cut:C.idx0;if(C.ix.array.length===want.length)C.ix.array.set(want);C.ix.needsUpdate=true;pos.needsUpdate=true;C.g.computeVertexNormals();C.o=o;return}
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
 //  한 벌 모델(2026-12-18 페이블36, 베스 롱티·미도리 목폴라): V0~V1 = 올릴 조각의 그림 자리(uv 세로) 범위(몸판만 올리고 소매·바지는 그대로), BACK = 뒤쪽 천도 원래 옷 뒷면보다 뒤에 있게,
 //  ROLL = 멀리서 올라온 천일수록 더 앞(뒤)으로 내밀어 말린 두께를 만듦(긴 원피스), BACK이면 옆 너비도 그 높이의 원래 옷 너비 안으로 모음(엉덩이 너비 천이 가슴 옆으로 삐져나오지 않게)
 //  V2 = [v아래,v위,|x|최대]: 그림 자리가 소매와 겹치는 몸판 조각(승무원 재킷 앞 깃 v 1.0)을 x로 골라 더함
 //  CELL = 앞면·너비를 찾는 칸 크기(기본 .1, 점이 성긴 옷은 크게 — 칸이 비면 그 점은 밀려나지 않아 톱니처럼 깨짐)
 //  XS = |x|가 이보다 작은 점만 올림(소매가 몸판과 한 조각인 옷), XSY = 이 높이 아래는 XS 없이(엉덩이까지 오는 긴 윗옷)
 //  XM = 올라가는 천의 옆 끝 |x| 최대(겨드랑이 쪽 천이 말린 단 끝에서 팔 밖으로 삐져나오지 않게)
 //  REF = 다른 조각의 C: 그 옷 위에 얹힌 조각(목걸이)이 그 옷과 같은 높이·앞면을 따라 같이 올라감(NOY면 높이는 그대로, 십자가가 맨가슴 위에 늘어짐)
 function liftPrep(mesh,O){const g=mesh.geometry,pos=g.attributes.position,uv=g.attributes.uv,n=pos.count,base=Float32Array.from(pos.array),wf=new Float32Array(n);let ymin=1e9;
  const Q=1/(O.CELL??.1),G=new Map(),GB=new Map(),XW=new Map(),key=(x,y)=>Math.round(x*Q)+','+Math.round(y*Q),
  LT=O.LIGHT?(()=>{try{const sm=Array.isArray(mesh.material)?mesh.material[0]:mesh.material,im=sm.map.image,cv=document.createElement('canvas'),W=cv.width=Math.min(512,im.width),Hh=cv.height=Math.min(512,im.height),cx=cv.getContext('2d');cx.drawImage(im,0,0,W,Hh);const D=cx.getImageData(0,0,W,Hh).data,r=new Uint8Array(n);for(let i=0;i<n;i++){const u=uv.getX(i),v=uv.getY(i),fv=sm.map.flipY===false?v:1-v,px=Math.min(W-1,Math.max(0,(u-Math.floor(u))*W|0)),py=Math.min(Hh-1,Math.max(0,(fv-Math.floor(fv))*Hh|0)),o=(py*W+px)*4;r[i]=D[o]+D[o+1]+D[o+2]>=O.LIGHT}return r}catch(e){return null}})():null,   /* LIGHT: 그림 밝기(0~765)가 이 값 이상인 점만(한 조각인 스웨터+검은 바지에서 스웨터만) */
  AR=O.NOARM&&mesh.skeleton?(()=>{const si=g.attributes.skinIndex,sw=g.attributes.skinWeight,bn=mesh.skeleton.bones.map(b=>b.name),r=new Uint8Array(n);for(let i=0;i<n;i++){let a=0;for(let k=0;k<4;k++)if(/arm|hand|clavicle/.test(bn[si.array[i*4+k]]||''))a+=sw.array[i*4+k];r[i]=a>(O.ART??.3)}return r})():null,sel=i=>(!(AR&&AR[i]))&&(!LT||LT[i])&&(O.YB==null||base[i*3+1]>=O.YB)&&(O.YT==null||base[i*3+1]<=O.YT)&&(!O.XS||Math.abs(base[i*3])<O.XS||base[i*3+1]<(O.XSY??-9))&&(O.V1==null||(uv.getY(i)>=(O.V0??0)&&uv.getY(i)<=O.V1)||(O.V2&&uv.getY(i)>=O.V2[0]&&uv.getY(i)<=O.V2[1]&&Math.abs(base[i*3])<O.V2[2]));let ymax=-1e9;
  for(let i=0;i<n;i++){if(!sel(i))continue;const x=base[i*3],y=base[i*3+1],z=base[i*3+2];ymin=Math.min(ymin,y);ymax=Math.max(ymax,y);wf[i]=O.ANG?sm(O.ANG[0],O.ANG[1],Math.atan2(z-(O.ZC||0),Math.abs(x))*57.3):sm(O.Z0??-.4,O.Z1??.5,z);const k=key(x,y),ky=Math.round(y*Q);if(z>0){if(!(G.get(k)>z))G.set(k,z)}else if(!(GB.get(k)<z))GB.set(k,z);if(!(XW.get(ky)>Math.abs(x)))XW.set(ky,Math.abs(x))}
  const near=(M,sg)=>(x,y)=>{let m=-1e9;for(let dx=-1;dx<=1;dx++)for(let dy=-1;dy<=1;dy++){const v=M.get((Math.round(x*Q)+dx)+','+(Math.round(y*Q)+dy));if(v!=null&&sg*v>m)m=sg*v}return m},R=O.REF,front=R?R.front:near(G,1),back=R?R.back:near(GB,-1),xw=y=>{const k=Math.round(y*Q);return Math.max(XW.get(k)??0,XW.get(k-1)??0,XW.get(k+1)??0)};if(R)ymin=R.ymin;
  const m0=mesh.material;mesh.material=Array.isArray(m0)?m0.map(m=>{m=m.clone();m.side=2;return m}):Object.assign(m0.clone(),{side:2});
  let cut=null;if(O.CUT&&g.index){const ix=g.index.array,on=i=>wf[i]>.5;cut=Uint32Array.from(ix);for(let t=0;t<cut.length;t+=3){const a=cut[t],b=cut[t+1],c=cut[t+2],k=on(a)+on(b)+on(c);if(k&&k<3)cut[t]=cut[t+1]=cut[t+2]=a}}   // CUT: 옮기는 점과 안 옮기는 점을 잇는 면은 지움(몸에 붙는 한 벌 옷의 뒤만 허리 YT에서 끊어 내림: 버니·슈트)
  return {mesh,g,pos,base,wf,O,ymin,ymax,front,back,xw,o:0,lift:1,cut,idx0:g.index&&Uint32Array.from(g.index.array)}}
 // 끌어내리기(2026-12-19 룸1009호15, 사용자 "가슴이 안 보이는 옷은 벌리거나 끌어올려"): DOWN이면 위(가슴 덮은 윗단)를 아래로 모아 윗단이 H(가슴 밑)에 오게 함. H2 = 그대로 두는 아래 끝(H2 < H).
 //  내려온 천은 그 높이 옷 앞면 + BZ로 붙음(가슴 앞 높이의 z를 끌고 내려오지 않게). 끈 없는 드레스·버니·브라
 function liftSet(C,o){const {pos,base,wf,O}=C,DN=!!O.DOWN,ymin=DN?C.ymax:C.ymin,a=pos.array,H=O.H,H2=O.H2??(DN?O.H-.35:O.H+.35),BZ=O.BZ??.05,RL=O.ROLL||0;
  for(let i=0;i<wf.length;i++){const i3=i*3,x=base[i3],y=base[i3+1],z=base[i3+2],w=wf[i]*o;if(w<=0||(DN?y<=H2:y>=H2)){a[i3]=x;a[i3+1]=y;a[i3+2]=z;continue}
   if(O.NOY){const f=C.front(x,y),k=sm(H-.3,H-.05,y);a[i3]=x;a[i3+1]=y;a[i3+2]=f>-1e8?z+Math.max(0,f+(O.BZ??.05)*w-z)*k:z;continue}   // NOY: 목걸이는 올리지 않고 늘어진 채, 말린 단 높이부터 위로만 천 앞으로 내밈
   const y1=H+(y-ymin)/(H2-ymin)*(H2-H),yy=y+(y1-y)*w,bz=(BZ+RL*Math.sin(Math.PI*Math.min(1,Math.max(0,(H2-y)/(H2-ymin)))))*w;let zz=z;
   if(z>0){if(!O.NOF){const f=C.front(x,yy);if(f>-1e8)zz=DN?z+(Math.max(f+bz,z-.6)-z)*w:O.ZW?z+(Math.max(z,f+bz)-z)*Math.min(1,w*O.ZW):Math.max(z,f+bz)}}else if(O.BACK){const f=C.back(x,yy);if(f>-1e8)zz=DN?z+(Math.min(-f-bz,z+.6)-z)*w:Math.min(z,-f-bz)}
   let xx=x;if(O.BACK){const m=C.xw(yy)+bz;if(Math.abs(x)>m)xx=x+(Math.sign(x)*m-x)*w}if(O.XM&&Math.abs(xx)>O.XM)xx+=(Math.sign(x)*O.XM-xx)*w;
   a[i3]=xx;a[i3+1]=yy;a[i3+2]=zz}
  if(C.cut){const want=o>0?C.cut:C.idx0;C.g.index.array.set(want);C.g.index.needsUpdate=true}
  pos.needsUpdate=true;C.g.computeVertexNormals();if(O.NF&&o>0){const N=C.g.attributes.normal.array;for(let i=0;i<wf.length;i++){const w=wf[i]*o,y=base[i*3+1];if(w<=0||y>=H2||base[i*3+2]<=0)continue;const k=O.NF*w,i3=i*3;let x=N[i3]*(1-k),yy=N[i3+1]*(1-k),z=N[i3+2]*(1-k)+k;const l=Math.hypot(x,yy,z)||1;N[i3]=x/l;N[i3+1]=yy/l;N[i3+2]=z/l}C.g.attributes.normal.needsUpdate=true}C.o=o}   // NF: 올린 앞 천의 면 방향을 앞(+z)으로 눕힘(말린 단이 접힌 면 때문에 어둡게 얼룩지지 않게)
 // 밑단 쥘 점: 앞쪽(z>.5)에서 가장 아래(gy를 주면 그 높이에 가까운, 긴 원피스는 손이 닿는 높이를 쥠), 옆 x가 sx에 가까운 점
 function hem(C,s,sx,gy){let bi=-1,bx=1e9;for(let i=0;i<C.wf.length;i++){const x=C.base[i*3],y=C.base[i*3+1],z=C.base[i*3+2];if(z<.5||Math.sign(x)!==s||!C.wf[i])continue;const d=Math.abs(y-(gy??C.ymin))*4+Math.abs(Math.abs(x)-sx);if(d<bx){bx=d;bi=i}}return bi}
 // 재킷 속 셔츠 메우기(2026-12-19 룸1009호15, 사용자 "재킷 벌릴 때 안 셔츠가 찢겨 보임"): 셔츠는 재킷에 덮인 자리 면이 잘려 있어 재킷을 벌리면 구멍(재킷 안쪽)이 보임.
 //  재킷 앞자락(벌리는 점, 닫힌 자리)을 본떠 셔츠 바로 뒤로 밀어 넣은 메우개를 셔츠 색으로 깔아 둠(벌린 동안만 보임). 셔츠가 있는 곳은 셔츠가 앞에 그대로 보임.
 //  fill(C(재킷), 셔츠 mesh, {GAP 셔츠 뒤 거리}) → SkinnedMesh
 function fill(C,sh,F){const T=THREE,me=C.mesh,B=C.base,n=C.wt.length,GAP=(F&&F.GAP)??.012,g0=new T.BufferGeometry();g0.setAttribute('position',new T.Float32BufferAttribute(B,3));g0.setIndex(Array.from(C.idx0));g0.computeVertexNormals();const N=g0.attributes.normal.array;
  const sp=sh.geometry.attributes.position.array,su=sh.geometry.attributes.uv,sn=sp.length/3,Q=10,G=new Map(),k=(x,y)=>x+','+y;
  for(let i=0;i<sn;i++){if(sp[i*3+2]<0)continue;const kk=k(Math.round(sp[i*3]*Q),Math.round(sp[i*3+1]*Q));(G.get(kk)||G.set(kk,[]).get(kk)).push(i)}
  const P=new Float32Array(n*3),gaps=[],dep=new Float32Array(n).fill(NaN);
  for(let i=0;i<n;i++){if(!C.wt[i])continue;const x=B[i*3],y=B[i*3+1],z=B[i*3+2],nx=N[i*3],ny=N[i*3+1],nz=N[i*3+2];let bd=.04,bj=-1;const cx=Math.round(x*Q),cy=Math.round(y*Q);
   for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(const j of G.get(k(cx+a,cy+b))||[]){const dx=x-sp[j*3],dy=y-sp[j*3+1],dz=z-sp[j*3+2],dn=dx*nx+dy*ny+dz*nz,l2=dx*dx+dy*dy+dz*dz-dn*dn;if(dn>-.02&&l2<bd){bd=l2;bj=j}}
   if(bj>=0){const d=(x-sp[bj*3])*nx+(y-sp[bj*3+1])*ny+(z-sp[bj*3+2])*nz;dep[i]=d;gaps.push(d)}}
  gaps.sort((a,b)=>a-b);const md=gaps.length?gaps[gaps.length>>1]:.05;
  for(let i=0;i<n;i++){const d=(isNaN(dep[i])?md:dep[i])+GAP;for(let q=0;q<3;q++)P[i*3+q]=B[i*3+q]-N[i*3+q]*d}
  const ix=[];for(let t=0;t<C.idx0.length;t+=3){const a=C.idx0[t],b=C.idx0[t+1],c=C.idx0[t+2];if(Math.max(C.wt[a],C.wt[b],C.wt[c])>0)ix.push(a,b,c)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setIndex(ix);g.setAttribute('skinIndex',me.geometry.attributes.skinIndex);g.setAttribute('skinWeight',me.geometry.attributes.skinWeight);g.computeVertexNormals();
  const sm=Array.isArray(sh.material)?sh.material[0]:sh.material,col=new T.Color(1,1,1);let TIE=null;
  try{const im=sm.map&&sm.map.image;if(im&&su){const cv=document.createElement('canvas'),W=cv.width=Math.min(256,im.width),H=cv.height=Math.min(256,im.height),cx=cv.getContext('2d');cx.drawImage(im,0,0,W,H);const D=cx.getImageData(0,0,W,H).data;const px3=[],tie=[];
   for(let i=0;i<sn;i++){if(sp[i*3+2]<.3)continue;const u=su.getX(i),v=su.getY(i),px=Math.min(W-1,Math.max(0,(u-Math.floor(u))*W|0)),py=Math.min(H-1,Math.max(0,((sm.map.flipY===false?v:1-v)-Math.floor(sm.map.flipY===false?v:1-v))*H|0)),o=(py*W+px)*4;(Math.abs(sp[i*3])<.035?tie:px3).push([D[o],D[o+1],D[o+2]])}
   px3.sort((a,b)=>(b[0]+b[1]+b[2])-(a[0]+a[1]+a[2]));const hb=px3.slice(0,Math.max(1,px3.length>>1)),c=hb.length,r=hb.reduce((t,q)=>t+q[0],0),gg=hb.reduce((t,q)=>t+q[1],0),bb=hb.reduce((t,q)=>t+q[2],0);   /* 밝은 절반 평균(그림에 구운 그늘·단추 빼기) */
   if(c)col.setRGB(r/c/255,gg/c/255,bb/c/255).convertSRGBToLinear?.();
   if(tie.length>3){const L=q=>q[0]+q[1]+q[2],tl=tie.map(L).sort((a,b)=>a-b)[tie.length>>1];if(r/c+gg/c+bb/c-tl>180){const dk=tie.filter(q=>L(q)<=tl),tc=new T.Color(dk.reduce((t,q)=>t+q[0],0)/dk.length/255,dk.reduce((t,q)=>t+q[1],0)/dk.length/255,dk.reduce((t,q)=>t+q[2],0)/dk.length/255);tc.convertSRGBToLinear?.();TIE=tc}}}}catch(e){}   /* 넥타이: 셔츠 가운데 줄이 셔츠보다 많이 어두우면 메우개 가운데(TW 안)도 그 색 */
  if(sm.color)col.multiply(sm.color);
  if(TIE){const TW=(F&&F.TW)??.07,vc=new Float32Array(n*3);for(let i=0;i<n;i++){const t=Math.abs(P[i*3])<TW,cc=t?TIE:col;vc[i*3]=cc.r;vc[i*3+1]=cc.g;vc[i*3+2]=cc.b}g.setAttribute('color',new T.Float32BufferAttribute(vc,3))}
  const mat=new T.MeshStandardMaterial({color:TIE?0xffffff:col,vertexColors:!!TIE,skinning:true,roughness:sm.roughness??.8,side:T.DoubleSide});if(sm.emissive&&sm.emissiveMap){mat.emissive=sm.emissive.clone().multiply(col)}
  const fm=new T.SkinnedMesh(g,mat);fm.bind(me.skeleton,me.bindMatrix);fm.position.copy(me.position);fm.quaternion.copy(me.quaternion);fm.scale.copy(me.scale);fm.renderOrder=me.renderOrder;fm.frustumCulled=false;fm.visible=false;me.parent.add(fm);return fm}
 return {prep,set,edge,world,liftPrep,liftSet,hem,fill}})();
