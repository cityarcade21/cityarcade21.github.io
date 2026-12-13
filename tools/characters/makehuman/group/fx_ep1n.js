// 1화 새판 영상(2026-12-13 감독11): 앉은 몸의 팔을 세계 목표점으로(ARMTO), 무릎 끌어안기 손(HUGH)
// ARMTO(i,s,[x,y,z] 세계, 손 모양, 팔꿈치 방향(몸 기준 x 왼쪽 y 위 z 앞), 손 방향 hd(몸 기준, 없으면 팔 방향))
window.ARMTO=(i,s,wt,hs,pe,hd)=>{use(i);const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);
  const loc=n=>{BB[n].updateWorldMatrix(true,false);return g2.worldToLocal(BB[n].getWorldPosition(new T.Vector3()))};
  const W=g2.worldToLocal(new T.Vector3(...wt));const S=loc('upperarm_'+s),E0=loc('lowerarm_'+s),H0=loc('hand_'+s);const a=E0.distanceTo(S),b=H0.distanceTo(E0);
  const D=W.clone().sub(S);D.setLength(Math.max(Math.min(D.length(),(a+b)*0.985),Math.abs(a-b)+0.05));const dd=D.length();
  const x=(a*a-b*b+dd*dd)/(2*dd),h=Math.sqrt(Math.max(0,a*a-x*x));const n=D.clone().normalize();
  const sg=s=='l'?1:-1;const p=new T.Vector3(...(pe||[sg,-1,-0.3]));p.sub(n.clone().multiplyScalar(p.dot(n)));if(p.length()<1e-4)p.set(sg,-1,0);p.normalize();
  const E=n.clone().multiplyScalar(x).add(p.multiplyScalar(h));
  wdir('upperarm_'+s,E.toArray());const fa=D.clone().sub(E);wdir('lowerarm_'+s,fa.toArray());wdir('hand_'+s,(hd?new T.Vector3(...hd):fa.clone().normalize()).toArray());
  hand(s,hs||'relax');g2.updateWorldMatrix(true,true)};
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
  for(const s of ['l','r']){const sg=s=='l'?1:-1;const t=wp('calf_'+s).add(fw.clone().multiplyScalar(0.1));t.y+=0.02;ARMTO(i,s,t.toArray(),'relax',[sg,-0.6,-0.4],[0,-0.3,1])}};
