// 1화 새판 "깨어남"(2026-12-13 촬영10): 바닥에 누운 몸(yoga 도구) + 손으로 가슴·아랫도리 가리기
// BODY(i,{Y:yoga 자세(없으면 서기), fm:[[표정,세기]..]})  — setPose로 표정만 넣고 yoga로 몸을 놓는다(눕기·앉기·무릎)
// COVER(i,s,kind,o): s 팔('l'|'r'), kind 'chest'(반대쪽 가슴을 손바닥으로, 팔뚝이 가까운 쪽 가슴을 가림) | 'crotch'(손끝이 아래로)
//   목표 자리는 바인드 몸에서 재고, 가슴은 spine_03·아랫도리는 pelvis 스킨 변환(뼈.matrixWorld × boneInverse × bindMatrix)으로 지금 몸에 옮긴다
//   o: {dz 앞으로 더 띄움, dy 위아래, p 팔꿈치 방향(몸 기준)}
HANDS.cover={f:[8,10,12,14],t:14,s:-14};HANDS.coverflat={f:[3,5,7,9],t:10,s:-4};
window.BODY=(i,b)=>{use(i);let F={};for(const [nm,wt] of (b.fm||[['neutral',1]])){const f=FACES[nm]||{};for(const k in f)F[k]=(F[k]||0)+f[k]*wt}
  setPose({arms:{l:{raise:-21,fwd:-3,elbow:8},r:{raise:-21,fwd:-3,elbow:8}},face:F});if(b.Y)yoga(b.Y,{});
  hand('l',b.hl||'relax');hand('r',b.hr||'relax');__S.g2.updateWorldMatrix(true,true)};
const __meas=i=>{const m=__S.MS[i];if(m.__cv)return m.__cv;const bd=m.M.meshes.find(x=>x.name=='body');const P=bd.pos.flat?bd.pos.flat():bd.pos;
  const B=n=>m.M.bones.find(x=>x.name===n).head;const s3=B('spine_03'),th=B('thigh_l');const ap={1:null,'-1':null};let zp=-1e9,yp=0,zv=-1e9,yv=0;
  for(let k=0;k<P.length;k+=3){const x=P[k],y=P[k+1],z=P[k+2];
    if(Math.abs(x)>0.4&&Math.abs(x)<1.8&&y>s3[1]+0.2&&y<s3[1]+2.4){const sg=x>0?1:-1;if(!ap[sg]||z>ap[sg][2])ap[sg]=[x,y,z,k/3]}
    if(Math.abs(x)<0.35&&y>th[1]-0.9&&y<th[1]+0.1&&z>zp){zp=z;yp=y}
    if(Math.abs(x)<0.2&&y>th[1]-1.5&&y<th[1]-0.8&&z>zv){zv=z;yv=y}}
  return m.__cv={ap,pub:[0,yp,zp],vul:[0,yv,zv],th}};
