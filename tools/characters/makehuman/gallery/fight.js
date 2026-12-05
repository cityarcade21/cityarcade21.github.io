// 격투 동작용 도구 (2026-12-04, ACTION_PATTERNS.md 10장 1~2번)
// run.py가 EXTRA=yoga.js,fight.js 로 읽는다(yoga.js의 wdir, groundFrame을 쓴다).
// 좌표는 인물 기준 모델 단위(약 10cm): x = 인물의 왼쪽, y = 위, z = 인물의 앞.
// F = {pp:[골반 이동 x,y,z], py:골반 좌우 돌기(도, +는 앞이 인물 왼쪽으로), tw:허리 비틀기, ln:앞숙임, sd:옆굽힘,
//      hy:고개 추가 돌기, nd:고개 숙임, fl/fr:[발목 목표 x,y,z], yl/yr:발끝 방향(도), el/er:뒤꿈치 들림(0~1),
//      L/R:{c:[가슴 기준 손목 위치], d:[어깨에서 뻗는 방향(인물 기준)], r:뻗는 비율, k:둘 섞기(0=가슴 기준, 1=뻗기), e:[가슴 기준 팔꿈치 방향], u:[가슴 기준 손등 방향]},
//      cam:{ty,cy,d,sx,sy,z}}
// 뼈 방향 + 비틀림까지 정하기: d = 뼈가 향할 방향, up = 손등이 향할 방향(인물 기준). 손목·아래팔에 쓴다
// ax(선택): 뼈 방향 대신 d에 맞출 기준 뼈 이름. 손은 'middle_01'(가운뎃손가락 뿌리 마디)을 넣어 손목→마디 선을 d에 맞춘다(손 뼈 자체는 이 선에서 13도 어긋나 있다)
window.wdir2=(name,d,up,side,ax)=>{const {BB,T,M,g2}=__S;const V=a=>new T.Vector3(a[0],a[1],a[2]);const bd=M.bones.find(x=>x.name===name);const bn=n=>V(M.bones.find(x=>x.name===n).head);
  const r0=(ax?bn(ax+'_'+side):V(bd.tail)).sub(V(bd.head)).normalize();const kn=bn('pinky_01_'+side).sub(bn('index_01_'+side)).normalize();
  const u0=new T.Vector3().crossVectors(kn,r0).multiplyScalar(side=='l'?-1:1);u0.sub(r0.clone().multiplyScalar(u0.dot(r0))).normalize();
  const t=V(d).normalize(),u=V(up);u.sub(t.clone().multiplyScalar(u.dot(t))).normalize();
  const m0=new T.Matrix4().makeBasis(r0,u0,new T.Vector3().crossVectors(r0,u0)),m1=new T.Matrix4().makeBasis(t,u,new T.Vector3().crossVectors(t,u));
  const qf=new T.Quaternion().setFromRotationMatrix(m1.multiply(m0.transpose()));
  const b=BB[name];b.parent.updateWorldMatrix(true,false);const qp=new T.Quaternion(),qg=new T.Quaternion();b.parent.getWorldQuaternion(qp);g2.getWorldQuaternion(qg);
  b.quaternion.copy(qg.invert().multiply(qp).invert().multiply(qf));b.updateWorldMatrix(false,true)};
