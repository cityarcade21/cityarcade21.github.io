// 요정 자세 덧붙이기: setPose 뒤 o.post에서 pxLeg({...}) → 그 뒤 addPixie(...)
// L={l:{thigh:[x,y,z],calf:x,foot:x,toe:x},r:{...},sup:'l'|'r'|'both'(땅을 딛는 발, 기본 both)}
// thigh x<0 앞으로 듦, calf x>0 뒤로 접음, foot x>0 발끝 내림(까치발), toe x<0 발가락 젖힘. 딛는 발 앞꿈치가 원래 높이에 오도록 몸을 올린다.
window.pxLeg=function(L){const {BB,qa,X,Y,Z,T,g2}=__S;const wy=n=>{g2.updateWorldMatrix(true,true);return BB[n].getWorldPosition(new T.Vector3()).y};
 const sup=(L.sup||'both')=='both'?['l','r']:[L.sup];const y0=Math.min(...['l','r'].map(s=>wy('ball_'+s)));
 for(const s of['l','r']){const a=L[s];if(!a)continue;const t=a.thigh||[0,0,0];
  BB['thigh_'+s].quaternion.multiply(qa(Y,t[1])).multiply(qa(Z,t[2])).multiply(qa(X,t[0]));
  if(a.calf)BB['calf_'+s].quaternion.multiply(qa(X,a.calf));if(a.foot)BB['foot_'+s].quaternion.multiply(qa(X,a.foot));if(a.toe)BB['ball_'+s].quaternion.multiply(qa(X,a.toe))}
 const y1=Math.min(...sup.map(s=>wy('ball_'+s)));const ws=g2.getWorldScale(new T.Vector3()).y;BB.pelvis.position.y+=(y0-y1)/ws;g2.updateWorldMatrix(true,true)};
