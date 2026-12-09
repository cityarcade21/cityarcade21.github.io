// 서버번 시안 5: FBI가 쓰는 검정 서버번 사진과 대조. 왼쪽 실제, 오른쪽 그린 것. 쓰는 법: node tools/tests/newcars/sub_sheet5.js <폴더들이 있는 곳> <저장.png>
// 폴더: ref(fbi_front1.jpg, fbi_front2.jpg), k(검정 sbH4), kw(흰색 sbH4)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const pair=(a,b,lb='그린 것')=>`<div class=g>${fig(a,'실제 FBI 차')}${fig(b,lb,'d')}</div>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:260px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>서버번 시안 5: FBI 검정 서버번과 대조</h1><p>왼쪽 실제 FBI 차(2007~2014년형), 오른쪽 그린 것(후보 1, 보닛 4).</p>
  <h2>게임 색(검정)</h2>${pair('ref/fbi_front1.jpg','k/sbH4_pf.png')}${pair('ref/fbi_front2.jpg','k/sbH4_pf2.png')}
  <h2>모양 비교용 흰색</h2>${pair('ref/fbi_front1.jpg','kw/sbH4_pf.png')}${pair('ref/fbi_front2.jpg','kw/sbH4_pf2.png')}
  <small>실제 사진: Raymond Wambsgans (flickr cak757), 위키미디어 공용</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
