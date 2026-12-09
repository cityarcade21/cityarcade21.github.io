// 서버번 시안 3: 후보 1을 고친 모습 + 보닛 길이 3단계. 왼쪽 실제 사진, 오른쪽 그린 것. 쓰는 법: node tools/tests/newcars/sub_sheet3.js <폴더들이 있는 곳> <저장.png>
// 폴더: ref(real_front.jpg, real_rear.jpg), h(흰색 sbH0~sbH3), hb(검정 sbH2)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const pair=(a,b,la='실제',lb='그린 것')=>`<div class=g>${fig(a,la)}${fig(b,lb,'d')}</div>`;
const opt=(k,t,d)=>`<h2>${t}</h2><p>${d}</p>`+pair('ref/real_front.jpg',`h/${k}_pf.png`)+`<div class=g>${fig('h/sbH0_side.png','옆 · 고치기 전 보닛')}${fig(`h/${k}_side.png`,'옆 · '+t.split(' · ')[0],'d')}</div>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:244px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>서버번 시안 3: 후보 1 고침 + 보닛 길이</h1><p>왼쪽 실제, 오른쪽 그린 것. 모양 비교용 흰색(게임에서는 검정). 앞등을 한 덩어리로, 앞 모서리 검은 부분을 가는 틈으로, 지붕 레일을 낮게, 뒷등 속을 맑게 고쳤습니다.</p>
  ${opt('sbH1','보닛 1 · 조금 짧게','앞유리를 16cm 앞으로')}
  ${opt('sbH2','보닛 2 · 중간','앞유리를 28cm 앞으로')}
  ${opt('sbH3','보닛 3 · 많이 짧게','앞유리를 40cm 앞으로')}
  <h2>뒤 (세 가지 모두 같음)</h2>${pair('ref/real_rear.jpg','h/sbH2_pr.png')}
  <h2>게임 색(검정) · 보닛 2 기준</h2><div class=g>${fig('hb/sbH2_pf.png','앞','d')}${fig('hb/sbH2_pr.png','뒤','d')}</div>
  <small>실제 사진: Kevauto, CC BY-SA 4.0 (위키미디어 공용)</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
