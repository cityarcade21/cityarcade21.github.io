// 릴스3(세리나케이 세션, 브랜치 claude/kind-darwin-gwpks5 tools/characters/coat_open.js)에서 그대로 가져옴(2026-12-17 룸1009호12). Room1009는 prep·set만 씀(hold·thumb은 group_photo 전용)
// 세리나(ember) 코트 앞자락을 실제로 벌리기(2026-12-13 사용자: "실제로 벌리는 모습"). 브라우저용, group_photo.html 장면의 인물 P에 쓴다.
// 코트 조각(점 2104개) 중 몸통 뼈에 붙은 앞쪽 점을, 옆구리 세로축을 돌쩌귀 삼아 바깥 앞으로 돌린다. 허리끈(y 2.2~2.7) 아래와 어깨 솔기는 그대로.
// CoatOpen.prep(P) 한 번 → CoatOpen.set(P, 0~1) 매 프레임. CoatOpen.grip(P, 's')는 그 쪽 깃 끝 자리(모델 좌표, 손을 놓을 곳)
window.CoatOpen=(()=>{const TORSO=/^(pelvis|spine_0[123]|clavicle_[lr]|neck_01)$/,sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
 const O={Y0:3.45,Y1:4.55,Y2:4.75,Y3:5.5,HX:2.05,HZ:0.15,MAX:29.4,SLIDE:.245,CUT:0,PR:1.1,TAX:'pn',TS:1};
 function prep(P){let coat=null;P.K.root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===2104)coat=o});if(!coat)return null;
  const g=coat.geometry,pos=g.attributes.position,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,bones=P.K.M.bones.map(b=>b.name),n=pos.count,base=Float32Array.from(pos.array),wt=new Float32Array(n),side=new Int8Array(n);
  for(let i=0;i<n;i++){let best=-1,bw=-1;for(let k=0;k<4;k++){const w=sw.array[i*4+k];if(w>bw){bw=w;best=si.array[i*4+k]}}
   const x=base[i*3],y=base[i*3+1],z=base[i*3+2];if(!TORSO.test(bones[best]||''))continue;
   const wy=sm(O.Y0,O.Y1,y)*(1-sm(O.Y2,O.Y3,y)),wz=sm(-.3,.5,z),wx=1-sm(O.HX-.2,O.HX+.4,Math.abs(x));wt[i]=wy*wz*wx;side[i]=x>=0?1:-1}
  const ix=g.index,idx0=Uint32Array.from(ix.array),cut=Uint32Array.from(idx0);   // 가운데를 가로지르는 삼각형(양쪽 점이 섞인 것)은 벌릴 때 지운다(안 지우면 배 위에 띠처럼 늘어남)
  for(let t=0;t<cut.length;t+=3){const a=cut[t],b=cut[t+1],c=cut[t+2];if(Math.max(wt[a],wt[b],wt[c])>.02&&!(side[a]===side[b]&&side[b]===side[c]))cut[t]=cut[t+1]=cut[t+2]=a}
  const DS=2;coat.material=Array.isArray(coat.material)?coat.material.map(m=>{m=m.clone();m.side=DS;return m}):Object.assign(coat.material.clone(),{side:DS});   // 양면 그리기: 벌린 자락 안쪽이 뚫려 보이지 않게(2026-12-13)
  P.coat={mesh:coat,g,pos,base,wt,side,o:0,ix,idx0,cut};return P.coat}
 function set(P,o,pull){const C=P.coat||prep(P);if(!C)return;const {pos,base,wt,side}=C,a=pos.array;
  for(let i=0;i<wt.length;i++){const i3=i*3;if(!wt[i]){a[i3]=base[i3];a[i3+1]=base[i3+1];a[i3+2]=base[i3+2];continue}
   const s=side[i],f=s*o*wt[i]*O.MAX*Math.PI/180,hx=s*O.HX,dx=base[i3]-hx,dz=base[i3+2]-O.HZ,c=Math.cos(f),sn=Math.sin(f);
   a[i3]=hx+dx*c+dz*sn+s*O.SLIDE*o*wt[i];a[i3+1]=base[i3+1];a[i3+2]=O.HZ-dx*sn+dz*c;
   const pl=pull&&pull[s>0?'l':'r'];if(pl){const b=pl.bi*3,r=Math.hypot(base[i3]-base[b],base[i3+1]-base[b+1],base[i3+2]-base[b+2]),f2=(1-sm(0,O.PR,r))*Math.min(1,wt[i]*2);a[i3]+=pl.d[0]*f2;a[i3+1]+=pl.d[1]*f2;a[i3+2]+=pl.d[2]*f2}}
  const want=o>0&&O.CUT?C.cut:C.idx0;if(C.ix.array.length===want.length)C.ix.array.set(want);C.ix.needsUpdate=true;pos.needsUpdate=true;C.g.computeVertexNormals();C.o=o}
 function grip(P,s,y=4.6){const C=P.coat;if(!C)return null;const sg=s==='l'?1:-1,a=C.pos.array;let bi=-1,bx=1e9;
  for(let i=0;i<C.wt.length;i++){if(C.side[i]!==sg||C.wt[i]<.5)continue;const d=Math.abs(C.base[i*3+1]-y)*3+Math.abs(C.base[i*3]);if(d<bx){bx=d;bi=i}}
  return bi<0?null:[a[bi*3],a[bi*3+1],a[bi*3+2]]}
 // 손이 깃 끝을 실제로 잡게: 엄지·검지 사이(집는 자리)를 재서 깃 끝 점에 오도록 손목 목표를 몇 번 고친다(2026-12-13 사용자 "자락을 손으로 못 잡고 있음")
 // 인물 뿌리는 원점·회전 0인 상태에서 부른다. 돌려주는 값은 그 팔 자세 W['p'+s]
 function edge(P,s,y=4.6){const C=P.coat;const sg=s==='l'?1:-1;let bi=-1,bx=1e9;for(let i=0;i<C.wt.length;i++){if(C.side[i]!==sg||C.wt[i]<.5)continue;const d=Math.abs(C.base[i*3+1]-y)*3+Math.abs(C.base[i*3]);if(d<bx){bx=d;bi=i}}return bi}
 function hold(G,P,s,o,it=6){const C=P.coat||prep(P),K=P.K,W=P.W,T=G.T,sg=s==='l'?1:-1;set(P,o);const bi=edge(P,s);
  const wp=(i)=>{const v=new T.Vector3().fromBufferAttribute(C.pos,i);(C.mesh.applyBoneTransform||C.mesh.boneTransform).call(C.mesh,i,v);C.mesh.localToWorld(v);return K.root.worldToLocal(v)};
  const pinch=()=>{const a=new T.Vector3(),b=new T.Vector3(),c=new T.Vector3();K.B['thumb_03_'+s].getWorldPosition(a);K.B['middle_01_'+s].getWorldPosition(b);K.B['middle_03_'+s].getWorldPosition(c);return K.root.worldToLocal(a.add(b).add(c).multiplyScalar(1/3))};   // 손 전체로 쥐기: 굽힌 가운뎃손가락·엄지가 감싼 주먹 속
  G.sc.updateMatrixWorld(true);let q=wp(bi);const g={w:[q.x+sg*.15,q.y-.55,q.z+.45],p:[q.x-sg*.25,q.y+.1,q.z+.35],out:0,back:0};
  for(let k=0;k<it;k++){G.solveArm(K,W,s,g,P.o.t,null,0);G.poseX(K,W,P.o.t,null,0);thumb(G,P,1);G.sc.updateMatrixWorld(true);q=wp(bi);const h=pinch(),d=q.clone().sub(h);
   // 깃 끝이 손가락 사이에 끼도록 집는 자리를 자락 바깥쪽 조금 뒤로
   g.w=g.w.map((x,i)=>x+[d.x,d.y,d.z][i]);g.p=g.p.map((x,i)=>x+[d.x,d.y,d.z][i]);if(d.length()<.03)break}
  // 손이 못 닿은 만큼은 깃 끝 둘레를 손 쪽으로 당긴다(자락 기하 공간에서 몇 번 되풀이)
  const pl={bi,d:[0,0,0]},PL=Object.assign({},C.pull||{});PL[s]=pl;
  for(let k=0;k<4;k++){set(P,o,PL);G.sc.updateMatrixWorld(true);const h=pinch();const r=h.sub(wp(bi));if(r.length()<.01)break;pl.d=pl.d.map((x,i)=>x+[r.x,r.y,r.z][i])}
  C.pull=PL;const err=+wp(bi).sub(pinch()).length().toFixed(3);return {...W['p'+s],pull:pl,err}}
 // 엄지도 감싸 쥐기(poseX 뒤에 부른다). k 0~1
 function thumb(G,P,k){const K=P.K,T=G.T;for(const [s,sg] of [['l',1],['r',-1]]){const kk=k[s]!=null?k[s]:k;if(!kk)continue;for(const [j,a] of [['01',15],['02',40],['03',45]])K.B['thumb_'+j+'_'+s].quaternion.multiply(new T.Quaternion().setFromAxisAngle(O.TAX==='pn'?K.pn[s]:K.fk[s],O.TS*sg*a*kk*Math.PI/180))}}
 return {prep,set,grip,hold,thumb,O}})();
