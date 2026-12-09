// 도요타 픽업 시안 1: 어떤 도요타 픽업을 닮게 할지 고르는 그림(실제 사진 4종 + 지금 게임 픽업). 쓰는 법: node tools/tests/newcars/pk_sheet1.js <폴더들이 있는 곳> <저장.png>
// 폴더: ref(t_hilux.jpg, t_classic.jpg, t_tacoma.jpg, t_tundra.jpg), pk(지금 pickup)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const one=(f,t,d)=>`<h2>${t}</h2><p>${d}</p><figure class=w><img src="${img(f)}"></figure>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:24px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px}figure{margin:0;position:relative}.g img{width:100%;height:250px;object-fit:cover;display:block}.w img{width:100%;height:380px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#06ca;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>도요타 픽업: 어떤 차를 닮게 할까요</h1>
  <h2>지금 게임 픽업</h2><p>상표 느낌 없는 보통 픽업입니다.</p><div class=g>${fig('pk/pickup_pf.png','앞')}${fig('pk/pickup_pr.png','뒤')}</div>
  ${one('ref/t_hilux.jpg','1 · 하이럭스 (2016~)','세계 어디서나 보이는 중형 픽업. 날렵한 앞등, 큰 사다리꼴 그릴')}
  ${one('ref/t_classic.jpg','2 · 옛 하이럭스 (1980년대)','네모난 옛날 픽업. 둥근/네모 앞등, 단순한 그릴')}
  ${one('ref/t_tacoma.jpg','3 · 타코마 (2016~)','미국 중형 픽업. 높은 육각 그릴, 각진 얼굴')}
  ${one('ref/t_tundra.jpg','4 · 툰드라 (2022~)','미국 대형 픽업. 앞면을 가득 채운 큰 그릴')}
  <small>실제 사진: EurovisionNim·Kevauto (CC BY-SA 4.0), OSX (공개), 위키미디어 공용</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
