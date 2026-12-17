// 서버번 시안 4: 보닛을 3보다 더 짧게 3단계. 왼쪽 실제 사진, 오른쪽 그린 것. 쓰는 법: node tools/tests/newcars/sub_sheet4.js <폴더들이 있는 곳> <저장.png>
// 폴더: ref(real_front.jpg, real_rear.jpg), h(흰색 sbH3~sbH6), hb(검정 sbH5)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const pair=(a,b,la='실제',lb='그린 것')=>`<div class=g>${fig(a,la)}${fig(b,lb,'d')}</div>`;
const opt=(k,t,d)=>`<h2>${t}</h2><p>${d}</p>`+pair('ref/real_front.jpg',`h/${k}_pf.png`)+`<div class=g>${fig('h/sbH3_side.png','옆 · 지난 시안 보닛 3')}${fig(`h/${k}_side.png`,'옆 · '+t.split(' · ')[0],'d')}</div>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:244px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>서버번 시안 4: 보닛 더 짧게</h1><p>왼쪽 실제, 오른쪽 그린 것. 모양 비교용 흰색(게임에서는 검정). 옆모습은 지난 시안의 보닛 3과 나란히.</p>
  ${opt('sbH4','보닛 4 · 3보다 조금 더','앞유리를 52cm 앞으로 (3보다 12cm 더)')}
  ${opt('sbH5','보닛 5 · 더 짧게','앞유리를 64cm 앞으로 (3보다 24cm 더)')}
  ${opt('sbH6','보닛 6 · 아주 짧게','앞유리를 77cm 앞으로 (3보다 37cm 더)')}
  <h2>게임 색(검정) · 보닛 5 기준</h2><div class=g>${fig('hb/sbH5_pf.png','앞','d')}${fig('hb/sbH5_side.png','옆','d')}</div>
  <small>실제 사진: Kevauto, CC BY-SA 4.0 (위키미디어 공용)</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
