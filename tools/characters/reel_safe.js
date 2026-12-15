// 릴스 자막 안전 영역 자동 검사(2026-12-15 사용자 "재발방지": 릴스 4 첫 대사 한글 자막이 아이디에 가려진 채로 올라감).
// 영상 페이지(540×960 css = 1080×1920)에서 자막 요소(.sub 등)를 하나씩 보이게 하고 글자 상자를 잰다.
// 글자 안전 영역(shorts-reels-guide A1): y 250~1550, 위(y<1000) x 60~1020, 아래(y≥1000) x 60~890. 하나라도 벗어나면 throw → 영상을 만들지 않음.
// 쓰는 법: await require('./reel_safe.js')(page,'.sub')   (SAFE_SKIP=1 이면 검사 건너뜀 — 쓰지 말 것)
module.exports=async function(p,sel='.sub'){if(process.env.SAFE_SKIP)return [];
 const bad=await p.evaluate(sel=>{const S=2,out=[];for(const el of document.querySelectorAll(sel)){const o=el.style.opacity,d=el.style.display;el.style.opacity=1;
   for(const c of el.querySelectorAll('span,div,b')){if(!c.textContent.trim())continue;const r=c.getBoundingClientRect();if(!r.width)continue;const y0=r.top*S,y1=r.bottom*S,x0=r.left*S,x1=r.right*S,xr=y1>=1000?890:1020;
    if(y0<250||y1>1550||x0<60||x1>xr)out.push(`${el.id||sel} "${c.textContent.trim().slice(0,30)}" x ${x0|0}~${x1|0} y ${y0|0}~${y1|0} (허용 x 60~${xr}, y 250~1550)`)}
   el.style.opacity=o}return out},sel);
 if(bad.length){console.log('자막 안전 영역 벗어남 '+bad.length+'곳:\n  '+bad.join('\n  '));throw new Error('자막 안전 영역 검사 실패 — 영상을 만들지 않음')}
 console.log('자막 안전 영역 검사 통과');return bad};
