// 맨몸 비교 사진(2026-12-17 어려운 일 28): 케이 / 미도리 지금 / 후보 몸을 같은 춤 자세·네 각도(정면·비스듬히·옆·뒤)로 나란히. 결과는 맨몸이라 스크래치에만(커밋 금지)
// 준비: 서버 8830(저장소 맨 위), 케이 맨몸 임시 옷 chars/kay/outfits/_bare.json = mh140.json에서 mh140·heels 메시를 빼고 shape '_bare', heel null, hide [] (커밋 금지, .git/info/exclude)
// node tools/midori_fit/bare_cmp.js <저장 폴더> [up2,head,hip]   환경값 SCALE(기본 2). 세 번째 줄 후보 몸은 chars/midori/_cand/hi.json(없으면 그 줄을 코드에서 뺄 것)
const {chromium}=require('playwright');const dir=process.argv[2],HS=(process.argv[3]||'up2,head,hip').split(','),SC=+(process.env.SCALE||2),[cx,cy,cw,ch]=(process.env.CLIP||'70,90,250,520').split(',').map(Number);
const ANG=[[0,'정면'],[Math.PI/4,'비스듬히'],[Math.PI/2,'옆'],[Math.PI,'뒤']],NM={kay:'케이',midori:'미도리'},HN={up2:'두 팔 위',head:'머리 손',hip:'허리 손'};
(async()=>{const b=await chromium.launch();
for(const H of HS){const imgs=[];
 for(const [c,MF,LB] of [['kay',null,'케이'],['midori','midori_game.json','미도리 지금'],['midori','_cand/hi.json','미도리 촘촘한 몸(시험)']]){
  const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:SC});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('http://localhost:8830/dance/index.html?t=0.1&c='+c);
  await p.waitForFunction(()=>window.__ready,null,{timeout:90000});
  await p.evaluate(async([H,c,MF])=>{const f=c==='kay'?{id:'_bare',shape:'_bare',name:'x',en:'x',tex:{}}:{id:'n',file:MF,name:'x'};await dance(c,{speed:1.53,bounce:.55,sway:.82,drop:.92,twist:.78,flow:.26,hands:H},f);stopMusic();for(let i=0;i<60;i++){last=0;frame(40)}},[H,c,MF]);
  for(const [a,an] of ANG){await p.evaluate(a=>{cur.K.root.rotation.y=a;last=0;frame(.01)},a);
   const buf=await p.screenshot({clip:{x:cx,y:cy,width:cw,height:ch}});imgs.push({l:LB+' · '+HN[H]+' · '+an,d:buf.toString('base64')})}
  await p.close()}
 const html=`<body style="margin:0;background:#222;font-family:'Noto Sans CJK KR';display:grid;grid-template-columns:repeat(4,${cw}px);gap:4px;padding:4px;width:${4*(cw+4)+4}px">`+imgs.map(i=>`<div><div style="color:#fff;font-size:15px;font-weight:700;padding:2px">${i.l}</div><img src="data:image/png;base64,${i.d}" width=${cw} height=${ch}></div>`).join('')+'</body>';
 const p=await b.newPage({viewport:{width:4*(cw+4)+4,height:400},deviceScaleFactor:SC});await p.setContent(html);await p.screenshot({path:dir+'/bare_'+H+'.jpg',type:'jpeg',quality:88,fullPage:true});await p.close()}
await b.close()})();
