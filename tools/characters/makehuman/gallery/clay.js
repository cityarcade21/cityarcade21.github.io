// 민무늬(몸 윤곽 보기, 2026-12-06): 무늬·색을 빼고 회색 한 가지로. EXTRA에 맨 끝으로 붙인다
window.__clay=()=>{const {sc}=__S;sc.traverse(o=>{if(!o.isMesh||!o.isSkinnedMesh)return;const nm=(o.name||'').toLowerCase();if(/lash|brow/.test(nm)){o.visible=false;return}
 const ms=Array.isArray(o.material)?o.material:[o.material];ms.forEach(m=>{if(!m||!m.color)return;if(m.transparent||m.alphaTest>0)m.color.set(0x4a4a4a);else{m.map=null;m.normalMap=null;m.color.set(0xc4c0bb)}if('roughness' in m){m.roughness=0.85;m.metalness=0}m.needsUpdate=true})})};
{const _sp=window.setPose;window.setPose=(P)=>{const r=_sp(P);window.__clay();return r}}