// 주먹 쥐기 (2026-12-04 사용자: 손가락이 이상함 → 손가락마다 손바닥 쪽으로 접는 축을 따로 계산)
// P = {m:첫마디, p:둘째, d:끝마디 각도, fm·fp·fd:[검지,중지,약지,새끼] 손가락마다 따로 줄 때, ad:손가락을 가운데(중지)로 모으기(도), mc·pc:검지→새끼로 갈수록 더 접기(손가락마다 더하는 각도), to:엄지가 손가락에서 떨어진 정도, t3:엄지 끝이 손가락에서 떨어진 정도, sg:손바닥 방향 부호}
// 엄지 뼈 방향 3개(손 뼈 기준, thumbfit.py가 계산: 검지·중지 둘째 마디 바깥에 얹히고 손가락과 겹치지 않음). 굳힐 때와 찍을 때 같은 값을 써야 굳힌 범위 밖(손목 쪽) 피부가 어긋나지 않는다
window.FIST_TD={"l": [[-0.3102, -0.4809, 0.8201], [0.1417, -0.9027, 0.4063], [0.6132, -0.3898, -0.687]], "r": [[0.3106, -0.4812, 0.8198], [-0.1422, -0.9026, 0.4064], [-0.6134, -0.3899, -0.6868]]};
window.fist=(side,P)=>{const {BB,qa,T,M}=__S;P=Object.assign({m:90,p:90,d:30,ad:-20,t0:-60,t1:35,t2:40,tw:-30,sg:-1},window.FIST||{},P||{});
  const V=a=>new T.Vector3(a[0],a[1],a[2]);const bh=n=>V(M.bones.find(x=>x.name===n).head),bt=n=>V(M.bones.find(x=>x.name===n).tail);
  const h=bh('hand_'+side),n=new T.Vector3().crossVectors(bh('index_01_'+side).sub(h),bh('pinky_01_'+side).sub(h)).normalize().multiplyScalar(P.sg*(side=='l'?1:-1));
  for(const [fi,f] of ['index','middle','ring','pinky'].entries())for(const [j,a] of [['01',(P.fm?P.fm[fi]:P.m)+(P.mc||0)*fi],['02',(P.fp?P.fp[fi]:P.p)+(P.pc||0)*fi],['03',P.fd?P.fd[fi]:P.d]]){const nm=f+'_'+j+'_'+side;const d=bt(nm).sub(bh(nm)).normalize();
    if(j=='01'&&P.ad){const qad=qa(n,P.ad*[-1,0,1,2][fi]*(side=='l'?1:-1));const d2=d.clone().applyQuaternion(qad);BB[nm].quaternion.copy(qa(new T.Vector3().crossVectors(d2,n),a)).multiply(qad)}  // 모으기를 접기 전에(펴진 상태에서) 해야 손가락이 실제로 모인다
    else BB[nm].quaternion.copy(qa(new T.Vector3().crossVectors(d,n),a))}
  // 엄지: 검지·중지 둘째 마디 바깥쪽을 감싸도록 목표 지점을 향하게 한다
  for(const [me,mk] of __S.morphMeshes)for(const [nm,v] of [['palmfill',P.pf??1],['knuckle',P.kn??1],['webfill',P.wf??1]]){const k=mk.indexOf(nm);if(k>=0)me.morphTargetInfluences[k]=v}  // 손바닥 채우기·마디·엄지 사이 보정(palmfill.py, corrective.py로 넣은 모델에서만)
  BB['hand_'+side].updateWorldMatrix(false,true);const g2=__S.g2;const P_=nm=>{const v=new T.Vector3();BB[nm].getWorldPosition(v);return g2.worldToLocal(v)};
  const len=nm=>bt(nm).sub(bh(nm)).length();const pc=P_('hand_'+side).add(P_('middle_01_'+side)).multiplyScalar(0.5);
  const seg=(a,b,t)=>P_(a).lerp(P_(b),t);const tgt=seg('index_02_'+side,'index_03_'+side,0.5).lerp(seg('middle_02_'+side,'middle_03_'+side,0.5),P.tm??0.45);
  const out=tgt.clone().sub(pc).normalize();tgt.add(out.multiplyScalar(P.to??0.2));
  const knb=P_('index_01_'+side).lerp(P_('hand_'+side),P.tk??0.35).add(P_('index_01_'+side).sub(pc).normalize().multiplyScalar(P.tq??0.25));
  const aim=(nm,p)=>{const h0=P_(nm);wdir(nm,p.clone().sub(h0).toArray())};
  const td0=P.td===undefined?window.FIST_TD:P.td;const td=td0&&(td0[side]||td0);if(td&&td.length==3){const qh=new T.Quaternion(),qg=new T.Quaternion();BB['hand_'+side].getWorldQuaternion(qh);g2.getWorldQuaternion(qg);const q=qg.invert().multiply(qh);const tr=P.tr===undefined?window.FIST_TR:P.tr;for(let k=0;k<3;k++){const nm='thumb_0'+(k+1)+'_'+side;wdir(nm,V(td[k]).applyQuaternion(q).toArray());if(tr&&tr[k]){BB[nm].quaternion.multiply(qa(bt(nm).sub(bh(nm)),tr[k]*(side=='l'?1:-1)));BB[nm].updateWorldMatrix(false,true)}}BB['hand_'+side].updateWorldMatrix(false,true);return}  // td: 엄지 뼈 방향 3개를 손 뼈 기준으로 직접 지정(thumbfit.py가 손가락과 겹치지 않게 계산)
  aim('thumb_01_'+side,knb);aim('thumb_02_'+side,tgt);const t3=P_('thumb_03_'+side);const t2=seg('middle_02_'+side,'middle_03_'+side,0.6);t2.add(t2.clone().sub(pc).normalize().multiplyScalar(P.t3??0.1));aim('thumb_03_'+side,t2);
  BB['hand_'+side].updateWorldMatrix(false,true)};
