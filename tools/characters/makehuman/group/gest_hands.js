
;HANDS.flat={f:[4,4,5,6],t:6,s:0};
// 손 확대 카메라(2026-12-12 손동작개선2): HANDCAM(i,'l'|'r'|'b') 뒤 SHOOT는 그 손(들) 가운데를 앞에서 비스듬히 0.8m로 찍는다
window.HANDCAM=(i,s)=>{const m=__S.MS[i],{T}=__S;m.g2.updateWorldMatrix(true,true);const w=n=>m.BB[n].getWorldPosition(new T.Vector3());
 let wide=0;if(s=='b'&&w('hand_l').distanceTo(w('hand_r'))>0.45){s='r';wide=1}const hs=s=='b'?['l','r']:[s];const c=new T.Vector3();for(const k of hs)c.add(w('hand_'+k).lerp(w('middle_01_'+k),0.5));c.multiplyScalar(1/hs.length);window.__HCT=c.toArray();window.__HCS=wide?'w':s;window.__HCD=s=='b'?Math.max(1.05,w('hand_l').distanceTo(w('hand_r'))*1.7+0.3):0.8};
if(!window.__SHOOT0){window.__SHOOT0=window.SHOOT;window.SHOOT=(c,t,fov)=>{if(window.__HCT){const T=__S.T,tg=new T.Vector3(...window.__HCT),sx=window.__HCS=='l'?0.45:window.__HCS=='r'?-0.45:window.__HCS=='w'?0.3:0.0;
 const d=new T.Vector3(sx,0.25,1).normalize().multiplyScalar(window.__HCD);c=tg.clone().add(d).toArray();t=tg.toArray();fov=30;window.__HCT=null}return window.__SHOOT0(c,t,fov)}}
// 몸 피하기(2026-12-12 손동작개선2): AVOID(i,ik) 팔뚝·손·손끝(+위팔 뒤쪽)이 몸에 묻히면 가장 깊은 곳의 몸 표면 방향으로 손목 자리를 밀어 다시 IK. 8cm 넘게 깊은 값은 잘못 잰 것으로 보고 무시
window.__BODY=(i)=>{const m=__S.MS[i],{T}=__S;let body=null;m.g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='body')body=o});
 const g=body.geometry,P=g.attributes.position,N=g.attributes.normal,SI=g.attributes.skinIndex,SW=g.attributes.skinWeight,sk=body.skeleton;sk.update();body.updateMatrixWorld(true);
 if(!body.__arm){body.__arm=new Uint8Array(P.count).fill(1);const used=new Uint8Array(P.count);if(g.index){for(const q of g.index.array)used[q]=1}else used.fill(1);const bad=/arm|twist|hand|thumb|index|middle|ring|pinky|clavicle/;
  for(let v=0;v<P.count;v++){let w=0;for(let k=0;k<4;k++){const b=sk.bones[SI.array[v*4+k]];if(b&&bad.test(b.name))w+=SW.array[v*4+k]}body.__arm[v]=(w>0.05||!used[v])?1:0}}
 const M=new T.Matrix4(),tmp=new T.Matrix4(),pos=[],nrm=[],v3=new T.Vector3(),n3=new T.Vector3();
 for(let v=0;v<P.count;v++){if(body.__arm[v])continue;M.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);
  for(let k=0;k<4;k++){const w=SW.array[v*4+k];if(!w)continue;tmp.fromArray(sk.boneMatrices,SI.array[v*4+k]*16);const e=tmp.elements,me=M.elements;for(let q=0;q<16;q++)me[q]+=e[q]*w}
  M.multiply(body.bindMatrix).premultiply(body.bindMatrixInverse).premultiply(body.matrixWorld);v3.fromBufferAttribute(P,v).applyMatrix4(M);n3.fromBufferAttribute(N,v).transformDirection(M);pos.push(v3.x,v3.y,v3.z);nrm.push(n3.x,n3.y,n3.z)}
 return {pos,nrm}};
window.AVOID=(i,ik,opt)=>{opt=opt||{};const m=__S.MS[i],{T}=__S,B=m.BB;const K=JSON.parse(JSON.stringify(ik));for(const s of 'lr')if(K[s])K[s].cl=0;
 let log=[];const L=s=>{const a=B['upperarm_'+s].getWorldPosition(new T.Vector3()).distanceTo(B['lowerarm_'+s].getWorldPosition(new T.Vector3()));const b=B['lowerarm_'+s].getWorldPosition(new T.Vector3()).distanceTo(B['hand_'+s].getWorldPosition(new T.Vector3()));return a+b};
 const inv=new T.Matrix4().copy(m.g2.matrixWorld).invert();
 for(let it=0;it<(opt.n||8);it++){m.g2.updateWorldMatrix(true,true);const {pos,nrm}=__BODY(i);const w=n=>B[n].getWorldPosition(new T.Vector3());let moved=false;
  for(const s of ['l','r']){if(!K[s]||(opt.skip||'').includes(s))continue;const sh=w('upperarm_'+s),e=w('lowerarm_'+s),h=w('hand_'+s),md=w('middle_01_'+s);
   const pts=[];for(const k of [0.6,0.8,1])pts.push(sh.clone().lerp(e,k));for(const k of [0.33,0.66,1])pts.push(e.clone().lerp(h,k));pts.push(h.clone().lerp(md,0.5));for(const f of ['index','middle','ring','pinky','thumb'])pts.push(w(f+'_03_'+s));
   let best=0,bn=null;for(const p of pts){let bd=1e9,bi=-1;for(let j=0;j<pos.length;j+=3){const dx=p.x-pos[j],dy=p.y-pos[j+1],dz=p.z-pos[j+2],d=dx*dx+dy*dy+dz*dz;if(d<bd){bd=d;bi=j}}
    const sd=(p.x-pos[bi])*nrm[bi]+(p.y-pos[bi+1])*nrm[bi+1]+(p.z-pos[bi+2])*nrm[bi+2];const dep=sd<0?Math.sqrt(bd):0;if(dep>best&&dep<0.08){best=dep;bn=new T.Vector3(nrm[bi],nrm[bi+1],nrm[bi+2])}}
   if(best>(opt.tol??0.006)){const ln=bn.clone().transformDirection(inv);const st=(best+0.004)/L(s);K[s].t=K[s].t.map((x,q)=>x+[ln.x,ln.y,ln.z][q]*st);moved=true;log.push(s+(best*100).toFixed(1))}}
  if(!moved)break;IKAPPLY(i,K)}
 window.__AV=log.join(',')};
