// 콜로라도 픽업 시안 2: 이전 세대(후보 3)에서 보닛 짧게·창 테두리(프레임) 두껍게, 세기 3가지. 왼쪽 실제, 오른쪽 그린 것.
// 쓰는 법: node tools/tests/newcars/co_sheet2.js <폴더들이 있는 곳> <저장.png>   폴더: ref(colorado_ref 사진), q(coO·coO1~3 찍은 것)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const row=(a,la,b,lb)=>`<div class=g>${fig(a,la)}${fig(b,lb,'d')}</div>`;
const opt=(k,t,d,g)=>`<h2>${t}</h2><p>${d}</p>`+(g==='n'?row('ref/n_front.jpg','실제 신형 앞',`q/${k}_pf.png`,'그린 것')+row('ref/n_rear.jpg','실제 신형 뒤',`q/${k}_prR.png`,'그린 것')
  :row('ref/o_front.jpg','실제 이전 앞',`q/${k}_pfR.png`,'그린 것')+row('ref/o_rear.jpg','실제 이전 뒤',`q/${k}_pr.png`,'그린 것'))+`<div class=g>${fig(`q/${k}_front.png`,'정면','d')}${fig(`q/${k}_side.png`,'옆','d')}</div>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:250px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>콜로라도 픽업 시안 2</h1><p>이전 세대(2015~2022)에서 보닛을 짧게, 창 테두리(프레임)를 두껍게. 세기만 다른 3가지</p>
  <h2>지난 시안 · 후보 3</h2><p>보닛 길이·창 테두리 그대로</p><div class=g>${fig('q/coO_pfR.png','앞','d')}${fig('q/coO_side.png','옆','d')}</div>
  ${opt('coO1','후보 1 · 약하게','보닛 약 25% 짧게, 창 테두리 조금 두껍게','o')}
  ${opt('coO2','후보 2 · 중간','보닛 약 40% 짧게, 창 테두리 두껍게','o')}
  ${opt('coO3','후보 3 · 강하게','보닛 약 50% 짧게, 창 테두리 많이 두껍게(유리가 작아짐)','o')}
  <small>실제 사진: MercurySable99·Elise240SX·Alexander-93 (CC BY-SA 4.0), Mr.choppers (CC BY-SA 3.0), 위키미디어 공용. 상표·로고는 그리지 않음</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