window.COVER1=(i,s,kind,o)=>{use(i);o=o||{};const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);
  const me=g2.children.find(c=>c.isSkinnedMesh&&c.name=='body');const C=__meas(i);
  const SK=n=>{const k=me.skeleton.bones.indexOf(BB[n]);BB[n].updateWorldMatrix(true,false);return new T.Matrix4().multiplyMatrices(BB[n].matrixWorld,me.skeleton.boneInverses[k]).multiply(me.bindMatrix)};
  const gi=new T.Matrix4().copy(g2.matrixWorld).invert();const V=a=>new T.Vector3(a[0],a[1],a[2]);
  let palm,hd,hu,pe,bone;const sa=s=='l'?1:-1,dz=o.dz||0,dy=o.dy||0;
  if(kind=='chest'){const sg=-sa,a=C.ap[sg];bone='spine_03';
    palm=V([sg*(Math.abs(a[0])+0.18+(o.dx||0)),a[1]+0.25+dy,a[2]+0.16+dz]);hd=V([sg,0.15,-0.25]).normalize();hu=V([0,0.05,1]);pe=V(o.p||[sa*1,0,0.6])}
  else{bone='pelvis';palm=V([-sa*0.38+(o.dx||0),(C.pub[1]+C.vul[1])/2-0.3+dy,C.pub[2]+0.03+dz]);hd=V([-sa*0.02+(o.tx||0),-0.94,-0.33+(o.tz||0)]).normalize();hu=V([o.ux||0,-0.36,0.93]);pe=V(o.p||(o.pa!=null?[sa*Math.cos(o.pa*Math.PI/180),-0.15,Math.sin(o.pa*Math.PI/180)]:[sa*1,-0.15,-0.35+(o.pz||0)]))}   // tx·tz 손 방향 기울기, ux 손등 방향 기울기, pa 팔꿈치 방향 각도(0 옆·90 앞, 아래팔이 아랫배를 뚫지 않게 앞으로)(어려운 일 21, 숫자만: recover가 섞음)
  if(o.hu)hu=V(o.hu);if(o.hd)hd=V(o.hd).normalize();
  const wr=palm.clone().sub(hd.clone().multiplyScalar(o.hl??(kind=='chest'?0.85:0.55)));
  const M=gi.clone().multiply(SK(bone)),R=new T.Matrix4().extractRotation(M);   // 바인드 → g2 안쪽(모델 단위)
  const W=wr.applyMatrix4(M),HD=hd.applyMatrix4(R).normalize(),HU=hu.applyMatrix4(R).normalize(),PE=pe.applyMatrix4(R).normalize();
  if(o.cl!=null||o.cf!=null){const {qa,Y,Z}=__S;BB['clavicle_'+s].quaternion.copy(qa(Y,-sa*(o.cf||0))).multiply(qa(Z,sa*(o.cl||0)));BB['clavicle_'+s].updateWorldMatrix(false,true)}   // 어깨 내림(cl 음수)·앞으로(cf): 팔이 짧아 아래까지 닿게(어려운 일 21). 값을 그대로 넣음(여러 번 불러도 같음)
  const loc=n=>{BB[n].updateWorldMatrix(true,false);return g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
  const S=loc('upperarm_'+s),E0=loc('lowerarm_'+s),H0=loc('hand_'+s);const a=E0.distanceTo(S),b=H0.distanceTo(E0);
  const D=W.clone().sub(S);D.setLength(Math.max(Math.min(D.length(),(a+b)*0.985),Math.abs(a-b)+0.05));const dd=D.length();
  const x=(a*a-b*b+dd*dd)/(2*dd),h=Math.sqrt(Math.max(0,a*a-x*x));const n=D.clone().normalize();
  const p=PE.clone();p.sub(n.clone().multiplyScalar(p.dot(n)));p.normalize();const E=n.clone().multiplyScalar(x).add(p.multiplyScalar(h));
  wdir('upperarm_'+s,E.toArray());wdir('lowerarm_'+s,D.clone().sub(E).toArray());wdir2('hand_'+s,HD.toArray(),HU.toArray().map(v=>v*(window.HUS??1)),s,o.ax?'middle_01':undefined);   // ax:1 = 손 방향을 손목→가운뎃손가락 뿌리로(뼈 꼬리 방향은 보이는 손과 약 25도 다름)
  if(o.c!=null){const c4=o.c4??o.c+6;HANDS.__c={f:[o.c,o.c+(c4-o.c)/3,o.c+(c4-o.c)*2/3,c4],t:o.th??10,s:o.sp??-12};hand(s,'__c')}else hand(s,o.hand||(kind=='chest'?'cover':'coverflat'));g2.updateWorldMatrix(true,true);   // c 집게 굽힘·c4 새끼 굽힘(사이는 고르게, 음수 = 펴기)
  const got=loc('hand_'+s);window.__MISS=got.distanceTo(W);window.__LOG=(window.__LOG||'')+`LOG cover ${i}${s} ${kind} miss ${got.distanceTo(W).toFixed(2)}\n`};
