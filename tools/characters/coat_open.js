// 세리나(ember) 코트 앞자락을 실제로 벌리기(2026-12-13 사용자: "실제로 벌리는 모습"). 브라우저용, group_photo.html 장면의 인물 P에 쓴다.
// 코트 조각(점 2104개) 중 몸통 뼈에 붙은 앞쪽 점을, 옆구리 세로축을 돌쩌귀 삼아 바깥 앞으로 돌린다. 허리끈(y 2.2~2.7) 아래와 어깨 솔기는 그대로.
// CoatOpen.prep(P) 한 번 → CoatOpen.set(P, 0~1) 매 프레임. CoatOpen.grip(P, 's')는 그 쪽 깃 끝 자리(모델 좌표, 손을 놓을 곳)
window.CoatOpen=(()=>{const TORSO=/^(pelvis|spine_0[123]|clavicle_[lr]|neck_01)$/,sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
 const O={Y0:3.45,Y1:4.55,Y2:4.75,Y3:5.5,HX:2.05,HZ:0.15,MAX:42,SLIDE:.35,CUT:0};
 function prep(P){let coat=null;P.K.root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===2104)coat=o});if(!coat)return null;
  const g=coat.geometry,pos=g.attributes.position,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,bones=P.K.M.bones.map(b=>b.name),n=pos.count,base=Float32Array.from(pos.array),wt=new Float32Array(n),side=new Int8Array(n);
  for(let i=0;i<n;i++){let best=-1,bw=-1;for(let k=0;k<4;k++){const w=sw.array[i*4+k];if(w>bw){bw=w;best=si.array[i*4+k]}}
   const x=base[i*3],y=base[i*3+1],z=base[i*3+2];if(!TORSO.test(bones[best]||''))continue;
   const wy=sm(O.Y0,O.Y1,y)*(1-sm(O.Y2,O.Y3,y)),wz=sm(-.3,.5,z),wx=1-sm(O.HX-.2,O.HX+.4,Math.abs(x));wt[i]=wy*wz*wx;side[i]=x>=0?1:-1}
  const ix=g.index,idx0=Uint32Array.from(ix.array),cut=Uint32Array.from(idx0);   // 가운데를 가로지르는 삼각형(양쪽 점이 섞인 것)은 벌릴 때 지운다(안 지우면 배 위에 띠처럼 늘어남)
  for(let t=0;t<cut.length;t+=3){const a=cut[t],b=cut[t+1],c=cut[t+2];if(Math.max(wt[a],wt[b],wt[c])>.02&&!(side[a]===side[b]&&side[b]===side[c]))cut[t]=cut[t+1]=cut[t+2]=a}
  P.coat={mesh:coat,g,pos,base,wt,side,o:0,ix,idx0,cut};return P.coat}
 function set(P,o){const C=P.coat||prep(P);if(!C)return;const {pos,base,wt,side}=C,a=pos.array;
  for(let i=0;i<wt.length;i++){const i3=i*3;if(!wt[i]){a[i3]=base[i3];a[i3+1]=base[i3+1];a[i3+2]=base[i3+2];continue}
   const s=side[i],f=s*o*wt[i]*O.MAX*Math.PI/180,hx=s*O.HX,dx=base[i3]-hx,dz=base[i3+2]-O.HZ,c=Math.cos(f),sn=Math.sin(f);
   a[i3]=hx+dx*c+dz*sn+s*O.SLIDE*o*wt[i];a[i3+1]=base[i3+1];a[i3+2]=O.HZ-dx*sn+dz*c}
  const want=o>0&&O.CUT?C.cut:C.idx0;if(C.ix.array.length===want.length)C.ix.array.set(want);C.ix.needsUpdate=true;pos.needsUpdate=true;C.g.computeVertexNormals();C.o=o}
 function grip(P,s,y=4.6){const C=P.coat;if(!C)return null;const sg=s==='l'?1:-1,a=C.pos.array;let bi=-1,bx=1e9;
  for(let i=0;i<C.wt.length;i++){if(C.side[i]!==sg||C.wt[i]<.5)continue;const d=Math.abs(C.base[i*3+1]-y)*3+Math.abs(C.base[i*3]);if(d<bx){bx=d;bi=i}}
  return bi<0?null:[a[bi*3],a[bi*3+1],a[bi*3+2]]}
 return {prep,set,grip,O}})();
