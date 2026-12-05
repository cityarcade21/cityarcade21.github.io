// 모션캡처 옮기기 시험(2026-12-05 케이 11): CMU 관절 위치(mocap_shots.py가 케이 방향·크기로 맞춰 줌)를 받아 뼈 방향을 맞춘다.
// 골반은 엉덩이 좌우선과 허리 위 방향으로 돌리고, 나머지 뼈는 wdir(뼈, 방향)으로 부모부터 차례로 겨눈다(뼈 자체의 비틀림은 옮기지 않음).
window.MOCAP_MAP=[['spine_01','root','lowerback'],['spine_02','lowerback','upperback'],['spine_03','upperback','thorax'],['neck_01','lowerneck','upperneck'],['head','upperneck','head'],
 ['thigh_l','lhipjoint','lfemur'],['calf_l','lfemur','ltibia'],['foot_l','ltibia','lfoot'],['thigh_r','rhipjoint','rfemur'],['calf_r','rfemur','rtibia'],['foot_r','rtibia','rfoot'],
 ['clavicle_l','thorax','lclavicle'],['upperarm_l','lclavicle','lhumerus'],['lowerarm_l','lhumerus','lradius'],['hand_l','lwrist','lhand'],
 ['clavicle_r','thorax','rclavicle'],['upperarm_r','rclavicle','rhumerus'],['lowerarm_r','rhumerus','rradius'],['hand_r','rwrist','rhand']];
window.mocapPose=(F,opt)=>{const {BB,T,M,g2}=__S;opt=opt||{};const V=a=>new T.Vector3(a[0],a[1],a[2]);const bd=n=>M.bones.find(x=>x.name===n);
  const basis=(l,u)=>{l=l.clone().normalize();const f=new T.Vector3().crossVectors(l,u).normalize();const u2=new T.Vector3().crossVectors(f,l).normalize();return new T.Matrix4().makeBasis(l,u2,f)};
  const l0=V(bd('thigh_l').head).sub(V(bd('thigh_r').head)),u0=new T.Vector3(0,1,0);
  const l1=V(F.lhipjoint).sub(V(F.rhipjoint)),u1=V(F.lowerback).sub(V(F.root));
  const q=new T.Quaternion().setFromRotationMatrix(basis(l1,u1).multiply(basis(l0,u0).invert()));
  BB.pelvis.quaternion.copy(q);BB.pelvis.updateWorldMatrix(true,true);
  for(const [b,a,c] of MOCAP_MAP){if(!BB[b]||!F[a]||!F[c])continue;wdir(b,V(F[c]).sub(V(F[a])).toArray())}
  g2.updateWorldMatrix(true,true)};
