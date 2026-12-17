// 고르기 카드 대체 사진 img/chars/<id>.webp(309×583, 투명)를 chars/idle.js 그림 그대로 찍는다. 서버를 저장소 뿌리에서 PORT(기본 8802)로 켜고: node tools/characters/card_photo.js <id> <저장.png>
const {chromium}=require('playwright');const [,,ID,OUT]=process.argv,PORT=process.env.PORT||8802;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:800,height:800},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://127.0.0.1:${PORT}/tools/characters/card_photo.html?id=${ID}`);
 await p.waitForSelector('#b canvas',{timeout:90000});await p.waitForTimeout(1500);
 await p.screenshot({path:OUT,omitBackground:true,clip:{x:400-154.5,y:0,width:309,height:583}});await b.close()})();
