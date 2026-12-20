// 옷 없는 모드(?nude): 케이는 옷 조각을 숨기고 숨긴 몸 면을 모두 그림. 미도리·메이는 맨몸 모델(fit=bare, mayfit 없음)
(()=>{if(!/[?&]nude/.test(location.search))return;window.NUDE=1;
 setInterval(()=>{const K=window.K;if(!K||!K.ok||window.CHW!=='kay')return;
  for(const m of K.wornM||[])m.visible=false;
  if(K.bodyFull&&!K.__nb){const o=K.bodyFull;K.__nb=o;K.bodyFull=()=>o(99,-99,99,-2)}if(K.__nb)K.bodyFull()},150)})();
