// 유키 사진용 설정(gallery/run.py에 EXTRA=../yuki/look.js 로 넣음). 케이 기본값(0.38)은 그대로
window.HAIR_ROUGH = 0.62;   // 머리 윤기 줄이기(2026-12-05 사용자: 플라스틱처럼 보이는 곳)
// 머리 안쪽 면(뒤집힌 면)을 어둡게: 3/4 각도에서 얼굴 건너편 옆머리 안쪽이 빛을 받아 회색으로 뜨던 것(2026-12-05)
{const _e=window.enhance;window.enhance=()=>{_e();if(window.__yb)return;window.__yb=1;__S.g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='hair'){o.material.onBeforeCompile=sh=>{sh.fragmentShader=sh.fragmentShader.replace('#include <dithering_fragment>','#include <dithering_fragment>\n if(!gl_FrontFacing) gl_FragColor.rgb*=0.28;')};o.material.needsUpdate=true}})}}
