// 서버번 시안 대조표: 줄마다 왼쪽 실제 사진, 오른쪽 그린 것(모양 비교용 흰색). 쓰는 법: node tools/tests/newcars/sub_sheet2.js <폴더들이 있는 곳> <저장.png>
// 폴더: ref(real_front.jpg, real_rear.jpg), w(흰색 후보들), wc(흰색 지금 suburban)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const pair=(a,b)=>`<div class=g><figure><img src="${img(a)}"><figcaption>실제</figcaption></figure><figure><img src="${img(b)}"><figcaption class=d>그린 것</figcaption></figure></div>`;
const sec=(f,k,t,d)=>`<h2>${t}</h2><p>${d}</p>`+pair('ref/real_front.jpg',`${f}/${k}_pf.png`)+pair('ref/real_rear.jpg',`${f}/${k}_pr.png`);
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:244px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>서버번 대조표: 왼쪽 실제 · 오른쪽 그린 것</h1><p>모양이 잘 보이게 흰색으로 칠했습니다. 게임에서는 검정입니다.</p>
  ${sec('w','sbA','후보 1 · 실차형','은색 두 줄 그릴, 갈라진 은색 휠, 은색 발판')}
  ${sec('w','sbB','후보 2 · 올블랙','검은 그릴·검은 휠·검은 발판')}
  ${sec('w','sbC','후보 3 · 고급형','촘촘한 은색 그릴, 가는 살 휠, 은색 지붕 레일')}
  ${sec('wc','suburban','참고 · 지금 게임 모습','고치기 전')}
  <small>실제 사진: Kevauto, CC BY-SA 4.0 (위키미디어 공용)</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
