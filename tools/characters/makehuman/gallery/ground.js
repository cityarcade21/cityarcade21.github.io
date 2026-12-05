// 바닥 붙이기(2026-12-05 케이 11): 앉기·무릎 굽힌 자세에서 발이 떠 보이던 것. setPose 뒤에 standGround()를 부른다.
// ① footFlat: 발 뼈를 쉬는 자세(바닥과 평평)의 세계 방향으로 되돌린다. 몸이 돌아선 만큼(골반의 세로축 돌림)은 따라간다. k(0~1)로 섞는다.
// ② groundFrame과 같은 방식으로 가장 낮은 점을 바닥 위 pad에 맞춘다(카메라 o 값은 건드리지 않음).
window.footFlat=(k)=>{const {BB,T,g2}=__S;k=k??1;g2.updateWorldMatrix(true,true);
  const qp=new T.Quaternion();BB.pelvis.getWorldQuaternion(qp);const e=new T.Euler().setFromQuaternion(qp,'YXZ');const qy=new T.Quaternion().setFromEuler(new T.Euler(0,e.y,0,'YXZ'));
  for(const s of ['l','r']){const b=BB['foot_'+s];if(!b)continue;b.parent.updateWorldMatrix(true,false);const pq=new T.Quaternion();b.parent.getWorldQuaternion(pq);
    const want=qy.clone();const loc=pq.invert().multiply(want);b.quaternion.slerp(loc,k);b.updateWorldMatrix(false,true)}};
window.standGround=(k,pad)=>{footFlat(k);groundFrame({},pad)};