window.fight=(F,o)=>{if(window.__ffill)__ffill.visible=false;const {BB,qa,T,M,g2}=__S;const V=(a)=>new T.Vector3(a[0],a[1],a[2]);const AY=new T.Vector3(0,1,0),AX=new T.Vector3(1,0,0),AZ=new T.Vector3(0,0,1);
  const blen=n=>{const b=M.bones.find(x=>x.name===n);return V(b.tail).sub(V(b.head)).length()};
  const toL=n=>{const v=new T.Vector3();BB[n].getWorldPosition(v);return g2.worldToLocal(v)};
  const relQ=n=>{const q=new T.Quaternion(),qg=new T.Quaternion();BB[n].getWorldQuaternion(q);g2.getWorldQuaternion(qg);return qg.invert().multiply(q)};
  const ik=(A,B,tgt,pole)=>{const H=toL(A);const D=tgt.clone().sub(H);const L1=blen(A),L2=blen(B);let d=D.length();const dm=(L1+L2)*0.998;if(d>dm){D.setLength(dm);d=dm}
    const u=D.clone().normalize();const p=pole.clone().sub(u.clone().multiplyScalar(pole.dot(u))).normalize();const a=(L1*L1-L2*L2+d*d)/(2*d);const h=Math.sqrt(Math.max(0,L1*L1-a*a));
    const K=H.clone().add(u.clone().multiplyScalar(a)).add(p.multiplyScalar(h));wdir(A,K.clone().sub(H).toArray());wdir(B,H.clone().add(D).sub(K).toArray());return D.clone().normalize()};
  // 1) 골반
  const pp=F.pp||[0,0,0];BB.pelvis.position.x+=pp[0];BB.pelvis.position.y+=pp[1];BB.pelvis.position.z+=pp[2];
  BB.pelvis.quaternion.copy(qa(AY,F.py||0));BB.pelvis.updateWorldMatrix(true,true);
  // 2) 허리, 고개 (뼈 자체 회전)
  for(const n of ['spine_01','spine_02','spine_03'])BB[n].quaternion.copy(qa(AY,(F.tw||0)/3)).multiply(qa(AX,(F.ln||0)/3)).multiply(qa(AZ,(F.sd||0)/3));
  const chestYaw=(F.py||0)+(F.tw||0),hy=-chestYaw*0.85+(F.hy||0);
  BB.neck_01.quaternion.copy(qa(AY,hy*0.4)).multiply(qa(AX,(F.nd||0)*0.4));BB.head.quaternion.copy(qa(AY,hy*0.6)).multiply(qa(AX,(F.nd||0)*0.6));
  BB.pelvis.updateWorldMatrix(true,true);
  // 3) 다리: 발목을 목표 지점에 고정, 무릎은 발끝 쪽으로
  for(const s of ['l','r']){const yaw=(F['y'+s]||0)*Math.PI/180,heel=F['e'+s]||0;const fwd=new T.Vector3(Math.sin(yaw),0,Math.cos(yaw));
    const tgt=V(F['f'+s]);tgt.y+=heel*0.55;ik('thigh_'+s,'calf_'+s,tgt,fwd.clone().add(new T.Vector3(0,0.15,0)));
    wdir('foot_'+s,[fwd.x,-0.5-heel*1.1,fwd.z])}
  // 4) 팔: 가슴 기준 위치와 어깨에서 뻗는 위치를 섞는다
  const cq=relQ('spine_03'),co=toL('neck_01');
  for(const s of ['l','r']){const A=F[s.toUpperCase()];if(!A)continue;const sh=toL('upperarm_'+s);
    const pc=V(A.c).applyQuaternion(cq).add(co);const reach=(blen('upperarm_'+s)+blen('lowerarm_'+s))*(A.r||0.95);const pw=sh.clone().add(V(A.d||[0,0,1]).normalize().multiplyScalar(reach));
    const tgt=pc.lerp(pw,A.k||0);const pole=V(A.e||[0,-1,0]).applyQuaternion(cq);const dir=ik('upperarm_'+s,'lowerarm_'+s,tgt,pole);
    const up=V(A.u||[0,0,1]).applyQuaternion(cq);const fa=toL('hand_'+s).sub(toL('lowerarm_'+s));
    const tb=BB['lowertwist1_'+s];
    if(!tb){const bd=M.bones.find(x=>x.name==='lowerarm_'+s);const bn=n=>V(M.bones.find(x=>x.name===n).head);const r0=V(bd.tail).sub(V(bd.head)).normalize();const kn=bn('pinky_01_'+s).sub(bn('index_01_'+s)).normalize();const u0=new T.Vector3().crossVectors(kn,r0).multiplyScalar(s=='l'?-1:1);u0.sub(r0.clone().multiplyScalar(u0.dot(r0))).normalize();const uc=u0.applyQuaternion(relQ('lowerarm_'+s));const uh=uc.clone().add(up.clone().normalize());if(uh.length()>0.2)wdir2('lowerarm_'+s,fa.toArray(),uh.normalize().toArray(),s)}
    const wf=(A.w||0)*Math.PI/180;const un=up.clone().sub(fa.clone().multiplyScalar(up.dot(fa)/fa.lengthSq())).normalize();const hd=fa.clone().normalize().multiplyScalar(Math.cos(wf)).sub(un.multiplyScalar(Math.sin(wf)));  // w: 손목을 손바닥 쪽으로 마는 각도(가드 때 살짝)
    wdir2('hand_'+s,hd.toArray(),up.toArray(),s,'middle_01');
    if(tb){const q=BB['hand_'+s].quaternion,bd=M.bones.find(x=>x.name==='lowerarm_'+s),r0=V(bd.tail).sub(V(bd.head)).normalize(),pj=r0.dot(new T.Vector3(q.x,q.y,q.z));const qt=new T.Quaternion(r0.x*pj,r0.y*pj,r0.z*pj,q.w).normalize(),q0=new T.Quaternion();
      for(let k=1;BB['lowertwist'+k+'_'+s];k++)BB['lowertwist'+k+'_'+s].quaternion.copy(q0).slerp(qt,k/3)}  // 아래팔 비틀림 뼈(armtwist.py로 넣은 모델): 손의 회전 중 아래팔 축으로 도는 몫을 1/3, 2/3, 전부로 나눠 준다 → 비틀림이 팔꿈치~손목에 고르게 퍼진다. 이 뼈가 없는 모델은 예전처럼 아래팔 뼈가 절반을 돈다
    fist(s,A.f)}  // 손목 곧게(2026-12-04 사용자: 손목이 꺾여 있음): 손목→가운데 마디 선을 아래팔 방향에 맞춘다. 전에는 어깨→손목 방향(팔꿈치를 굽히면 아래팔과 다름)에 손 뼈를 맞추고 아래로 조금 숙여서 가드 때 40~50도 꺾였다. 확인: wristAng()
  g2.updateWorldMatrix(true,true);
  groundFrame(o,F.pad);
  // 5) 카메라: 첫 장의 가로 위치를 고정하고, 높이·거리·흔들림은 F.cam으로
  if(!window.__fcam)window.__fcam={tx:o.tx,tz:o.tz};const C=F.cam||{};o.tx=__fcam.tx+(C.sx||0)+(C.bx||0);o.tz=__fcam.tz+(C.bz||0);if(C.ca!==undefined)o.ca=C.ca;o.ty=(C.ty??1.0)+(C.sy||0);o.cy=(C.cy??0.9)+(C.sy||0);o.d=(C.d??4.2)/(C.z||1)};
