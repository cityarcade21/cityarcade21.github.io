// 손동작 자동 점검(2026-12-12 손동작개선2): CHECK(i) → LOG에 손목 꺾임·손바닥 방향·몸 뚫림 깊이(cm)·두 손바닥 거리
window.CHECK=(i)=>{const m=__S.MS[i],{T}=__S,B=m.BB;m.g2.updateWorldMatrix(true,true);
 let body=null;m.g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='body')body=o});
 const g=body.geometry,P=g.attributes.position,N=g.attributes.normal,SI=g.attributes.skinIndex,SW=g.attributes.skinWeight;
 const sk=body.skeleton;sk.update();body.updateMatrixWorld(true);
 if(!body.__arm){body.__arm=new Uint8Array(P.count).fill(1);const used=new Uint8Array(P.count);if(g.index){for(const q of g.index.array)used[q]=1}else used.fill(1);const bad=/arm|twist|hand|thumb|index|middle|ring|pinky|clavicle/;
  for(let v=0;v<P.count;v++){let w=0;for(let k=0;k<4;k++){const b=sk.bones[SI.array[v*4+k]];if(b&&bad.test(b.name))w+=SW.array[v*4+k]}body.__arm[v]=(w>0.05||!used[v])?1:0}}
 const M=new T.Matrix4(),Mi=new T.Matrix4(),tmp=new T.Matrix4(),pos=[],nrm=[],v3=new T.Vector3(),n3=new T.Vector3();
 for(let v=0;v<P.count;v+=1){if(body.__arm[v])continue;M.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);
  for(let k=0;k<4;k++){const w=SW.array[v*4+k];if(!w)continue;const bi=SI.array[v*4+k];tmp.fromArray(sk.boneMatrices,bi*16);const e=tmp.elements,me=M.elements;for(let q=0;q<16;q++)me[q]+=e[q]*w}
  M.multiply(body.bindMatrix).premultiply(body.bindMatrixInverse).premultiply(body.matrixWorld);
  v3.fromBufferAttribute(P,v).applyMatrix4(M);n3.fromBufferAttribute(N,v).transformDirection(M);pos.push(v3.x,v3.y,v3.z);nrm.push(n3.x,n3.y,n3.z)}
 const w=n=>B[n].getWorldPosition(new T.Vector3());let o=[],worst=0,where='';
 const depth=(p)=>{let bd=1e9,bi=-1;for(let j=0;j<pos.length;j+=3){const dx=p.x-pos[j],dy=p.y-pos[j+1],dz=p.z-pos[j+2],d=dx*dx+dy*dy+dz*dz;if(d<bd){bd=d;bi=j}}
  const s=(p.x-pos[bi])*nrm[bi]+(p.y-pos[bi+1])*nrm[bi+1]+(p.z-pos[bi+2])*nrm[bi+2];return s<0?Math.sqrt(bd):-Math.sqrt(bd)};
 const pal={};
 for(const s of ['l','r']){const sh=w('upperarm_'+s),e=w('lowerarm_'+s),h=w('hand_'+s),md=w('middle_01_'+s),ix=w('index_01_'+s),pk=w('pinky_01_'+s);
  const fa=h.clone().sub(e).normalize(),hd=md.clone().sub(h).normalize();const ang=Math.acos(Math.max(-1,Math.min(1,fa.dot(hd))))*180/Math.PI;
  const across=ix.clone().sub(pk).normalize();const back=new T.Vector3().crossVectors(hd,across).normalize();if(s=='l')back.negate();
  const palm=back.clone().negate();pal[s]={c:h.clone().lerp(md,0.6).add(palm.clone().multiplyScalar(0.012)),n:palm};
  // 뚫림: 위팔 뒤쪽 절반·팔꿈치·팔뚝·손·손끝(몸통 쪽 근처만 의미 있음)
  const pts=[];for(const k of [0.5,0.75,1])pts.push(['ua',sh.clone().lerp(e,k)]);for(const k of [0.33,0.66,1])pts.push(['fa',e.clone().lerp(h,k)]);
  pts.push(['hand',h.clone().lerp(md,0.5)]);for(const f of ['index','middle','ring','pinky','thumb'])pts.push([f,w(f+'_03_'+s)]);
  let dm=0,dw='';for(const [nm,p] of pts){const d=depth(p);if(d>dm){dm=d;dw=nm}}
  if(dm>worst){worst=dm;where=s+'.'+dw}
  o.push(s+':bend '+ang.toFixed(0)+' palm '+palm.toArray().map(x=>x.toFixed(2)).join(',')+' pen '+(dm*100).toFixed(1)+(dw?'@'+dw:''))}
 const gap=pal.l.c.distanceTo(pal.r.c),face=-pal.l.n.dot(pal.r.n);
 window.__LOG='LOG '+o.join(' | ')+' | gap '+(gap*100).toFixed(1)+' facing '+face.toFixed(2)+' av '+(window.__AV||'')};