// AIM(i,뼈,[dx,dy,dz] 카메라를 뼈에서 떨어뜨릴 세계 방향·거리, 목표 dy, 화각): 이번 컷 카메라를 그 뼈에 맞춤(SHOOT 값 대신)
window.AIM=(i,bn,off,tdy,fov)=>{use(i);const {BB,T}=__S;const v=BB[bn].getWorldPosition(new T.Vector3());window.__AIM={c:[v.x+off[0],v.y+off[1],v.z+off[2]],t:[v.x,v.y+(tdy||0),v.z],fov}};
if(!window.SHOOT0){window.SHOOT0=SHOOT;window.SHOOT=(c,t,f)=>{const a=window.__AIM;window.__AIM=null;return a?SHOOT0(a.c,a.t,a.fov||f):SHOOT0(c,t,f)}}
// 노출 점검(인스타 B안, 2026-12-13): EXPO() — 사람마다 꼭지 2·아랫도리 2 자리 피부 점에 초록 작은 공(빨간 손톱과 헷갈리지 않게)(반쯤 묻힘)을 붙인다.
// 손·팔·다리에 가려지면 안 보임. 찍은 그림에서 순빨강 픽셀을 세어(expo.py) 0이 아니면 노출
window.EXPO=()=>{const {T,sc}=__S;__S.MS.forEach((m,i)=>{if(m.g2.position.x>20)return;const me=m.g2.children.find(c=>c.isSkinnedMesh&&c.name=='body');
  if(!m.__ex){const bd=m.M.meshes.find(x=>x.name=='body');const P=bd.pos.flat?bd.pos.flat():bd.pos;const B=n=>m.M.bones.find(x=>x.name===n).head;const s3=B('spine_03'),th=B('thigh_l');
    const best={};const up=(k,j,z)=>{if(!best[k]||z>best[k][1])best[k]=[j,z]};
    for(let k=0;k<P.length;k+=3){const x=P[k],y=P[k+1],z=P[k+2],j=k/3;
      if(Math.abs(x)>0.4&&Math.abs(x)<1.8&&y>s3[1]+0.2&&y<s3[1]+2.4)up(x>0?'nl':'nr',j,z);
      if(Math.abs(x)<0.3&&y>th[1]-0.9&&y<th[1]+0.1)up('pub',j,z);
      if(Math.abs(x)<0.2&&y>th[1]-1.5&&y<th[1]-0.8)up('vul',j,z)}
    m.__ex=Object.values(best).map(b=>b[0])}
  const mat=new T.MeshBasicMaterial({color:[0x00ff00,0x00ff1e,0x00ff37][i]});mat.toneMapped=false;   // 사람마다 파랑 값을 조금 달리(0·30·55)
  const ga=me.geometry.attributes,sk=me.skeleton;m.g2.updateWorldMatrix(true,true);
  for(const j of m.__ex){const p0=new T.Vector3().fromBufferAttribute(ga.position,j),v=new T.Vector3();   // 뼈.matrixWorld × boneInverse × bindMatrix (README 촬영8)
    for(let q=0;q<4;q++){const G=['getX','getY','getZ','getW'][q];const w=ga.skinWeight[G](j);if(!w)continue;const b=ga.skinIndex[G](j);v.add(p0.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(sk.bones[b].matrixWorld,sk.boneInverses[b]).multiply(me.bindMatrix)).multiplyScalar(w))}const s=new T.Mesh(new T.SphereGeometry(0.012,10,8),mat);s.position.copy(v);s.name='EXPO';sc.add(s)}})};
