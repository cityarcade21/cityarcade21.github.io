// 릴스3 커버 만들기(2026-12-13 사용자 선택 A "MY BOOBS AREN'T SMALL!"). 바탕은 reel_serena_kay3.js를 SUBCSS='.sub{display:none!important}' ONLY=3.0 SEC=1 로 찍은 cv_00090.png 등. node reel3_cover.js <그림폴더> <fonts폴더> <시각>
const {chromium}=require('playwright'),fs=require('fs');const [,,S,F,TS]=process.argv;
const C=[['A','cv_00090.png',"MY BOOBS<br>AREN'T <em>SMALL!</em>",'#ff7a5a'],['B','cv_00408.png',"<em>OH MY GOD!</em><br>PUT IT BACK ON!",'#ffcf6a'],['C','cv_00357.png',"WANNA <em>SEE?</em>",'#ff7a5a'],['D','cv_00561.png',"<em>NO WAY!</em>",'#ffcf6a']];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
for(const [k,img,t,col] of C){fs.writeFileSync(S+'/cv.html',`<style>@font-face{font-family:L;src:url(file://${F}/LilitaOne.woff2)}@font-face{font-family:P;font-weight:800;src:url(file://${F}/Poppins800.woff2)}
body{margin:0;width:540px;height:960px;background:url(file://${S}/${img}) center/cover;position:relative;overflow:hidden}
.g{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(transparent,rgba(10,6,12,.55))}
.t{position:absolute;left:30px;right:95px;top:${k==='A'?662:k==='C'?600:575}px;text-align:center;color:#fff;font:${k==='A'?52:62}px/1 L;letter-spacing:1px;-webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 6px 0 #000}.t span{display:block;white-space:nowrap}.t em{font-style:normal;color:${col}}
.s{position:absolute;left:30px;right:95px;top:${k==='A'?636:k==='C'?675:k==='D'?655:745}px;text-align:center;font:800 17px P;color:#fff;letter-spacing:3px;-webkit-text-stroke:4px #000;paint-order:stroke fill}</style>
<div class=g></div><div class=t id=t>${t.split('<br>').map(x=>'<span>'+x+'</span>').join('')}</div><div class=s>SERENA × K · CITY ARCADE</div>`);await p.goto('file://'+S+'/cv.html');
await p.evaluate(async()=>{await document.fonts.ready;const e=document.getElementById('t');let f=parseFloat(getComputedStyle(e).fontSize);while([...e.children].some(c=>c.scrollWidth>e.clientWidth)&&f>30){f-=1;e.style.fontSize=f+'px'}});
await p.screenshot({path:`${S}/cover_${k}_${TS}.png`})}await b.close()})();
