// Room1009 실제 속도 영상(소리 포함) 만들기 — 2026-12-05 사용자 요청: "영상 만들 때 음향을 꼭 넣기"
// 쓰는 법: 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 을 띄운 뒤
//   node tools/room1009/record_video.js <저장할.mp4> [주소 뒤 쿼리, 예: "spin&outfit=cocktail_05"] [기본 주소]
//   (실제 사이트: 세 번째 인자에 https://cityarcade21.github.io/room1009/)
//   노크 전에 기다릴 초는 PRE=6 처럼 앞에 붙임(방 안 소리 들려 줄 때)
// 방식: 브라우저 시계를 멈춰 40ms씩 넘기며 화면을 찍고(25fps), 소리는 AudioContext를 OfflineAudioContext로 바꿔
//   같은 가짜 시계에 맞춰 예약된 소리(노크·걸쇠·문·목소리)를 끝에 한꺼번에 렌더링 → ffmpeg로 합침. 노크부터 KNOCK AGAIN까지 전체.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]||'room1009.mp4'),q=process.argv[3]||'',base=process.argv[4]||'http://127.0.0.1:8811/room1009/';
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'r9v-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});
await p.addInitScript({path:__dirname+'/pda.js'});await p.addInitScript({path:__dirname+'/scene.js'});await p.addInitScript({path:__dirname+'/nude.js'});
await p.addInitScript(()=>{try{localStorage.setItem('r9_fails','2')}catch(e){}
 const SR=44100;window.__T0=null;
 window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*120,SR);window.__oac=o;
  Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
  Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
 // start()를 시간 없이 부르면 오프라인에선 0초에 울리므로 지금 시각으로 바꿔 줌(AudioBufferSourceNode는 start를 따로 가짐)
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}}
 // stop()도 시간 없이 부르면 오프라인에선 0초에 멈춰 소리가 통째로 사라짐(긴 반복 소리: 샤워·라디오 지직) → 지금 시각으로
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()=='error'||/PDA/.test(m.text()))console.log('CON',m.text())});
await p.clock.install();
await p.goto(base+'?dbg'+(q?'&'+q:''));
for(let i=0;i<120;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
await p.click('#visit');await p.clock.runFor(1500);
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);
await p.evaluate(()=>{window.__T0=performance.now()});
let k=0;const shot=()=>p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')});
const pre=process.env.PRE?Math.round(+process.env.PRE*25):12;for(let i=0;i<pre;i++){await p.clock.runFor(40);await shot()}   // PRE=초: 노크 전에 방 안 소리를 듣는 시간
for(let t=0;t<3;t++){await p.click('#doorL',{position:{x:135,y:300+t*40}});for(let j=0;j<6;j++){await p.clock.runFor(40);await shot()}}let done=0;
for(let i=0;i<3000;i++){await p.clock.runFor(40);await shot();
 if(process.env.TAP&&i%25==0){const h=await p.$('#hots i:not(.done)');if(h&&!(await p.evaluate(()=>document.getElementById('sub').classList.contains('on'))))await h.click({force:true})}   // TAP=1: 방 안 장면에서 물건을 차례로 누름
 if(await p.evaluate(()=>window.__DONE))break;
 const again=await p.evaluate(()=>{const b=document.getElementById('btn');return /KNOCK AGAIN/.test(b.textContent)&&!b.classList.contains('hide')});
 if(again&&++done>25)break}
const secs=k*0.04;
const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
 const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
 for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
 let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs);
await b.close();
const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png')];
if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-shortest')}
args.push('-vf','format=yuv420p','-c:v','libx264','-crf','22',out);execFileSync('ffmpeg',args);
fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',out,secs.toFixed(1)+'s',wav?'소리 있음':'소리 없음')})();
