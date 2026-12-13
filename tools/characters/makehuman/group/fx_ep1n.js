// 1화 새판 영상(2026-12-13 감독11): 앉은 몸의 팔을 세계 목표점으로(ARMTO), 무릎 끌어안기 손(HUGH)
// ARMTO(i,s,[x,y,z] 세계, 손 모양, 팔꿈치 방향(몸 기준 x 왼쪽 y 위 z 앞), 손 방향 hd(몸 기준, 없으면 팔 방향))
window.ARMTO=(i,s,wt,hs,pe,hd)=>{use(i);const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);
  const loc=n=>{BB[n].updateWorldMatrix(true,false);return g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
  const W=g2.worldToLocal(new T.Vector3(...wt));const S=loc('upperarm_'+s),E0=loc('lowerarm_'+s),H0=loc('hand_'+s);const a=E0.distanceTo(S),b=H0.distanceTo(E0);
  const sg=s=='l'?1:-1;const D=W.clone().sub(S).multiplyScalar(1/(a+b));   // IKAPPLY로 풀어 쇄골 자동 올림(AUTOCL)이 같이 들어가게(2026-12-13 신체오류: 어깨선)
  IKAPPLY(i,{[s]:{t:D.toArray(),p:pe||[sg,-1,-0.3],hd:hd||D.clone().normalize().toArray()}});hand(s,hs||'relax');g2.updateWorldMatrix(true,true)};
// 무릎 끌어안기: 양손을 정강이 앞에(손 모양 grip)
window.HUGH=(i,o)=>{o=o||{};use(i);const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);const wp=n=>{BB[n].updateWorldMatrix(true,false);return BB[n].getWorldPosition(new T.Vector3())};
  const fw=new T.Vector3(0,0,1).applyQuaternion(g2.getWorldQuaternion(new T.Quaternion()));
  for(const s of (o.only||['l','r'])){const k=wp('calf_'+s),f=wp('foot_'+s);const t=k.clone().lerp(f,o.u??0.3).add(fw.clone().multiplyScalar(o.f??0.05));t.y+=o.dy||0;
    const sg=s=='l'?1:-1;ARMTO(i,s,t.toArray(),'grip',[sg,-0.3,-0.6],null)}};
// 다리 모으기(서서 가릴 때): s 쪽 무릎을 안쪽 앞으로 굽혀 허벅지 사이를 막음. k 세기(0~1)
window.LEGX=(i,s,k)=>{use(i);k=k??1;const sg=s=='l'?1:-1;wdir('thigh_'+s,[-sg*0.13*k,-1,0.1*k]);wdir('calf_'+s,[-sg*0.02*k,-1,-0.12*k]);wdir('foot_'+s,[-sg*0.1,-0.45,0.9]);__S.g2.updateWorldMatrix(true,true)};
// 앉아서 팔을 무릎 위에 걸침(가리지 않는 편한 자세)
window.REST=(i)=>{use(i);const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);const wp=n=>{BB[n].updateWorldMatrix(true,false);return BB[n].getWorldPosition(new T.Vector3())};
  const fw=new T.Vector3(0,0,1).applyQuaternion(g2.getWorldQuaternion(new T.Quaternion()));
  for(const s of ['l','r']){const sg=s=='l'?1:-1;const t=wp('thigh_'+s).lerp(wp('calf_'+s),0.62).add(fw.clone().multiplyScalar(0.02));t.y+=0.06;ARMTO(i,s,t.toArray(),'relax',[sg,-0.6,-0.4],[0,-0.3,1])}};
// 두 사람 샷(2026-12-13 감독12): i·j 머리 뼈 가운데를 보고 off만큼 떨어진 곳에서
window.AIM2=(i,j,k,ang,d,cy,fov)=>{const {T}=__S;const hp=n=>{use(n);__S.g2.updateWorldMatrix(true,true);return __S.BB.head.getWorldPosition(new T.Vector3())};
  const fw=n=>{use(n);return new T.Vector3(0,0,1).applyQuaternion(__S.g2.getWorldQuaternion(new T.Quaternion()))};
  const a=hp(i),b=hp(j),v=a.clone().add(b).multiplyScalar(0.5);const u=a.clone().sub(b);u.y=0;u.normalize();const fm=fw(i).add(fw(j));fm.y=0;fm.normalize();
  const f=u.multiplyScalar(k).add(fm);f.y=0;f.normalize().applyAxisAngle(new T.Vector3(0,1,0),ang*Math.PI/180).multiplyScalar(d);
  window.__AIM={c:[v.x+f.x,v.y+cy,v.z+f.z],t:[v.x,v.y+cy,v.z],fov}};
