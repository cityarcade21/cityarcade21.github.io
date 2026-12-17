// rr_shot.js로 찍은 그림을 후보별로 한 장에 모은다(휴대폰 세로로 내려 보는 긴 그림).
// 쓰는 법: node tools/tests/newcars/rr_sheet.js <그림 폴더> <저장.png> '<제목>' 'rrA=설명|rrB=설명|...' [보기=front34,rear34,side,front]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [dir,out,title,spec,vw]=process.argv.slice(2),views=(vw||'front34,rear34,side,front').split(',');
const img=f=>'data:image/png;base64,'+fs.readFileSync(path.join(dir,f)).toString('base64');
const rows=spec.split('|').map(s=>{const i=s.indexOf('='),k=s.slice(0,i),d=s.slice(i+1).split('::');
  return `<h2>${d[0]}</h2><p>${d[1]||''}</p><div class=g>${views.map(v=>`<img src="${img(k+'_'+v+'.png')}">`).join('')}</div>`}).join('');
(async()=>{const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1280,height:800},deviceScaleFactor:+(process.env.SHEET_SCALE||1)});
  await pg.setContent(`<style>body{margin:0;background:#fff;font-family:sans-serif;width:1280px}h1{font-size:34px;margin:18px 20px 4px}h2{font-size:30px;margin:22px 20px 2px}p{font-size:22px;margin:0 20px 10px;color:#333}.g{display:grid;grid-template-columns:1fr 1fr}img{width:640px;display:block}</style><h1>${title}</h1>${rows}`);
  await pg.screenshot({path:out,fullPage:true});await b.close();console.log('sheet',out)})();
