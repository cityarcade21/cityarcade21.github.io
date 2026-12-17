// 미도리에게 옷을 입혀 팔 든 자세로 크게 찍기(2026-12-17 어려운 일 27). 서버: 저장소 맨 위에서 python3 -m http.server 8830 (끝나면 끄기)
// node tools/midori_fit/shot.js <저장.png> <자세: up2,head,hip> <옷 id …>   옷마다 자세×앞뒤. 옷 id가 댄스 목록(GIRLS.midori.fits)에 없으면
//   chars/midori/outfits/<id>.json + chars/kay/outfits/<id>.jpg(옷 그림)를 바로 입힘(자료실 옷 시험용, mh<번호>)
// 환경값 COLS(한 줄 칸 수, 기본 4) SCALE(배율, 기본 1) CLIP="x,y,w,h"(기본 70,90,250,520 = 몸 전체)
const {chromium}=require('playwright');
const out=process.argv[2],HS=process.argv[3].split(','),IDS=process.argv.slice(4),COLS=+(process.env.COLS||4),SC=+(process.env.SCALE||1),[cx,cy,cw,chh]=(process.env.CLIP||'70,90,250,520').split(',').map(Number);
const fs=require('fs'),EXT={};for(const c of IDS)EXT[c]=fs.existsSync(__dirname+'/../../chars/kay/outfits/'+c+'.png')?'.png':'.jpg';
(async()=>{const b=await chromium.launch();const imgs=[];
for(const c of IDS)for(const H of HS)for(const T of [1,0]){
 const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:SC});
 await p.goto('http://localhost:8830/dance/index.html?t=0.1&c=midori&fit=cocktail_01');
 await p.waitForFunction(()=>window.__ready,null,{timeout:90000});
 await p.evaluate(async([H,c,T,EXT])=>{const g=GIRLS.midori.fits.find(o=>o.id===c);const f=g||{id:c,file:'midori_game.json',name:c,fit:{id:c,shape:c,name:c,en:c,tex:{[c]:c+EXT[c]},heels:'kal_heels.jpg'}};await dance('midori',{speed:1.53,bounce:.55,sway:.82,drop:.92,twist:.78,flow:.26,hands:H},f);stopMusic();if(T)document.querySelector('#turn').click();for(let i=0;i<60;i++){last=0;frame(40)}},[H,c,T,EXT]);
 const buf=await p.screenshot({clip:{x:cx,y:cy,width:cw,height:chh}});imgs.push({l:c+' '+H+(T?' 앞':' 뒤'),d:buf.toString('base64')});await p.close()}
const html=`<body style="margin:0;background:#222;font-family:'Noto Sans CJK KR';display:grid;grid-template-columns:repeat(${COLS},${cw}px);gap:4px;padding:4px;width:${COLS*(cw+4)+4}px">`+imgs.map(i=>`<div><div style="color:#fff;font-size:14px;font-weight:700">${i.l}</div><img src="data:image/png;base64,${i.d}" width=${cw} height=${chh}></div>`).join('')+'</body>';
const p=await b.newPage({viewport:{width:COLS*(cw+4)+4,height:400},deviceScaleFactor:SC});await p.setContent(html);await p.screenshot({path:out,fullPage:true});await b.close()})();
