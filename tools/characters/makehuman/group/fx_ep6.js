// 6화 "이름" 효과 (2026-12-12 촬영8). fx_ep2~5.js 뒤에 HELPX로 붙인다
// DARK(k, 바탕) 방 조명 세기(1 보통, 0 전구 꺼짐). 하늘빛·해빛·전구 점광을 k배로 줄이되 얼굴이 아예 안 사라지게 바탕(기본 0.1)만 남김. 효과 빛(주황 빛·바닥 문·문틈·불꽃)은 그대로
(()=>{if(window.__FX6)return;window.__FX6=1;const {T,sc}=__S;let L=null,bm=null;
 window.DARK=(k,amb)=>{amb=amb??0.1;if(!L){L=[];sc.traverse(o=>{if(o.isHemisphereLight||o.isDirectionalLight)L.push([o,o.intensity,1]);else if(o.isPointLight&&Math.abs(o.position.x)<1e-3&&Math.abs(o.position.z)<1e-3&&o.position.y>2)L.push([o,o.intensity,0]);
   if(o.isMesh&&!o.isSkinnedMesh&&o.parent===sc&&Math.abs(o.position.x)<1e-4&&Math.abs(o.position.z)<1e-4&&o.position.y>2&&o.material&&o.material.color)bm=[o,o.material.color.clone()]})}
  L.forEach(([o,b,a])=>o.intensity=b*(a?amb+(1-amb)*k:k));if(bm)bm[0].material.color.copy(bm[1]).multiplyScalar(0.25+0.75*k)};
})();
// AMBERL(세기) 주황 빛 점광 세기만 따로 정함(AMBER 뒤에 부름). 가까운 컷에서 얼굴이 하얗게 날지 않게
(()=>{if(window.__FX6B)return;window.__FX6B=1;let pl=null;window.AMBERL=(x)=>{if(!pl)__S.sc.traverse(o=>{if(o.isPointLight&&o.color.getHex()==0xffa850)pl=o});if(pl&&pl.intensity>0)pl.intensity=x}})();
// DIMFX(f) 효과 점광(주황 빛 빼고: 바닥 문·픽시·문틈·열쇠 등)을 f배로. post 맨 끝에 부름(전구 꺼진 어둠을 살리려고)
window.DIMFX=(f)=>{__S.sc.traverse(o=>{if(o.isPointLight&&o.color.getHex()!=0xffa850&&!(Math.abs(o.position.x)<1e-3&&Math.abs(o.position.z)<1e-3&&o.position.y>2))o.intensity*=f})};
