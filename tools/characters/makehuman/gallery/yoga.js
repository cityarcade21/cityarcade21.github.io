// 요가처럼 몸이 눕거나 접히는 자세용 도구 (2026-12-04 사용자: 고양이 자세 포함 요가 자세 10개)
// run.py가 EXTRA=yoga.js 로 읽는다. 찍을 때 o.post 에서 yoga({...}, o) 를 부른다.
// 방향은 인물 기준(찍을 때 돌린 각도와 상관없음): x = 인물의 왼쪽, y = 위, z = 인물의 앞.
window.wdir=(name,d)=>{const {BB,T,M}=__S;const b=BB[name],bd=M.bones.find(x=>x.name===name);
  const rest=new T.Vector3(bd.tail[0]-bd.head[0],bd.tail[1]-bd.head[1],bd.tail[2]-bd.head[2]).normalize();
  b.parent.updateWorldMatrix(true,false);const qp=new T.Quaternion(),qg=new T.Quaternion();b.parent.getWorldQuaternion(qp);__S.g2.getWorldQuaternion(qg);
  const rel=qg.invert().multiply(qp);const t=new T.Vector3(...d).normalize().applyQuaternion(rel.invert());
  b.quaternion.setFromUnitVectors(rest,t);b.updateWorldMatrix(false,true)};
// 몸에서 가장 낮은 점을 바닥에 붙이고(pad만큼 띄움), 몸 전체가 화면에 들어오게 카메라를 맞춘다
window.groundFrame=(o,pad)=>{const {g2,T}=__S;g2.updateWorldMatrix(true,true);for(const n in __S.BB)__S.BB[n].updateWorldMatrix(true,false);
  const mn=new T.Vector3(1e9,1e9,1e9),mx=new T.Vector3(-1e9,-1e9,-1e9),v=new T.Vector3();
  g2.children.forEach(me=>{if(!me.isSkinnedMesh||!['body','shorts','shoes','hair','tee'].includes(me.name))return;me.skeleton.update();const n=me.geometry.attributes.position.count;
    for(let i=0;i<n;i+=3){me.boneTransform(i,v);v.applyMatrix4(me.matrixWorld);mn.min(v);mx.max(v)}});
  const dy=(pad??0.004)-mn.y;__S.BB.pelvis.position.y+=dy/g2.scale.y;mn.y+=dy;mx.y+=dy;g2.updateWorldMatrix(true,true);  // g2를 옮기면 뼈와 몸에 두 번 적용되어 어긋난다. 골반 뼈를 옮긴다
  const c=mn.clone().add(mx).multiplyScalar(0.5),sz=mx.clone().sub(mn);const fov=(o.fov||24)*Math.PI/180,asp=__S.W/__S.H;
  const need=Math.max(sz.y/(2*Math.tan(fov/2)),Math.max(sz.x,sz.z)/(2*Math.tan(fov/2)*asp))*(o.zoom||1.25)+Math.max(sz.x,sz.z)/2;
  o.tx=c.x;o.tz=c.z;o.ty=c.y;o.d=o.d||need;if(o.cy===undefined)o.cy=c.y+(o.up||0.25)};
// 자세 한 번에: Y = {pelvis:[축x,축y,축z,각도] 또는 생략, 뼈이름:[x,y,z], ...}
window.yoga=(Y,o)=>{const {BB,qa,X,Y:YA,Z,T}=__S;
  if(Y.pelvis){const [ax,ay,az,deg]=Y.pelvis;BB.pelvis.quaternion.copy(qa(new T.Vector3(ax,ay,az),deg))}
  BB.pelvis.updateWorldMatrix(true,true);
  const order=['spine_01','spine_02','spine_03','neck_01','head','thigh_l','calf_l','foot_l','thigh_r','calf_r','foot_r','clavicle_l','upperarm_l','lowerarm_l','hand_l','clavicle_r','upperarm_r','lowerarm_r','hand_r'];
  const R=Y.rot||{};  // 고개·허리 돌리기 등 뼈 자체 회전(방향을 정한 다음, 자식 뼈보다 먼저)
  for(const n of order){if(Y[n])wdir(n,Y[n]);if(R[n]){const [ax,ay,az,deg]=R[n];BB[n].quaternion.multiply(qa(new T.Vector3(ax,ay,az),deg));BB[n].updateWorldMatrix(false,true)}}
  groundFrame(o,Y.pad)};
// 가까이 찍기: yoga() 다음에 focus(o,'head',0.9,0.1) → 그 뼈를 보고 d(미터) 거리, 뼈보다 h만큼 높은 곳에서
window.focus=(o,bone,d,h)=>{const v=new __S.T.Vector3();__S.BB[bone].getWorldPosition(v);o.tx=v.x;o.ty=v.y;o.tz=v.z;o.d=d;o.cy=v.y+(h||0)};