// 주먹 확인용 카메라: 주먹 가운데를 보고, 주먹 기준 방향 v=[앞, 손등, 새끼 쪽]에서 d미터 떨어져 찍는다 (fist_test.py)
window.fview=(o,v,d,side,world,fill)=>{const {BB,T}=__S;side=side||'l';d=d||0.32;const W=n=>{const p=new T.Vector3();BB[n+'_'+side].getWorldPosition(p);return p};
  const w=W('hand'),m=W('middle_01'),fw=m.clone().sub(w).normalize(),sd=W('pinky_01').sub(W('index_01')).normalize();const up=new T.Vector3().crossVectors(sd,fw).multiplyScalar(side=='l'?-1:1).normalize();
  let c=m.clone().add(fw.clone().multiplyScalar(0.025));{const me=__S.g2.children.find(x=>x.isSkinnedMesh&&x.name=='body');if(me){me.skeleton.update();const q=new T.Vector3(),acc=new T.Vector3();let k=0;const n=me.geometry.attributes.position.count;
    for(let i=0;i<n;i++){me.boneTransform(i,q);q.applyMatrix4(me.matrixWorld);if(q.distanceTo(c)<0.07){acc.add(q);k++}}if(k)c=acc.multiplyScalar(1/k)}}const dir=world?new T.Vector3(v[0],v[1],v[2]).normalize():fw.clone().multiplyScalar(v[0]).add(up.clone().multiplyScalar(v[1])).add(sd.clone().multiplyScalar(v[2])).normalize();  // world=1이면 v는 인물 기준 방향[왼쪽, 위, 앞](주먹이 얼굴 옆에 있어 주먹 기준 방향으로는 머리카락에 걸릴 때)
 
  const cp=c.clone().add(dir.multiplyScalar(d));o.tx=c.x;o.ty=c.y;o.tz=c.z;o.ca=Math.atan2(cp.x-c.x,cp.z-c.z)*180/Math.PI;o.d=Math.hypot(cp.x-c.x,cp.z-c.z)||0.001;o.cy=cp.y;o.fov=30;if(fill){if(!window.__ffill){window.__ffill=new T.PointLight(0xfff4ea,1,0,0);__S.sc.add(__ffill)}__ffill.visible=true;__ffill.intensity=fill;__ffill.position.copy(cp).add(new T.Vector3(0,0.1,0))}};  // fill: 카메라 자리에 보조 조명(손바닥 쪽처럼 위 조명이 닿지 않는 방향을 찍을 때). fight()가 장마다 끈다
