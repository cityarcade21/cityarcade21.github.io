// 댄스 옷 점검 사진(2026-12-23): 인물의 댄스 옷을 모양마다 하나씩 BOTH UP·HIPS 자세 앞·뒤로 찍어 6벌씩 한 장(8칸×3줄)
// 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 띄운 뒤: node tools/dance_outfit_shot.js <kay|ember|midori|mayparker> <저장 앞이름> [옷 id…]  (끝나면 서버 끄기)
// 환경값 LIST=1(옷 목록만) ALLV=1(색만 다른 옷도 전부) SCALE(배율) PER(한 장에 옷 수) CLIP="x,y,w,h" QS="&nocov"(주소 뒤에 붙일 값)
const {chromium}=require('playwright'),fs=require('fs');
const c=process.argv[2],out=process.argv[3],ONLY=process.argv.slice(4),SC=+(process.env.SCALE||1),PER=+(process.env.PER||6),[cx,cy,cw,ch]=(process.env.CLIP||'70,90,250,520').split(',').map(Number);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:SC});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://127.0.0.1:8811/dance/index.html?t=0.1&c='+c+(process.env.QS||''));await p.waitForFunction(()=>window.__ready,null,{timeout:120000});await p.waitForTimeout(2500);
let L=await p.evaluate(c=>{const L=c==='kay'?KAYFITS:GIRLS[c].fits;return L.map(o=>({id:o.id,shape:o.shape||(o.fit&&o.fit.shape)||o.id,name:o.en||o.name}))},c);
if(process.env.LIST){console.log(L.length,JSON.stringify(L));await b.close();return}
if(ONLY.length)L=L.filter(o=>ONLY.includes(o.id));else if(!process.env.ALLV){const s=new Set();L=L.filter(o=>!s.has(o.shape)&&s.add(o.shape))}
const cells=[];
for(const o of L){for(const H of ['up2','hip']){errs.length=0;
  const ok=await p.evaluate(async([c,id,H])=>{try{const LL=c==='kay'?KAYFITS:GIRLS[c].fits,f=LL.find(o=>o.id===id);front=false;await dance(c,{speed:1.53,bounce:.55,sway:.82,drop:.92,twist:.78,flow:.26,hands:H},f);try{stopMusic()}catch(e){}for(let i=0;i<60;i++){last=0;frame(40)}return cur.f.id}catch(e){return 'ERR '+e.message}},[c,o.id,H]);
  if(ok!==o.id)console.log('!!',o.id,H,ok,errs.join('|'));
  for(const T of [1,0]){await p.evaluate(T=>{front=!!T;cur.K.root.rotation.y=T?0:Math.PI;for(let i=0;i<4;i++){last=0;frame(40)}},T);
    const buf=await p.screenshot({clip:{x:cx,y:cy,width:cw,height:ch}});cells.push({l:o.id+' '+(H==='up2'?'UP':'HIP')+(T?' 앞':' 뒤'),d:buf.toString('base64')})}}
  console.log('찍음',o.id)}
const per=PER*4,cols=8;let n=0;
for(let i=0;i<cells.length;i+=per){const part=cells.slice(i,i+per),W=cols*(cw+4)+4;
  const html=`<body style="margin:0;background:#222;font-family:'Noto Sans CJK KR',sans-serif;display:grid;grid-template-columns:repeat(${cols},${cw}px);gap:4px;padding:4px;width:${W}px">`+part.map(x=>`<div><div style="color:#ffd84a;font-size:15px;font-weight:700;white-space:nowrap;overflow:hidden">${x.l}</div><img src="data:image/png;base64,${x.d}" width=${cw} height=${ch}></div>`).join('')+'</body>';
  const q=await b.newPage({viewport:{width:W,height:400},deviceScaleFactor:SC});await q.setContent(html);await q.screenshot({path:`${out}_${++n}.jpg`,fullPage:true,type:'jpeg',quality:82});await q.close()}
console.log('장수',n);await b.close()})();