window.EXPOCLR=()=>{const r=[];__S.sc.traverse(o=>{if(o.name=='EXPO')r.push(o)});r.forEach(o=>o.parent.remove(o))};
// 가슴 가리기: 손 높이 dy·손목 자리 hl을 찾아서 두 꼭지가 팔뚝·손 뼈 줄에 가장 가깝게(사람·자세마다 다름)
const __skin=(i,j)=>{const m=__S.MS[i],{T}=__S,me=m.g2.children.find(c=>c.isSkinnedMesh&&c.name=='body'),ga=me.geometry.attributes,sk=me.skeleton;
  const p0=new T.Vector3().fromBufferAttribute(ga.position,j),v=new T.Vector3();
  for(let q=0;q<4;q++){const G=['getX','getY','getZ','getW'][q];const w=ga.skinWeight[G](j);if(!w)continue;const b=ga.skinIndex[G](j);
    v.add(p0.clone().applyMatrix4(new T.Matrix4().multiplyMatrices(sk.bones[b].matrixWorld,sk.boneInverses[b]).multiply(me.bindMatrix)).multiplyScalar(w))}return v};
window.COVER=(i,s,kind,o)=>{o=o||{};if(kind!='chest'||!o.search)return COVER1(i,s,kind,o);use(i);const {BB,T,g2}=__S;const C=__meas(i);const sa=s=='l'?1:-1;
  const W=n=>{BB[n].updateWorldMatrix(true,false);return BB[n].getWorldPosition(new T.Vector3())};
  BB.spine_03.updateWorldMatrix(true,false);const fw=new T.Vector3(0,0,1).applyQuaternion(BB.spine_03.getWorldQuaternion(new T.Quaternion())).normalize();   // 몸 앞 방향(앞에서 본 평면에 눌러서 잰다)
  const pr=v=>v.clone().sub(fw.clone().multiplyScalar(v.dot(fw)));
  const sd=(p0,a0,b0)=>{const p=pr(p0),a=pr(a0),b=pr(b0);const ab=b.clone().sub(a),t=Math.max(0,Math.min(1,p.clone().sub(a).dot(ab)/ab.lengthSq()));return p.distanceTo(a.clone().add(ab.multiplyScalar(t)))};
  let best=null;const save=window.__LOG;
  for(const dy of [-0.1,0,0.1,0.2,0.3,0.4,0.5])for(const hl of [0.6,0.75,0.9]){COVER1(i,s,kind,Object.assign({},o,{dy:(o.dy||0)+dy,hl}));g2.updateWorldMatrix(true,true);
    const nN=__skin(i,C.ap[sa][3]),nF=__skin(i,C.ap[-sa][3]),e=W('lowerarm_'+s),w=W('hand_'+s),f=W('middle_01_'+s);
    const fr=(p,a,b)=>{const ab=b.clone().sub(a),t=Math.max(0,Math.min(1,p.clone().sub(a).dot(ab)/ab.lengthSq()));const q=a.clone().add(ab.multiplyScalar(t));return Math.max(0,p.clone().sub(q).dot(fw)+0.01)};   // 꼭지가 팔보다 앞으로 나오면 벌점(옆에서 보임)
    const sc=sd(nN,e,w)+sd(nF,w,f)*1.2+fr(nN,e,w)*1.5+fr(nF,w,f)*1.5;if(!best||sc<best[0])best=[sc,dy,hl]}
  window.__LOG=save;COVER1(i,s,kind,Object.assign({},o,{dy:(o.dy||0)+best[1],hl:best[2]}));window.__LOG=(window.__LOG||'')+`LOG chest ${i} dy ${best[1]} hl ${best[2]} sc ${best[0].toFixed(3)}\n`};
// AIML: AIM과 같고 카메라 떨어짐을 그 사람 몸 방향(g2: x 왼쪽, y 위, z 앞) 기준으로 준다
window.AIML=(i,bn,off,tdy,fov)=>{use(i);const {T,g2}=__S;const v=new T.Vector3(...off).applyQuaternion(g2.getWorldQuaternion(new T.Quaternion()));AIM(i,bn,[v.x,v.y,v.z],tdy,fov)};
