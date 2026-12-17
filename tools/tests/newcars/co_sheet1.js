// 콜로라도 픽업 시안 1: 연식(신형·이전) 사진 + 후보 3가지(신형 Z71·신형 ZR2·이전 세대). 왼쪽 실제, 오른쪽 그린 것.
// 쓰는 법: node tools/tests/newcars/co_sheet1.js <폴더들이 있는 곳> <저장.png>   폴더: ref(colorado_ref 사진), q(coN·coZ·coO 찍은 것), pk(지금 pickup)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const row=(a,la,b,lb)=>`<div class=g>${fig(a,la)}${fig(b,lb,'d')}</div>`;
const opt=(k,t,d,g)=>`<h2>${t}</h2><p>${d}</p>`+(g==='n'?row('ref/n_front.jpg','실제 신형 앞',`q/${k}_pf.png`,'그린 것')+row('ref/n_rear.jpg','실제 신형 뒤',`q/${k}_prR.png`,'그린 것')
  :row('ref/o_front.jpg','실제 이전 앞',`q/${k}_pfR.png`,'그린 것')+row('ref/o_rear.jpg','실제 이전 뒤',`q/${k}_pr.png`,'그린 것'))+`<div class=g>${fig(`q/${k}_front.png`,'정면','d')}${fig(`q/${k}_side.png`,'옆','d')}</div>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:250px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>콜로라도 픽업 시안 1</h1>
  <h2>지금 게임 픽업</h2><p>짧은 1열 캐빈, 둥근 얼굴, 가로 한 줄 뒷등</p><div class=g>${fig('pk/pickup_pf.png','앞','d')}${fig('pk/pickup_pr.png','뒤','d')}</div>
  <h2>연식 A · 신형 (2023~)</h2><p>얇은 LED 앞등, 아래로 큰 검은 그릴, 각진 높은 앞</p><div class=g>${fig('ref/n_front.jpg','신형 앞')}${fig('ref/n_rear.jpg','신형 뒤')}</div>
  <h2>연식 B · 이전 (2015~2022)</h2><p>뒤로 넘어간 큰 앞등, 위아래 2단 그릴 + 가운데 굵은 띠</p><div class=g>${fig('ref/o_front.jpg','이전 앞')}${fig('ref/o_rear.jpg','이전 뒤')}</div>
  ${opt('coN','후보 1 · 신형 Z71','4도어·긴 짐칸, 가는 앞등 + 큰 검은 그릴, 세로 주간등, 검은 뒤 범퍼, 6살 은색 휠','n')}
  ${opt('coZ','후보 2 · 신형 ZR2 (오프로드형)','후보 1보다 더 높이 들고 바퀴 크게, 검은 펜더 몰딩, 빨간 견인고리, 짙은 휠','n')}
  ${opt('coO','후보 3 · 이전 세대 (2015~2022)','큰 앞등, 크롬 2단 그릴, 동그란 안개등, 크롬 뒤 범퍼','o')}
  <small>실제 사진: MercurySable99·Elise240SX·Alexander-93 (CC BY-SA 4.0), Mr.choppers (CC BY-SA 3.0), 위키미디어 공용. 상표·로고는 그리지 않음</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
