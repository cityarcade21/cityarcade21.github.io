// 메이 옷 합치기(2026-12-18 메이8): 맨몸 모델(머리 3가지) + 딜러복·간호사복 모양(chars/mayparker/outfits/uni_*.json, tools/may_uniform.py)을 불러와 한 벌 모델처럼 돌려줌
// Room1009: 간호사복 3·딜러복 4·레이스 속옷 4벌 무작위 + 머리(긴 머리·포니테일) 무작위 / 카지노: 맨몸·레이스 속옷 4색 무작위(loadCasino) / 예전 카지노 딜러: 딜러복 4벌 무작위 + 같은 머리 무작위(2026-12-18 메이9 사용자 "메이 전체 반영할 때 카지노에도 같이")
// 시험: 주소에 ?mayfit=uni_nB&mayhair=up1 (레이스 속옷은 ?mayfit=lace | lace_white | lace_black | lace_red) (up1 쪽머리, up2 헝클 올림머리, pony 포니테일, long 긴 머리)
window.MayUni={
  FIT:{nurse:['uni_nA','uni_nB','uni_nC'],dealer:['uni_dA','uni_dB','uni_dC','uni_dD'],lace:['lace','lace_white','lace_black','lace_red']},   // lace: 비치는 레이스 속옷(회색·흰색·블랙·레드, 2026-12-26 메이11). 모양은 outfits/lace.json 하나, 그림만 uni/lace_top_<색>.png·lace_bot_<색>.png로 바꿔 끼움
  HAIR:{long:'maybare_game.json',up1:'maybare_up1_game.json',up2:'maybare_up2_game.json',pony:'maybare_pony_game.json'},
  // 맨몸(2026-12-19 사용자 "메이와 미도리도 당분간 옷없이 미니게임에"): 머리만 무작위, 옷 없음. Room1009·카지노가 load 대신 씀
  loadBare(dir){const q=location.search;if(/[?&]mayfit=lace/.test(q))return this.load(dir,'lace');const h=(q.match(/[?&]mayhair=(\w+)/)||[])[1]||['long','pony'][Math.random()*2|0];return fetch(dir+(this.HAIR[h]||this.HAIR.long)).then(r=>r.json()).then(J=>{J.heel=null;J.mayFit='';J.mayHair=h;return J})},
  // 카지노(2026-12-26 메이11 사용자 "세 게임 모두 넣기"): 맨몸과 레이스 속옷 4색 무작위(다섯 가지 고르게)
  loadCasino(dir){return /[?&]mayfit=/.test(location.search)||Math.random()<.8?this.load(dir,'lace'):this.loadBare(dir)},
  load(dir,kind){const q=location.search,r=a=>a[Math.random()*a.length|0],
    f=(q.match(/[?&]mayfit=(uni_\w+|lace(?:_\w+)?)/)||[])[1]||r(this.FIT[kind]),lc=/^lace/.test(f),
    h=(q.match(/[?&]mayhair=(\w+)/)||[])[1]||r(['long','pony'])/* 쪽머리 up1 뺌(2026-12-18 메이10 사용자), 헝클 올림머리 up2도 당분간 뺌(2026-12-26 메이11 사용자). 파일은 ?mayhair= 시험용으로 남김 */;
    return Promise.all([fetch(dir+(this.HAIR[h]||this.HAIR.long)).then(r=>r.json()),fetch(dir+'outfits/'+(lc?'lace':f)+'.json').then(r=>r.json())]).then(([J,O])=>{
      if(lc)for(const m of O.meshes)m.tex='uni/lace_'+(m.name==='lacetop'?'top':'bot')+f.slice(4)+'.png';
      const b=J.meshes.find(m=>m.name==='body'),kill=new Uint8Array(b.idx.length/3);
      for(let i=0;i<O.hide.length;i+=2)for(let j=0;j<O.hide[i+1];j++)kill[O.hide[i]+j]=1;
      const ni=[],ui=[];for(let t=0;t<kill.length;t++)(kill[t]?ui:ni).push(b.idx[3*t],b.idx[3*t+1],b.idx[3*t+2]);b.idx=ni;J.underIdx=ui;   // underIdx: 옷에 덮여 뺀 몸 면(Room1009 치마 걷어 올리기에서 그 동안만 다시 그림)
      if(O.noBase)J.meshes=J.meshes.filter(m=>!O.noBase.includes(m.name));
      J.meshes=J.meshes.concat(O.meshes);J.heel=O.heel||null;J.mayFit=f;J.mayHair=h;return J})}};
