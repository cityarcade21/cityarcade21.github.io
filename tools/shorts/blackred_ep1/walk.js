// 미도리 걷기: walkP(p, x, z) p=걸음 위상(라디안), x·z=세계 자리
window.walkP=(p,x,z)=>{const s=Math.sin(p),c=Math.cos(p);
  __S.g2.position.x=x;__S.g2.position.z=z;__S.g2.position.y=0.015*Math.abs(Math.cos(p));
  wdir('thigh_l',[0,-1,0.5*s]);wdir('thigh_r',[0,-1,-0.5*s]);
  wdir('calf_l',[0,-1,0.5*s-0.45*Math.max(0,-c)]);wdir('calf_r',[0,-1,-0.5*s-0.45*Math.max(0,c)]);
  wdir('foot_l',[0,-0.35,1]);wdir('foot_r',[0,-0.35,1]);
  wdir('upperarm_l',[0.12,-1,-0.35*s]);wdir('upperarm_r',[-0.12,-1,0.35*s]);
  wdir('lowerarm_l',[0.08,-1,-0.35*s+0.25]);wdir('lowerarm_r',[-0.08,-1,0.35*s+0.25]);
  __S.g2.updateWorldMatrix(true,true)};
