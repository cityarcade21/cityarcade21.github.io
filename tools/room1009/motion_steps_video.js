// 걸음 10종 이어 붙인 영상(소리: 걸음마다 발소리). node steps.js out.mp4
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),os=require('os'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]);const NAMES=['','작은 걸음 10번','여섯 걸음 리듬','발끝으로 종종','모델처럼 발 교차','엉덩이 흔들며','한 발 축 + 밀기','반 바퀴씩 두 번','빠르게 → 천천히 멈춤','천천히 → 빨라짐','통통 튀듯'];
(async()=>{const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'stp-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{const SR=44100;window.__T0=null;
 window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*60,SR);window.__oac=o;
  Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
  Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}}});
await p.clock.install();await p.goto('http://127.0.0.1:8811/room1009/?dbg&outfit=slip_01');
for(let i=0;i<120;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{document.getElementById(id).style.visibility='hidden'}catch(e){}
 const lb=document.createElement('div');lb.id='lb';lb.style.cssText='position:fixed;left:0;right:0;bottom:60px;text-align:center;color:#fff;font:600 22px sans-serif;text-shadow:0 2px 6px #000;z-index:99';document.body.appendChild(lb);
 K.cam={d:4.7,y:1.0,ly:0.86};K.start();window.__T0=performance.now();
 const a=ac();const nb=a.createBuffer(1,a.sampleRate*.08,a.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/d.length,3);
 K.onStep=()=>{const s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();s.buffer=nb;f.type='lowpass';f.frequency.value=700;g.gain.value=.5;s.connect(f).connect(g).connect(a.destination);s.start()}});
let k=0;const shot=()=>p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')});
for(let i=1;i<=10;i++){await p.evaluate(([i,nm])=>{document.getElementById('lb').textContent=i+'. '+nm;const o=STEPS[i],r0=K.g.rotation.y;turnWalk(r0,r0+2*Math.PI,2900*o.n/(o.n+1),0,o)},[i,NAMES[i]]);
 for(let j=0;j<75;j++){await p.clock.runFor(40);await shot()}}
const secs=k*.04;
const wav=await p.evaluate(async secs=>{const o=window.__oac;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
 const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
 for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
 let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs);
await b.close();fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));
execFileSync('ffmpeg',['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png'),'-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','23',out]);
fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',out,secs.toFixed(1)+'s')})();
