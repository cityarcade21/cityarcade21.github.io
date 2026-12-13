// Room1009 베스 웨이브 춤 영상(2026-12-13 댄스1): 게임의 GEST.bwave(두 손 머리 쓸어 올린 채 가슴→골반 물결·골반 원)를 그대로 춤. 방 음악(dance) + 베스 대사 자막
// 사용: 서버 8811 켜고 VO='[[초,"소리","자막"]]' node tools/room1009/wave_video.js <저장.mp4> "char=bess&fit=suit"  (방 음악은 room=dance로 자동, BJSON 가로채기는 필요 없음: 게임이 불러올 때 어깨를 폄)
//  hipdance2_video.js를 고쳐 만듦. 소리는 OfflineAudioContext 가짜 시계로 받아 ffmpeg로 합침
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]),q=(process.argv[3]||'char=bess&fit=suit')+'&room=dance',SHOTS=!!process.env.SHOTS;
(async()=>{const tmp=fs.mkdtempSync(path.join(require('os').tmpdir(),'hv-'));
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{const SR=44100;window.__T0=null;
 window.AudioContext=window.webkitAudioContext=function(){const o=new OfflineAudioContext(2,SR*60,SR);window.__oac=o;
  Object.defineProperty(o,'currentTime',{get:()=>window.__T0==null?0:Math.max(0,(performance.now()-window.__T0)/1000)});
  Object.defineProperty(o,'state',{get:()=>'running'});o.resume=()=>Promise.resolve();return o};
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const st=P.start;P.start=function(w,...r){const c=this.context.currentTime;return st.call(this,(w==null||w<c)?c:w,...r)}}
 for(const P of [AudioScheduledSourceNode.prototype,AudioBufferSourceNode.prototype]){const sp=P.stop;P.stop=function(w){const c=this.context.currentTime;return sp.call(this,(w==null||w<c)?c:w)}}});
await p.clock.install();
await p.addInitScript(v=>{if(v)window.HC=JSON.parse(v)},process.env.HC||'');await p.addInitScript(v=>{window.NOCOV=v},!!process.env.NOCOV);await p.addInitScript(v=>{if(v)window.VO=JSON.parse(v)},process.env.VO||'');await p.addInitScript(v=>{if(v)window.CAM=JSON.parse(v)},process.env.CAM||'');if(process.env.BJSON)await p.route(/chars\/bess\/suit_game\.json/,r=>r.fulfill({status:200,contentType:'application/json',body:fs.readFileSync(process.env.BJSON)}));await p.addInitScript(v=>{if(v)window.AUTOCL=JSON.parse(v)},process.env.AUTOCL||'');await p.addInitScript({path:__dirname+'/hipdance2_shake.js'});await p.addInitScript(v=>{window.SC=JSON.parse(v)},process.env.SC||'{}');await p.goto('http://127.0.0.1:8811/room1009/?dbg&room=dance&'+q);
for(let i=0;i<160;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.R9&&R9.K&&R9.K.ok))break}
await p.evaluate(()=>{window.K=R9.K});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg','sub'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.clock.runFor(1500);
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);
await p.evaluate(()=>{window.__T0=performance.now();try{document.getElementById('visit').onclick();for(const id of ['corr','doorL','door','btn','hint','msg','sub','title'])try{document.getElementById(id).style.visibility='hidden'}catch(e){}}catch(e){console.log('room',e.message)}
 K.cam=Object.assign(K.cam||{},window.CAM||{d:4.6,y:1.05,ly:.9});window.__done=0;setTimeout(()=>R9.GEST.bwave().then(()=>setTimeout(()=>window.__done=1,600)),600);
 const VO=window.VO||[];if(VO.length){const a=window.__oac,cap=document.createElement('div');cap.style.cssText='position:fixed;left:16px;right:16px;bottom:18px;text-align:center;font:600 17px sans-serif;color:#fff;text-shadow:0 1px 3px #000,0 0 8px #000;z-index:99';document.body.appendChild(cap);
  for(const [t,u,tx] of VO){fetch(u).then(r=>r.arrayBuffer()).then(x=>a.decodeAudioData(x)).then(bf=>{const s=a.createBufferSource(),g=a.createGain();g.gain.value=1.4;s.buffer=bf;s.connect(g).connect(a.destination);s.start(t);
   const t0=window.__T0;const iv=setInterval(()=>{const now=(performance.now()-t0)/1000;if(now>=t&&now<t+bf.duration+.4)cap.textContent=tx;else if(now>=t+bf.duration+.4&&cap.textContent==tx){cap.textContent='';clearInterval(iv)}},40)})}}});
let k=0;const shot=()=>p.screenshot({path:path.join(tmp,String(k++).padStart(5,'0')+'.png')});let after=0;
for(let i=0;i<600;i++){await p.clock.runFor(40);await shot();if(await p.evaluate(()=>window.__done)&&++after>15)break}
const secs=k*.04;
const wav=await p.evaluate(async secs=>{const o=window.__oac;if(!o)return null;const ab=await o.startRendering();const n=Math.min(ab.length,Math.ceil(secs*ab.sampleRate)),ch=[ab.getChannelData(0),ab.getChannelData(1)];
 const buf=new ArrayBuffer(44+n*4),v=new DataView(buf),w=(o2,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o2+i,s.charCodeAt(i))};
 w(0,'RIFF');v.setUint32(4,36+n*4,true);w(8,'WAVE');w(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,2,true);v.setUint32(24,ab.sampleRate,true);v.setUint32(28,ab.sampleRate*4,true);v.setUint16(32,4,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*4,true);
 for(let i=0;i<n;i++)for(let c=0;c<2;c++){const s=Math.max(-1,Math.min(1,ch[c][i]));v.setInt16(44+(i*2+c)*2,s<0?s*0x8000:s*0x7fff,true)}
 let bin='';const u=new Uint8Array(buf);for(let i=0;i<u.length;i+=0x8000)bin+=String.fromCharCode.apply(null,u.subarray(i,i+0x8000));return btoa(bin)},secs);
await b.close();
const args=['-loglevel','error','-y','-framerate','25','-i',path.join(tmp,'%05d.png')];
if(wav){fs.writeFileSync(path.join(tmp,'a.wav'),Buffer.from(wav,'base64'));args.push('-i',path.join(tmp,'a.wav'),'-c:a','aac','-b:a','128k','-shortest')}
args.push('-vf','format=yuv420p','-c:v','libx264','-crf','22',out);execFileSync('ffmpeg',args);
if(SHOTS){const fr=fs.readdirSync(tmp).filter(f=>f.endsWith('.png')).sort();const pick=[0.08,.2,.3,.45,.62,.72,.85].map(x=>fr[Math.floor(x*fr.length)]);execFileSync('python3',['-c',`
import sys
from PIL import Image
ims=[Image.open(f).convert('RGB').resize((195,422)) for f in sys.argv[2:]]
c=Image.new('RGB',(195*len(ims),422))
for i,im in enumerate(ims):c.paste(im,(i*195,0))
c.save(sys.argv[1])`,out.replace('.mp4','_s.png'),...pick.map(f=>path.join(tmp,f))])}
if(process.env.FRAMES){fs.mkdirSync(process.env.FRAMES,{recursive:true});for(const f of fs.readdirSync(tmp))if(f.endsWith(".png"))fs.copyFileSync(path.join(tmp,f),path.join(process.env.FRAMES,f))}fs.rmSync(tmp,{recursive:true,force:true});   /* FRAMES=<폴더>: 낱장 그림도 남김(점검용) */console.log('saved',out,secs.toFixed(1)+'s',wav?'sound':'nosound')})();
