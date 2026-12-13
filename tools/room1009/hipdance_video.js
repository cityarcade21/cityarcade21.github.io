// Room1009 엉덩이춤 영상(소리 포함, 2026-12-13 룸1009호8): 앞으로 추다 뒤돌아 추고 다시 앞으로. 동작은 운전 게임 베스 기술(HIPS)을 Room1009 몸짓 방식(play100)으로 옮긴 것
// 사용: 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 켜고
//   node tools/room1009/hipdance_video.js <저장.mp4> "<쿼리>"   예) "char=bess&fit=suit" (베스), "outfit=slip_01" (케이)
//   환경: VO='[[초,"소리 주소","자막"],...]'(주소는 room1009/ 기준, 예 ../sfx/bess/shake_0.mp3, voice/dance_1.mp3)
//        HC='{"sq":40,"ln":26,"hp":16,"rl":12,"tw":7,"sw":.045,"bb":.04,"hy":-.3,"hz":.34,"bk":20,"bl":26}'(무릎·상체 숙임·골반 들기·좌우 기울기·비틀기·옆 밀기·위아래·손 자리)
//        CAM='{"d":4.6,"y":1.05,"ly":0.9}'(베스는 키가 커서 이 값), SHOTS=1 이면 7칸 점검 사진(<저장>_s.png), NOCOV=1 이면 치마 처리(K.cover) 끔
// 소리: 방 음악은 #visit 단추를 눌러 켬(?room=dance), 목소리는 VO. 끝나면 서버 끄기
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const out=path.resolve(process.argv[2]),q=process.argv[3]||'outfit=slip_01',SHOTS=!!process.env.SHOTS;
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
await p.addInitScript(v=>{if(v)window.HC=JSON.parse(v)},process.env.HC||'');await p.addInitScript(v=>{window.NOCOV=v},!!process.env.NOCOV);await p.addInitScript(v=>{if(v)window.VO=JSON.parse(v)},process.env.VO||'');await p.addInitScript(v=>{if(v)window.CAM=JSON.parse(v)},process.env.CAM||'');await p.goto('http://127.0.0.1:8811/room1009/?dbg&room=dance&'+q);
for(let i=0;i<160;i++){await p.clock.runFor(500);await p.waitForTimeout(150);if(await p.evaluate(()=>window.K&&K.ok))break}
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg','sub'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.clock.runFor(1500);
const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+300);
await p.evaluate(()=>{window.__T0=performance.now();try{document.getElementById('visit').onclick();for(const id of ['corr','doorL','door','btn','hint','msg','sub','title'])try{document.getElementById(id).style.visibility='hidden'}catch(e){}}catch(e){console.log('room',e.message)}
 const H=H100,FI=FI100,F=F100,f=2.4,S=t=>Math.sin(Math.PI*2*f*t),S2=t=>Math.abs(Math.sin(Math.PI*4*f*t));
 const C=Object.assign({sq:40,ln:26,hp:16,rl:12,tw:7,sw:.045,bb:.04,hy:-.3,hz:.34,bk:20,bl:26},window.HC||{});
 const ik={r:['pelvis',[-.1,C.hy,C.hz],[-1,.2,-.2]],l:['pelvis',[.1,C.hy,C.hz],[1,.2,-.2]]};
 window.__def={k:[{t:700,h:100},{t:800,ik,p:{knee:C.sq,hipPitch:C.hp,spineLow:-C.hp*.5,spine:[C.ln,0,0],head:[-C.ln*.8,0,0],handR:FI.open,handL:FI.open},f:F.grin,h:4300},
  {t:1000,ry:180,p:{knee:C.bk,hipPitch:0,spineLow:0,spine:[C.bl,0,0],head:[-C.bl*.8,0,0]},h:4300},{t:900,ry:360,p:{knee:C.sq,hipPitch:C.hp,spineLow:-C.hp*.5,spine:[C.ln,0,0],head:[-C.ln*.8,0,0]},h:200},{t:800,ik:{},p:{knee:0,hipPitch:0,spineLow:0,spine:[0,0,0],head:[0,0,0]},ry:360,h:200}],
  nocov:!!window.NOCOV,o:t=>({hipRoll:C.rl*S(t),hipTwist:C.tw*S(t),dx:C.sw*S(t),dy:C.bb*S2(t),head:[0,0,-C.rl*.3*S(t)]}),ow:[1,3]};
 K.cam=Object.assign(K.cam||{},window.CAM||{d:4.2,y:1.0,ly:.82});
 window.__done=0;play100(window.__def,0).then(()=>window.__done=1);
 const VO=window.VO||[];if(VO.length){const a=ac(),cap=document.createElement('div');cap.style.cssText='position:fixed;left:16px;right:16px;bottom:70px;text-align:center;font:600 17px sans-serif;color:#fff;text-shadow:0 1px 3px #000,0 0 8px #000;z-index:99';document.body.appendChild(cap);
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
fs.rmSync(tmp,{recursive:true,force:true});console.log('saved',out,secs.toFixed(1)+'s',wav?'sound':'nosound')})();
