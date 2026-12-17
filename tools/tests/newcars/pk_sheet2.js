// 픽업 시안 2: 도요타 말고 다른 흔한 픽업 5종 실제 사진(번호는 시안 1에 이어 5~9). 쓰는 법: node tools/tests/newcars/pk_sheet2.js <ref 폴더가 있는 곳> <저장.png>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/jpeg;base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const one=(f,t,d)=>`<h2>${t}</h2><p>${d}</p><figure><img src="${img(f)}"></figure>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:24px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  figure{margin:0}img{width:100%;height:380px;object-fit:cover;display:block}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>다른 흔한 픽업트럭</h1><p>번호는 앞의 도요타 4종(1~4)에 이어집니다.</p>
  ${one('ref/o_f150.jpg','5 · 포드 F-150','미국에서 가장 많이 팔리는 대형 픽업. ㄷ자 앞등, 큰 네모 그릴')}
  ${one('ref/o_silverado.jpg','6 · 쉐보레 실버라도','미국 대형 픽업. 위아래로 나뉜 가는 앞등, 넓은 은색 그릴')}
  ${one('ref/o_ram.jpg','7 · 램 1500','미국 대형 픽업. 둥글게 부푼 보닛, 큰 은색 그릴')}
  ${one('ref/o_ranger.jpg','8 · 포드 레인저','세계 곳곳에서 흔한 중형 픽업. 단정한 육각 그릴')}
  ${one('ref/o_dmax.jpg','9 · 이스즈 D-맥스','태국·동남아에서 가장 흔한 중형 픽업. 송곳니 모양 그릴')}
  <small>실제 사진: Kevauto, Deathpallie325, LuvsMG481 (CC BY-SA 4.0), 위키미디어 공용</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
