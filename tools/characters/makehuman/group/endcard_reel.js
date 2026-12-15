// 극장판 끝 화면 — 릴스(세리나케이, reel_serena_kay4.js #end)와 같은 디자인(극장10 사용자 요청 "마지막페이지 디자인변경 케이세리나세션참고")
// 마지막 장면을 흐리고 어둡게 + CITY(노랑)/ARCADE(주황) Lilita One 검정 테두리 + 한 줄 문구 + 흰 알약 cityarcade21.com, 0.5초 동안 떠오름(크기 .85→1)
// node endcard_reel.js <출력 폴더(f_00000.png…, audio.wav)> [초=3.5]   문구는 END_LINE 환경변수(기본 "To be continued...")
// PREVIEW=<저장.png> 이면 다 떠오른 한 장만 찍고 끝(시안용, 폴더의 마지막 프레임을 배경으로)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const O=path.resolve(process.argv[2]),SEC=+(process.argv[3]||3.5),FPS=24,LINE=process.env.END_LINE||'To be continued...';
const F=path.resolve(__dirname,'../../fonts');
const sm=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
(async()=>{
 const fr=fs.readdirSync(O).filter(f=>/^f_\d+\.png$/.test(f)).sort(),n0=fr.length,last='file://'+O+'/'+fr[n0-1];
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
 const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
 const H=O+'/_end.html';fs.writeFileSync(H,`<html><head><style>
 @font-face{font-family:'Lilita One';src:url(file://${F}/LilitaOne.woff2)}@font-face{font-family:'Poppins';font-weight:800;src:url(file://${F}/Poppins800.woff2)}
 html,body{margin:0;width:540px;height:960px;overflow:hidden;background:#000}
 #bg{position:absolute;inset:0;width:540px;height:960px;object-fit:cover}
 #vg{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 55%,rgba(0,0,0,.45) 100%)}
 #end{position:absolute;inset:0;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#fff;background:rgba(10,6,12,.72);backdrop-filter:blur(6px)}
 #end .t{font:96px/.95 'Lilita One';letter-spacing:2px;-webkit-text-stroke:10px #000;paint-order:stroke fill;text-shadow:0 7px 0 #000}#end .t1{color:#ffcf6a}#end .t2{color:#ff7a5a}
 #end .pr{margin:34px 30px 0;font:30px/1.2 'Lilita One';-webkit-text-stroke:6px #000;paint-order:stroke fill;text-shadow:0 4px 0 #000}
 #end .dm{margin-top:30px;font:800 26px 'Poppins',sans-serif;background:#fff;color:#111;padding:8px 22px;border-radius:40px}
 </style></head><body><img id="bg" src="${last}"><div id="vg"></div><div id="end"><div class="t t1">CITY</div><div class="t t2">ARCADE</div><div class="pr">${esc(LINE)}</div><div class="dm">cityarcade21.com</div></div></body></html>`);await p.goto('file://'+H);
 await p.evaluate(async()=>{await document.fonts.load("96px 'Lilita One'");await document.fonts.load("800 26px Poppins");await document.fonts.ready;await new Promise(r=>{const i=document.getElementById('bg');i.complete?r():i.onload=r})});
 const set=t=>p.evaluate(([a,q])=>{const e=document.getElementById('end');e.style.opacity=a;for(const c of e.children)c.style.transform=`scale(${.85+.15*q})`},[sm(t/.5),sm((t-.1)/.6)]);
 if(process.env.PREVIEW){await set(5);await p.screenshot({path:process.env.PREVIEW});await b.close();return}
 const N=Math.round(SEC*FPS);
 for(let k=0;k<N;k++){await set(k/FPS);await p.screenshot({path:`${O}/f_${String(n0+k).padStart(5,'0')}.png`})}
 await b.close();fs.unlinkSync(H);
 const {execFileSync}=require('child_process');   // 소리 뒤에 무음 붙이기(endcard.py와 같음)
 execFileSync('python3',['-c',`import soundfile as sf,numpy as np;a,sr=sf.read('${O}/audio.wav');sf.write('${O}/audio.wav',np.concatenate([a,np.zeros((int(${SEC}*sr),)+a.shape[1:])]),sr)`]);
 console.log('endcard',n0,'+',N);
})();
