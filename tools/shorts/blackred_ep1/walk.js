// 미도리 걷기: walkP(p, x, z) p=걸음 위상(라디안), x·z=세계 자리
window.walkP=(p,x,z)=>{const W=window.WSTR||0.5,s=Math.sin(p)*W/0.5,c=Math.cos(p);   // WSTR: 다리 흔들기 크기(기본 0.5)
  __S.g2.position.x=x;__S.g2.position.z=z;const U=__S.g2.userData;if(U.y0===undefined)U.y0=__S.g2.position.y;__S.g2.position.y=U.y0+0.015*Math.abs(Math.cos(p));   // 바닥 맞춤 높이(y0) 위에서 콩콩
  wdir('thigh_l',[0,-1,0.5*s]);wdir('thigh_r',[0,-1,-0.5*s]);
  wdir('calf_l',[0,-1,0.5*s-0.45*Math.max(0,-c)]);wdir('calf_r',[0,-1,-0.5*s-0.45*Math.max(0,c)]);
  wdir('foot_l',[0,-0.35,1]);wdir('foot_r',[0,-0.35,1]);
  wdir('upperarm_l',[0.12,-1,-0.35*s]);wdir('upperarm_r',[-0.12,-1,0.35*s]);
  wdir('lowerarm_l',[0.08,-1,-0.35*s+0.25]);wdir('lowerarm_r',[-0.08,-1,0.35*s+0.25]);
  const H=window.HEEL;if(H){const X=new __S.T.Vector3(1,0,0);for(const k of ['l','r']){__S.BB['foot_'+k].quaternion.multiply(__S.qa(X,H.foot));if(__S.BB['ball_'+k])__S.BB['ball_'+k].quaternion.copy(__S.qa(X,-H.toe))}__S.g2.position.y+=H.lift}   // 하이힐: 발끝 세우기·발가락 되꺾기·몸 올리기(Room1009 kal.json heel 값)
  __S.g2.updateWorldMatrix(true,true)};
window.HEEL=null;   // 하이힐 옷이면 post 앞에 HEEL={foot:40,toe:40,lift:0.0545}
