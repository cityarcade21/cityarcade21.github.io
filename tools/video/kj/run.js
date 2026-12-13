// 케이잭1(2026-12-13) K·잭 돌아보기 영상. 서버(저장소 뿌리, 8802) 켜고 이 폴더에서: node run.js preview "1.6,10,25.9" pv  /  node run.js full fr 30 → ffmpeg로 fr/%05d.jpg + mix.wav(./venv/bin/python audio.py) 합침. 계획은 plan.js, 장면은 scene_page.js, 팔 IK·손 흔들기 후보는 ik_page.js. 자막은 subtitle-rules 규칙(이름 없음·42자 나눔·목소리 동안만)
// node run.js preview "t1,t2,..." <폴더>   또는   node run.js full <폴더> [fps]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,MODE,A,B]=process.argv,PL=require('./plan.js');
(async()=>{const full=MODE==='full',DIR=full?A:B,FPS=full?+(B||30):10;fs.mkdirSync(DIR,{recursive:true});
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:full?2:(+process.env.DPR||1)});p.on('pageerror',x=>console.log('ERR',x.message));p.on('console',m=>{if(/mouth|Error/.test(m.text()))console.log(m.text().slice(0,200))});
await require('./hook.js')(p);
await p.route(/\/__vo\//,r=>r.fulfill({body:fs.readFileSync(path.join(__dirname,'vo',r.request().url().split('/__vo/')[1])),contentType:'audio/wav'}));
await p.goto('http://127.0.0.1:8802/?city=manhattan&hour='+(process.env.HR||17.6)+'&wx=clear');await p.waitForTimeout(4000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});await p.waitForTimeout(8000);
await require('./lib.js').setup(p,{DPR:full?2:(+process.env.DPR||1)});
await p.addScriptTag({path:path.join(__dirname,'ik_page.js')});await p.addScriptTag({path:path.join(__dirname,'scene_page.js')});
await p.evaluate(P=>{window.__PLAN=P},PL);
const info=await p.evaluate(VO=>__initScene(VO),PL.VO);console.log(JSON.stringify(info.S));
await p.addStyleTag({content:`#ov{position:fixed;inset:0;z-index:100000;pointer-events:none;font-family:'DejaVu Sans',sans-serif}
#sub{position:absolute;left:30px;width:415px;bottom:190px;text-align:center;color:#fff;line-height:1.28;font-weight:700;text-shadow:0 2px 6px #000,0 0 2px #000}#sub .en{font-size:25px}#sub .ko{font-size:23px;margin-top:4px;font-family:'Noto Sans CJK KR','Noto Sans CJK JP',sans-serif;color:#ffe9a8}#fd{position:absolute;inset:0;background:#000;opacity:0}
#ti,#sl,#dm{position:absolute;left:30px;right:30px;text-align:center;color:#fff;opacity:0}#ti{top:395px;font-size:30px;letter-spacing:10px;font-weight:700}#sl{top:448px;font-size:17px;letter-spacing:2px;color:#e8e2f2}#dm{top:482px;font-size:16px;letter-spacing:3px;color:#ffd27a;font-weight:700}`});
await p.evaluate(()=>{const d=document.createElement('div');d.id='ov';d.innerHTML='<div id="fd"></div><div id="sub"></div><div id="ti">CITY ARCADE</div><div id="sl"></div><div id="dm"></div>';document.body.appendChild(d)});
const cut=tx=>{let parts=tx.match(/[^.!?…]+[.!?…]*\s*/g).map(x=>x.trim()).filter(Boolean),out=[];for(let p of parts){while(p.length>42){const n=Math.ceil(p.length/42),h=Math.round(p.length/n);let i=p.indexOf(', ',h-8);if(i<0||i>42)i=-1;if(i<0){let best=-1;for(let k=0;k<p.length;k++)if(p[k]===' '&&k<=42&&(best<0||Math.abs(k-h)<Math.abs(best-h)))best=k;i=best}out.push(p.slice(0,i+1).trim());p=p.slice(i+1).trim()}out.push(p)}
 const m=[];for(const x of out){if(m.length&&(m[m.length-1]+' '+x).length<=42&&(x.length<14||m[m.length-1].length<14))m[m.length-1]+=' '+x;else m.push(x)}return m};
await p.evaluate(([a,b])=>{document.getElementById('sl').textContent=a;document.getElementById('dm').textContent=b},[PL.SLOGAN,PL.DOMAIN]);
// 케이잭3: 릴스 안전 영역(글자 x 60~890, y ~1550 위) 안에 영어 한 줄 아래 한글
const SUBS=PL.VO.map(v=>({t0:v.t,t1:v.t+v.d,x:'<div class="en">'+v.tx+'</div><div class="ko">'+v.ko+'</div>'}));
SUBS.forEach((u,i)=>{u.t1=Math.max(u.t1+.3,u.t0+1);if(SUBS[i+1]&&u.t1>SUBS[i+1].t0)u.t1=SUBS[i+1].t0});
console.log(JSON.stringify(SUBS.map(u=>[u.t0.toFixed(2),u.t1.toFixed(2),u.x])));
const ovl=async t=>p.evaluate(([t,SUBS,FADE,END])=>{let s='';for(const u of SUBS)if(t>=u.t0&&t<u.t1)s=u.x;
 const sb=document.getElementById('sub');if(sb.innerHTML!==s)sb.innerHTML=s;const k=Math.min(1,Math.max(0,(t-FADE)/1.6));document.getElementById('fd').style.opacity=k;
 const out=1-Math.min(1,Math.max(0,(t-END+.4)/.4));[['ti',1.0],['sl',1.8],['dm',2.6]].forEach(([id,o])=>document.getElementById(id).style.opacity=Math.min(1,Math.max(0,(t-FADE-o)/.8))*out)},[t,SUBS,PL.FADE,PL.END]);
await p.evaluate(()=>__step(30,30));
const want=full?null:A.split(',').map(Number);let n=0;const N=Math.round(PL.END*FPS);
for(let i=0;i<=N;i++){const t=i/FPS;if(!full&&t>Math.max(...want)+.01)break;
 const shoot=full?t>=(+process.env.FROM||0)-1e-6:want.some(w=>Math.abs(w-t)<.5/FPS);/*FROM=초: 그 뒤 장면만 다시 찍기(번호는 그대로)*/await p.evaluate(F=>__step(Math.round(30/F),30),FPS);
 await p.evaluate(([t,dt,nr])=>__SC(t,dt,nr),[t,1/FPS,!shoot]);
 if(shoot){await ovl(t);const f=full?path.join(DIR,String(i).padStart(5,'0')+'.jpg'):path.join(DIR,'p_'+t.toFixed(1)+'.jpg');await p.screenshot({path:f,type:'jpeg',quality:full?92:80});n++;if(full&&n%60===0)console.log('frame',n,'/',N+1)}}
console.log('done',n);await b.close()})();
