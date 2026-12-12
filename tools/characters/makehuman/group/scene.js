// 둥글게 서기 + 자세 도구
window.CIRCLE=(R,angs)=>{__S.MS.forEach((m,i)=>{const a=angs[i]*__S.D2R;const r=Array.isArray(R)?R[i]:R;m.g2.position.x=r*Math.sin(a);m.g2.position.z=r*Math.cos(a);m.g2.rotation.y=a+Math.PI;m.g2.updateWorldMatrix(true,true)})};
const STANDPOST=(BB,qa,Z)=>{for(const [n,sg] of [['l',1],['r',-1]]){BB['thigh_'+n].quaternion.multiply(qa(Z,-sg*5.5));BB['foot_'+n].quaternion.multiply(qa(Z,sg*5.5));BB['clavicle_'+n].quaternion.multiply(qa(Z,sg*(-7)))}};
const fixDown=n=>{const {T,BB,g2}=__S;g2.updateWorldMatrix(true,true);const lo=BB['lowerarm_'+n],h=BB['hand_'+n];const gq=g2.getWorldQuaternion(new T.Quaternion());const e=lo.getWorldPosition(new T.Vector3()),hp=h.getWorldPosition(new T.Vector3());const f=hp.sub(e).normalize();const down=new T.Vector3(0,-1,0).applyQuaternion(gq);const q=new T.Quaternion().setFromUnitVectors(f,down);const bw=lo.getWorldQuaternion(new T.Quaternion());const pw=lo.parent.getWorldQuaternion(new T.Quaternion()).invert();lo.quaternion.copy(pw.multiply(q.multiply(bw)));g2.updateWorldMatrix(true,true)};
// 머리 위치(세계)
window.headPos=i=>{use(i);const v=new __S.T.Vector3();__S.g2.updateWorldMatrix(true,true);__S.BB.head.getWorldPosition(v);v.y+=0.08;return v};
// 사람 i의 자세. o: {arms:{l:..,r:..}(setPose 값) , w:{bone:[x,y,z]}(wdir), down:['l','r'], hl,hr, look:j 또는 [x,y,z], face, lean:[x,y,z], hip, kneeL, kneeR, dx, extra:[yaw,pitch,tilt]}
window.POSE=(i,o)=>{use(i);const {BB,qa,X,Y,Z,T,g2}=__S;
 // 바라볼 곳 → 고개 각도(사람 기준)
 let yaw=0,pit=0;if(o.look!=null){const tgt=Array.isArray(o.look)?new T.Vector3(...o.look):headPos(o.look);use(i);
   BB.head.getWorldPosition(new T.Vector3());const me=new T.Vector3();setPose({arms:{l:{raise:-21},r:{raise:-21}}});BB.head.getWorldPosition(me);me.y+=0.08;
   const d=tgt.clone().sub(me).applyQuaternion(g2.getWorldQuaternion(new T.Quaternion()).invert());yaw=Math.atan2(d.x,d.z)/__S.D2R;pit=-Math.atan2(d.y,Math.hypot(d.x,d.z))/__S.D2R;yaw=Math.max(-70,Math.min(70,yaw))}
 const ex=o.extra||[0,0,0];const sy=yaw*0.35;
 let F;if(o.fm){F={};for(const [nm,wt] of o.fm){const f=FACES[nm]||{};for(const k in f)F[k]=(F[k]||0)+f[k]*wt}}else F=typeof o.face=='string'?FACES[o.face]:(o.face||FACES.neutral);
 const arms=o.arms||{};const A={l:arms.l||{raise:-21,fwd:-3,elbow:8},r:arms.r||{raise:-21,fwd:-3,elbow:8}};
 setPose({arms:A,head:[pit*0.8+ex[1],(yaw-sy)+ex[0],ex[2]],spine:[(o.lean||[0,0,0])[0],sy+(o.lean||[0,0,0])[1],(o.lean||[0,0,0])[2]],hipRoll:o.hip||0,kneeL:o.kneeL||0,kneeR:o.kneeR||0,dx:o.dx||0,face:F});
 STANDPOST(BB,qa,Z);
 for(const s of ['l','r'])if(!arms[s]||(o.down||[]).includes(s))fixDown(s);
 if(o.w)for(const n of ['clavicle_l','clavicle_r','upperarm_l','upperarm_r','lowerarm_l','lowerarm_r','hand_l','hand_r'])if(o.w[n])wdir(n,o.w[n]);
 hand('l',o.hl||'relax');hand('r',o.hr||'relax');if(o.yoga){yoga(o.yoga,{});}g2.updateWorldMatrix(true,true)};
window.SHOOT=(c,t,fov)=>{const {cam,r,sc,W,H}=__S;cam.fov=fov||30;cam.aspect=W/H;cam.updateProjectionMatrix();cam.position.set(...c);cam.lookAt(...t);r.render(sc,cam);return ''};

FACES.talk={'mouth-open':0.32,'mouth-corner-puller':0.1};
