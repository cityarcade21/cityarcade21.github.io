// 서버번 시안 6: FBI형(큰 네모 앞등·그물 그릴·철제 휠·지붕 장비) + 빨강·파랑 경광등 위치 3가지. 왼쪽 실제, 오른쪽 그린 것.
// 쓰는 법: node tools/tests/newcars/sub_sheet6.js <폴더들이 있는 곳> <저장.png>   폴더: ref(fbi_front1.jpg, fbi_front2.jpg), q(검정 sbF1~sbF3)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out]=process.argv.slice(2),img=f=>'data:image/'+(f.endsWith('jpg')?'jpeg':'png')+';base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const fig=(f,l,c='')=>`<figure><img src="${img(f)}"><figcaption class="${c}">${l}</figcaption></figure>`;
const opt=(k,t,d)=>`<h2>${t}</h2><p>${d}</p><div class=g>${fig('ref/fbi_front1.jpg','실제 FBI 차')}${fig(`q/${k}_pf.png`,'그린 것','d')}</div><div class=g>${fig('ref/fbi_front2.jpg','실제 FBI 차')}${fig(`q/${k}_pf2.png`,'그린 것','d')}</div><div class=g>${fig(`q/${k}_front.png`,'정면','d')}${fig(`q/${k}_side.png`,'옆','d')}</div>`;
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:780,height:800},deviceScaleFactor:2});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:780px}h1{font-size:30px;margin:16px 14px 4px}h2{font-size:26px;margin:26px 14px 2px}p{font-size:19px;margin:0 14px 8px;color:#333;line-height:1.35}
  .g{display:grid;grid-template-columns:1fr 1fr;gap:2px;margin-bottom:2px}figure{margin:0;position:relative}img{width:100%;height:250px;object-fit:cover;display:block}figcaption{position:absolute;left:6px;top:6px;background:#000a;color:#fff;font-size:16px;padding:2px 8px;border-radius:4px}.d{background:#06ca}small{display:block;font-size:14px;color:#666;margin:4px 14px}</style>
  <h1>서버번 시안 6: FBI형 + 빨강·파랑 경광등</h1><p>왼쪽 실제 FBI 차, 오른쪽 그린 것(게임 색 검정, 보닛 4). 큰 네모 앞등, 그물 그릴, 수수한 철제 휠, 지붕 안테나·흰 돔, 큰 네모 미러는 세 가지 모두 같습니다.</p>
  ${opt('sbF1','경광등 1 · 앞유리 안 + 그릴 속','실제 FBI 방식. 겉으로 튀어나온 것이 없음')}
  ${opt('sbF2','경광등 2 · 지붕 위 바','경찰차처럼 지붕 위에 큰 등')}
  ${opt('sbF3','경광등 3 · 지붕 앞 끝 가는 줄','지붕 앞 끝에 낮고 가는 등')}
  <h2>뒤 (세 가지 모두 같음)</h2><div class=g>${fig('q/sbF1_pr.png','뒤','d')}${fig('q/sbF1_rear.png','뒤 정면','d')}</div>
  <small>실제 사진: Raymond Wambsgans (flickr cak757), CC BY-SA 2.0, 위키미디어 공용</small>`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
