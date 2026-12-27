// 팔 든 자세(두 팔 위·머리 손)를 정면·비스듬히·뒤로 찍기(2026-12-27 미진6). 맨몸 사진이라 스크래치에만 저장하고 커밋하지 않는다
// 저장소 뿌리에서 python3 -m http.server 8876 --bind 127.0.0.1 켜고: node tools/characters/makehuman/mijin/up_shot.js 8876 <스크래치/이름> <인물 id> <모델 파일> ['&nofix=1']  → <이름>_0~5.png (500×600), 끝나면 서버 끄기
// 케이는 tools/body_shot/prep.py make 뒤 tools/midori_fit/bare_cmp.js 방식(_bare 옷)으로
const {chromium}=require('playwright');const [,,PORT,OUT,C,FILE]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${PORT}/dance/index.html?t=0.1&c=${C}${process.argv[6]||""}`);await p.waitForFunction(()=>window.__ready,null,{timeout:90000});
let i=0;for(const H of ['up2','head']){await p.evaluate(async([C,FILE,H])=>{const f={id:'n',file:FILE,name:'x'};await dance(C,{speed:1.53,bounce:.55,sway:.82,drop:.92,twist:.78,flow:.26,hands:H},f);stopMusic();for(let i=0;i<60;i++){last=0;frame(40)}},[C,FILE,H]);
 for(const a of [0,Math.PI/4,Math.PI]){await p.evaluate(a=>{cur.K.root.rotation.y=a;last=0;frame(.01)},a);await p.screenshot({path:OUT+'_'+(i++)+'.png',clip:{x:70,y:90,width:250,height:300}})}}await b.close()})();
