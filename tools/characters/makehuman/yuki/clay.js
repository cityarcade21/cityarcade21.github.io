// 몸매 모양 확인용(2026-12-05): 티셔츠의 그림(주름·그늘이 그려져 있음)을 빼고 민무늬 회색으로 찍는다. EXTRA=../yuki/look.js,../yuki/clay.js
{const _e=window.enhance;window.enhance=()=>{_e();if(window.__clay)return;window.__clay=1;__S.g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='tee'){const m=o.material;m.map=null;m.emissiveMap=null;m.emissive.set(0);m.color.set(0xb9bcc4);m.roughness=0.85;m.needsUpdate=true}})}}
