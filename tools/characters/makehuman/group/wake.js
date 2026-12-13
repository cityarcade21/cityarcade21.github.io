// 1화 새판 "깨어남"(2026-12-13 촬영10): 바닥에 누운 몸(yoga 도구) + 손으로 가슴·아랫도리 가리기
// BODY(i,{Y:yoga 자세(없으면 서기), fm:[[표정,세기]..]})  — setPose로 표정만 넣고 yoga로 몸을 놓는다(눕기·앉기·무릎)
// COVER(i,s,kind,o): s 팔('l'|'r'), kind 'chest'(반대쪽 가슴을 손바닥으로, 팔뚝이 가까운 쪽 가슴을 가림) | 'crotch'(손끝이 아래로)
//   목표 자리는 바인드 몸에서 재고, 가슴은 spine_03·아랫도리는 pelvis 스킨 변환(뼈.matrixWorld × boneInverse × bindMatrix)으로 지금 몸에 옮긴다
//   o: {dz 앞으로 더 띄움, dy 위아래, p 팔꿈치 방향(몸 기준)}
HANDS.cover={f:[8,10,12,14],t:14,s:-8};HANDS.coverflat={f:[3,4,5,6],t:10,s:-6};
window.BODY=(i,b)=>{use(i);let F={};for(const [nm,wt] of (b.fm||[['neutral',1]])){const f=FACES[nm]||{};for(const k in f)F[k]=(F[k]||0)+f[k]*wt}
  setPose({arms:{l:{raise:-21,fwd:-3,elbow:8},r:{raise:-21,fwd:-3,elbow:8}},face:F});if(b.Y)yoga(b.Y,{});
  hand('l',b.hl||'relax');hand('r',b.hr||'relax');__S.g2.updateWorldMatrix(true,true)};
const __meas=i=>{const m=__S.MS[i];if(m.__cv)return m.__cv;const bd=m.M.meshes.find(x=>x.name=='body');const P=bd.pos.flat?bd.pos.flat():bd.pos;
  const B=n=>m.M.bones.find(x=>x.name===n).head;const s3=B('spine_03'),th=B('thigh_l');const ap={1:null,'-1':null};let zp=-1e9,yp=0;
  for(let k=0;k<P.length;k+=3){const x=P[k],y=P[k+1],z=P[k+2];
    if(Math.abs(x)>0.4&&Math.abs(x)<1.8&&y>s3[1]+0.2&&y<s3[1]+2.4){const sg=x>0?1:-1;if(!ap[sg]||z>ap[sg][2])ap[sg]=[x,y,z]}
    if(Math.abs(x)<0.35&&y>th[1]-0.9&&y<th[1]+0.1&&z>zp){zp=z;yp=y}}
  return m.__cv={ap,pub:[0,yp,zp],th}};
window.COVER=(i,s,kind,o)=>{use(i);o=o||{};const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);
  const me=g2.children.find(c=>c.isSkinnedMesh&&c.name=='body');const C=__meas(i);
  const SK=n=>{const k=me.skeleton.bones.indexOf(BB[n]);BB[n].updateWorldMatrix(true,false);return new T.Matrix4().multiplyMatrices(BB[n].matrixWorld,me.skeleton.boneInverses[k]).multiply(me.bindMatrix)};
  const gi=new T.Matrix4().copy(g2.matrixWorld).invert();const V=a=>new T.Vector3(a[0],a[1],a[2]);
  let palm,hd,hu,pe,bone;const sa=s=='l'?1:-1,dz=o.dz||0,dy=o.dy||0;
  if(kind=='chest'){const sg=-sa,a=C.ap[sg];bone='spine_03';
    palm=V([sg*(Math.abs(a[0])-0.05),a[1]+0.28+dy,a[2]+0.16+dz]);hd=V([sg,0.15,-0.25]).normalize();hu=V([0,0.05,1]);pe=V(o.p||[sa*1,-0.2,0.6])}
  else{bone='pelvis';palm=V([0,C.th[1]-0.35+dy,C.pub[2]+0.16+dz]);hd=V([-sa*0.22,-0.9,-0.35]).normalize();hu=V([0,-0.36,0.93]);pe=V(o.p||[sa*1,-0.15,-0.35])}
  const wr=palm.clone().sub(hd.clone().multiplyScalar(o.hl??(kind=='chest'?0.6:0.5)));
  const M=gi.clone().multiply(SK(bone)),R=new T.Matrix4().extractRotation(M);   // 바인드 → g2 안쪽(모델 단위)
  const W=wr.applyMatrix4(M),HD=hd.applyMatrix4(R).normalize(),HU=hu.applyMatrix4(R).normalize(),PE=pe.applyMatrix4(R).normalize();
  const loc=n=>{BB[n].updateWorldMatrix(true,false);return g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
  const S=loc('upperarm_'+s),E0=loc('lowerarm_'+s),H0=loc('hand_'+s);const a=E0.distanceTo(S),b=H0.distanceTo(E0);
  const D=W.clone().sub(S);D.setLength(Math.max(Math.min(D.length(),(a+b)*0.985),Math.abs(a-b)+0.05));const dd=D.length();
  const x=(a*a-b*b+dd*dd)/(2*dd),h=Math.sqrt(Math.max(0,a*a-x*x));const n=D.clone().normalize();
  const p=PE.clone();p.sub(n.clone().multiplyScalar(p.dot(n)));p.normalize();const E=n.clone().multiplyScalar(x).add(p.multiplyScalar(h));
  wdir('upperarm_'+s,E.toArray());wdir('lowerarm_'+s,D.clone().sub(E).toArray());wdir2('hand_'+s,HD.toArray(),HU.toArray().map(v=>v*(window.HUS??1)),s);
  hand(s,o.hand||(kind=='chest'?'cover':'coverflat'));g2.updateWorldMatrix(true,true);
  const got=loc('hand_'+s);window.__LOG=(window.__LOG||'')+`LOG cover ${i}${s} ${kind} miss ${got.distanceTo(W).toFixed(2)}\n`};
// AIM(i,뼈,[dx,dy,dz] 카메라를 뼈에서 떨어뜨릴 세계 방향·거리, 목표 dy, 화각): 이번 컷 카메라를 그 뼈에 맞춤(SHOOT 값 대신)
window.AIM=(i,bn,off,tdy,fov)=>{use(i);const {BB,T}=__S;const v=BB[bn].getWorldPosition(new T.Vector3());window.__AIM={c:[v.x+off[0],v.y+off[1],v.z+off[2]],t:[v.x,v.y+(tdy||0),v.z],fov}};
if(!window.SHOOT0){window.SHOOT0=SHOOT;window.SHOOT=(c,t,f)=>{const a=window.__AIM;window.__AIM=null;return a?SHOOT0(a.c,a.t,a.fov||f):SHOOT0(c,t,f)}}
