// 뼈 행렬 뽑기(2026-12-13 어려운 일 17, armpit_fix.py 재료): 장면 post에 DUMPB(사람 번호)를 넣으면 그 자세의 뼈마다 '몸 기준 4×4'를 LOGBONES{...} 한 줄로 찍는다.
// HELPX="$(cat fx_ep2.js wrist.js dumpbones.js)" python3 mk_ep1.py .. → node group.js .. | grep LOGBONES | sed 's/^LOGBONES//' > armup_<누구>.json
;window.DUMPB=(i)=>{const m=__S.MS[i];const T=__S.T;m.g2.updateWorldMatrix(true,true);let o;m.g2.traverse(x=>{if(x.isSkinnedMesh&&x.name=='body'&&!x.material.wireframe)o=x});const sk=o.skeleton;
 o.updateMatrixWorld(true);const inv=new T.Matrix4().copy(o.matrixWorld).invert();const out={};sk.bones.forEach((b,j)=>{const mm=new T.Matrix4().multiplyMatrices(b.matrixWorld,sk.boneInverses[j]);mm.premultiply(inv).multiply(o.bindMatrix);out[b.name]=Array.from(mm.elements).map(v=>+v.toFixed(6))});
 console.log('LOGBONES'+JSON.stringify(out))};
