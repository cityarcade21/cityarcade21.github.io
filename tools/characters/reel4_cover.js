// 릴스4 커버 10개(2026-12-15 사용자 "릴스커버 10개"). 바탕은 reel_serena_kay4.js를 SUBCSS='.sub{display:none!important}' NOEND=1 SEC=1 ONLY=… 로 찍은 cv_*.png
// node reel4_cover.js <그림폴더> <fonts폴더> <시각>   → cover4_<A~J>_<시각>.png (1080×1920). 글자는 3:4 프로필 잘림·릴스 안전 영역 안(y 1150~1500)
const {chromium}=require('playwright'),fs=require('fs');const [,,S,F,TS]=process.argv;
const C=[['A','cv_00578.png',"SOMEONE WAS<br><em>WATCHING…</em>",'#8fd3ff'],['B','cv_00609.png',"I SAW<br><em>NOTHING!</em>",'#8fd3ff'],['C','cv_00702.png',"YOU SAW<br><em>WHAT?!</em>",'#ff7a5a'],
 ['D','cv_00777.png',"PEEKING?<br><em>BURN.</em>",'#ff7a5a'],['E','cv_00843.png',"<em>FIRE</em> FOR<br>THE PEEPER",'#ff9a3a'],['F','cv_00816.png',"OH NO.<br><em>SHE'S MAD.</em>",'#ff7a5a'],
 ['G','cv_00558.png',"<em>NO WAY!</em>",'#ffcf6a'],['H','cv_00030.png',"MY BOOBS<br>AREN'T <em>SMALL!</em>",'#ff7a5a'],['I','cv_00414.png',"WANNA <em>SEE?</em>",'#ff7a5a'],['J','cv_00858.png',"WRONG DOOR,<br><em>NINJA.</em>",'#ff9a3a']];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
for(const [k,img,t,col] of C){fs.writeFileSync(S+'/cv.html',`<style>@font-face{font-family:L;src:url(file://${F}/LilitaOne.woff2)}@font-face{font-family:P;font-weight:800;src:url(file://${F}/Poppins800.woff2)}
body{margin:0;width:540px;height:960px;background:url(file://${S}/${img}) center/cover;position:relative;overflow:hidden}
.g{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(transparent,rgba(10,6,12,.55))}
.t{position:absolute;left:30px;right:95px;top:${t.includes('<br>')?600:640}px;text-align:center;color:#fff;font:60px/1 L;letter-spacing:1px;-webkit-text-stroke:9px #000;paint-order:stroke fill;text-shadow:0 6px 0 #000}.t span{display:block;white-space:nowrap}.t em{font-style:normal;color:${col}}
.s{position:absolute;left:30px;right:95px;top:${t.includes('<br>')?572:612}px;text-align:center;font:800 15px P;color:#fff;letter-spacing:3px;-webkit-text-stroke:4px #000;paint-order:stroke fill}</style>
<div class=g></div><div class=s>SERENA × K × BLACKRAY</div><div class=t id=t>${t.split('<br>').map(x=>'<span>'+x+'</span>').join('')}</div>`);await p.goto('file://'+S+'/cv.html');
await p.evaluate(async()=>{await document.fonts.ready;const e=document.getElementById('t');let f=parseFloat(getComputedStyle(e).fontSize);while([...e.children].some(c=>c.scrollWidth>e.clientWidth)&&f>30){f-=1;e.style.fontSize=f+'px'}});
await p.screenshot({path:`${S}/cover4_${k}_${TS}.png`})}await b.close()})();