// 옷 안쪽 면(목둘레·소매 속으로 보이는 뒷면)이 빛을 못 받아 짙은 회색으로 나오던 것: 뒷면은 옷 색의 그늘진 밝기로 섞는다 (2026-12-04)
window.teeInside=()=>{if(window.__teeIn)return;window.__teeIn=1;__S.g2.traverse(o=>{if(o.isSkinnedMesh&&(o.name=='tee'||o.name=='shorts')){const k0=o.material.customProgramCacheKey?o.material.customProgramCacheKey():'';o.material.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );','if(!gl_FrontFacing)outgoingLight=mix(outgoingLight,diffuseColor.rgb*0.45,0.7);gl_FragColor = vec4( outgoingLight, diffuseColor.a );')};o.material.customProgramCacheKey=()=>k0+'in';o.material.needsUpdate=true}})};
// 어두운 체육관 배경 (2026-12-04 사용자가 화면 배치 B를 고름: ¾ 샷 + 어두운 체육관, 복장은 지금 그대로)
// 색 값이 화면에서 밝게 바뀌어 나오므로(sRGB 출력) 아주 어둡게 넣는다. mood('gym'): 위쪽 따뜻한 조명, 뒤쪽 붉은 테두리 빛, 어두운 바닥, 멀리 샌드백 두 개. 다른 mood로 바꾸면 샌드백은 숨긴다
(()=>{const base=window.mood;window.mood=(m)=>{const {sc,k,pk,cy,pan,floor,T}=__S;
  if(!window.__gym){const g=new T.Group();
    const tex=(w,h,draw)=>{const cv=document.createElement('canvas');cv.width=w;cv.height=h;draw(cv.getContext('2d'),w,h);const t=new T.CanvasTexture(cv);t.encoding=T.sRGBEncoding;t.anisotropy=8;return t};
    // 샌드백: 위아래가 둥근 가죽 자루 + 박음질 띠 + 끈 네 가닥 + 사슬. 하나는 왼쪽 가까이, 하나는 오른쪽 멀리(화면 가장자리에 걸리거나 겹치지 않게)
    const bagT=tex(256,512,(c,w,h)=>{c.fillStyle='#2a0d0c';c.fillRect(0,0,w,h);for(let i=0;i<2600;i++){c.fillStyle='rgba('+(Math.random()<0.5?'0,0,0':'120,60,50')+','+(Math.random()*0.05)+')';c.fillRect(Math.random()*w,Math.random()*h,2+Math.random()*10,1+Math.random()*3)}
      for(const y of [0.1,0.5,0.9]){c.fillStyle='#24090a';c.fillRect(0,h*y-9,w,18);c.fillStyle='rgba(190,150,130,0.35)';for(let x=0;x<w;x+=9){c.fillRect(x,h*y-12,5,1.5);c.fillRect(x,h*y+11,5,1.5)}}
      c.fillStyle='#24090a';c.fillRect(w*0.5-3,0,6,h)});
    const bagM=new T.MeshStandardMaterial({map:bagT,roughness:0.55,metalness:0.05}),dark=new T.MeshStandardMaterial({color:0x0a0a0a,roughness:0.6,metalness:0.6});
    for(const [x,z,ry] of [[-0.02,-2.3,0.6],[1.85,-4.8,2.2]]){const b=new T.Group();b.position.set(x,0,z);b.rotation.y=ry;const R=0.19,H=1.05,Y=1.5;
      const cyl=new T.Mesh(new T.CylinderGeometry(R,R,H,32,1,true),bagM);cyl.position.y=Y;b.add(cyl);
      for(const sg of [1,-1]){const cap=new T.Mesh(new T.SphereGeometry(R,32,12,0,Math.PI*2,0,Math.PI/2),new T.MeshStandardMaterial({color:0x1c0707,roughness:0.6}));cap.scale.y=0.28*sg;cap.position.y=Y+sg*H/2;b.add(cap)}
      const top=Y+H/2+0.05,ring=top+0.38;for(let k=0;k<4;k++){const a=k*Math.PI/2+0.4,p0=new T.Vector3(Math.cos(a)*R*0.8,top-0.04,Math.sin(a)*R*0.8),p1=new T.Vector3(0,ring,0);const st=new T.Mesh(new T.CylinderGeometry(0.007,0.007,p0.distanceTo(p1),6),dark);st.position.copy(p0).lerp(p1,0.5);st.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),p1.clone().sub(p0).normalize());b.add(st)}
      const ch=new T.Mesh(new T.CylinderGeometry(0.009,0.009,3,6),dark);ch.position.y=ring+1.5;b.add(ch);g.add(b)}
    // 벽: 벽돌 줄눈 + 인물 뒤 은은한 빛, 아래로 갈수록 바닥 먼 쪽 색과 같아져 경계선이 안 보이게
    const wallT=tex(2048,1024,(c,w,h)=>{c.fillStyle='#070505';c.fillRect(0,0,w,h);const px=w/30,bh=0.12*px,bw=0.36*px;c.strokeStyle='rgba(0,0,0,0.55)';c.lineWidth=1.5;
      for(let r=0;r*bh<h;r++){c.beginPath();c.moveTo(0,r*bh);c.lineTo(w,r*bh);c.stroke();for(let x=(r%2)*bw/2;x<w;x+=bw){c.beginPath();c.moveTo(x,r*bh);c.lineTo(x,(r+1)*bh);c.stroke();if(Math.random()<0.3){c.fillStyle='rgba(60,30,24,'+(0.04+Math.random()*0.07)+')';c.fillRect(x,r*bh,bw,bh)}}}
      const cx=w/2+0.55*px,cy=h-2.1*px,gr=c.createRadialGradient(cx,cy,0,cx,cy,4.2*px);gr.addColorStop(0,'rgba(120,70,50,0.30)');gr.addColorStop(0.5,'rgba(90,40,30,0.12)');gr.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=gr;c.fillRect(0,0,w,h);
      const lg=c.createLinearGradient(0,h-1.1*px,0,h);lg.addColorStop(0,'rgba(5,3,3,0)');lg.addColorStop(1,'rgba(5,3,3,1)');c.fillStyle=lg;c.fillRect(0,h-1.1*px,w,1.1*px)});
    const wall=new T.Mesh(new T.PlaneGeometry(30,8),new T.MeshBasicMaterial({map:wallT}));wall.position.set(0,4,-5.5);g.add(wall);
    const top=new T.SpotLight(0xffe2c0,1.4,14,0.55,0.6);top.position.set(0.6,5.5,2.5);top.target.position.set(0.55,1,0);g.add(top);g.add(top.target);
    // 바닥: 인물 밑에 조명 웅덩이, 멀어질수록 벽 아래 색으로. 매트 이음선
    const flT=tex(2048,2048,(c,w,h)=>{c.fillStyle='#050303';c.fillRect(0,0,w,h);const px=w/30,cx=w/2+0.55*px,cy=h/2-0.3*px;const gr=c.createRadialGradient(cx,cy,0,cx,cy,4.6*px);gr.addColorStop(0,'#3a302c');gr.addColorStop(0.35,'#231c1a');gr.addColorStop(1,'#050303');c.fillStyle=gr;c.fillRect(0,0,w,h);
      c.strokeStyle='rgba(0,0,0,0.5)';c.lineWidth=2;for(let m=-15;m<=15;m++){c.beginPath();c.moveTo(w/2+m*px,0);c.lineTo(w/2+m*px,h);c.stroke();c.beginPath();c.moveTo(0,h/2+m*px);c.lineTo(w,h/2+m*px);c.stroke()}});
    const fl=new T.Mesh(new T.PlaneGeometry(30,30),new T.MeshBasicMaterial({map:flT}));fl.rotation.x=-Math.PI/2;fl.position.y=0.001;g.add(fl);
    sc.add(g);window.__gym=g}
  __S.r.shadowMap.type=m==='gym'?T.PCFShadowMap:T.PCFSoftShadowMap;k.shadow.radius=m==='gym'?5:1;  // 팔이 가슴에 드리우는 그림자 가장자리를 흐리게(각진 조각처럼 보이던 것)
  const hemi=sc.children.find(x=>x.isHemisphereLight);if(m!=='gym'){__gym.visible=false;floor.visible=true;if(hemi)hemi.intensity=0.7;return base(m)}if(hemi)hemi.intensity=0.32;
  teeInside();  __gym.visible=true;floor.visible=false;sc.background=new T.Color(0x020101);sc.fog=new T.Fog(0x020101,7,16);
  k.color.setHex(0xfff0e0);k.intensity=0.5;k.position.set(2,5,7);pk.color.setHex(0xff5a2a);pk.intensity=1.0;pk.position.set(-0.6,2.0,-1.0);cy.intensity=0;pan.forEach(p=>p.visible=false);
  floor.material.color.setHex(0x010101);floor.material.metalness=0;floor.material.roughness=0.9}})();
// 듀얼 쿼터니언 스키닝 (2026-12-04, 주먹 다듬기 방법 4번): 관절이 많이 꺾일 때 피부가 홀쭉하게 꺼지는 것을 줄이는 계산 방식
// enableDQS()를 한 번 부르면 피부 계산 셰이더를 바꾸고 다시 만든다. 렌더러 파일(lib/three.min.js)은 건드리지 않는다.
// 뼈 행렬은 회전+이동만 있다고 본다(g2의 0.1배 축소는 뼈 행렬과 역행렬에서 서로 상쇄됨).
window.enableDQS=(mix)=>{if(window.__dqs)return;window.__dqs=1;const C=__S.T.ShaderChunk;const MX=(mix??1).toFixed(3);  // mix: 0=기존 방식, 1=듀얼 쿼터니언. 섞으면 부피는 살리고 엄지 사이 깨짐은 줄인다
  C.skinning_pars_vertex+=`
#ifdef USE_SKINNING
vec4 dqQ(mat4 m){mat3 r=mat3(m);float tr=r[0][0]+r[1][1]+r[2][2];vec4 q;
 if(tr>0.0){float s=sqrt(tr+1.0)*2.0;q=vec4((r[1][2]-r[2][1])/s,(r[2][0]-r[0][2])/s,(r[0][1]-r[1][0])/s,0.25*s);}
 else if(r[0][0]>r[1][1]&&r[0][0]>r[2][2]){float s=sqrt(1.0+r[0][0]-r[1][1]-r[2][2])*2.0;q=vec4(0.25*s,(r[1][0]+r[0][1])/s,(r[2][0]+r[0][2])/s,(r[1][2]-r[2][1])/s);}
 else if(r[1][1]>r[2][2]){float s=sqrt(1.0+r[1][1]-r[0][0]-r[2][2])*2.0;q=vec4((r[1][0]+r[0][1])/s,0.25*s,(r[2][1]+r[1][2])/s,(r[2][0]-r[0][2])/s);}
 else{float s=sqrt(1.0+r[2][2]-r[0][0]-r[1][1])*2.0;q=vec4((r[2][0]+r[0][2])/s,(r[2][1]+r[1][2])/s,0.25*s,(r[0][1]-r[1][0])/s);}
 return normalize(q);}
vec4 dqMul(vec4 a,vec4 b){return vec4(a.w*b.xyz+b.w*a.xyz+cross(a.xyz,b.xyz),a.w*b.w-dot(a.xyz,b.xyz));}
vec3 dqRot(vec4 q,vec3 v){return v+2.0*cross(q.xyz,cross(q.xyz,v)+q.w*v);}
#endif
`;
  C.skinbase_vertex+=`
#ifdef USE_SKINNING
vec4 dq0=dqQ(boneMatX),dq1=dqQ(boneMatY),dq2=dqQ(boneMatZ),dq3=dqQ(boneMatW);
vec4 dd0=0.5*dqMul(vec4(boneMatX[3].xyz,0.0),dq0),dd1=0.5*dqMul(vec4(boneMatY[3].xyz,0.0),dq1),dd2=0.5*dqMul(vec4(boneMatZ[3].xyz,0.0),dq2),dd3=0.5*dqMul(vec4(boneMatW[3].xyz,0.0),dq3);
float sg1=dot(dq0,dq1)<0.0?-1.0:1.0,sg2=dot(dq0,dq2)<0.0?-1.0:1.0,sg3=dot(dq0,dq3)<0.0?-1.0:1.0;
vec4 dqR=skinWeight.x*dq0+skinWeight.y*sg1*dq1+skinWeight.z*sg2*dq2+skinWeight.w*sg3*dq3;
vec4 dqD=skinWeight.x*dd0+skinWeight.y*sg1*dd1+skinWeight.z*sg2*dd2+skinWeight.w*sg3*dd3;
float dqL=length(dqR);dqR/=dqL;dqD/=dqL;
#endif
`;
  C.skinnormal_vertex=`
#ifdef USE_SKINNING
mat4 lbM=bindMatrixInverse*(skinWeight.x*boneMatX+skinWeight.y*boneMatY+skinWeight.z*boneMatZ+skinWeight.w*boneMatW)*bindMatrix;
vec3 lbN=(lbM*vec4(objectNormal,0.0)).xyz;
objectNormal=mix(normalize(lbN),normalize((bindMatrixInverse*vec4(dqRot(dqR,(bindMatrix*vec4(objectNormal,0.0)).xyz),0.0)).xyz),${MX});
#ifdef USE_TANGENT
objectTangent=(bindMatrixInverse*vec4(dqRot(dqR,(bindMatrix*vec4(objectTangent,0.0)).xyz),0.0)).xyz;
#endif
#endif
`;
  C.skinning_vertex=`
#ifdef USE_SKINNING
vec3 skP=(bindMatrix*vec4(transformed,1.0)).xyz;
skP=dqRot(dqR,skP)+2.0*(dqR.w*dqD.xyz-dqD.w*dqR.xyz+cross(dqR.xyz,dqD.xyz));
vec4 skV=bindMatrix*vec4(transformed,1.0);vec4 lbP=boneMatX*skV*skinWeight.x+boneMatY*skV*skinWeight.y+boneMatZ*skV*skinWeight.z+boneMatW*skV*skinWeight.w;
transformed=mix((bindMatrixInverse*lbP).xyz,(bindMatrixInverse*vec4(skP,1.0)).xyz,${MX});
#endif
`;
  __S.g2.traverse(o=>{if(o.isSkinnedMesh){o.material.customProgramCacheKey=()=>'dqs'+MX;o.material.needsUpdate=true}})};  // 캐시 키를 바꿔야 예전 셰이더를 재사용하지 않는다
// 주먹 굳히기 (2026-12-04, 주먹 다듬기 방법 5번: 주먹 전용 손): 지금 자세의 손 피부 점 위치를 손 뼈 기준 좌표로 꺼낸다.
// 반드시 인물을 돌리지 않은 상태(o.yaw=0)에서 부를 것: 돌린 상태면 이 렌더러가 피부에 회전을 한 번 더 적용해 좌표가 어긋난다.
// 손(손바닥·손가락·엄지) 뼈에만 묶인 점들이 대상. 7차 2판: 아래팔 끝 비틀림 뼈(lowertwist3)에도 묶인 손목 쪽 점은 xl·xr로 따로 꺼낸다(bakefist.py EXT). 모양 보정(모프)까지 넣은 기존 방식 피부 계산 결과. bakefist.py가 이걸 받아 모델에 넣는다.
window.bakeHands=()=>{const {BB,T,g2}=__S;const me=g2.children.find(x=>x.isSkinnedMesh&&x.name=='body');const G=me.geometry,P=G.attributes.position,SI=G.attributes.skinIndex,SW=G.attributes.skinWeight;
  const sk=me.skeleton;sk.update();const bn=sk.bones.map(b=>b.name);const out={};
  const MA=G.morphAttributes.position||[],inf=me.morphTargetInfluences||[];
  for(const s of ['l','r']){const hb=new Set(['hand_'+s,...['index','middle','ring','pinky','thumb'].flatMap(f=>['01','02','03'].map(j=>f+'_'+j+'_'+s))].map(n=>bn.indexOf(n)));
    const hv=new T.Vector3();BB['hand_'+s].getWorldPosition(hv);g2.worldToLocal(hv);const hq=new T.Quaternion(),qg=new T.Quaternion();BB['hand_'+s].getWorldQuaternion(hq);g2.getWorldQuaternion(qg);const qi=qg.invert().multiply(hq).invert();
    const rows=[],rowsx=[];const tw3=bn.indexOf('lowertwist3_'+s);const v=new T.Vector3(),acc=new T.Vector3(),tmp=new T.Vector3(),m=new T.Matrix4();
    for(let i=0;i<P.count;i++){let wh=0;for(let k=0;k<4;k++){const w=SW.array[i*4+k];if(w>0&&hb.has(SI.array[i*4+k]))wh+=w}let wt=0;if(wh<0.99){for(let k=0;k<4;k++)if(SI.array[i*4+k]===tw3)wt+=SW.array[i*4+k];if(tw3<0||wh+wt<0.99||wt>0.97)continue}
      v.fromBufferAttribute(P,i);for(let t=0;t<MA.length;t++)if(inf[t])v.addScaledVector(tmp.fromBufferAttribute(MA[t],i),inf[t]);
      v.applyMatrix4(me.bindMatrix);acc.set(0,0,0);for(let k=0;k<4;k++){const w=SW.array[i*4+k];if(!w)continue;const b=SI.array[i*4+k];m.multiplyMatrices(sk.bones[b].matrixWorld,sk.boneInverses[b]);acc.addScaledVector(tmp.copy(v).applyMatrix4(m),w)}
      acc.applyMatrix4(me.bindMatrixInverse).sub(hv).applyQuaternion(qi);(wh<0.99?rowsx:rows).push([i,+acc.x.toFixed(5),+acc.y.toFixed(5),+acc.z.toFixed(5)])}
    out[s]=rows;out['x'+s]=rowsx;const bl={};for(const n of [...hb].map(i=>bn[i])){const b=BB[n],e=new T.Vector3();b.getWorldPosition(e);g2.worldToLocal(e);e.sub(hv).applyQuaternion(qi);bl[n]=[+e.x.toFixed(5),+e.y.toFixed(5),+e.z.toFixed(5)];if(n.includes('_03_')){const bd=__S.M.bones.find(x=>x.name===n);const t=new T.Vector3(bd.tail[0]-bd.head[0],bd.tail[1]-bd.head[1],bd.tail[2]-bd.head[2]);b.localToWorld(t);g2.worldToLocal(t);t.sub(hv).applyQuaternion(qi);bl[n+'_tip']=[+t.x.toFixed(5),+t.y.toFixed(5),+t.z.toFixed(5)]}}out['bones_'+s]=bl}  // 뼈 머리 위치도 손 뼈 기준으로(bakefist.py가 엄지를 둥글게 다듬을 때 씀)
  console.log('LOGBAKE'+JSON.stringify(out))};
// 손목 꺾임 재기(확인용): 아래팔 방향과 손목→가운데 마디 선의 차이. flex = 손바닥 쪽(+)·손등 쪽(-), ulnar = 새끼 쪽(+)·엄지 쪽(-). 기본 자세는 약 2, -6도
window.wristAng=(tag)=>{const {BB,T}=__S;const out={};for(const s of ['l','r']){const W=n=>{const p=new T.Vector3();BB[n+'_'+s].getWorldPosition(p);return p};
  const h=W('hand'),f=h.clone().sub(W('lowerarm')).normalize(),fw=W('middle_01').sub(h).normalize(),sd=W('pinky_01').sub(W('index_01')).normalize();
  const up=new T.Vector3().crossVectors(sd,fw).multiplyScalar(s=='l'?-1:1).normalize();const sd2=new T.Vector3().crossVectors(fw,up).multiplyScalar(s=='l'?-1:1);
  const D=x=>+(Math.asin(Math.max(-1,Math.min(1,x)))*180/Math.PI).toFixed(1);
  const e=h.clone().sub(W('lowerarm')).normalize(),ua=W('lowerarm').sub(W('upperarm')).normalize();
  const tb=BB['lowertwist3_'+s];out[s]={flex:D(f.dot(up)),ulnar:D(-f.dot(sd2)),elbow:+(Math.acos(e.dot(ua))*180/Math.PI).toFixed(0),twist:tb?+(2*Math.acos(Math.min(1,Math.abs(tb.quaternion.w)))*180/Math.PI).toFixed(0):null}}
  console.log('LOGW '+tag+' '+JSON.stringify(out))};
