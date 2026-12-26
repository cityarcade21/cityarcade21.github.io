// 댄스 가슴·엉덩이 흔들림 점검(2026-12-20): 인물마다 맨몸(BODY)·옷 하나를 불러 흔들림 뼈(breast_l/r, butt_l/r)에 무게가 실린 점 수를 셈
// 쓰는 법(ALL=1이면 모든 옷을 돌고 문제 있는 줄만): 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 띄운 뒤 node tools/dance_jig_check.js [주소]
const {chromium}=require('playwright');const base=process.argv[2]||'http://127.0.0.1:8811/dance/';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto(base);await p.waitForFunction(()=>window.Dance&&typeof GIRLS!=='undefined',null,{timeout:60000});await p.waitForTimeout(3000);
const r=await p.evaluate(async ALL=>{const out=[];for(const c of ['kay','ember','midori','mayparker','eugene']){const fs=[{id:'bare',file:BAREF[c],name:'BODY',fit:BAREFIT(c)}];BODY=false;if(ALL){const L=c==='kay'?(KAYFITS||[]):GIRLS[c].fits;for(const g of L)fs.push(g)}else{let g=null;try{g=pickFit(c)}catch(e){}if(g)fs.push(g)}
  for(const f of fs){try{const M=await loadGirl(c,f),K=Dance.build(M),cnt={};K.root.traverse(o=>{if(!o.isSkinnedMesh||!o.visible)return;const bm=new Map(Object.entries(K.B).map(([k,v])=>[v,k])),nm=o.skeleton.bones.map(x=>bm.get(x)||''),SI=o.geometry.attributes.skinIndex,SW=o.geometry.attributes.skinWeight;
      for(let v=0;v<SI.count;v++)for(let j=0;j<4;j++){const w=SW.array[4*v+j],n=nm[SI.array[4*v+j]];if(w>.2&&/^(breast|butt)_/.test(n))cnt[n]=(cnt[n]||0)+1}});
    out.push(c+' '+f.name+': '+['breast_l','breast_r','butt_l','butt_r'].map(n=>n+'='+(cnt[n]||0)+(K.B[n]?'':'(뼈없음)')).join(' '))}catch(e){out.push(c+' '+(f&&f.name)+' 오류 '+e.message)}}}return ALL?out.filter(x=>/뼈없음|오류|=0 /.test(x+' ')):out},!!process.env.ALL);
console.log(r.join('\n'));await b.close()})();
