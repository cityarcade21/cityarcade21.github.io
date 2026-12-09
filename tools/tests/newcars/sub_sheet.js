// 서버번 디자인 개선 시안 한 장: 실제 사진과 나란히 + 후보별 그림. 쓰는 법: node tools/tests/newcars/sub_sheet.js <찍은 폴더들이 있는 곳> <저장.png>
// 폴더: ref(real_front.jpg, real_rear.jpg), fw(흰색 sbA), f(검정 후보들), fc(지금 suburban)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const pair=(a,b,la,lb)=>`<div class=g><figure><img src="${img(a)}"><figcaption>${la}</figcaption></figure><figure><img src="${img(b)}"><figcaption>${lb}</figcaption></figure></div>`;
const cand=(k,t,d)=>`<h2>${t}</h2><p>${d}</p>`+pair(`f/${k}_pf.png`,`f/${k}_pr.png`,'앞','뒤')+pair(`f/${k}_side.png`,`f/${k}_front.png`,'옆','정면');
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px}figure{margin:0;position:relative}img{width:100%;height:244px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>큰 검정 SUV(서버번 닮음) 디자인 개선 시안</h1>
  <h2>실제 차와 나란히 (모양 비교용 흰색)</h2><p>왼쪽 실제 2021년형, 오른쪽 새 모양(후보 1과 같은 몸통). 게임에서는 검정입니다.</p>
  ${pair('ref/real_front.jpg','fw/sbA_pf.png','실제','새 모양')}${pair('ref/real_rear.jpg','fw/sbA_pr.png','실제','새 모양')}
  <small>실제 사진: Kevauto, CC BY-SA 4.0 (위키미디어 공용)</small>
  <h2>지금 게임 모습</h2><p>앞얼굴이 승용차 같고, 뒷유리가 없고, 빨간 브레이크가 보입니다.</p>${pair('fc/suburban_pf.png','fc/suburban_pr.png','앞','뒤')}
  ${cand('sbA','후보 1 · 실차형','은색 두 줄 그릴, 갈라진 은색 휠, 은색 발판·창 아래 줄')}
  ${cand('sbB','후보 2 · 올블랙 (경호 차량)','은색을 모두 뺌. 검은 그릴·검은 휠·검은 발판')}
  ${cand('sbC','후보 3 · 고급형','촘촘한 은색 그릴, 가는 살 많은 휠, 은색 지붕 레일·발판')}`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
