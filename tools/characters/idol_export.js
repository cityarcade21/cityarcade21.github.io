// IDOL 게임 모델 내보내기(2026-12-12 아이돌 게임연결): 저장소 뿌리에서 서버 8802 → node tools/characters/idol_export.js [who=idol_a] [출력=chars/idol]
// docs/mockups/men3d.html?who=<who>&export=1 이 시안을 잭 기본 팔 자세로 조립한 뒤 window.__exp에 게임 형식(json + 그림)을 담는다
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const who=process.argv[2]||'idol_a',out=process.argv[3]||'chars/idol',SRC={'body.jpg':'chars/jack/outfits/body.jpg','eyes.png':'chars/jack/outfits/eyes.png','brows.png':'chars/jack/outfits/brows.png','lashes.png':'chars/jack/outfits/lashes.png'};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('http://127.0.0.1:8802/docs/mockups/men3d.html?who='+who+'&export=1');await p.waitForFunction(()=>window.__exp||window.__err,null,{timeout:60000});
  const r=await p.evaluate(()=>window.__err?{err:window.__err}:window.__exp);await b.close();if(r.err){console.log('실패',r.err);process.exit(1)}
  fs.mkdirSync(out,{recursive:true});const name=path.basename(out);
  fs.writeFileSync(path.join(out,name+'_game.json'),JSON.stringify(r.json));
  for(const [f,d] of Object.entries(r.img))fs.writeFileSync(path.join(out,f),Buffer.from(d.split(',')[1],'base64'));
  for(const [f,s] of Object.entries(SRC))fs.copyFileSync(s,path.join(out,f));
  console.log(r.stat.join(' '),'→',out)})();
