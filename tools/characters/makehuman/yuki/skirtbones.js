// 치마 도움 뼈 돌리기(yuki/skirtbones.py로 skirt_f·skirt_b 뼈를 붙인 모델용). gallery/run.py에 EXTRA=../yuki/look.js,../yuki/skirtbones.js 로 넣는다.
// 앞판 뼈 = 두 허벅지 중 더 앞으로 간 쪽, 뒤판 뼈 = 더 뒤로 간 쪽을 그대로 따라간다(뒤판이 앞으로 따라가는 정도는 M.skirt.backK). 뼈가 없는 모델에서는 아무 일도 안 한다.
// 게임에 넣을 때는 걷기 코드에서 다리 뼈를 돌린 바로 뒤에 skirtFix와 같은 계산을 한 번 부르면 된다(뼈 이름 thigh_l·thigh_r·skirt_f·skirt_b만 씀).
window.skirtFix=()=>{const {BB,qa,X,Z,T,M}=__S;if(!BB.skirt_f)return;const v=new T.Vector3(),D=180/Math.PI,hx=BB.thigh_l.position.x;
  const ang=s=>{v.set(0,-1,0).applyQuaternion(BB['thigh_'+s].quaternion);return [Math.atan2(v.z,-v.y)*D,Math.atan2(v.x,-v.y)*D]};   // [앞으로 든 각도, 옆으로 벌린 각도]
  const l=ang('l'),r=ang('r'),bk=(M.skirt||{}).backK??1,w=Math.min(1,Math.max(0,0.5+(l[0]-r[0])/20));   // w: 왼다리가 더 앞이면 1, 오른다리면 0(10도 차이 안에서 부드럽게)
  const put=(b,p,wl)=>{if(!b.userData.p0)b.userData.p0=b.position.clone();b.quaternion.copy(qa(Z,l[1]*wl+r[1]*(1-wl))).multiply(qa(X,-p));
    v.set(hx*(2*wl-1),0,0);b.position.copy(b.userData.p0).add(v).sub(v.clone().applyQuaternion(b.quaternion))};   // 따라가는 허벅지의 관절을 축으로 돌린 것과 같게 자리 보정
  const mn=Math.min(l[0],r[0]);put(BB.skirt_f,Math.max(l[0],r[0]),w);put(BB.skirt_b,mn>0?mn*bk:mn,1-w);__S.g2.updateWorldMatrix(true,true)};
{const _s=window.snap;window.snap=(P,o)=>{o=Object.assign({},o||{});o.post=(o.post||'')+';skirtFix();';_s(P,o)}}
